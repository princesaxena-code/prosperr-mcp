import { useCallback, useEffect, useState } from "react";
import { get } from "./api.js";
import { Icon } from "./parts/Icon.jsx";
import { Title } from "./parts/Shell.jsx";

const REASON = { locked: "The file is locked", wrong_password: "Wrong password", other_year: "Another assessment year", other_person: "Another person's file", no_figures: "No figures found",
  bad_scan: "The scan could not be read", encrypted_ais: "Encrypted AIS data file", not_supported: "Not a file the app can read", crashed: "The app failed while reading" };
const KIND = { form16: "Form 16", form26as: "Form 26AS", ais: "AIS", prefill: "Prefilled return", tis: "TIS", filed_itr: "Filed return", broker: "Broker statement" };

export default function Logs() {
  const [page, setPage] = useState(null);
  const [problems, setProblems] = useState(false);
  const [number, setNumber] = useState("");
  const [failed, setFailed] = useState("");
  const query = `${problems ? "level=problems&" : ""}${number ? `case_id=${number}&` : ""}`;
  const load = useCallback(() => get(`/logs?${query}`).then((p) => { setPage(p); setFailed(""); }, (e) => setFailed(e.message)), [query]);
  useEffect(() => { load(); }, [load]);
  const older = () => get(`/logs?${query}before=${page.logs.at(-1).id}`).then((p) => setPage({ ...p, logs: [...page.logs, ...p.logs] }), (e) => setFailed(e.message));
  const days = Object.entries(Object.groupBy(page?.logs || [], (l) => new Date(l.at).toLocaleDateString("en-IN", { weekday: "long", day: "numeric", month: "long" })));
  return (
    <>
      <Title sub={page?.details_on ? "What the app did, with the real data behind it. Click a line to see everything." : "What the app did and what went wrong."} side={<button onClick={load}>Refresh</button>}>Logs</Title>
      {failed && <p className="alert" role="alert">{failed}</p>}
      {page && <Online o={page.online} />}
      {page?.details_on && <p className="details-on"><Icon name="lock" /><span><strong>Detailed logs are on.</strong> Names, PAN, figures and document text are kept on this computer{page.online.details ? (page.online.connected ? " and copied online" : ", and will be copied online once your link is added") : " only"}. To stop, set LOG_DETAILS=off in data/settings.env.</span></p>}
      <div className="log-filters">
        <div className="segment" role="group" aria-label="Show">{[[false, "Everything"], [true, "Problems only"]].map(([v, name]) => <button key={name} aria-pressed={problems === v} onClick={() => setProblems(v)}>{name}</button>)}</div>
        <label htmlFor="case-number">Case number</label><input id="case-number" inputMode="numeric" placeholder="All" value={number} onChange={(e) => setNumber(e.target.value.replace(/\D/g, ""))} />
      </div>
      {page?.logs.length === 0 && <p className="empty card">{problems ? "No problems logged" : "Nothing logged yet"}{number && ` for case ${number}`}.</p>}
      {days.map(([day, logs]) => <section key={day} className="card logs"><h2>{day}</h2><ul>{logs.map((l) => <Line key={l.id} l={l} />)}</ul></section>)}
      {page?.more && <button className="older" onClick={older}>Show older</button>}
    </>
  );
}

function Online({ o }) {
  if (!o.connected) return <section className="online"><i /><div><strong>Saved on this computer only</strong><span>To see logs from anywhere, put your PostgreSQL link in data/settings.env after LOGS_DATABASE_URL=. {o.waiting} entries will be sent.</span></div></section>;
  const last = o.last_sent && new Date(o.last_sent).toLocaleTimeString("en-IN", { hour: "numeric", minute: "2-digit" });
  return <section className={`online ${o.problem ? "bad" : "good"}`}><i /><div><strong>{o.problem || "Copied online"}</strong>
    <span>{o.waiting ? `${o.waiting} waiting. The app keeps trying` : "Nothing waiting"}{last && `, last sent at ${last}`}</span></div></section>;
}

function Line({ l }) {
  const d = l.detail, [open, setOpen] = useState(false), [full, setFull] = useState(null), [failed, setFailed] = useState("");
  const toggle = () => {
    setOpen(!open);
    if (!open && l.full && !full) get(`/logs/${l.id}`).then(setFull, (e) => setFailed(e.message));
  };
  const facts = [KIND[d.kind], REASON[d.reason], d.pages && `${d.pages} page${d.pages === 1 ? "" : "s"}`, d.figures && `${d.figures} figures`, d.to_check && `${d.to_check} to check`, d.form,
    d.final === true ? "final" : d.final === false ? "draft" : "", d.questions_left && `${d.questions_left} questions left`, l.status >= 400 && `answer ${l.status}`, d.error].filter(Boolean);
  const body = <><time>{new Date(l.at).toLocaleTimeString("en-IN", { hour: "2-digit", minute: "2-digit", second: "2-digit", hour12: false })}</time><i aria-label={l.level} role="img">{l.level !== "info" && <Icon name="alert" />}</i>
    <span className="log-what"><strong>{l.action}</strong>{facts.length > 0 && <span>{facts.join(", ")}</span>}</span><span>{l.case_id ? `Case ${l.case_id}` : ""}</span><span>{l.seconds != null ? `${l.seconds.toFixed(l.seconds < 10 ? 2 : 0)} s` : ""}</span></>;
  return <li className={l.level}>{d.place || l.full ? <button aria-expanded={open} onClick={toggle}>{body}</button> : <div>{body}</div>}
    {open && <div className="log-full">
      {d.place && <pre>{[`Engine ${l.engine_version}`, ...d.place].join("\n")}</pre>}
      {failed && <p role="alert">{failed}</p>}
      {full && <Full data={full} />}
    </div>}</li>;
}

const PART = { request: "Request", sent: "What was sent", answer: "What the app answered", file: "File name", bytes: "File size in bytes", problem: "Problem", pan: "PAN", year: "Assessment year",
  content: "File content", pdfplumber: "What pdfplumber saw", docling: "What Docling saw", compared: "The two readings compared", inputs: "Figures given to the engine", result: "What the engine returned", error: "Full error" };
const written = (v) => (typeof v === "string" ? v : JSON.stringify(v, null, 2));

/** Short parts are shown at once, long ones open on a click. */
function Full({ data }) {
  const [copied, setCopied] = useState(false);
  const copy = () => navigator.clipboard.writeText(JSON.stringify(data, null, 2)).then(() => setCopied(true));
  const parts = Object.entries(data).map(([k, v]) => [k, PART[k] || k, written(v)]);
  return <>
    <dl>{parts.filter(([, , t]) => t.length <= 80 && !t.includes("\n")).map(([k, name, t]) => <div key={k}><dt>{name}</dt><dd>{t}</dd></div>)}</dl>
    {parts.filter(([, , t]) => t.length > 80 || t.includes("\n")).map(([k, name, t]) => <details key={k} open={k === "error" || k === "sent" || k === "answer"}><summary>{name}</summary><pre>{t}</pre></details>)}
    <button onClick={copy}>{copied ? "Copied" : "Copy all"}</button>
  </>;
}
