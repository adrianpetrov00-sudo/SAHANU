#!/usr/bin/env node
// SPDX-FileCopyrightText: 2026 Petrov Adrian-Marian
// SPDX-License-Identifier: AGPL-3.0-only
// SAHANU was created by Petrov Adrian-Marian. Additional terms under GNU AGPL section 7(b) and (c) in NOTICE.md.
// This launcher holds no mathematics. It runs the original Python engine, which travels inside this package as a wheel.
"use strict";
const { spawnSync, spawn } = require("node:child_process");
const { existsSync, mkdirSync, readdirSync, rmSync, writeFileSync } = require("node:fs");
const { homedir } = require("node:os");
const path = require("node:path");
const { pathToFileURL } = require("node:url");

const win = process.platform === "win32";
const args = process.argv.slice(2);
const mcp = args[0] === "mcp";
const dir = path.join(__dirname, "..", "wheel");
const wheel = path.join(dir, readdirSync(dir).find((f) => f.endsWith(".whl")));
const version = require("../package.json").version;
const spec = `sahanu${mcp ? "[mcp]" : ""} @ ${pathToFileURL(wheel)}`;
const works = (cmd, a) => spawnSync(cmd, a, { stdio: "ignore" }).status === 0;

function run(cmd, a) {
  const child = spawn(cmd, a, { stdio: "inherit" });
  for (const s of ["SIGINT", "SIGTERM"]) process.on(s, () => child.kill(s));
  child.on("error", (e) => { console.error(`sahanu: ${e.message}`); process.exit(1); });
  child.on("exit", (code, signal) => process.exit(signal ? 1 : code));
}

function python() {
  const min = mcp ? 11 : 10;
  const test = `import sys,venv,ensurepip;sys.exit(sys.version_info<(3,${min}))`;
  const list = [["python3", []], ["python", []], ["py", ["-3"]]];
  return list.find(([c, a]) => works(c, [...a, "-c", test]));
}

if (!process.env.SAHANU_NO_UV && works("uvx", ["--version"])) {
  run("uvx", ["--quiet", "--python", `>=3.${mcp ? 11 : 10}`, "--from", spec, "sahanu", ...args]);
} else {
  const base = process.env.SAHANU_HOME || path.join(process.env.XDG_CACHE_HOME || path.join(homedir(), ".cache"), "sahanu");
  const home = path.join(base, `${version}${mcp ? "-mcp" : ""}`);
  const exe = path.join(home, win ? "Scripts" : "bin", win ? "sahanu.exe" : "sahanu");
  if (!existsSync(path.join(home, "ready"))) {
    const py = python();
    if (!py) {
      console.error(`SAHANU needs uv, or Python 3.${mcp ? 11 : 10} or newer.\nInstall one of them:\n  https://docs.astral.sh/uv/getting-started/installation/\n  https://www.python.org/downloads/`);
      process.exit(1);
    }
    console.error("Preparing SAHANU for the first run...");
    rmSync(home, { recursive: true, force: true });
    mkdirSync(base, { recursive: true });
    const bin = path.join(home, win ? "Scripts" : "bin", win ? "python.exe" : "python");
    const steps = [[py[0], [...py[1], "-m", "venv", home]], [bin, ["-m", "pip", "install", "--quiet", "--disable-pip-version-check", spec]]];
    for (const [c, a] of steps) {
      if (spawnSync(c, a, { stdio: ["ignore", 2, "inherit"] }).status !== 0) {
        rmSync(home, { recursive: true, force: true });
        console.error("sahanu: the first-run setup failed. See the message above.");
        process.exit(1);
      }
    }
    writeFileSync(path.join(home, "ready"), version);
  }
  run(exe, args);
}
