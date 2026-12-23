import { useState } from "react";
import { Title } from "../parts/Shell.jsx";
import { number, post, put, rupees, wholeRupees } from "../api.js";

const STATE = { matched: "Matched", rounding: "Rounding", different: "Different", not_entered: "Not entered" };
const HEAD = { matched: "Matches Winman", different: "Differs from Winman", partly_matched: "The lines entered match. Add net tax to be sure", nothing_entered: "Type Winman's figures" };

export default function Winman({ id, state, act }) {
  const regimes = Object.keys(state.lines || {});
  const [regime, setRegime] = useState(() => Object.keys(state.winman)[0] || (state.result?.lower_tax_regime?.startsWith("old") ? "old" : "new"));
  if (!regimes.length) return <><Title>Compare with Winman</Title><p className="empty card">There is nothing to compare until the tax is worked out. <a href={`#/case/${id}/questions`}>Go to the questions</a></p></>;
  return (
    <>
      <Title sub="Type the figures from its computation sheet. Leave a line empty if you do not have it." side={<div className="segment" role="group" aria-label="Regime">{regimes.map((g) => <button key={g} aria-pressed={regime === g} onClick={() => setRegime(g)}>{g === "new" ? "New regime" : "Old regime"}</button>)}</div>}>Compare with Winman</Title>
      <Compare key={regime} id={id} regime={regime} state={state} act={act} />
    </>
  );
}

function Compare({ id, regime, state, act }) {
  const given = state.winman[regime], compared = state.comparison[regime];
  const [text, setText] = useState(() => Object.fromEntries(Object.entries(given?.lines || {}).map(([k, v]) => [k, number(v)])));
  const [version, setVersion] = useState(given?.winman_version || "");
  const [note, setNote] = useState("");
  const [sent, setSent] = useState(false);
  const [dirty, setDirty] = useState(false);
  const labels = Object.fromEntries(state.workings[regime].map((w) => [w.line, w.label]));
  const bad = Object.values(text).some((t) => t.trim() && wholeRupees(t) === null);
  const row = (name) => compared?.rows.find((r) => r.line === name);
  const save = () => act(async () => {
    await put(`/cases/${id}/winman/${regime}`, { lines: Object.fromEntries(Object.entries(text).filter(([, t]) => t.trim()).map(([k, t]) => [k, wholeRupees(t)])), winman_version: version });
    setDirty(false); setSent(false);
  });
  const send = () => act(async () => { await post(`/cases/${id}/feedback`, { regime, note }); setSent(true); setNote(""); });
  const head = dirty || !compared ? "nothing_entered" : compared.state;
  return (
    <>
      {head !== "nothing_entered" && <div className={`verdict ${head}`}><h2>{HEAD[head]}</h2>
        {!dirty && compared?.first_difference && <p>The first difference is in <strong>{labels[compared.first_difference]}</strong>. Check first that both programs were given the same figures.</p>}
        {!dirty && compared?.state === "different" && (sent ? <p className="sent">Sent. <a href="#/feedback">See all feedback</a></p> : <div className="send"><input id="note" aria-label="Note" placeholder="Note (optional)" value={note} onChange={(e) => setNote(e.target.value)} /><button className="dark" onClick={send}>Send feedback</button></div>)}
      </div>}
      <form onSubmit={(e) => { e.preventDefault(); if (!bad) save(); }}>
        <div className="card scroll"><table className="lines compare">
          <thead><tr><th>Line</th><th>Prosperr</th><th>Winman</th><th>Result</th></tr></thead>
          <tbody>{state.workings[regime].map((w) => { const r = !dirty && row(w.line); return (
            <tr key={w.line} className={r?.state || ""}><th scope="row"><label htmlFor={`w-${w.line}`}>{w.label}</label></th><td>{rupees(w.value)}</td>
              <td><input id={`w-${w.line}`} inputMode="numeric" value={text[w.line] || ""} aria-invalid={!!text[w.line]?.trim() && wholeRupees(text[w.line]) === null} onChange={(e) => { setText({ ...text, [w.line]: e.target.value }); setDirty(true); }} /></td>
              <td>{r && r.state !== "not_entered" ? STATE[r.state] + (r.state === "different" && r.difference !== null ? `, ${rupees(r.difference)}` : "") : ""}</td></tr>); })}</tbody>
        </table></div>
        <div className="actions stick"><label htmlFor="version">Winman version</label><input id="version" value={version} maxLength={40} onChange={(e) => { setVersion(e.target.value); setDirty(true); }} /><button className="dark" disabled={bad || !dirty}>Compare</button></div>
      </form>
    </>
  );
}
