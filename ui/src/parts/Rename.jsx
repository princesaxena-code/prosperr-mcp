import { useState } from "react";
import { Icon } from "./Icon.jsx";

// A pencil that turns into a box for the new name. `save` answers true once the name is stored.
export const RenameButton = ({ label, open }) => <button className="icon-only" onClick={open} aria-label={`Rename ${label}`} title="Rename"><Icon name="pencil" /></button>;

export function RenameForm({ label, save, close }) {
  const [text, setText] = useState(label);
  const [busy, setBusy] = useState(false);
  const submit = async (e) => {
    e.preventDefault();
    if (text.trim() === label) return close();
    setBusy(true);
    if (await save(text.trim())) close(); else setBusy(false);
  };
  return (
    <form className="rename" onSubmit={submit} onKeyDown={(e) => e.key === "Escape" && close()}>
      <input aria-label={`New name for ${label}`} value={text} onChange={(e) => setText(e.target.value)} maxLength={60} autoFocus onFocus={(e) => e.target.select()} />
      <div><button className="lime" disabled={busy || !text.trim()}>Save</button><button type="button" className="text" onClick={close}>Cancel</button></div>
    </form>
  );
}
