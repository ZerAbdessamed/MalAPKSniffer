'use client';
import { useEffect, useState } from 'react';

const API = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8080';
type Scan = { scan_id: string; filename: string; sha256: string; status: string; verdict?: string; risk_score?: number };
export default function Home() {
  const [scans, setScans] = useState<Scan[]>([]);
  const [busy, setBusy] = useState(false);
  const [message, setMessage] = useState('');
  async function refresh() {
    try { const r = await fetch(`${API}/api/scans`); if (r.ok) setScans(await r.json()); }
    catch { setMessage('API unavailable. Start the FastAPI service on port 8080.'); }
  }
  useEffect(() => { refresh(); const t = setInterval(refresh, 4000); return () => clearInterval(t); }, []);
  async function upload(e: React.ChangeEvent<HTMLInputElement>) {
    const file = e.target.files?.[0]; if (!file) return;
    const body = new FormData(); body.append('file', file); setBusy(true); setMessage('');
    try { const r = await fetch(`${API}/api/scans`, { method: 'POST', body }); const data = await r.json();
      if (!r.ok) throw new Error(data.detail || 'Upload failed');
      setMessage(`Scan submitted: ${data.scan_id}`); await refresh();
    } catch (err) { setMessage(err instanceof Error ? err.message : 'Upload failed'); }
    finally { setBusy(false); e.target.value = ''; }
  }
  const count = (v: string) => scans.filter(s => s.verdict === v).length;
  return <main className="mx-auto max-w-6xl p-8">
    <header className="mb-10 flex flex-wrap items-center justify-between gap-4">
      <div><p className="text-sm uppercase tracking-[.25em] text-cyan-400">Android Threat Analysis</p><h1 className="mt-2 text-4xl font-bold">MalAPKSniffer</h1><p className="mt-2 text-slate-400">Lightweight malware analysis and analyst workbench</p></div>
      <label className="cursor-pointer rounded-lg bg-cyan-500 px-5 py-3 font-semibold text-slate-950 hover:bg-cyan-400">{busy ? 'Uploading…' : 'Upload APK'}<input className="hidden" type="file" accept=".apk" onChange={upload} disabled={busy}/></label>
    </header>
    {message && <p className="mb-5 rounded-lg border border-slate-700 bg-slate-900 p-3 text-sm">{message}</p>}
    <section className="grid gap-4 sm:grid-cols-2 lg:grid-cols-4">
      {[['Total scans', scans.length],['Malicious',count('MALICIOUS')],['Suspicious',count('SUSPICIOUS')],['Benign',count('BENIGN')]].map(([label,value]) =>
        <div key={label} className="rounded-xl border border-slate-800 bg-slate-900 p-5"><p className="text-sm text-slate-400">{label}</p><p className="mt-2 text-3xl font-bold">{value}</p></div>)}
    </section>
    <section className="mt-10 rounded-xl border border-slate-800 bg-slate-900 p-6">
      <div className="mb-5 flex items-center justify-between"><h2 className="text-xl font-semibold">Recent scans</h2><button onClick={refresh} className="text-sm text-cyan-400">Refresh</button></div>
      <div className="overflow-x-auto"><table className="w-full text-left text-sm"><thead className="text-slate-400"><tr><th className="p-3">File</th><th className="p-3">SHA-256</th><th className="p-3">Status</th><th className="p-3">Verdict</th><th className="p-3">Risk</th></tr></thead>
      <tbody>{scans.map(s => <tr key={s.scan_id} className="border-t border-slate-800"><td className="p-3">{s.filename}</td><td className="p-3 font-mono">{s.sha256.slice(0,16)}…</td><td className="p-3">{s.status}</td><td className="p-3">{s.verdict || '—'}</td><td className="p-3">{s.risk_score ?? '—'}</td></tr>)}
      {scans.length === 0 && <tr><td colSpan={5} className="p-6 text-center text-slate-500">No scans yet. Upload an APK to begin.</td></tr>}</tbody></table></div>
    </section>
    <p className="mt-6 text-xs text-slate-500">Research prototype. Heuristic findings and synthetic-demo ML predictions are not definitive malware determinations. APKs are not executed.</p>
  </main>;
}
