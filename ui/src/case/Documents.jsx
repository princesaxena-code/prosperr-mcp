import { useEffect, useRef, useState } from "react";
import { get, post, remove } from "../api.js";
import Timeline from "./Timeline.jsx";

const STATE = { reading: "Reading", done: "Read", needs_password: "Locked", failed: "Problem" };

export default function Documents({ id, state, act, reload }) {
  const [live, setLive] = useState({ events: [], documents: [] });
  const [chosen, setChosen] = useState(null);
  const [problems, setProblems] = useState([]);
  const [over, setOver] = useState(false);
  const [round, setRound] = useState(0); // starts the polling again after an upload
  const files = useRef(new Map()); // kept in this page only, to send a locked file again with its password
  const input = useRef();

  useEffect(() => {
    let stop = false, after = 0, wasReading = false;
    const poll = async () => {
      if (stop) return;
      let reading = true;
      try {
        const r = await get(`/cases/${id}/timeline?after=${after}`);
        if (stop) return;
        after = r.events.at(-1)?.id ?? after;
        setLive((old) => ({ events: merge(old.events, r.events), documents: r.documents }));
        reading = r.documents.some((d) => d.status === "reading");
        if (wasReading && !reading) reload();
        wasReading = reading;
      } catch { /* the next try shows whether the app is back */ }
      if (reading) setTimeout(poll, 350);
    };
    poll();
    return () => { stop = true; };
  }, [id, round, reload]);

  const send = async (list, password = "", replaces) => {
    setProblems([]);
    for (const file of list) {
      const form = new FormData();
      form.append("file", file);
      form.append("password", password);
      if (replaces) form.append("replaces", replaces);
      try {
        const { id: document } = await post(`/cases/${id}/documents`, form);
        files.current.set(document, file);
        setChosen(document);
      } catch (e) { setProblems((p) => [...p, `${file.name}: ${e.message}`]); }
    }
    setRound((r) => r + 1);
  };
  const drop = (e) => { e.preventDefault(); setOver(false); send([...e.dataTransfer.files]); };
  const documents = live.documents;
  const current = documents.find((d) => d.id === chosen) || documents[0];
  const reading = documents.some((d) => d.status === "reading");
  const usable = documents.some((d) => d.status === "done");

  return (
    <main className="stage" onDragOver={(e) => { e.preventDefault(); setOver(true); }} onDragLeave={() => setOver(false)} onDrop={drop}>
      <aside>
        <button className={`drop ${over ? "over" : ""}`} onClick={() => input.current.click()}>
          <strong>{documents.length ? "Add another file" : "Drop files here"}</strong>
          <span>or choose them. PDF, or the portal's text and JSON files, up to 25 MB</span>
        </button>
        <input ref={input} type="file" multiple hidden accept=".pdf,.txt,.json" onChange={(e) => { send([...e.target.files]); e.target.value = ""; }} />
        {problems.map((p) => <p key={p} className="stage-problem" role="alert">{p}</p>)}
        <ul className="files">
          {documents.map((d) => (
            <li key={d.id} className={d.id === current?.id ? "on" : ""}>
              <button onClick={() => setChosen(d.id)}><strong>{d.kind === "unknown" && d.status === "reading" ? "New file" : d.name}</strong><span className={`file-state ${d.status}`}>{STATE[d.status]}</span></button>
              {d.status !== "reading" && <button className="drop-file" aria-label={`Remove ${d.name}`} onClick={() => confirm(`Remove this ${d.name} and its figures?`) && act(async () => { await remove(`/documents/${d.id}`); setLive((l) => ({ ...l, documents: l.documents.filter((x) => x.id !== d.id) })); })}>×</button>}
            </li>
          ))}
        </ul>
        {usable && !reading && <a className="main link" href={`#/case/${id}/check`}>Check {state.to_confirm || "the"} figures</a>}
        <p className="stage-note">Files are read on this computer and are not kept. Names, PAN and addresses are left out of what is saved.</p>
      </aside>
      <section aria-live="polite">
        {current ? <Timeline key={current.id} document={current} events={live.events.filter((e) => e.document_id === current.id)}
          unlock={files.current.has(current.id) ? (password) => send([files.current.get(current.id)], password, current.id) : null} /> : <Welcome id={id} />}
      </section>
    </main>
  );
}

const merge = (old, fresh) => { const seen = new Set(old.map((e) => e.id)); return [...old, ...fresh.filter((e) => !seen.has(e.id))]; };

const Welcome = ({ id }) => (
  <div className="welcome">
    <h2>Every figure is read twice</h2>
    <p>Two readers go through each PDF on their own. Where they agree, the figure is tied off. Where they differ, you decide.</p>
    <svg viewBox="0 0 600 190" aria-hidden="true" fill="none" strokeWidth="5" strokeLinecap="round">
      <path d="M10 40C90 40 100 95 160 95S230 40 300 40 370 95 440 95 510 40 590 40" stroke="var(--one)" />
      <path d="M10 150C90 150 100 95 160 95S230 150 300 150 370 95 440 95 510 150 590 150" stroke="var(--two)" />
      <circle cx="160" cy="95" r="11" fill="var(--agree)" /><circle cx="440" cy="95" r="11" fill="var(--agree)" />
    </svg>
    <p>Works with Form 16, 26AS, the AIS (PDF) and the prefilled return (JSON). No documents? <a href={`#/case/${id}/questions`}>Type the figures instead</a>.</p>
  </div>
);
