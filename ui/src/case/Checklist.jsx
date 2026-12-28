import { Icon } from "../parts/Icon.jsx";
import { Title } from "../parts/Shell.jsx";

const GO = { documents: "Go to documents", check: "Check figures", questions: "Answer", tax: "Add it" };
const FIRST = 5; // a new case has many open questions: the rest open on a click

// Whether everything the tax needs is there. The list itself comes from the server.
export default function Checklist({ id, state }) {
  const { items, ready, needed, advised } = state.checklist;
  const of = (kind) => items.filter((i) => i.state === kind);
  const title = needed ? `${needed} thing${needed === 1 ? "" : "s"} still needed` : ready ? "Nothing required is missing" : "Almost there";
  return (
    <>
      <Title sub={needed ? "The tax stays a draft until these are settled." : advised ? "The tax can be used. A few things are still worth a look." : "The tax can be used."}
        side={ready && <a className="button lime" href={`#/case/${id}/tax`}>See the tax <Icon name="next" /></a>}>{title}</Title>
      <Group id={id} name="Needed" items={of("needed")} kind="needed" />
      <Group id={id} name="Worth adding" items={of("advised")} kind="advised" />
      <Group id={id} name="Compare with these papers" items={of("paper")} kind="paper" />
      <Group id={id} name="Already there" items={of("have")} kind="have" />
    </>
  );
}

function Group({ id, name, items, kind }) {
  if (!items.length) return null;
  const row = (i, n) => (
    <li key={n}><i><Icon name={kind === "have" ? "check" : kind === "paper" ? "file" : "alert"} /></i><div><strong>{i.name}</strong>{i.why && <span>{i.why}</span>}</div>
      {i.go && <a href={`#/case/${id}/${i.go}`}>{GO[i.go]}</a>}</li>
  );
  return (
    <section className={`card checklist ${kind}`}><h2>{name} <small>{items.length}</small></h2>
      <ul>{items.slice(0, FIRST).map(row)}</ul>
      {items.length > FIRST && <details><summary>Show {items.length - FIRST} more</summary><ul>{items.slice(FIRST).map(row)}</ul></details>}</section>
  );
}
