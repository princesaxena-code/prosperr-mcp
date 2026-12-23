import { useRef, useState } from "react";
import { Icon } from "../parts/Icon.jsx";

/** Asks for the password of one locked file, on the spot. After a page reload the file itself is needed again, as it is never stored. */
export default function Unlock({ document, file, unlock, first }) {
  const [password, setPassword] = useState("");
  const [seen, setSeen] = useState(false);
  const [again, setAgain] = useState(null);
  const [busy, setBusy] = useState(false);
  const pick = useRef();
  const ready = file || again, wrong = document.problem.startsWith("That password");
  const submit = async (e) => {
    e.preventDefault();
    setBusy(true);
    await unlock(ready, password);
    setBusy(false);
  };
  const box = `password-${document.id}`;
  return (
    <form className="unlock" onSubmit={submit}>
      <i><Icon name="lock" /></i>
      <div>
        <h2>{ready ? `${ready.name} is locked` : "A file is locked"}</h2>
        {wrong && <p className="wrong" role="alert">That password did not open it. Try again</p>}
        {!ready && <p>Choose the file again, as files are never stored. <button type="button" onClick={() => pick.current.click()}>Choose file</button></p>}
        <input ref={pick} type="file" hidden accept=".pdf,.json" onChange={(e) => setAgain(e.target.files[0] || null)} />
        <label htmlFor={box}>Password</label>
        <div className="unlock-row">
          <input id={box} type={seen ? "text" : "password"} autoComplete="off" autoCapitalize="none" spellCheck={false} autoFocus={first} value={password} onChange={(e) => setPassword(e.target.value)} />
          <button type="button" aria-pressed={seen} onClick={() => setSeen(!seen)}>{seen ? "Hide" : "Show"}</button>
          <button className="lime" disabled={!password || !ready || busy}>Unlock</button>
        </div>
        <dl><div><dt>AIS</dt><dd>PAN in small letters, then date of birth: abcde1234f15061990</dd></div><div><dt>Form 26AS</dt><dd>Date of birth: 15061990</dd></div><div><dt>Form 16</dt><dd>Set by the employer</dd></div></dl>
        <small>Used once to open the file. It is not saved.</small>
      </div>
    </form>
  );
}
