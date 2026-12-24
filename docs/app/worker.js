// SPDX-License-Identifier: AGPL-3.0-only
// SAHANU was created by Petrov Adrian-Marian.
// Additional terms under GNU AGPL section 7(b) and (c) in NOTICE.md.
// Runs the original Python engine in this browser. No result is calculated in JavaScript.
const BASE = "https://cdn.jsdelivr.net/npm/pyodide@314.0.8/";
const SETUP = `
import sys, io, json, contextlib
sys.path.insert(0, "/sahanu")
from sahanu import cli, core
def run(argv):
    out, err = io.StringIO(), io.StringIO()
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
        try:
            code = cli.main(json.loads(argv))
        except SystemExit as e:
            code = e.code or 0
    return json.dumps([code, out.getvalue(), err.getvalue()])
def script(text):
    import traceback
    out, code = io.StringIO(), 0
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(out):
        try:
            exec(compile(text, "your code", "exec"), {"__name__": "__main__"})
        except BaseException:
            traceback.print_exc()
            code = 1
    return json.dumps([code, out.getvalue()[:200000], ""])
`;
let ready;
async function boot(base) {
  const { loadPyodide } = await import(base + "pyodide.mjs");
  const py = await loadPyodide({ indexURL: base });
  const info = await (await fetch("engine.json")).json();
  const wheel = await (await fetch(info.wheel)).arrayBuffer();
  const hash = [...new Uint8Array(await crypto.subtle.digest("SHA-256", wheel))].map((b) => b.toString(16).padStart(2, "0")).join("");
  if (hash !== info.sha256) throw new Error("The engine file is damaged. Reload the page.");
  py.unpackArchive(wheel, "zip", { extractDir: "/sahanu" });
  py.runPython(SETUP);
  return { run: py.globals.get("run"), script: py.globals.get("script"), version: info.version };
}
self.onmessage = async ({ data }) => {
  try {
    ready ??= boot(data.base || BASE);
    const e = await ready;
    if (data.type === "boot") return postMessage({ id: data.id, version: e.version });
    postMessage({ id: data.id, answer: JSON.parse(data.type === "script" ? e.script(data.text) : e.run(JSON.stringify(data.argv))) });
  } catch (err) {
    ready = undefined;
    postMessage({ id: data.id, failed: String(err.message || err) });
  }
};
