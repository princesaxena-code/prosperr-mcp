// Calls to the server on this computer. A failed call throws the server's own message.
async function call(method, path, body) {
  const form = body instanceof FormData;
  const r = await fetch(`/api${path}`, { method, body: form ? body : body === undefined ? undefined : JSON.stringify(body), headers: form || body === undefined ? {} : { "Content-Type": "application/json" } })
    .catch(() => { throw new Error("The app is not running. Start it again and retry"); });
  const data = await r.json().catch(() => ({}));
  if (!r.ok) throw new Error(typeof data.detail === "string" ? data.detail : "That did not work. Check what you entered");
  return data;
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
