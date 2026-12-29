import { useState } from "react";
import { date, post, put, rupees } from "../api.js";
import { Entry, Field } from "../parts/Fields.jsx";
import { Icon } from "../parts/Icon.jsx";
import { useSchema } from "../parts/schema.js";
import { Title } from "../parts/Shell.jsx";

// First the questions that decide the form, then what the tax engine still needs, then the facts to approve. One at a time.
export default function Questions({ id, state, act }) {
  const [changing, setChanging] = useState(null);
  const left = state.open_questions.length, total = state.questions.length;
  const answer = async (q, value) => { if (await act(() => put(`/cases/${id}/answers/${q}`, { value }))) setChanging(null); };
  const open = state.questions.filter((q) => !q.answered), change = state.questions.find((q) => q.id === changing);
  const answered = state.questions.filter((q) => q.answered);
  return (
    <>
      <Title sub={left ? "Yes or no is enough for most of them." : state.form.reasons.join(". ")}>{left ? "Which form fits?" : `This is an ${state.form.form}`}</Title>
      {change ? <Question key={change.id} q={change} answer={answer} close={() => setChanging(null)} />
        : left ? <Deck items={open} done={total - left} total={total} draw={(q, skip) => <Question key={q.id} q={q} answer={answer} skip={skip} />} />
          : state.form.can_compute ? <>
            {state.sales_missing && <SalesMissing id={id} form={state.form.form} done={() => answer("more_sales", "added")} change={() => setChanging("gain_112a")} />}
            <Engine id={id} state={state} act={act} /></> : <>
            {state.answers.presumptive === false && !state.answers.fno && <section className="card wrong-form"><h2>Was ITR-4 filed instead?</h2><p>It came out as ITR-3 because you said the profit was not declared as a fixed share of the receipts. ITR-4 needs a yes there.</p><button className="dark" onClick={() => setChanging("presumptive")}>Change that answer</button></section>}
            <p className="alert">The tax for {state.form.form} is not built yet. ITR-1 and ITR-2 are.</p></>}
      {answered.length > 0 && <section className="answered"><h2>Your answers</h2><ul>{answered.map((q) => <li key={q.id}><button onClick={() => { setChanging(q.id); window.scrollTo(0, 0); }}><span>{q.ask}</span><b>{said(q)}</b></button></li>)}</ul></section>}
    </>
  );
}

const SalesMissing = ({ id, form, done, change }) => (
  <section className="card wrong-form"><h2>Some sales are still missing</h2>
    <p>{form === "ITR-1" ? "Add their gain to the total gain on shares and funds." : "Add them on the Tax page, under Add or change a figure, Sales."} The tax stays a draft until then.</p>
    <div className="actions">{form === "ITR-1" ? <button className="dark" onClick={change}>Change the total gain</button> : <a className="button dark" href={`#/case/${id}/tax`}>Add the sales</a>}
      <button className="text" onClick={done}>I have added them</button></div></section>
);

const said = (q) => (q.kind === "yesno" ? (q.answer ? "Yes" : "No") : q.kind === "choice" ? q.choices.find(([v]) => v === q.answer)?.[1] : q.kind === "date" ? date(q.answer) : rupees(q.answer));

function Deck({ items, done, total, draw }) {
  const [at, setAt] = useState(0);
  const item = items[at % items.length];
  return (
    <div className="deck">
      <div className="progress"><div className="meter"><i style={{ width: `${(done / total) * 100}%` }} /></div><span>{items.length} left</span></div>
      {draw(item, items.length > 1 ? () => setAt((at + 1) % items.length) : null)}
    </div>
  );
}

function Question({ q, answer, skip, close }) {
  const choices = q.kind === "yesno" ? [[true, "Yes"], [false, "No"]] : q.choices;
  return (
    <section className="question">
      <h2 id={`q-${q.id}`}>{q.ask}</h2>{q.help && <p>{q.help}</p>}
      {q.hints.length > 0 && <ul className="hints">{q.hints.map((h) => <li key={h}>{h}</li>)}</ul>}
      {q.kind === "yesno" || q.kind === "choice"
        ? <div className={`big-choices ${q.kind}`} role="group" aria-labelledby={`q-${q.id}`}>{choices.map(([value, name]) => <button key={name} aria-pressed={q.answered && q.answer === value} onClick={() => answer(q.id, value)}>{name}</button>)}</div>
        : <Entry id={`a-${q.id}`} kind={q.kind} label={q.ask} value={q.answered ? q.answer : ""} save={(v) => answer(q.id, v)} />}
      {(skip || close) && <button className="text" onClick={skip || close}>{close ? "Keep the answer" : "Answer later"}</button>}
    </section>
  );
}

