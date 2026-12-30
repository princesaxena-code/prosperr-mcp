// Calls to the server on this computer. A failed call throws the server's own message.
async function call(method, path, body) {
  const form = body instanceof FormData;
  const r = await fetch(`/api${path}`, { method, body: form ? body : body === undefined ? undefined : JSON.stringify(body), headers: form || body === undefined ? {} : { "Content-Type": "application/json" } })
    .catch(() => { throw new Error("The app is not running. Start it again and retry"); });
  const data = await r.json().catch(() => ({}));
  if (!r.ok) throw new Error(typeof data.detail === "string" ? data.detail : "That did not work. Check what you entered");
  return data;
}
// Sends details as a form, which the logs never keep, and saves the file that comes back.
export async function download(path, body, name) {
  const r = await fetch(`/api${path}`, { method: "POST", body }).catch(() => { throw new Error("The app is not running. Start it again and retry"); });
  if (!r.ok) throw new Error((await r.json().catch(() => ({}))).detail || "That did not work");
  save(await r.blob(), name);
}
export function save(blob, name) {
  const link = Object.assign(document.createElement("a"), { href: URL.createObjectURL(blob), download: name });
  link.click();
  setTimeout(() => URL.revokeObjectURL(link.href), 10000);
}
export const get = (path) => call("GET", path);
export const post = (path, body = {}) => call("POST", path, body);
export const put = (path, body) => call("PUT", path, body);
export const patch = (path, body) => call("PATCH", path, body);
export const remove = (path) => call("DELETE", path);

export const number = (n) => (n == null ? "" : new Intl.NumberFormat("en-IN").format(n));
export const rupees = (n) => (n == null ? "–" : `${n < 0 ? "−" : ""}₹${number(Math.abs(n))}`);
export const shown = (value, kind) => (kind === "amount" ? rupees(Number(value)) : kind === "date" ? date(value) : words(String(value ?? "")));
export const date = (iso) => (iso ? new Date(`${iso.slice(0, 10)}T00:00`).toLocaleDateString("en-IN", { day: "numeric", month: "short", year: "numeric" }) : "");
export const words = (name) => { const s = name.replaceAll("_", " "); return s.charAt(0).toUpperCase() + s.slice(1); };
export const wholeRupees = (text) => { const t = String(text).replace(/[₹,\s]/g, ""); return /^-?\d+$/.test(t) ? Number(t) : null; };

// Named by when the income was earned: assessment year 2026-27 and tax year 2026-27 look the same but are different years.
export const YEARS = [["2025-26", "April 2025 to March 2026", "Assessment year 2026-27. Filed in 2026"], ["2026-27", "April 2026 to March 2027", "Tax year 2026-27, new Act. Filed in 2027"]];
export const yearName = (key) => { const y = YEARS.find(([k]) => k === key); return y ? y[1].replace("April", "Apr").replace("March", "Mar") : key; };
