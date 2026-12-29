#!/usr/bin/env node
"use strict";

const { spawnSync } = require("child_process");
const fs = require("fs");
const path = require("path");

const pkgRoot = path.resolve(__dirname, "..");
const versionFile = path.join(pkgRoot, "VERSION");
const installScript = path.join(pkgRoot, "install.sh");
const args = process.argv.slice(2);

if (args.includes("--version") || args.includes("-v")) {
  const version = fs.existsSync(versionFile)
    ? fs.readFileSync(versionFile, "utf8").trim()
    : require(path.join(pkgRoot, "package.json")).version;
  process.stdout.write(`${version}\n`);
  process.exit(0);
}

if (args.includes("--help") || args.includes("-h")) {
  process.stdout.write(
    [
      "Development Orchestra CLI",
      "",
      "Usage:",
      "  development-orchestra [install.sh options]",
      "  development-orchestra scaffold --list",
      "  development-orchestra scaffold --template <id> --name <slug> [--dest <dir>]",
      "  development-orchestra --version",
      "",
      "Examples:",
      "  development-orchestra --platform antigravity",
      "  development-orchestra --platform claude-code --target /path/to/project",
      "  development-orchestra scaffold -t scrollytelling-astro-three -n my-3d-site -d ./my-3d-site",
      "  development-orchestra --platform all --target ./dist/platforms",
      "",
    ].join("\n")
  );
  process.exit(0);
}

if (args[0] === "scaffold") {
  const scaffoldScript = path.join(pkgRoot, "tools", "scaffold_site.py");
  const py = spawnSync("python3", [scaffoldScript, ...args.slice(1)], {
    cwd: process.cwd(),
    stdio: "inherit",
  });
  process.exit(py.status === null ? 1 : py.status);
}

const result = spawnSync("bash", [installScript, ...args], {
  cwd: pkgRoot,
  stdio: "inherit",
});

process.exit(result.status === null ? 1 : result.status);
