import { useState } from "react";
import { date, number, rupees, wholeRupees, words } from "../api.js";
import { kindOf, nameOf, nodeAt, plain, valueAt } from "./schema.js";

const read = (kind, text) => (kind === "amount" ? wholeRupees(text) : kind === "number" ? (text !== "" && !Number.isNaN(Number(text)) ? Number(text) : null) : text || null);

// One value with its own Save button.
export function Entry({ id, kind, value, save, label }) {
  const [text, setText] = useState(value === "" || value == null ? "" : kind === "amount" ? number(value) : String(value));
  const [saved, setSaved] = useState(false);
  const parsed = read(kind, text);
  return (
    <form className="entry" onSubmit={async (e) => { e.preventDefault(); if (parsed !== null && await save(parsed)) setSaved(true); }}>
      <input id={id} type={kind === "date" ? "date" : "text"} inputMode={kind === "amount" ? "numeric" : undefined} aria-label={label} value={text} placeholder={kind === "amount" ? "₹" : ""}
        aria-invalid={text !== "" && parsed === null} onChange={(e) => { setText(e.target.value); setSaved(false); }} />
      <button className="main small" disabled={parsed === null}>{saved ? "Saved" : "Save"}</button>
    </form>
  );
}

// One input the engine asked for, whatever its type.
export function Field({ f, schema, inputs, save }) {
  const node = nodeAt(schema, f.path), kind = kindOf(node), now = valueAt(inputs, f.path);
  const name = nameOf(f.path), id = `f-${f.path}`;
  if (kind === "list" || kind === "group") return <Structure name={name} node={node} schema={schema} now={now} save={save} />;
  return (
    <div className="field">
      <label htmlFor={id}>{name}</label>
      {kind === "yesno" ? <Pick options={[[true, "Yes"], [false, "No"]]} value={now} pick={save} /> : kind === "choice" ? <Pick options={node.enum.map((x) => [x, words(x)])} value={now} pick={save} />
        : <Entry id={id} kind={kind} label={name} value={now} save={save} />}
      <Help text={node.description} />
    </div>
  );
}

const Pick = ({ options, value, pick }) => <div className="choices" role="group">{options.map(([v, text]) => <button type="button" key={text} aria-pressed={value === v} onClick={() => pick(v)}>{text}</button>)}</div>;

// A list, such as houses or sales, or a group of fields. It is saved whole.
export function Structure({ name, node, schema, now, save }) {
  const [draft, setDraft] = useState(null);
  const list = node.type === "array", item = list ? plain(schema, node.items) : node;
  const missing = draft && (list ? draft.some((x) => lacks(item, x)) : lacks(item, draft));
  if (!draft) {
    return <div className="field"><label>{name}</label>
      {list && now?.length > 0 && <ul className="brief">{now.map((x, i) => <li key={i}>{brief(x)}</li>)}</ul>}
      <button type="button" onClick={() => setDraft(list ? structuredClone(now?.length ? now : [{}]) : structuredClone(now || {}))}>{list ? (now?.length ? "Change" : "Add") : "Enter"}</button>
      <Help text={node.description} /></div>;
  }
  const rows = list ? draft : [draft];
  const change = (i, row) => setDraft(list ? draft.map((x, j) => (j === i ? row : x)) : row);
  return (
    <fieldset className="structure"><legend>{name}</legend>
      {rows.map((row, i) => <div key={i} className="row"><Group node={item} schema={schema} value={row} change={(r) => change(i, r)} place={`${name}-${i}`} />
        {list && <button type="button" className="quiet" onClick={() => setDraft(draft.filter((_, j) => j !== i))}>Remove</button>}</div>)}
      <div className="actions">{list && <button type="button" onClick={() => setDraft([...draft, {}])}>Add another</button>}
        <button type="button" className="main small" disabled={missing} onClick={async () => { if (await save(draft)) setDraft(null); }}>Save</button>
        <button type="button" className="quiet" onClick={() => setDraft(null)}>Cancel</button></div>
    </fieldset>
  );
}

// A short note is shown. A long one is folded.
function Help({ text }) {
  if (!text) return null;
  const readable = text.replaceAll("`", "").replace(/\b[a-z]+(_[a-z0-9]+)+\b/g, (m) => m.replaceAll("_", " "));
  return readable.length < 110 ? <small>{readable}</small> : <details className="help"><summary>What goes here</summary>{readable}</details>;
}

