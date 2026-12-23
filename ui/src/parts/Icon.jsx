const PATHS = {
  leaf: "M5 19C5 9 11 5 20 4c0 10-5 15-13 14M5 21c1-5 4-8 9-10",
  cases: "M4 7h16v12H4zM9 7V5h6v2M4 12h16",
  chat: "M4 5h16v11H10l-5 4v-4H4z",
  list: "M9 6h11M9 12h11M9 18h11M4.5 6v.1M4.5 12v.1M4.5 18v.1",
  lock: "M6 11h12v9H6zM8.5 11V8a3.5 3.5 0 0 1 7 0v3",
  check: "M5 12.5l4.5 4.5L19 7.5",
  file: "M7 3h7l4 4v14H7zM14 3v4h4M10 12h5M10 16h5",
  up: "M12 19V6M6.5 11L12 5.5 17.5 11",
  next: "M5 12h13M12.5 6.5L18 12l-5.5 5.5",
  back: "M19 12H6M11.5 6.5L6 12l5.5 5.5",
  alert: "M12 7v6M12 16.6v.1",
  close: "M7 7l10 10M17 7L7 17",
  down: "M6 9.5l6 6 6-6",
  pencil: "M5 19l1-4L16 5l3 3L9 18zM13.5 7.5l3 3",
  plus: "M12 5v14M5 12h14",
};
export const Icon = ({ name }) => <svg className="icon" viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" strokeWidth="1.9" strokeLinecap="round" strokeLinejoin="round"><path d={PATHS[name]} /></svg>;
