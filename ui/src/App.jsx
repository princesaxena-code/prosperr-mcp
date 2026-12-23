import { useEffect, useState } from "react";
import Case from "./case/Case.jsx";
import Cases from "./Cases.jsx";
import Feedback from "./Feedback.jsx";

const place = () => location.hash.replace(/^#\/?/, "").split("/");

export default function App() {
  const [at, setAt] = useState(place);
  useEffect(() => {
    const moved = () => { setAt(place()); window.scrollTo(0, 0); };
    addEventListener("hashchange", moved);
    return () => removeEventListener("hashchange", moved);
  }, []);
  return (
    <>
      <header className="top">
        <a className="brand" href="#/"><Knot /> Prosperr</a>
        <nav aria-label="Main">
          <a href="#/" aria-current={at[0] !== "feedback" ? "page" : undefined}>Cases</a>
          <a href="#/feedback" aria-current={at[0] === "feedback" ? "page" : undefined}>Feedback</a>
        </nav>
        <span className="year">AY 2026-27</span>
      </header>
      {at[0] === "case" ? <Case key={at[1]} id={Number(at[1])} step={at[2] || "documents"} /> : at[0] === "feedback" ? <Feedback /> : <Cases />}
    </>
  );
}

const Knot = () => (
  <svg viewBox="0 0 24 24" width="22" height="22" aria-hidden="true" fill="none" strokeWidth="3.4" strokeLinecap="round">
    <path d="M6 2c0 10 12 10 12 20" stroke="var(--one)" /><path d="M18 2c0 10-12 10-12 20" stroke="var(--two)" /><circle cx="12" cy="12" r="3.6" fill="var(--agree)" />
  </svg>
);
