/* living-3d: real 3D objects, for the few places that deserve them. Load after living.js. Needs nothing else.
   <div data-object='{"svg":"#logo","material":"metal","color":"#ffd24a","turn":[-20,340]}' style="height:60vh"></div>
   shape:  "svg":"#id" or a file (it gets thickness and soft edges) | "glb":"model.glb" | "make":"ball|coin|pill|ring|card|box"
   material: clay, gloss, metal, glass, paper. Or your own numbers in "look":{"roughness":.2,...}
   turn: degrees at the start and end of the scroll. lean: follows the pointer. knock: springs when clicked. swing: hangs from the top. */
import { WebGLRenderer, Scene, PerspectiveCamera, Group, Mesh, MeshPhysicalMaterial, ExtrudeGeometry, SphereGeometry, CylinderGeometry, TorusGeometry, CapsuleGeometry, Box3, Vector3, CanvasTexture, PMREMGenerator, EquirectangularReflectionMapping, SRGBColorSpace, ACESFilmicToneMapping, DirectionalLight, HemisphereLight, Shape, TextureLoader, DoubleSide } from "three";
import { SVGLoader } from "three/addons/loaders/SVGLoader.js";
import { GLTFLoader } from "three/addons/loaders/GLTFLoader.js";
import { RoundedBoxGeometry } from "three/addons/geometries/RoundedBoxGeometry.js";
const { clamp, mix, spring, pull, json } = window.Living.tools;
const LOOK = {
  clay: { roughness: 0.62, metalness: 0, sheen: 0.6, sheenRoughness: 0.5, clearcoat: 0.12, clearcoatRoughness: 0.5 }, gloss: { roughness: 0.16, metalness: 0, clearcoat: 1, clearcoatRoughness: 0.06 },
  metal: { roughness: 0.2, metalness: 1 }, glass: { roughness: 0.06, metalness: 0, transmission: 1, thickness: 0.6, ior: 1.45, attenuationDistance: 1.2 }, paper: { roughness: 0.95, metalness: 0 },
};
/* a photo studio, painted: what shiny things reflect. Give your own colours with "studio":["#top","#horizon","#floor"] */
const studio = (col) => { const c = document.createElement("canvas"), w = (c.width = 1024), h = (c.height = 512), x = c.getContext("2d"), g = x.createLinearGradient(0, 0, 0, h); [[0, col[0]], [0.48, col[1]], [0.56, col[2]], [1, col[2]]].forEach(([p, q]) => g.addColorStop(p, q)); x.fillStyle = g; x.fillRect(0, 0, w, h); const box = (a, b, u, v, k, s) => { x.save(); x.filter = `blur(${s}px)`; x.fillStyle = k; [-w, 0, w].forEach((o) => x.fillRect(a * w - (u * w) / 2 + o, b * h - (v * h) / 2, u * w, v * h)); x.restore(); }; box(0.16, 0.3, 0.05, 0.42, "#fff", 6); box(0.42, 0.18, 0.2, 0.1, "#fff", 9); box(0.62, 0.36, 0.022, 0.5, "#fff", 4); box(0.84, 0.3, 0.09, 0.32, "#fff", 10); const t = new CanvasTexture(c); t.colorSpace = SRGBColorSpace; t.mapping = EquirectangularReflectionMapping; return t; };
let R = null, pm = null; const envs = {};
const renderer = () => { if (!R) { R = new WebGLRenderer({ alpha: true, antialias: true, powerPreference: "low-power" }); R.toneMapping = ACESFilmicToneMapping; R.toneMappingExposure = 1.05; pm = new PMREMGenerator(R); } return R; };
async function shape(o, el) {
  if (o.glb) return (await new GLTFLoader().loadAsync(o.glb)).scene;
  const mat = new MeshPhysicalMaterial({ color: o.color || "#ffffff", ...(LOOK[o.material || "clay"] || {}), ...(o.look || {}) }); if (o.material === "glass") mat.attenuationColor.set(o.color || "#ffffff");
  const g = new Group(), add = (geo, m = mat) => { const q = new Mesh(geo, m); g.add(q); return q; };
  if (o.svg) {
    const n = o.svg[0] === "#" ? el.ownerDocument.querySelector(o.svg).outerHTML : await (await fetch(o.svg)).text(), { paths } = new SVGLoader().parse(n), d = o.depth ?? 0.22, all = [];
    paths.forEach((p) => { const st = p.userData.style || {}; if (st.fill === "none") return; const m = o.keepColors && st.fill && st.fill !== "currentColor" ? Object.assign(mat.clone(), { color: p.color.clone() }) : mat; (p.toShapes ? p.toShapes(true) : SVGLoader.createShapes(p)).forEach((s) => all.push([s, m])); });
    const b = new Box3(), v = new Vector3(); all.forEach(([s]) => s.getPoints(12).forEach((q) => b.expandByPoint(v.set(q.x, q.y, 0)))); const size = Math.max(b.max.x - b.min.x, b.max.y - b.min.y) || 1;
    all.forEach(([s, m], i) => { const q = add(new ExtrudeGeometry(s, { depth: size * d, bevelEnabled: true, bevelThickness: size * (o.bevel ?? 0.03), bevelSize: size * (o.bevel ?? 0.03) * 0.7, bevelSegments: 6, curveSegments: 24 }), m); q.position.z = i * size * 0.004; }); g.scale.y = -1; g.children.forEach((m) => (m.material.side = DoubleSide));
  } else {
    const k = o.make || "ball"; add(k === "coin" ? new CylinderGeometry(1, 1, 0.22, 72) : k === "ring" ? new TorusGeometry(0.8, 0.26, 40, 96) : k === "pill" ? new CapsuleGeometry(0.5, 1, 16, 48) : k === "card" ? new RoundedBoxGeometry(1.6, 1, 0.05, 6, 0.025) : k === "box" ? new RoundedBoxGeometry(1.4, 1.4, 1.4, 8, 0.18) : new SphereGeometry(1, 64, 48)); if (k === "coin") g.children[0].rotation.x = Math.PI / 2;
    if (o.image) new TextureLoader().load(o.image, (t) => { t.colorSpace = SRGBColorSpace; mat.map = t; mat.color.set("#fff"); mat.needsUpdate = true; });
  }
  return g;
}
export function object(P, el) {
  const o = json(el, "data-object"), cv = document.createElement("canvas"), x2 = cv.getContext("2d"); cv.setAttribute("aria-hidden", "true"); Object.assign(cv.style, { width: "100%", height: "100%", display: "block" }); el.append(cv);
  let S = null, busy = false, still = 0; const s = { x: spring(), y: spring(), k: spring() };
  const load = async () => {
    busy = true; const r = renderer(), sc = new Scene(), key = (o.studio || ["#cfd8ea", "#f5f0e6", "#6b6258"]).join(); envs[key] = envs[key] || pm.fromEquirectangular(studio(key.split(","))).texture; sc.environment = envs[key]; sc.environmentIntensity = o.light ?? 0.95;
    const sun = new DirectionalLight(o.sun || "#fff3df", 1.6); sun.position.set(-3, 5, 4); sc.add(sun, new HemisphereLight("#ffffff", "#998877", 0.35)); const cam = new PerspectiveCamera(30, 1, 0.1, 50); cam.position.z = 7.4;
    const m = await shape(o, el), hold = new Group(), piv = new Group(), b = new Box3().setFromObject(m), c = b.getCenter(new Vector3()), z = b.getSize(new Vector3()), k = (2.6 * (o.size || 1)) / Math.max(z.x, z.y, z.z || 0); m.position.sub(c); hold.add(m); hold.scale.setScalar(k); piv.add(hold);
    if (o.swing) { hold.position.y = -(z.y * k) / 2; piv.position.y = (z.y * k) / 2; } sc.add(piv); S = { r, sc, cam, piv, hold }; busy = false; el.classList.add("is-3d"); if (P.calm) draw(0, 0);
  };
  const knock = (f = 1) => { s.k.v += 9 * f; s.y.v += 3 * f; }; P.on(el, "click", () => o.knock !== false && knock(1));
  const draw = (T, dt) => {
    const r = P.rect(el), d = Math.min(1.6, window.devicePixelRatio || 1) * P.quality, W = Math.max(2, Math.round(r.width * d)), H = Math.max(2, Math.round(r.height * d)); if (cv.width !== W || cv.height !== H) { cv.width = W; cv.height = H; }
    const lean = o.lean ?? 0.35, dx = clamp((P.pointer.x - r.left - r.width / 2) / P.w, -1, 1), dy = clamp((P.pointer.y - r.top - r.height / 2) / P.h, -1, 1), seen = P.pointer.seen ? 1 : 0; pull(s.x, dx * lean * 2 * seen, 40, 0.7, dt); pull(s.y, dy * lean * 2 * seen, 40, 0.7, dt); pull(s.k, 0, o.swing ? 60 : 110, o.swing ? 0.12 : 0.2, dt);
    const [a, z] = o.turn || [0, 0], turn = (mix(a, z, P.progress(el)) * Math.PI) / 180, f = P.calm ? 0 : 1; S.piv.rotation.set((o.pitch || 0) * 0.01745 + s.y.x + Math.sin(T * 0.7) * 0.04 * f, turn + s.x.x + Math.sin(T * 0.5) * 0.08 * f, o.swing ? s.k.x * 0.32 : s.k.x * 0.12); S.hold.position.x = 0; const q = o.swing ? 0 : Math.sin(T * 1.1) * 0.05 * f; S.sc.position.y = q; const pop = o.swing ? 1 : 1 + Math.abs(s.k.x) * 0.06; S.sc.scale.setScalar(pop);
    S.cam.aspect = W / H; S.cam.position.z = 7.4 / Math.min(1, W / H); S.cam.updateProjectionMatrix(); S.r.setSize(W, H, false); S.r.render(S.sc, S.cam); x2.clearRect(0, 0, W, H); x2.drawImage(S.r.domElement, 0, 0);
  };
  return { name: "object", el, knock, get scene() { return S; }, step(T, dt) { if (!S) { if (!busy && P.near(el, 1)) load().catch((e) => { busy = true; console.warn("[living-3d]", e.message); }); return; } if (P.calm || !P.near(el, 0.02)) return; /* two objects on screen: draw them on alternate frames */ if (++still % (P.quality < 0.8 ? 2 : 1)) return; draw(T, dt); }, stop() { if (S) S.sc.traverse((m) => m.geometry && m.geometry.dispose()); cv.remove(); } };
}
window.Living.part("object", object);
