import { useCallback, useEffect, useState } from "react";
import { get, patch, yearName } from "../api.js";
import { Icon } from "../parts/Icon.jsx";
import { RenameButton, RenameForm } from "../parts/Rename.jsx";
import Shell from "../parts/Shell.jsx";
import Check from "./Check.jsx";
import Checklist from "./Checklist.jsx";
import Documents from "./Documents.jsx";
import Output from "./Output.jsx";
import Questions from "./Questions.jsx";
import Tax from "./Tax.jsx";
import Winman from "./Winman.jsx";

export default function Case({ id, step }) {
  const [state, setState] = useState(null);
  const [problem, setProblem] = useState("");
  const [renaming, setRenaming] = useState(false);
  const reload = useCallback(() => get(`/cases/${id}`).then(setState, (e) => setProblem(e.message)), [id]);
  useEffect(() => { reload(); }, [reload, step]);
  const reading = state?.documents.some((d) => d.status === "reading");
  useEffect(() => { // files can still be read while another step is open
    if (!reading || step === "documents") return;
    const timer = setInterval(reload, 1000);
    return () => clearInterval(timer);
  }, [reading, step, reload]);
  // Runs a change and shows the state the server answers with.
  const act = useCallback(async (change) => {
    try { setProblem(""); const next = await change(); if (next?.documents) setState(next); else await reload(); return true; } catch (e) { setProblem(e.message); return false; }
  }, [reload]);

  if (!state) return <Shell at="case">{problem ? <p className="alert" role="alert">{problem}</p> : <p className="empty">Opening…</p>}</Shell>;
  const asks = state.open_questions.length + (state.result ? state.result.questions.length + state.result.doubts.length : 0);
  const read = state.documents.some((d) => d.status === "done"), final = !!state.result?.final;
  const compared = Object.values(state.comparison).some((c) => c.state !== "nothing_entered");
  const { needed, ready } = state.checklist;
  const steps = [ // key, name, what is known about it, finished
    ["documents", "Documents", read ? `${state.documents.length} added` : "Add files", read],
    ["check", "Check figures", state.to_confirm ? `${state.to_confirm} to accept` : read ? "All accepted" : "", read && !state.to_confirm],
    ["questions", "Questions", asks ? `${asks} left` : final ? "All answered" : "", final],
    ["checklist", "Checklist", needed ? `${needed} needed` : ready ? "Nothing missing" : "", ready],
    ["tax", "Tax", final ? "Final" : state.result ? "Draft" : "", final],
    ["output", "Sheet and return", final ? "Ready to make" : state.result ? "Draft only" : "", false],
    ["winman", "Compare", compared ? "Winman entered" : "With Winman", compared],
  ];
  const Screen = { check: Check, questions: Questions, checklist: Checklist, tax: Tax, output: Output, winman: Winman }[step] || Documents;
  const rail = (
    <nav aria-label="Steps" className="steps">
      {renaming ? <RenameForm label={state.label} save={(label) => act(() => patch(`/cases/${id}`, { label }))} close={() => setRenaming(false)} />
        : <p><strong>{state.label}</strong><RenameButton label={state.label} open={() => setRenaming(true)} />{state.form && <span className="tag">{state.form.form}</span>}</p>}
      <p className="year">{yearName(state.income_year)}</p>
      <ol>{steps.map(([key, name, about, done]) => (
        <li key={key} className={done ? "done" : ""}><a href={`#/case/${id}/${key}`} aria-current={step === key ? "step" : undefined}><i>{done && <Icon name="check" />}</i><span>{name}<small>{about}</small></span></a></li>
      ))}</ol>
    </nav>
  );
  return (
    <Shell at="case" rail={rail}>
      {problem && <p className="alert" role="alert">{problem}</p>}
      <Screen id={id} state={state} act={act} reload={reload} />
    </Shell>
  );
}
