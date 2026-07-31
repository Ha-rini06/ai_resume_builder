const BASE_URL = 'http://localhost:8000';

async function request(path, body) {
  const response = await fetch(`${BASE_URL}${path}`, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(body) });
  const data = await response.json().catch(() => ({}));
  if (!response.ok) throw new Error(data.detail || 'The request could not be completed.');
  return data;
}
export const generateResume = (student_profile, job_description, target_words) => request('/generate-resume', { student_profile, job_description, target_words });
export const getATSReport = (resume, job_description) => request('/ats-report', { resume, job_description });
export const getImprovementPlan = (resume, job_description) => request('/improvement-plan', { resume, job_description });
export const getCoverLetter = (resume, job_description, recipient = {}) => request('/cover-letter', { resume, job_description, ...recipient });
export const fileUrl = (url) => `${BASE_URL}${url}`;
