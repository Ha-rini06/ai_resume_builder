"""Task factories used by the resume-building workflows."""

import json
from datetime import date
from crewai import Task


RESUME_SCHEMA = '''{"name":"string","contact":{"email":"string","phone":"string","location":"string","linkedin":"string","github":"string","portfolio":"string"},"summary":"string, maximum 40 words","education":[{"institution":"string","location":"string","degree":"string","cgpa":"string","years":"string"}],"skills":{"languages":["string"],"tools":["string"],"databases":["string"]},"experience":[{"role":"string","company":"string","location":"string","dates":"string","bullets":["each bullet maximum 20 words; maximum 4"]}],"projects":[{"name":"string","stack":"string","date":"string","bullets":["maximum 3"]}],"achievements":["string"]}'''


def generate_resume_task(agent, student_profile: str, job_description: str, target_words: int = 400) -> Task:
    """Build the task for creating an ATS-optimized resume."""
    return Task(description=f"""Create a truthful, targeted, professional resume from the student profile and job description below. Return STRICT JSON ONLY: no markdown fences, commentary, or keys beyond this schema: {RESUME_SCHEMA}.

This is a conventional one-page software-engineering resume, not a profile summary. Make it read like a real applicant document: concise factual headline, prioritized technical skills, action-led experience, and projects with outcomes. Target approximately {target_words} total words, staying within 480 to 550 words. Use one education entry, at most two experience entries, at most two projects, and at most three achievements. Use accurate metrics only when supplied. Do not fabricate facts, vague objectives, soft-skill lists, or generic filler.

CONTENT ENRICHMENT: Expand terse profile notes into polished, ATS-ready resume language. Explain the supplied technical context, implementation detail, and job-description relevance in complete professional phrasing; for example, turn a supplied technology list and quantified result into an outcome-led bullet. Include relevant coursework, tools, testing, deployment, collaboration context, and project capabilities when explicitly supported by the profile. You may improve wording and connect supplied facts, but never invent employers, users, metrics, technologies, certifications, responsibilities, or outcomes. Prefer a focused but substantive resume over a minimal one.

SUMMARY: Write two lines maximum, approximately 28 to 32 words. Open with the specific role title or field from the job description, never a generic label. Include final-year status or years of relevant experience, two or three technologies present in both the profile and job description, and one quantified proof point from the strongest project or internship.

EXPERIENCE AND PROJECT BULLETS: Use at most three bullets per entry, each 12 to 18 words. Every bullet must follow this pattern: strong action verb + specific work completed + quantified outcome or concrete scope. Rewrite vague claims so each includes a number, metric, user count, endpoint count, record count, team scope, or other supplied concrete scope. Prioritize technologies and keywords shared with the job description. Never repeat an accomplishment in another section; every real activity belongs in only its most relevant section.

ONE-PAGE PRIORITIZATION: If the profile offers too much content, drop the least job-relevant entry rather than crowding the page. Do not invent duplicate entries, such as a project-developer experience entry for projects already listed under Projects.

MANDATORY FINAL AUDIT BEFORE OUTPUT: Verify that the summary has 28 to 32 words; every experience/project bullet has 12 to 18 words and a concrete number or scope; and no project appears in both Experience and Projects. If a project is listed under Projects, it must not appear as an experience role, employer, or bullet. Remove any entry or bullet that fails these rules rather than returning a noncompliant resume. Return only the final audited JSON.

STUDENT PROFILE:
{student_profile}

JOB DESCRIPTION:
{job_description}""", expected_output="One valid JSON object matching the provided resume schema only.", agent=agent)


def ats_review_task(agent, resume_json: dict, job_description: str) -> Task:
    """Build the task for ATS evaluation."""
    return Task(description=f"""Review this resume against the job description. Return STRICT JSON ONLY, no markdown fences or commentary: {{"score":0,"matched_keywords":["string"],"missing_keywords":["string"],"strengths":["string"],"weaknesses":["string"]}}. Score must be an integer from 0 to 100 and findings must be grounded in the supplied material.\n\nRESUME JSON:\n{json.dumps(resume_json)}\n\nJOB DESCRIPTION:\n{job_description}""", expected_output="One valid ATS report JSON object only.", agent=agent)


def improvement_plan_task(agent, resume_json: dict, job_description: str) -> Task:
    """Build the task for a focused career improvement plan."""
    return Task(description=f"""Create a practical improvement plan based on the resume and job description. Return STRICT JSON ONLY, no markdown fences or commentary: {{"missing_skills":["string"],"certifications":["string"],"roadmap":["ordered actionable step"]}}. Do not recommend skills already shown as strengths unless deeper practice is needed.\n\nRESUME JSON:\n{json.dumps(resume_json)}\n\nJOB DESCRIPTION:\n{job_description}""", expected_output="One valid improvement plan JSON object only.", agent=agent)


def cover_letter_task(agent, resume_json: dict, job_description: str) -> Task:
    """Build the task for a tailored, plain-text cover letter."""
    today = date.today().strftime("%B %d, %Y")
    return Task(description=f"""Write a 300 to 350 word, plain-text cover letter using only the supplied resume, job description, and any RECIPIENT DETAILS supplied at the end of the job description. It must fit one page including header, date, and signature. Include applicant name/address/phone/email header, then this exact date on its own line: {today}. Do not add spaces before that date because the document exporter will align it. Use the provided recipient name, company, and location in the recipient block when available; otherwise use "Hiring Manager" and the company name extracted from the job description. Then include Dear Hiring Manager, exactly four body paragraphs (role interest; relevant background and core skills; one proof-point project; company-specific rationale), then a direct thank-you and invitation to discuss, Sincerely, and applicant name.

Paragraph three must reference exactly one project and exactly one specific number. Paragraph four must anchor its rationale in an actual job-description detail such as the company product area, technology, or stated responsibility. Never use generic praise. Do not use the phrase pattern "I am confident that I can make a valuable contribution" or "valuable addition"; instead state the concrete outcome the employer should expect. Do not open the closing with "In conclusion." Do not repeat a fact or accomplishment across paragraphs two, three, or the closing. No markdown, no JSON, no bracket placeholders except recipient name/company block, generic filler, or invented claims.

MANDATORY FINAL AUDIT BEFORE OUTPUT: Verify 300 to 350 words, exactly one named project and one number in paragraph three, an actual extracted job-description anchor in paragraph four, no banned filler phrase, no "In conclusion," and no repeated accomplishment across paragraphs. Rewrite before responding if any check fails.

RESUME JSON:
{json.dumps(resume_json)}

JOB DESCRIPTION:
{job_description}""", expected_output="A complete, tailored plain-text cover letter.", agent=agent)
