#!/usr/bin/env node

/**
 * bro-skills Standalone Runner for NPX & Global NPM.
 * 1. Checks for local Python 3.9+ runtime and executes package module.
 * 2. If Python is not installed, automatically resolves or downloads
 *    the pre-compiled standalone native binary for the current OS/architecture.
 */

const { spawnSync } = require("node:child_process");
const path = require("node:path");
const fs = require("node:fs");
const os = require("node:os");
const https = require("node:https");
const http = require("node:http");

const repoRoot = path.resolve(__dirname, "..");
const cliArgs = process.argv.slice(2);

const pythonCandidates = process.env.PYTHON
  ? [[process.env.PYTHON, []]]
  : [
      ["python", []],
      ["python3", []],
      ["py", ["-3"]],
    ];

const env = {
  ...process.env,
  PYTHONPATH: process.env.PYTHONPATH
    ? `${repoRoot}${path.delimiter}${process.env.PYTHONPATH}`
    : repoRoot,
  BRO_SKILLS_INSTALL_METHOD: "npm",
};

function tryRunPython() {
  for (const [command, prefixArgs] of pythonCandidates) {
    try {
      const result = spawnSync(command, [...prefixArgs, "-m", "bro_skills", ...cliArgs], {
        cwd: process.cwd(),
        env,
        stdio: "inherit",
      });

      if (result.error && result.error.code === "ENOENT") {
        continue;
      }

      if (result.error) {
        continue;
      }

      process.exit(result.status ?? 0);
    } catch {
      continue;
    }
  }
  return false;
}

function getBinaryCacheDir() {
  if (process.env.BRO_SKILLS_BIN_DIR) {
    return process.env.BRO_SKILLS_BIN_DIR;
  }
  if (process.platform === "win32") {
    const localAppData = process.env.LOCALAPPDATA || path.join(os.homedir(), "AppData", "Local");
    return path.join(localAppData, "bro-skills", "bin");
  }
  return path.join(os.homedir(), ".cache", "bro-skills", "bin");
}

function getBinaryName() {
  return process.platform === "win32" ? "bro-skills.exe" : "bro-skills";
}

function downloadBinary(url, destPath) {
  return new Promise((resolve, reject) => {
    const follow = (currentUrl, redirects = 0) => {
      if (redirects > 5) {
        return reject(new Error("Too many redirects"));
      }
      const client = currentUrl.startsWith("https") ? https : http;
      client.get(currentUrl, { headers: { "User-Agent": "bro-skills-npx-runner" } }, (res) => {
        if (res.statusCode >= 300 && res.statusCode < 400 && res.headers.location) {
          return follow(res.headers.location, redirects + 1);
        }
        if (res.statusCode !== 200) {
          return reject(new Error(`HTTP ${res.statusCode}: ${res.statusMessage}`));
        }
        const fileStream = fs.createWriteStream(destPath);
        res.pipe(fileStream);
        fileStream.on("finish", () => {
          fileStream.close(() => resolve(destPath));
        });
        fileStream.on("error", (err) => {
          try { fs.unlinkSync(destPath); } catch {}
          reject(err);
        });
      }).on("error", reject);
    };

    follow(url);
  });
}

async function runStandaloneBinary() {
  const cacheDir = getBinaryCacheDir();
  const binaryName = getBinaryName();
  const binaryPath = path.join(cacheDir, binaryName);

  if (fs.existsSync(binaryPath)) {
    const res = spawnSync(binaryPath, cliArgs, {
      cwd: process.cwd(),
      stdio: "inherit",
    });
    process.exit(res.status ?? 0);
  }

  // Not found in cache -> check if installed in PATH
  const pathCheck = spawnSync(binaryName, ["--version"], { stdio: "ignore" });
  if (!pathCheck.error) {
    const res = spawnSync(binaryName, cliArgs, {
      cwd: process.cwd(),
      stdio: "inherit",
    });
    process.exit(res.status ?? 0);
  }

  // Attempt automatic download for current platform
  const platform = process.platform;
  const arch = process.arch;
  const ext = platform === "win32" ? ".exe" : "";
  const releaseAsset = `bro-skills-${platform}-${arch}${ext}`;
  const downloadUrl = `https://github.com/wedabro/bro-skills/releases/latest/download/${releaseAsset}`;

  console.log(`⚡ Python runtime not found. Preparing standalone bro-skills binary (${platform}-${arch})...`);

  try {
    fs.mkdirSync(cacheDir, { recursive: true });
    console.log(`📥 Downloading ${releaseAsset} from GitHub Releases...`);
    await downloadBinary(downloadUrl, binaryPath);

    if (platform !== "win32") {
      fs.chmodSync(binaryPath, 0o755);
    }

    console.log(`✅ Standalone binary installed at: ${binaryPath}\n`);
    const res = spawnSync(binaryPath, cliArgs, {
      cwd: process.cwd(),
      stdio: "inherit",
    });
    process.exit(res.status ?? 0);
  } catch (err) {
    console.error(`\n❌ Could not automatically download standalone binary: ${err.message}`);
    console.error("\nTo run bro-skills, please choose one of the following options:");
    console.error("  1. Install Python 3.9+ (Recommended): https://www.python.org/downloads/");
    console.error("  2. Or download the standalone binary manually from: https://github.com/wedabro/bro-skills/releases");
    console.error(`     and place it into: ${binaryPath}\n`);
    process.exit(1);
  }
}

async function main() {
  // 1. Try local Python runtime first
  const pythonStarted = tryRunPython();
  if (pythonStarted) return;

  // 2. Fall back to standalone native binary runner
  await runStandaloneBinary();
}

main().catch((err) => {
  console.error(`bro-skills: unexpected error: ${err.message}`);
  process.exit(1);
});
