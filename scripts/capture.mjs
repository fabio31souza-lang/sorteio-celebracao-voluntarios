// Capturas de revisão (viewport nativo) do sorteio. Uso: node scripts/capture.mjs [url]
import { createRequire } from "node:module";
import path from "node:path";
import { fileURLToPath } from "node:url";
const HERE = path.dirname(fileURLToPath(import.meta.url));
const require = createRequire(path.join(HERE, "../../_loop/scripts/package.json"));
const puppeteer = require("puppeteer-core");
const URL = process.argv[2] || "http://127.0.0.1:8765/";
const OUT = path.join(HERE, "../.impeccable/review");
const KEY = "sorteio-celebracao-voluntarios-v1";
const sleep = ms => new Promise(r => setTimeout(r, ms));

const browser = await puppeteer.launch({ executablePath: "C:/Program Files/Google/Chrome/Application/chrome.exe", headless: true, args: ["--force-color-profile=srgb", "--hide-scrollbars"] });
const page = await browser.newPage();
page.on("pageerror", e => console.log("[pageerror]", e.message));

async function open(w, h, state) {
  await page.setViewport({ width: w, height: h, deviceScaleFactor: 1 });
  await page.goto(URL, { waitUntil: "networkidle0" });
  await page.evaluate((k, s) => { localStorage.clear(); if (s) localStorage.setItem(k, JSON.stringify(s)); }, KEY, state || null);
  await page.reload({ waitUntil: "networkidle0" });
  await page.evaluate(() => document.fonts.ready);
  await sleep(300);
}
const shot = async name => { await page.screenshot({ path: path.join(OUT, name), captureBeyondViewport: false }); console.log("saved", name); };

await open(1440, 900); await shot("desktop.png");
await open(390, 844); await shot("mobile.png");
await open(1920, 1080); await shot("telao_1920.png");

const hist = { qty: 5, min: 1, max: 5, noRepeat: true, history: [30, 4, 15, 19, 42, 62], lastResult: [4, 15, 19, 42, 62] };
await open(1920, 1080, hist);
await page.click("#moreBtn"); await page.click("#drawBtn"); await sleep(200);
await shot("telao_1920_estado_topo.png");
await page.evaluate(() => scrollTo(0, document.documentElement.scrollHeight)); await sleep(200);
await shot("telao_1920_estado_baixo.png");

await open(1920, 1080, { qty: 1, min: 1, max: 300, noRepeat: true, history: [112, 45, 208, 27, 163, 9, 274, 88], lastResult: [88] });
await shot("telao_1920_pos_sorteio.png");

await open(1920, 1080, { qty: 5, min: 1, max: 100 });
await page.click("#drawBtn"); await sleep(2100); await shot("telao_1920_resultado_5.png");
await open(1920, 1080, { qty: 1, min: 1, max: 300 });
await page.click("#drawBtn"); await sleep(1950); await shot("telao_1920_resultado_1.png");
await browser.close();
