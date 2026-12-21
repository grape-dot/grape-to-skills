// 一式一页：examples/wall-*.html（48 页）→ 同名 *.jpg（1280×720、q92；需 playwright-core + chromium）
// 环境变量（都可选）：CHROME_PATH 指浏览器；PW_CORE 指 playwright-core 模块路径
const path = require("path");
const fs = require("fs");
const os = require("os");
const { pathToFileURL } = require("url");

function loadPlaywright() {
  const tries = [
    process.env.PW_CORE,
    "playwright-core",
    "playwright",
    path.join(process.cwd(), "node_modules/playwright-core"),
  ].filter(Boolean);
  for (const t of tries) {
    try {
      return require(t);
    } catch {
      /* 试下一个 */
    }
  }
  console.error("找不到 playwright-core：npm i -D playwright-core，或设 PW_CORE 指模块路径");
  process.exit(2);
}

function findChrome() {
  if (process.env.CHROME_PATH && fs.existsSync(process.env.CHROME_PATH))
    return process.env.CHROME_PATH;
  const roots = [
    path.join(os.homedir(), "AppData/Local/ms-playwright"),
    path.join(os.homedir(), "Library/Caches/ms-playwright"),
    path.join(os.homedir(), ".cache/ms-playwright"),
  ];
  const inner = [
    "chrome-win64/chrome.exe",
    "chrome-win/chrome.exe",
    "chrome-linux/chrome",
    "chrome-mac/Chromium.app/Contents/MacOS/Chromium",
  ];
  for (const root of roots) {
    if (!fs.existsSync(root)) continue;
    for (const b of fs
      .readdirSync(root)
      .filter((d) => /^chromium-\d+$/.test(d))
      .sort()
      .reverse()) {
      for (const i of inner) {
        const p = path.join(root, b, i);
        if (fs.existsSync(p)) return p;
      }
    }
  }
  return null;
}

const pw = loadPlaywright();
const EXE = findChrome();
if (!EXE) {
  console.error("找不到 Chromium/Chrome：设 CHROME_PATH，或 npx playwright install chromium");
  process.exit(2);
}
const OUT_DIR = path.join(__dirname, "..", "examples");
const BASE = pathToFileURL(path.join(OUT_DIR) + path.sep).href;
const pages = [
  "wall-stagger",
  "wall-wave",
  "wall-depth",
  "wall-fan",
  "wall-coil",
  "wall-sec",
  "wall-crest",
  "wall-grid",
  "wall-fold",
  "wall-arc",
  "wall-arc-inner",
  "wall-sky",
  "wall-tarc",
  "wall-conc",
  "wall-tilt",
  "wall-duet",
  "wall-arena",
  "wall-film",
  "wall-dial",
  "wall-rotor",
  "wall-timeline",
  "wall-easel",
  "wall-loop",
  "wall-windows",
  "wall-torn",
  "wall-scroll",
  "wall-target",
  "wall-bridge",
  "wall-gallery",
  "wall-drops",
  "wall-globe",
  "wall-plaza",
  "wall-ridge",
  "wall-podium",
  "wall-reel",
  "wall-cinema",
  "wall-vanish",
  "wall-rails",
  "wall-splice",
  "wall-curl",
  "wall-orbit",
  "wall-mosaic",
  "wall-ribbon",
  "wall-peaks",
  "wall-ripple",
  "wall-wings",
  "wall-diamond",
  "wall-meander",
];
(async () => {
  const browser = await pw.chromium.launch({ executablePath: EXE });
  const ctx = await browser.newContext({
    viewport: { width: 1280, height: 720 },
    deviceScaleFactor: 1,
  });
  for (const name of pages) {
    const page = await ctx.newPage();
    await page.emulateMedia({ reducedMotion: "reduce" });
    await page.goto(BASE + name + ".html#1", { waitUntil: "networkidle" });
    await page.waitForTimeout(600);
    const el = await page.$(".slide.on");
    if (!el) {
      console.log("NO .slide.on ->", name);
      await page.close();
      continue;
    }
    await el.screenshot({ path: path.join(OUT_DIR, name + ".jpg"), type: "jpeg", quality: 92 });
    console.log("ok", name + ".jpg");
    await page.close();
  }
  await browser.close();
})();
