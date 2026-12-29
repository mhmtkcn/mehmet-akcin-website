// Builds the public DEHA page from the readable source.
// Usage (from this folder): npm install && npm run build
// - minifies CSS and JS
// - encodes the mission data so answers are not readable in view-source
// - adds a Content-Security-Policy pinned to the exact script hash
import { readFileSync, writeFileSync } from "node:fs";
import { createHash } from "node:crypto";
import { createRequire } from "node:module";
const require = createRequire(import.meta.url);
const { minify } = require("terser");
const CleanCSS = require("clean-css");

const here = new URL(".", import.meta.url).pathname;
const [src = here + "deha.src.html", out = here + "../../../games/deha/classic/index.html"] = process.argv.slice(2);
const html = readFileSync(src, "utf8");

const css = html.match(/<style>([\s\S]*?)<\/style>/)[1];
let js = html.match(/<script>([\s\S]*?)<\/script>/)[1];
const head = html.slice(0, html.indexOf("<style>"));
const body = html.slice(html.indexOf("</style>") + 8, html.indexOf("<script>"));

// Pull the mission data out and replace it with an encoded blob.
const m = js.match(/^const missions=(\[[\s\S]*?\]);\(function game\(\)\{/);
if (!m) throw new Error("mission data not found");
const missions = JSON.parse(m[1]);
const key = [0x44, 0x45, 0x48, 0x41, 0x32, 0x2e, 0x30];
const bytes = Buffer.from(JSON.stringify(missions), "utf8").map((b, i) => b ^ key[i % key.length]);
const blob = bytes.toString("base64");
js = js.replace(
  m[0],
  `const missions=(()=>{const k=[${key}],b=Uint8Array.from(atob("${blob}"),(c,i)=>c.charCodeAt(0)^k[i%k.length]);return JSON.parse(new TextDecoder().decode(b))})();(function game(){`
);

const minJs = (await minify(js, {
  compress: { passes: 2 },
  mangle: { toplevel: true },
  format: { comments: false },
})).code;
const minCss = new CleanCSS({ level: 2 }).minify(css).styles;

const hash = (s) => "'sha256-" + createHash("sha256").update(s, "utf8").digest("base64") + "'";
const csp = [
  "default-src 'none'",
  `script-src ${hash(minJs)}`,
  // style attributes are used for bar widths and grid sizes; adding a hash
  // here would make browsers ignore 'unsafe-inline' and break them
  "style-src 'unsafe-inline'",
  "img-src 'self'",
  "base-uri 'none'",
  "form-action 'none'",
].join("; ");

const meta =
  `<meta http-equiv="Content-Security-Policy" content="${csp}">` +
  `<meta name="referrer" content="no-referrer">`;

const result =
  head.replace('<meta charset="utf-8">', '<meta charset="utf-8">' + meta) +
  `<style>${minCss}</style>` +
  body.trim() +
  `<script>${minJs}</script></body></html>\n`;

writeFileSync(out, result);
console.log("built", out, result.length, "bytes");
