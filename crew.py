"""Crew workflow entry points with reliable JSON parsing."""

import json
import logging
import re
from crewai import Crew, Process

from agents import create_ats_reviewer_agent, create_career_coach_agent, create_resume_writer_agent
from tasks import ats_review_task, cover_letter_task, generate_resume_task, improvement_plan_task


def _raw(result: object) -> str:
    """Extract a text response from CrewAI's output object."""
    return str(getattr(result, "raw", result)).strip()


def _run_json(agent, task_factory, *values: object) -> dict:
    """Run a one-task crew and retry once with a stricter JSON task if needed."""
    task = task_factory(agent, *values)
    result = Crew(agents=[agent], tasks=[task], process=Process.sequential, verbose=False).kickoff()
    try:
        return json.loads(_raw(result))
    except json.JSONDecodeError:
        retry_task = task_factory(agent, *values)
        retry_task.description += "\n\nYour previous response could not be parsed. Return only valid JSON, nothing else."
        retry_result = Crew(agents=[agent], tasks=[retry_task], process=Process.sequential, verbose=False).kickoff()
        return json.loads(_raw(retry_result))


def generate_resume_crew(student_profile: str, job_description: str, target_words: int = 400) -> dict:
    """Generate and parse resume JSON."""
    resume = _run_json(create_resume_writer_agent(), generate_resume_task, student_profile, job_description, target_words)
    text_parts = [resume.get("summary", ""), *resume.get("achievements", [])]
    for entry in [*resume.get("experience", []), *resume.get("projects", [])]:
        text_parts.extend(entry.get("bullets", []))
    word_count = len(re.findall(r"\b\w+[\w-]*\b", " ".join(text_parts)))
    if word_count > 550:
        logging.warning("Generated resume contains %s words across summary, bullets, and achievements; expected at most 550.", word_count)
    return resume


def ats_review_crew(resume_json: dict, job_description: str) -> dict:
    """Generate and parse the ATS review JSON."""
    return _run_json(create_ats_reviewer_agent(), ats_review_task, resume_json, job_description)


def improvement_plan_crew(resume_json: dict, job_description: str) -> dict:
    """Generate and parse the improvement plan JSON."""
    return _run_json(create_career_coach_agent(), improvement_plan_task, resume_json, job_description)


def cover_letter_crew(resume_json: dict, job_description: str) -> str:
    """Generate the plain-text cover letter."""
    agent = create_career_coach_agent()
    task = cover_letter_task(agent, resume_json, job_description)
    letter = _raw(Crew(agents=[agent], tasks=[task], process=Process.sequential, verbose=False).kickoff())
    word_count = len(re.findall(r"\b\w+[\w-]*\b", letter))
    if word_count > 380:
        logging.warning("Generated cover letter contains %s words; expected at most 380.", word_count)
    return letter
