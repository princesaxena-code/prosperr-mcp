import { useEffect, useState } from "react";
import Case from "./case/Case.jsx";
import Cases from "./Cases.jsx";
import Feedback from "./Feedback.jsx";
import Logs from "./Logs.jsx";
import Shell from "./parts/Shell.jsx";

const place = () => location.hash.replace(/^#\/?/, "").split("/");

export default function App() {
  const [at, setAt] = useState(place);
  useEffect(() => {
    const moved = () => { setAt(place()); window.scrollTo(0, 0); };
    addEventListener("hashchange", moved);
    return () => removeEventListener("hashchange", moved);
  }, []);
  if (at[0] === "case") return <Case key={at[1]} id={Number(at[1])} step={at[2] || "documents"} />;
  if (at[0] === "logs") return <Shell at="logs"><Logs /></Shell>;
  return at[0] === "feedback" ? <Shell at="feedback"><Feedback /></Shell> : <Shell at="cases"><Cases /></Shell>;
}
