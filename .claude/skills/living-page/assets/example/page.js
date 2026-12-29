/* everything here belongs to this page only. The kit does the rest. */
const $ = (q) => document.querySelector(q), $$ = (q) => [...document.querySelectorAll(q)];
const { clamp, smooth } = Living.tools;

/* the messages, painted once and shared by every card */
const NOTES = [["Sam", "liked your photo", "#e8492f"], ["Parcel", "is 9 stops away", "#c98a1b"], ["Weather", "Light rain at 16:00", "#4f9bd0"], ["Group (14)", "who’s bringing chairs", "#2f9e5f"], ["Dana", "you up?", "#9a62c4"], ["Shoes", "We miss you. 20% off", "#8c7a66"], ["Calendar", "Quick sync in 5 min", "#d2563b"], ["Video", "Lee is live now", "#d83a6a"], ["Bank", "Card used at Café Uno", "#33608c"], ["Work", "@here small thing", "#5a4fc0"], ["News", "You won’t believe", "#444"], ["Game", "Your sheep are hungry", "#5f9e2f"]];
const draw = (x, w, h, i) => { const [a, b, c] = NOTES[i]; x.fillStyle = "#fffaf0"; x.fillRect(0, 0, w, h); x.fillStyle = c; x.beginPath(); x.roundRect(26, 34, 100, 100, 32); x.fill(); x.fillStyle = "#fff"; x.font = "800 58px Bricolage,sans-serif"; x.textAlign = "center"; x.textBaseline = "middle"; x.fillText(a[0], 76, 88); x.textAlign = "left"; x.fillStyle = "#2a1d12"; x.font = "700 37px Instrument,sans-serif"; x.fillText(a, 150, 62); x.fillStyle = "#7a6a58"; x.font = "500 29px Instrument,sans-serif"; x.fillText(b, 150, 108, w - 170); };

/* our own formation: from the bell, in an arc, into the phone. Then, if asked, a tidy pile. */
let sent = [], out = 0, T = 0;
Living.formation("toss", (i, c) => {
  T = c.t; const [a, z, pile] = c.slots, s = sent[i], w = c.size;
  if (out) { if (i >= Math.min(sent.length, 14) || c.t - out > 7) return [pile.x, pile.y, -200, 0, 0, 0, w, w * c.ratio, 0, 0]; const k = Math.min(sent.length, 14) - 1 - i, q = clamp((c.t - out - i * 0.05) * 2); return [pile.x, pile.y - k * w * 0.07 + (1 - q) * 160 + (c.H > 700 ? 90 : 60), -k * 26, -0.28, 0, 0, w * 1.5, w * 1.5 * c.ratio, q, 0]; }
  if (!s) return [a.x, a.y, -100, 0, 0, 0, 20, 8, 0, 0];
  const u = clamp((c.t - s.t) / 1.5), e = u < 1 ? u : 1, y = a.y + (z.y - a.y) * e * e + Math.sin(e * Math.PI) * c.H * (0.2 + s.r * 0.22), k = (0.35 + Math.sin(Math.min(1, e * 1.25) * Math.PI) * 0.75);
  return [a.x + (z.x - a.x) * e + Math.sin(e * 3.14) * (s.r - 0.5) * 220, y, Math.sin(e * 3.14) * 240, e * 5 * (s.r - 0.5), e * 4 * (0.5 - s.r), (s.r - 0.5) * 1.6 * (1 - e), w * k, w * k * c.ratio, u >= 1 || c.t < s.t ? 0 : clamp(u * 12) * clamp((1 - u) * 9), 0.2];
});

const page = Living.mount("[data-living]", { faces: { count: NOTES.length, draw } });
window.page = page;

/* ping, ping, ping */
const pings = $$("#pings li");
page.add({ name: "pings", step() { const b = page.beatOf(pings[0]); if (!b) return; const k = Math.min(2, Math.floor(b.u * 3.2)); pings.forEach((e, i) => e.classList.toggle("on", b.on && i === k)); } });

/* the app: it follows the story until you touch it, then it is yours */
const ui = $(".ui"), demo = $("[data-demo]"); let held = 7;
const show = (s) => (ui.dataset.screen = s), num = (n) => { held = n; $("#held").textContent = n; };
const choose = (b) => { $$("#hours .chip").forEach((q) => q.setAttribute("aria-pressed", q === b)); $("#until").textContent = "Quiet until " + b.textContent; const e = $("#nestegg"); e.classList.add("wob"); setTimeout(() => e.classList.remove("wob"), 160); };
demo.addEventListener("living:step", (e) => { const i = e.detail.index; show(["nest", "nest", "post", "done"][i]); $("#clock").textContent = ["9:00", "10:40", "12:30", "18:00"][i]; $("#state").textContent = i === 2 ? "Post is here" : "Door shut"; num([7, 23, 0, 0][i]); if (i > 0) choose($("#h12")); });
demo.addEventListener("living:tap", () => choose($("#h12")));
$$("#hours .chip").forEach((b) => b.addEventListener("click", () => choose(b)));
$$("#people .chip").forEach((b) => b.addEventListener("click", () => b.setAttribute("aria-pressed", b.getAttribute("aria-pressed") !== "true")));
$("#now").addEventListener("click", () => { show("post"); $("#state").textContent = "Post is here"; });
$("#shut").addEventListener("click", () => { num(0); show("done"); $("#state").textContent = "Door shut"; });
$("#again").addEventListener("click", () => { num(7); show("nest"); });

/* the bell */
const deep = page.get("photo", "#deep"), count = $("#count"); let total = 0;
$("#bell").addEventListener("click", () => {
  if (out) { out = 0; sent = []; total = 0; }
  const n = 7; for (let i = 0; i < n; i++) sent.push({ t: T + 0.15 + i * 0.09, r: Math.random() }); if (sent.length > 95) sent.splice(0, sent.length - 95);
  total += n; count.textContent = "Held: " + total; deep && deep.twitch("body", 0.4);
});
$("#hand").addEventListener("click", () => { if (!total) { count.textContent = "Ring it first"; return; } out = T; count.textContent = total + ", all at once"; });

$("#form").addEventListener("submit", (e) => { e.preventDefault(); const v = $("#mail").value.trim(), m = $("#msg"); if (!/^\S+@\S+\.\S{2,}$/.test(v)) { m.textContent = "That address is missing something after the @."; $("#mail").focus(); return; } m.textContent = "You have a perch. Nothing was sent, this is an example."; page.get("photo", "#up")?.twitch("", 1); });