function Engine({ id, state, act }) {
  const schema = useSchema(state.form.form, state.income_year);
  const [most, setMost] = useState(0);
  if (state.errors.length) return <ul className="alert">{state.errors.map((e) => <li key={e}>{e}</li>)}</ul>;
  if (!state.result || !schema) return null;
  const { questions, doubts, facts, issues, final } = state.result;
  const approval = questions.find((q) => q.id.startsWith("approve"));
  const edit = (edits) => act(() => post(`/cases/${id}/edits`, edits));
  const settle = (ids) => act(() => post(`/cases/${id}/confirm`, { ids }));
  const items = [...questions.filter((q) => q !== approval), ...doubts.map((q) => ({ ...q, doubt: true }))];
  if (items.length > most) setMost(items.length);
  const reminders = state.notes.filter((n) => n.level === "missing");
  if (final) return <section className="finished"><span><Icon name="check" /></span><h2>Everything is answered</h2><a className="button lime" href={`#/case/${id}/tax`}>See the tax <Icon name="next" /></a></section>;
  return (
    <>
      {issues.length > 0 && <ul className="alert">{issues.map((i) => <li key={i}>{i}</li>)}</ul>}
      {reminders.length > 0 && <section className="card notes-card"><h2>Keep in mind from the documents</h2><ul>{reminders.map((n) => <li key={n.text} className="missing">{n.text}</li>)}</ul></section>}
      {items.length > 0 && <Deck items={items} done={Math.max(0, most - items.length)} total={most || 1} draw={(q, skip) => <Ask key={q.id} q={q} state={state} schema={schema} edit={edit} skip={skip} settle={q.doubt ? () => settle([q.id]) : null} />} />}
      {approval && !items.length && <Approve facts={facts} settle={() => settle([approval.id])} waiting={state.to_confirm} id={id} />}
    </>
  );
}

function Ask({ q, state, schema, edit, settle, skip }) {
  const none = q.inputs.filter((f) => f.can_be_none);
  return (
    <section className="question">
      <h2>{q.ask}</h2><p>{q.why}</p>
      <div className="fields">{q.inputs.map((f) => <Field key={f.path} f={f} schema={schema} inputs={state.inputs} save={(value) => edit([{ path: f.path, value }])} />)}</div>
      <div className="actions">
        {settle ? <button className="dark" onClick={settle}>It is correct</button> : none.length > 0 && <button className="dark" onClick={() => edit(none.map((f) => ({ path: f.path, none: true })))}>{none.length > 1 ? "None of these" : "None"}</button>}
        {skip && <button className="text" onClick={skip}>Answer later</button>}
      </div>
    </section>
  );
}

const Approve = ({ facts, settle, waiting, id }) => (
  <section className="question approve">
    <h2>Is all of this right?</h2><p>The tax rests on these facts. Something nobody mentioned looks the same as a no.</p>
    <h3>Entered</h3><Facts rows={facts.entered} />
    <details><summary>Taken as no, none or zero</summary><Facts rows={facts.taken_as_no_or_zero} /></details>
    {waiting ? <p className="alert">{waiting} figures from the documents are not accepted yet. <a href={`#/case/${id}/check`}>Check them first</a></p> : <button className="dark" onClick={settle}><Icon name="check" /> Yes, all of it is right</button>}
  </section>
);

// Each row comes as "Salary 1: gross salary Rs 5, professional tax Rs 2".
const Facts = ({ rows }) => (
  <dl className="facts">{rows.map((row) => {
    const [, title, rest] = row.match(/^([A-Z][^:,]{0,40}): (.*)$/) || [null, "This person", row];
    return <div key={row}><dt>{title}</dt><dd>{rest.split(/, (?!not stated)/).map((f) => <span key={f}>{f}</span>)}</dd></div>;
  })}</dl>
);
