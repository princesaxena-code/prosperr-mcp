import { useState } from "react";
import { shown } from "../api.js";

// The steps of one document, as the server reports them. The two readers are two strands: a figure they agree on is a closed knot, one they do not is left open.
export default function Timeline({ document, events, unlock }) {
  const last = (step) => events.findLast((e) => e.step === step);
  const open = last("open"), kind = last("recognise"), one = last("pdfplumber"), two = last("docling"), compared = last("compare"), person = last("person");
  const sums = events.filter((e) => e.step === "sums"), end = last("ready"), stop = last("stop");
  const single = compared && !one && !two;
  const values = compared?.detail.values || one?.detail.values || (two?.detail.values ?? []);
  const twin = one || two;
  return (
    <ol className="timeline">
      <Step event={open} title={open?.state === "done" ? "Opened" : "Opening"} text={open?.state === "done" ? open.text : ""} />
      {document.status === "needs_password" && <Password problem={open?.text} unlock={unlock} />}
      {kind && <Step event={kind} title={kind.text} text={kind.state === "done" ? "Recognised from its contents" : ""} big />}
      {twin && (
        <li className="weave">
          <div className="readers">
            <Reader name="pdfplumber" about="Ruled tables" event={one} missing="Not used on scans" />
            <Fork />
            <Reader name="Docling" about="Page layout" event={two} right />
          </div>
          <ul className="knots">
            {values.map((v, i) => <Knot key={i} v={v} settled={!!compared} left={compared ? v.readings.pdfplumber : one?.state === "done" ? v.value : undefined}
              right={compared ? v.readings.docling : two?.state === "done" && two.detail.values?.find((x) => x.label === v.label)?.value} order={i} />)}
          </ul>
        </li>
      )}
      {compared && <Step event={compared} title={compared.text} text={single ? "A data file from the portal needs no second reader" : compared.detail.agreed === compared.detail.total ? "Both readers saw the same amounts" : "The open knots are waiting for you"} big />}
      {single && <li className="exact"><ul>{values.map((v, i) => <li key={i} style={{ "--i": i }}><span>{v.label}</span><b>{shown(v.value, v.kind)}</b></li>)}</ul></li>}
      {sums.map((e) => <Step key={e.id} event={e} title={e.state === "problem" ? `Does not hold: ${e.text}` : e.text} text={e.state === "problem" ? "The document disagrees with itself, so check these figures" : ""} />)}
      {person && <Step event={person} title={person.text} text="" />}
      {end && <Step event={end} title={end.text} text="" big />}
      {stop && <Step event={stop} title={stop.text} text="" big />}
      {document.status === "reading" && <li className="step working"><i /><div><strong>{twin && !compared ? "Reading" : "Working"}</strong></div></li>}
    </ol>
  );
}

const Step = ({ event, title, text, big }) => event ? (
  <li className={`step ${event.state} ${big ? "big" : ""}`}><i /><div><strong>{title}</strong>{(text ?? event.text) && <span>{text ?? event.text}</span>}</div></li>
) : null;

const Reader = ({ name, about, event, missing, right }) => (
  <div className={`reader ${right ? "two" : "one"} ${event?.state || "off"}`}>
    <strong>{name}</strong><span>{!event ? missing || "Waiting" : event.state === "started" ? `${about}…` : event.text}</span>
  </div>
);

const Fork = () => (
  <svg className="fork" viewBox="0 0 160 56" preserveAspectRatio="none" aria-hidden="true"><path d="M80 0C80 30 20 26 20 56" className="one" /><path d="M80 0C80 30 140 26 140 56" className="two" /></svg>
);

function Knot({ v, settled, left, right, order }) {
  const state = !settled ? "waiting" : v.status === "check" ? "open" : "tied";
  const show = (x) => (x === undefined || x === false ? "" : shown(x, v.kind));
  return (
    <li className={`knot ${state}`} style={{ "--i": Math.min(order, 24) }}>
      <em>{v.label}</em>
      <span className="left">{show(left) || (settled ? "not seen" : "")}</span>
      <svg viewBox="0 0 160 52" preserveAspectRatio="none" aria-hidden="true">
        {state === "tied" ? <><path className="one" d="M20 0C20 20 76 12 80 26S20 32 20 52" /><path className="two" d="M140 0C140 20 84 12 80 26S140 32 140 52" /></>
          : <><path className="one" d="M20 0C20 16 44 16 44 26S20 36 20 52" /><path className="two" d="M140 0C140 16 116 16 116 26S140 36 140 52" /></>}
      </svg>
      <span className="right">{show(right) || (settled ? "not seen" : "")}</span>
      <i role="img" aria-label={state === "tied" ? "agreed" : state === "open" ? "needs your check" : "reading"} />
    </li>
  );
}

function Password({ problem, unlock }) {
  const [password, setPassword] = useState("");
  return (
    <li className="step problem"><i /><div><strong>{problem}</strong>
      {unlock ? <form onSubmit={(e) => { e.preventDefault(); unlock(password); }}>
        <label htmlFor="password">Password. For an AIS: the PAN in small letters, then the date of birth as ddmmyyyy. It is used once and not saved</label>
        <input id="password" type="password" autoComplete="off" value={password} onChange={(e) => setPassword(e.target.value)} /><button className="main">Unlock</button>
      </form> : <span>Remove it and add the file again to enter its password</span>}
    </div></li>
  );
}
