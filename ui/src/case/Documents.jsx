import { useEffect, useRef, useState } from "react";
import { get, post, remove } from "../api.js";
import { Icon } from "../parts/Icon.jsx";
import { Title } from "../parts/Shell.jsx";
import Timeline from "./Timeline.jsx";
import Unlock from "./Unlock.jsx";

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
    let stop = false, after = 0, before = round ? "" : null; // after an upload the case is always loaded again: a small file is read before the first look
    const poll = async () => {
      if (stop) return;
      let reading = true;
      try {
        const r = await get(`/cases/${id}/timeline?after=${after}`);
        if (stop) return;
        const all = after === 0; // everything was asked for: drop what is on screen, as a removed file's step numbers are used again
        after = r.events.at(-1)?.id ?? after;
        setLive((old) => ({ events: all ? r.events : merge(old.events, r.events), documents: r.documents }));
        reading = r.documents.some((d) => d.status === "reading");
        const now = r.documents.map((d) => `${d.id}${d.status}`).join();
        if (!reading && before !== null && before !== now) reload();
        before = now;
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
  const locked = documents.filter((d) => d.status === "needs_password");
  const usable = documents.some((d) => d.status === "done" && !d.problem);

  const choose = () => input.current.click();
  return (
    <div className="reading" onDragOver={(e) => { e.preventDefault(); setOver(true); }} onDragLeave={() => setOver(false)} onDrop={drop}>
      <Title sub="Two readers go through every PDF separately, and only matching figures pass."
        side={usable && !reading && <a className="button dark" href={`#/case/${id}/check`}>Check the figures <Icon name="next" /></a>}>Documents</Title>
      <input ref={input} type="file" multiple hidden accept=".pdf,.txt,.json" onChange={(e) => { send([...e.target.files]); e.target.value = ""; }} />
      {problems.map((p) => <p key={p} className="alert" role="alert">{p}</p>)}
      {documents.length > 0 ? (
        <ul className="files">
          {documents.map((d) => (
            <li key={d.id} className={`${d.id === current?.id ? "on" : ""} ${unread(d) ? "failed" : d.status}`}>
              <button onClick={() => setChosen(d.id)}><i><Icon name={d.status === "done" && !d.problem ? "check" : d.status === "reading" ? "file" : "alert"} /></i><span>{d.kind === "unknown" && d.status !== "done" ? files.current.get(d.id)?.name || (d.status === "needs_password" ? "Locked file" : d.status === "reading" ? "New file" : d.name) : d.name}<small>{unread(d) ? "Not read" : STATE[d.status]}</small></span></button>
              {d.status !== "reading" && <button className="icon-only" aria-label={`Remove ${d.name}`} onClick={() => confirm(`Remove this ${d.name} and its figures?`) && act(async () => { await remove(`/documents/${d.id}`); setLive((l) => ({ ...l, documents: l.documents.filter((x) => x.id !== d.id) })); })}><Icon name="close" /></button>}
            </li>
          ))}
          <li className={`add ${over ? "over" : ""}`}><button onClick={choose}><i><Icon name="plus" /></i><span>Add files<small>or drop them here</small></span></button></li>
        </ul>
      ) : <Empty id={id} choose={choose} over={over} />}
      {locked.map((d, i) => <Unlock key={d.id} document={d} file={files.current.get(d.id)} first={i === 0} unlock={(file, password) => send([file], password, d.id)} />)}
      {current && current.status !== "needs_password" && <Timeline key={current.id} document={current} events={live.events.filter((e) => e.document_id === current.id)} />}
    </div>
  );
}

const unread = (d) => d.status === "done" && !!d.problem; // kept in the case, but no figures came from it
const merge = (old, fresh) => { const seen = new Set(old.map((e) => e.id)); return [...old, ...fresh.filter((e) => !seen.has(e.id))]; };

const KINDS = [["Form 16", "PDF from the employer"], ["Form 26AS", "PDF or text file"], ["AIS", "PDF or JSON, locked is fine"], ["Prefilled return", "JSON from the portal"]];

const Empty = ({ id, choose, over }) => (
  <div className={`dropzone ${over ? "over" : ""}`}>
    <div className="fan" aria-hidden="true">{KINDS.map(([name], i) => <div key={name} style={{ "--n": i - 1.5 }}><b>{name}</b><u /><u /><u /><u /></div>)}</div>
    <h2>Drop the documents here</h2>
    <button className="lime" onClick={choose}><Icon name="up" /> Choose files</button>
    <ul>{KINDS.map(([name, about]) => <li key={name}><strong>{name}</strong>{about}</li>)}</ul>
    <p>No documents? <a href={`#/case/${id}/questions`}>Type the figures instead</a></p>
  </div>
);
