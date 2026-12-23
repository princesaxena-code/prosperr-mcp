import { useState } from "react";
import { post, put } from "../api.js";
import { useSchema } from "../parts/schema.js";
import { Entry, Field } from "../parts/Fields.jsx";

export default function Questions({ id, state, act }) {
  const answer = (q, value) => act(() => put(`/cases/${id}/answers/${q}`, { value }));
  const left = state.open_questions.length;
  return (
    <>
      <div className="lead"><h2>{left ? `${left} questions decide the form` : `This is an ${state.form.form}`}</h2>
        {!left && <ul className="reasons">{state.form.reasons.map((r) => <li key={r}>{r}</li>)}</ul>}
        {!left && !state.form.can_compute && <p className="problem">The tax for {state.form.form} is not built yet. ITR-1 and ITR-2 are.</p>}
      </div>
      {!left && <Engine id={id} state={state} act={act} />}
      <details className="asked" open={left > 0} key={left > 0}>
        <summary>{left ? "Questions" : "Change an answer"}</summary>
        <ul>{state.questions.map((q) => <Question key={q.id} q={q} answer={answer} />)}</ul>
      </details>
    </>
  );
}

function Question({ q, answer }) {
  const choices = q.kind === "yesno" ? [[true, "Yes"], [false, "No"]] : q.choices;
  return (
    <li className={q.answered ? "answered" : ""}>
      <div><strong id={`q-${q.id}`}>{q.ask}</strong>{q.help && <span>{q.help}</span>}{q.hints.map((h) => <em key={h}>{h}</em>)}</div>
      {q.kind === "yesno" || q.kind === "choice"
        ? <div className="choices" role="group" aria-labelledby={`q-${q.id}`}>{choices.map(([value, name]) => <button key={name} aria-pressed={q.answered && q.answer === value} onClick={() => answer(q.id, value)}>{name}</button>)}</div>
        : <Entry id={`a-${q.id}`} kind={q.kind} label={q.ask} value={q.answered ? q.answer : ""} save={(v) => answer(q.id, v)} />}
    </li>
  );
}

// What the tax engine still wants to know, then its list of facts to approve.
function Engine({ id, state, act }) {
  const schema = useSchema(state.form.can_compute ? state.form.form : null);
  if (state.errors.length) return <ul className="notes">{state.errors.map((e) => <li key={e} className="mismatch">{e}</li>)}</ul>;
  if (!state.result || !schema) return null;
  const { questions, doubts, facts, issues } = state.result;
  const approval = questions.find((q) => q.id.startsWith("approve"));
  const edit = (edits) => act(() => post(`/cases/${id}/edits`, edits));
  const settle = (ids) => act(() => post(`/cases/${id}/confirm`, { ids }));
  const open = questions.filter((q) => q !== approval);
  const reminders = state.result.final ? [] : state.notes.filter((n) => n.level === "missing");
  return (
    <>
      {reminders.length > 0 && <><h3>Keep in mind from the documents</h3><ul className="notes">{reminders.map((n) => <li key={n.text} className="missing">{n.text}</li>)}</ul></>}
      {issues.length > 0 && <ul className="notes">{issues.map((i) => <li key={i} className="mismatch">{i}</li>)}</ul>}
      {open.length + doubts.length > 0 && <h3>{open.length + doubts.length} more to finish the tax</h3>}
      <ul className="asks">
        {open.map((q) => <Ask key={q.id} q={q} state={state} schema={schema} edit={edit} />)}
        {doubts.map((q) => <Ask key={q.id} q={q} state={state} schema={schema} edit={edit} settle={() => settle([q.id])} />)}
      </ul>
      {approval && !open.length && !doubts.length && <Approve facts={facts} ask={approval} settle={() => settle([approval.id])} waiting={state.to_confirm} id={id} />}
      {state.result.final && <p className="done">The result is final. <a href={`#/case/${id}/tax`}>See the tax</a></p>}
    </>
  );
}

function Ask({ q, state, schema, edit, settle }) {
  const canBeNone = q.inputs.filter((f) => f.can_be_none);
  return (
    <li>
      <div className="ask"><strong>{q.ask}</strong><span>{q.why}</span></div>
      <div className="fields">{q.inputs.map((f) => <Field key={f.path} f={f} schema={schema} inputs={state.inputs} save={(value) => edit([{ path: f.path, value }])} />)}</div>
      {settle ? <button className="main small" onClick={settle}>It is correct</button>
        : canBeNone.length > 0 && <button className="main small" onClick={() => edit(canBeNone.map((f) => ({ path: f.path, none: true })))}>{canBeNone.length > 1 ? "None of these" : "None"}</button>}
    </li>
  );
}

const Approve = ({ facts, ask, settle, waiting, id }) => (
  <section className="approve">
    <h3>Is all of this right?</h3>
    <p>{ask.why}</p>
    <Facts facts={facts} />
    {waiting ? <p className="problem">{waiting} figures from the documents are not checked yet. <a href={`#/case/${id}/check`}>Check them first</a></p> : <button className="main" onClick={settle}>Yes, it is right</button>}
  </section>
);

const Facts = ({ facts }) => (
  <>
    <h4>Entered</h4><ul className="facts">{facts.entered.map((f) => <li key={f}>{f}</li>)}</ul>
    <h4>Taken as no, none or zero</h4><ul className="facts">{facts.taken_as_no_or_zero.map((f) => <li key={f}>{f}</li>)}</ul>
  </>
);
