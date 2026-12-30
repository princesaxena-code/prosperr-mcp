import { useState } from "react";
import { post, shown, wholeRupees } from "../api.js";
import { Icon } from "../parts/Icon.jsx";
import { Title } from "../parts/Shell.jsx";

export default function Check({ id, state, act }) {
  const documents = state.documents.filter((d) => d.status === "done" && d.values.length);
  const save = (ids, more = {}) => act(() => post(`/cases/${id}/values`, { ids, ...more }));
  const all = documents.flatMap((d) => d.values.map((v) => ({ ...v, from: d.name, own: v.group === d.source })));
  const sure = all.filter((v) => !v.confirmed && v.status !== "check").map((v) => v.id);
  const doubtful = all.filter((v) => !v.confirmed && v.status === "check");
  if (!all.length) return <><Title>Check figures</Title><p className="empty card">No figures to check yet. <a href={`#/case/${id}/documents`}>Add documents</a>, or <a href={`#/case/${id}/questions`}>go on to the questions</a>.</p></>;
  return (
    <>
      <Title sub="Only the figures you accept are used for the tax." side={state.to_confirm ? sure.length > 0 && <button className="dark" onClick={() => save(sure)}><Icon name="check" /> Accept {sure.length} sure figures</button>
        : <a className="button dark" href={`#/case/${id}/questions`}>Go to the questions <Icon name="next" /></a>}>{state.to_confirm ? `${state.to_confirm} figures to accept` : "All figures accepted"}</Title>
      <div className="meter" role="img" aria-label={`${all.length - state.to_confirm} of ${all.length} accepted`}><i style={{ width: `${((all.length - state.to_confirm) / all.length) * 100}%` }} /></div>
      {state.notes.length > 0 && <section className="card notes-card"><h2>Across your documents</h2><ul>{state.notes.map((n) => <li key={n.text} className={n.level}>{n.text}</li>)}</ul></section>}
      {doubtful.length > 0 && <section className="card attention"><h2>Look at these first</h2><ul className="values">{doubtful.map((v) => <Value key={v.id} v={v} group={`${v.from}${v.own || !v.group ? "" : `, ${v.group}`}`} told={state.told} save={save} />)}</ul></section>}
      {documents.map((d) => {
        const rest = d.values.filter((v) => v.confirmed || v.status !== "check");
        return rest.length > 0 && <section key={d.id} className="card"><h2>{d.name}{d.source && <small>{d.source}</small>}</h2><ul className="values">{rest.map((v) => <Value key={v.id} v={v} group={v.group === d.source ? "" : v.group} told={state.told} save={save} />)}</ul></section>;
      })}
    </>
  );
}

function Value({ v, group, told, save }) {
  const [text, setText] = useState(null);
  const [more, setMore] = useState(false);
  const value = v.corrected ?? v.value;
  const bad = text !== null && v.kind === "amount" && wholeRupees(text) === null;
  const store = async (e) => { e.preventDefault(); if (!bad && await save([v.id], { corrected: v.kind === "amount" ? String(wholeRupees(text)) : text })) setText(null); };
  const differ = new Set(Object.values(v.readings)).size > 1;
  return (
    <li className={v.confirmed ? "accepted" : ""}>
      <button className="tick" aria-pressed={v.confirmed} aria-label={v.confirmed ? `Undo ${v.label}` : `Accept ${v.label}`} onClick={() => save([v.id], { confirmed: !v.confirmed })}><Icon name="check" /></button>
      <div className="what"><strong>{v.label}</strong>{group && <span>{group}</span>}
        {v.status === "check" && v.note && <span className="why">{v.note}{differ ? `: ${Object.entries(v.readings).map(([r, x]) => `${r} ${shown(x, v.kind)}`).join(", ")}` : ""}</span>}
        {told?.id === v.id && <span className="why" role="status">{told.text}</span>}
        {more && <span className="source">Page {v.page}: {v.text || "no text"}</span>}</div>
      <button className="text" onClick={() => setMore(!more)} aria-expanded={more}>{v.corrected != null ? "Corrected" : v.status === "agreed" ? "Both agree" : v.status === "exact" ? "Exact" : "Source"}</button>
      {text === null ? <button className="amount" onClick={() => setText(value)} aria-label={`Change ${v.label}, ${shown(value, v.kind)}`}>{shown(value, v.kind)}</button>
        : <form onSubmit={store}><input autoFocus aria-label={v.label} aria-invalid={bad} value={text} onChange={(e) => setText(e.target.value)} /><button className="dark" disabled={bad}>Save</button><button type="button" className="icon-only" aria-label="Cancel" onClick={() => setText(null)}><Icon name="close" /></button></form>}
    </li>
  );
}
