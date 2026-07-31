import { useState } from 'react';
import LoadingSpinner from './LoadingSpinner';
import { getATSReport, getImprovementPlan } from '../services/api';

export default function ATSChecker({ resume, jobDescription, onPlan }) {
  const [report, setReport] = useState(null); const [loading, setLoading] = useState(false); const [error, setError] = useState('');
  async function check() { if (!resume || !jobDescription.trim()) { setError('Generate a resume before checking its ATS match.'); return; } setLoading(true); setError(''); try { const data = await getATSReport(resume, jobDescription); setReport(data); onPlan(await getImprovementPlan(resume, jobDescription)); } catch (err) { setError(err.message); } finally { setLoading(false); } }
  const color = report?.score >= 75 ? '#16a34a' : report?.score >= 50 ? '#d97706' : '#dc2626';
  return <section className="card"><div className="card-kicker">STEP 02</div><h2>ATS Match</h2><p className="card-intro">See the evidence behind your fit, then improve the gaps.</p><button className="primary-button" onClick={check} disabled={loading}>{loading ? 'Checking match' : 'Check ATS Score'}</button>{error && <p className="error">{error}</p>}{loading && <LoadingSpinner />}{report && <div className="report"><div className="score-row"><div className="score-number" style={{ color }}>{report.score}<small>/100</small></div><p>{report.score >= 75 ? 'Strong alignment' : report.score >= 50 ? 'Good foundation' : 'Needs tailoring'}</p></div><div className="progress"><i style={{ width: `${report.score}%`, background: color }} /></div><Group title="Matched keywords" values={report.matched_keywords} good /><Group title="Keywords to add" values={report.missing_keywords} /><List title="What works" values={report.strengths} /><List title="What to improve" values={report.weaknesses} /></div>}</section>;
}
function Group({ title, values, good }) { return <div className="report-section"><h4>{title}</h4><div className="chips">{values.map(value => <span className={good ? 'chip good' : 'chip'} key={value}>{value}</span>)}</div></div>; }
function List({ title, values }) { return <div className="report-section"><h4>{title}</h4><ul>{values.map(value => <li key={value}>{value}</li>)}</ul></div>; }
