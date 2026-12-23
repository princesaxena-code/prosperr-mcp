import { useState } from "react";
import { shown } from "../api.js";
import { Icon } from "../parts/Icon.jsx";

// Left, the document as a sheet that fills up as each reader reports. Right, the steps in time. Both come from the server's events.
export default function Timeline({ document, events, unlock }) {
  const last = (step) => events.findLast((e) => e.step === step);
  const open = last("open"), kind = last("recognise"), one = last("pdfplumber"), two = last("docling"), compared = last("compare");
  const person = last("person"), end = last("ready"), stop = last("stop"), sums = events.filter((e) => e.step === "sums");
  const file = compared && !one && !two; // a data file, with one exact reading
  const busy = document.status === "reading", failed = sums.filter((e) => e.state === "problem");
  const values = compared?.detail.values || one?.detail.values || two?.detail.values || [];
  const seen = (e, v) => e?.state === "done" && e.detail.values?.find((x) => x.label === v.label)?.value;
  return (
    <div className="desk">
      <section className={`sheet ${busy && !compared ? "scanning" : ""}`} aria-label="Figures found">
        <header>
          <div><h2>{kind?.text || "Reading your file"}</h2><p>{open?.state === "done" ? open.text : "Opening"}</p></div>
          {!file && (one || two) && <ul className="key"><li className="a">pdfplumber</li><li className="b">Docling</li></ul>}
        </header>
        {document.status === "needs_password" ? <Password problem={open?.text} unlock={unlock} />
          : values.length ? <ul className="found">{values.map((v, i) => <Line key={i} i={i} v={v} settled={!!compared} exact={file} a={compared ? v.readings.pdfplumber : seen(one, v)} b={compared ? v.readings.docling : seen(two, v)} />)}</ul>
            : busy ? <ul className="blank" aria-hidden="true">{Array.from({ length: 9 }, (_, i) => <li key={i} style={{ "--w": `${38 + ((i * 37) % 34)}%` }} />)}</ul>
              : <p className="empty">{document.problem || "No figures were found"}</p>}
      </section>
      <ol className="line" aria-live="polite">
        <Step e={open} title={open?.state === "done" ? "File opened" : "Opening the file"} text={open?.state === "done" ? open.text : ""} />
        <Step e={kind} title={kind && `This is a ${kind.text}`.replace("a Annual", "an Annual").replace("This is a Not recognised", "Not recognised")} />
        <Step e={one} title="First reader: tables" text={one?.state === "done" ? one.text : "pdfplumber is reading"} mark="a" />
        <Step e={two} title="Second reader: layout" text={two?.state === "started" ? "Docling is reading" : two?.text} mark="b" />
        <Step e={compared} title={file ? "Exact figures from the portal" : "Readings compared"} text={compared?.text} warn={compared && compared.detail.agreed < compared.detail.total} />
        {sums.length > 0 && <Step e={sums[0]} warn={failed.length > 0} title={failed.length ? "A total does not add up" : "The document's own totals add up"} text={failed.length ? `Should hold: ${failed.map((e) => e.text.toLowerCase()).join("; ")}` : `${sums.length} sum${sums.length === 1 ? "" : "s"} checked`} />}
        <Step e={person} title={person?.text} />
        <Step e={end} title={end?.detail.to_check ? `${end.detail.to_check} figure${end.detail.to_check === 1 ? "" : "s"} for you to check` : end?.state === "done" ? "Ready" : end?.text} text={end?.state === "done" ? `${end.detail.total} figures read` : ""} warn={end?.detail.to_check > 0} />
        <Step e={stop} title={stop?.text} />
        {busy && <li className="now"><i /><div><strong>Working…</strong></div></li>}
      </ol>
    </div>
  );
}

function Step({ e, title, text, mark, warn }) {
  if (!e) return null;
  const state = e.state === "started" ? "now" : warn || e.state === "problem" ? "warn" : "ok";
  return <li className={`${state} ${mark || ""}`}><i><Icon name={state === "warn" ? "alert" : "check"} /></i><div><strong>{title}</strong>{text && <span>{text}</span>}</div></li>;
}

function Line({ v, a, b, settled, exact, i }) {
  const has = (x) => x !== undefined && x !== false;
  const doubt = settled && v.status === "check", differ = has(a) && has(b) && a !== b;
  return (
    <li className={doubt ? "doubt" : settled ? "sure" : ""} style={{ "--i": Math.min(i, 20) }}>
      <span>{v.label}</span>
      <b>{differ ? <><em className="a">{shown(a, v.kind)}</em> <em className="b">{shown(b, v.kind)}</em></> : shown(v.value, v.kind)}</b>
      {!exact && <span className="dots"><i className={`a ${has(a) ? "on" : ""}`} /><i className={`b ${has(b) ? "on" : ""}`} /></span>}
      <span className="verdict-mark" role="img" aria-label={doubt ? "needs your check" : settled ? "confirmed" : "reading"}>{settled && <Icon name={doubt ? "alert" : "check"} />}</span>
    </li>
  );
}

function Password({ problem, unlock }) {
  const [password, setPassword] = useState("");
  return (
    <div className="password"><h3>{problem}</h3>
      {unlock ? <form onSubmit={(e) => { e.preventDefault(); unlock(password); }}>
        <label htmlFor="password">For an AIS: the PAN in small letters, then the date of birth as ddmmyyyy. It is used once and not saved.</label>
        <input id="password" type="password" autoComplete="off" value={password} onChange={(e) => setPassword(e.target.value)} /><button className="dark">Unlock</button>
      </form> : <p>Remove it and add the file again to enter its password</p>}
    </div>
  );
}