// Shown before "more fields", since most entries have them.
const COMMON = ["sold_on", "bought_on", "cost", "annual_rent", "municipal_taxes_paid", "loan_interest", "paid_on", "basic_plus_da", "professional_tax", "hra_received", "rent_paid", "metro"];

const lacks = (node, value) => (node.required || []).some((k) => value[k] === undefined || value[k] === null);
const brief = (x) => Object.entries(x).filter(([, v]) => v !== null && v !== false && typeof v !== "object").slice(0, 4)
  .map(([k, v]) => `${words(k)}: ${typeof v === "number" ? rupees(v) : /^\d{4}-\d\d-\d\d$/.test(v) ? date(v) : words(String(v))}`).join(", ");

function Group({ node, schema, value, change, place }) {
  const [all, setAll] = useState(false);
  const names = Object.keys(node.properties || {}), first = names.filter((n) => (node.required || []).includes(n) || value[n] !== undefined);
  const common = names.filter((n) => !first.includes(n) && COMMON.includes(n));
  const shown = all || names.length <= 6 ? names : first.length + common.length ? [...first, ...common] : names.slice(0, 6);
  const set = (n, v) => { const next = { ...value }; if (v === undefined || v === null) delete next[n]; else next[n] = v; change(next); };
  return (
    <div className="group">
      {names.filter((n) => shown.includes(n)).map((n) => {
        const part = plain(schema, node.properties[n]), kind = kindOf(part), id = `${place}-${n}`;
        if (kind === "list" || kind === "group") return <Nested key={n} name={nameOf(n)} node={part} schema={schema} value={value[n]} change={(v) => set(n, v)} place={id} />;
        return <div className="field" key={n}><label htmlFor={id}>{nameOf(n)}{(node.required || []).includes(n) || COMMON.includes(n) ? "" : " (if any)"}</label>
          {kind === "yesno" ? <Pick options={[[true, "Yes"], [false, "No"]]} value={value[n]} pick={(v) => set(n, v)} /> : kind === "choice" ? <Pick options={part.enum.map((x) => [x, words(x)])} value={value[n]} pick={(v) => set(n, v)} />
            : <Raw id={id} kind={kind} value={value[n]} change={(v) => set(n, v)} />}
          <Help text={part.description} /></div>;
      })}
      {shown.length < names.length && <button type="button" className="quiet" onClick={() => setAll(true)}>{names.length - shown.length} more fields</button>}
    </div>
  );
}

function Nested({ name, node, schema, value, change, place }) {
  const list = node.type === "array", item = list ? plain(schema, node.items) : node;
  if (value === undefined) return <div className="field"><label>{name} (if any)</label><button type="button" onClick={() => change(list ? [{}] : {})}>Add</button></div>;
  const rows = list ? value : [value];
  return <fieldset className="structure"><legend>{name}</legend>{rows.map((r, i) => item.properties
    ? <Group key={i} node={item} schema={schema} value={r} change={(x) => change(list ? value.map((y, j) => (j === i ? x : y)) : x)} place={`${place}-${i}`} />
    : <Raw key={i} id={`${place}-${i}`} kind={kindOf(item)} value={typeof r === "object" ? undefined : r} change={(x) => change(value.map((y, j) => (j === i ? x : y)))} />)}
    <div className="actions">{list && <button type="button" onClick={() => change([...value, {}])}>Add another</button>}<button type="button" className="quiet" onClick={() => change(undefined)}>Remove</button></div></fieldset>;
}

function Raw({ id, kind, value, change }) {
  const [text, setText] = useState(value == null ? "" : kind === "amount" ? number(value) : String(value));
  const bad = text !== "" && read(kind, text) === null;
  return <input id={id} type={kind === "date" ? "date" : "text"} inputMode={kind === "amount" ? "numeric" : undefined} placeholder={kind === "amount" ? "₹" : ""} value={text} aria-invalid={bad}
    onChange={(e) => { setText(e.target.value); change(e.target.value === "" ? undefined : read(kind, e.target.value) ?? undefined); }} />;
}
