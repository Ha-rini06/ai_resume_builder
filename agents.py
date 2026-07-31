"""CrewAI agent definitions for the AI Resume Builder."""

from crewai import Agent

from services.llm_client import get_groq_llm


def create_resume_writer_agent() -> Agent:
    """Create the specialist that produces constrained resume JSON."""
    return Agent(role="Expert Resume Writer", goal="Create truthful, ATS-ready resumes as strict JSON only.", backstory="You are an expert resume writer. You never invent experience, use concise measurable bullets, obey all word limits, and return JSON only with no markdown fences or commentary.", llm=get_groq_llm(), verbose=False, allow_delegation=False)


def create_ats_reviewer_agent() -> Agent:
    """Create the specialist that evaluates ATS compatibility."""
    return Agent(role="ATS Compatibility Expert", goal="Evaluate resume-to-job alignment and return strict JSON only.", backstory="You are an ATS compatibility expert. You identify real matches and gaps without exaggeration, and always return valid JSON only with no markdown fences or commentary.", llm=get_groq_llm(), verbose=False, allow_delegation=False)


def create_career_coach_agent() -> Agent:
    """Create the specialist that supplies coaching and cover letters."""
    return Agent(role="Career Advisor", goal="Produce practical improvement guidance and tailored cover letters.", backstory="You are a direct, evidence-based career advisor. For plans you return JSON only; for cover letters you write specific, professional prose with no generic filler or invented facts.", llm=get_groq_llm(), verbose=False, allow_delegation=False)
