import { useCallback, useEffect, useState } from "react";
import { get } from "../api.js";
import Check from "./Check.jsx";
import Documents from "./Documents.jsx";
import Questions from "./Questions.jsx";
import Tax from "./Tax.jsx";
import Winman from "./Winman.jsx";

export default function Case({ id, step }) {
  const [state, setState] = useState(null);
  const [problem, setProblem] = useState("");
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

  if (!state) return <main className="page">{problem ? <p className="problem" role="alert">{problem}</p> : <p className="empty">Opening…</p>}</main>;
  const engineAsks = state.result ? state.result.questions.length + state.result.doubts.length : 0;
  const steps = [
    ["documents", "Documents", ""],
    ["check", "Check", state.to_confirm || ""],
    ["questions", "Questions", state.open_questions.length + engineAsks || ""],
    ["tax", "Tax", ""],
    ["winman", "Winman", ""],
  ];
  const Screen = { check: Check, questions: Questions, tax: Tax, winman: Winman }[step];
  return (
    <>
      <div className="case-head">
        <h1>{state.label}</h1>
        {state.form && <span className="form-mark">{state.form.form}</span>}
        <nav aria-label="Steps" className="steps">
          {steps.map(([key, name, count]) => (
            <a key={key} href={`#/case/${id}/${key}`} aria-current={step === key ? "step" : undefined}>{name}{count ? <b>{count}</b> : null}</a>
          ))}
        </nav>
      </div>
      {problem && <p className="problem wide" role="alert">{problem}</p>}
      {Screen ? <main className="page"><Screen id={id} state={state} act={act} /></main> : <Documents id={id} state={state} act={act} reload={reload} />}
    </>
  );
}
