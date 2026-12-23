// The frame around every screen: the side rail, and the page beside it.
import { Icon } from "./Icon.jsx";

export default function Shell({ at, children, rail }) {
  return (
    <div className="shell">
      <header className="rail">
        <a className="brand" href="#/"><span className="logo"><Icon name="leaf" /></span>Prosperr</a>
        <nav aria-label="Main" className="main-nav">
          <a href="#/" aria-current={at === "cases" ? "page" : undefined}><Icon name="cases" />Cases</a>
          <a href="#/feedback" aria-current={at === "feedback" ? "page" : undefined}><Icon name="chat" />Feedback</a>
          <a href="#/logs" aria-current={at === "logs" ? "page" : undefined}><Icon name="list" />Logs</a>
        </nav>
        {rail}
        <p className="rail-foot"><Icon name="lock" />Runs on this computer. Files are read and not kept.</p>
      </header>
      <main className="canvas">{children}</main>
    </div>
  );
}

export const Title = ({ children, sub, side }) => (
  <div className="title"><div><h1>{children}</h1>{sub && <p>{sub}</p>}</div>{side && <div className="title-side">{side}</div>}</div>
);
