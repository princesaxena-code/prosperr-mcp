// Reads the engine's own description of its input, so the forms here never need a copy of it.
import { useEffect, useState } from "react";
import { get, words } from "../api.js";

export function useSchema(form, year) {
  const [schema, setSchema] = useState(null);
  useEffect(() => { if (form) get(`/schema/${form}?income_year=${year}`).then(setSchema, () => setSchema(null)); }, [form, year]);
  return schema;
}

export function plain(schema, node) {
  const { $ref, anyOf, ...own } = node;
  let base = node;
  if (anyOf) base = anyOf.find((x) => x.type !== "null");
  if (base.$ref) base = schema.$defs[base.$ref.split("/").pop()];
  return { ...base, ...own };
}

export const steps = (path) => [...path.matchAll(/[a-z_][a-z_0-9]*|(?<=\[)\d+(?=\])/gi)].map((m) => (/^\d+$/.test(m[0]) ? Number(m[0]) - 1 : m[0]));

export function nodeAt(schema, path) {
  return steps(path).reduce((node, step) => plain(schema, typeof step === "number" ? node.items : node.properties[step]), schema);
}
export const valueAt = (inputs, path) => steps(path).reduce((here, step) => here?.[step], inputs);

export function kindOf(node) {
  if (node.enum) return "choice";
  if (node.format === "date") return "date";
  return { integer: "amount", number: "number", boolean: "yesno", array: "list", object: "group" }[node.type] || "text";
}

const NAMES = { section_80c: "80C: PF, PPF, ELSS, insurance, school fees", section_80ccd1b: "80CCD(1B): own NPS, extra", section_80ccd1: "80CCD(1): own NPS", section_80d_self_family: "80D: health insurance, self and family",
  section_80d_parents: "80D: health insurance, parents", section_80e: "80E: education loan interest", ltcg_112a: "Gain on listed shares and equity funds", tds_tcs: "TDS and TCS", basic_plus_da: "Basic pay with DA",
  employer_nps_80ccd2: "Employer NPS, 80CCD(2)", hra_received: "HRA received" };
export const nameOf = (path) => { const last = path.split(".").pop().replace(/\[\d+\]/, ""); return NAMES[last] || words(last).replace(/\b80(\w+)/gi, (m) => m.toUpperCase()).replace(/\b(tds|tcs|nps|hra|psu)\b/gi, (m) => m.toUpperCase()); };
