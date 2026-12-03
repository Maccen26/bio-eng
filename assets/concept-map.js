/* ConceptMap: interactive, clickable concept diagram with a built-in recall mode.

   Usage:
     ConceptMap.render(document.getElementById("map"), {
       id: "week1",                      // storage key for progress
       height: 560,                      // stage height in px (desktop)
       nodes: [{ id, label, x, y,        // x/y in percent of the stage
                 kind: "core"|"quant"|"qual",
                 body: "<p>HTML</p>",
                 src: [["BIO1 slide 63", "../course_material/...pdf#page=64"]] }],
       edges: [["from", "to", "optional label"]]
     });

   Explore mode: click a node to read it.
   Recall mode: click a node, say what you know OUT LOUD, then reveal and grade
   yourself. Grades are remembered per browser (if storage is available). */
(function () {
  const CSS = `
  .cmap-tools{font-family:var(--sans);font-size:.82rem;display:flex;flex-wrap:wrap;gap:8px;align-items:center;margin:.6em 0}
  .cmap-tools .prog{color:var(--muted);margin-left:auto}
  .cmap-tools label{display:flex;gap:6px;align-items:center;cursor:pointer}
  .cmap-stage{position:relative;background:var(--surface);border:1px solid var(--rule);border-radius:var(--radius);overflow:hidden}
  .cmap-stage svg{position:absolute;inset:0;width:100%;height:100%;pointer-events:none}
  .cmap-stage line{stroke:var(--rule);stroke-width:2;vector-effect:non-scaling-stroke}
  .cmap-stage line.hot{stroke:var(--accent);stroke-width:2.5}
  .cmap-elabel{position:absolute;transform:translate(-50%,-50%);font-family:var(--sans);font-size:.66rem;color:var(--muted);background:var(--surface);padding:0 4px;border-radius:4px;white-space:nowrap;pointer-events:none}
  .cnode{position:absolute;transform:translate(-50%,-50%);max-width:150px;font-family:var(--sans);font-size:.78rem;line-height:1.25;
    padding:7px 10px;border-radius:9px;border:1.5px solid;text-align:center;cursor:pointer;background:var(--surface);color:var(--ink)}
  .cnode.core{border-color:var(--core);background:var(--core-soft);font-weight:600;font-size:.86rem}
  .cnode.quant{border-color:var(--quant);background:var(--quant-soft)}
  .cnode.qual{border-color:var(--qual);background:var(--qual-soft)}
  .cnode.sel{outline:3px solid var(--accent);outline-offset:2px}
  .cnode.known::after{content:"✓";position:absolute;top:-8px;right:-8px;background:var(--good);color:#fff;border-radius:50%;width:17px;height:17px;font-size:.66rem;line-height:17px}
  .cnode.weak::after{content:"!";position:absolute;top:-8px;right:-8px;background:var(--bad);color:#fff;border-radius:50%;width:17px;height:17px;font-size:.7rem;line-height:17px;font-weight:700}
  .cmap-panel{margin-top:12px;min-height:120px}
  .cmap-panel h3{margin:0 0 .3em}
  .cmap-panel .tag{font-family:var(--sans);font-size:.7rem;letter-spacing:.05em;text-transform:uppercase;padding:2px 7px;border-radius:5px;margin-left:6px;vertical-align:3px}
  .cmap-panel .tag.quant{background:var(--quant-soft);color:var(--quant)}
  .cmap-panel .tag.qual{background:var(--qual-soft);color:var(--qual)}
  .cmap-panel .tag.core{background:var(--core-soft);color:var(--core)}
  .cmap-panel .src{font-family:var(--sans);font-size:.8rem;color:var(--muted);margin-top:.6em}
  .cmap-panel .row{display:flex;gap:8px;flex-wrap:wrap;margin-top:10px}
  .cmap-prompt{font-style:italic;color:var(--muted)}
  @media (max-width:680px){
    .cmap-stage{height:auto!important;display:flex;flex-direction:column;gap:6px;padding:10px}
    .cmap-stage svg,.cmap-elabel{display:none}
    .cnode{position:relative;left:auto!important;top:auto!important;transform:none;max-width:none;text-align:left}
  }`;

  function injectCss() {
    if (document.getElementById("cmap-css")) return;
    const s = document.createElement("style");
    s.id = "cmap-css"; s.textContent = CSS; document.head.appendChild(s);
  }

  function load(key) {
    try { return JSON.parse(localStorage.getItem(key)) || {}; } catch (e) { return {}; }
  }
  function save(key, val) {
    try { localStorage.setItem(key, JSON.stringify(val)); } catch (e) { /* storage unavailable: progress just isn't kept */ }
  }

  const KIND_LABEL = { core: "central idea", quant: "calculate", qual: "explain" };

  function render(root, cfg) {
    injectCss();
    const key = "cmap:" + cfg.id;
    const state = load(key);           // { nodeId: "known" | "weak" }
    let recall = false, selected = null;
    const byId = Object.fromEntries(cfg.nodes.map(n => [n.id, n]));

    root.innerHTML = `
      <div class="cmap-tools no-print">
        <label><input type="checkbox" class="rc"> Recall mode (say it before you see it)</label>
        <button class="rand">Random node</button>
        <button class="weakbtn">Next weak node</button>
        <button class="reset">Reset progress</button>
        <span class="prog"></span>
      </div>
      <div class="cmap-stage" style="height:${cfg.height || 540}px">
        <svg viewBox="0 0 100 100" preserveAspectRatio="none" aria-hidden="true"></svg>
      </div>
      <div class="cmap-panel card"><p class="cmap-prompt">Click any box in the map. Purple = the central idea, blue = you must be able to calculate it, green = you must be able to explain it.</p></div>`;

    const stage = root.querySelector(".cmap-stage");
    const svg = root.querySelector("svg");
    const panel = root.querySelector(".cmap-panel");
    const prog = root.querySelector(".prog");

    const lines = cfg.edges.map(([a, b, label]) => {
      const A = byId[a], B = byId[b];
      const ln = document.createElementNS("http://www.w3.org/2000/svg", "line");
      ln.setAttribute("x1", A.x); ln.setAttribute("y1", A.y);
      ln.setAttribute("x2", B.x); ln.setAttribute("y2", B.y);
      svg.appendChild(ln);
      if (label) {
        const t = document.createElement("span");
        t.className = "cmap-elabel"; t.textContent = label;
        t.style.left = (A.x + B.x) / 2 + "%"; t.style.top = (A.y + B.y) / 2 + "%";
        stage.appendChild(t);
      }
      return { a, b, el: ln };
    });

    const els = {};
    cfg.nodes.forEach(n => {
      const b = document.createElement("button");
      b.className = "cnode " + n.kind;
      b.style.left = n.x + "%"; b.style.top = n.y + "%";
      b.textContent = n.label;
      b.addEventListener("click", () => select(n.id));
      stage.appendChild(b);
      els[n.id] = b;
    });

    // Hide edge labels that would sit underneath a node box (they'd be unreadable).
    function declutter() {
      const boxes = Object.values(els).map(e => e.getBoundingClientRect());
      stage.querySelectorAll(".cmap-elabel").forEach(l => {
        l.style.visibility = "";
        const r = l.getBoundingClientRect();
        const hit = boxes.some(b => r.left < b.right && r.right > b.left && r.top < b.bottom && r.bottom > b.top);
        if (hit) l.style.visibility = "hidden";
      });
    }
    declutter();
    window.addEventListener("resize", declutter);

    function paint() {
      let known = 0;
      cfg.nodes.forEach(n => {
        els[n.id].classList.toggle("known", state[n.id] === "known");
        els[n.id].classList.toggle("weak", state[n.id] === "weak");
        els[n.id].classList.toggle("sel", n.id === selected);
        if (state[n.id] === "known") known++;
      });
      lines.forEach(l => l.el.classList.toggle("hot", l.a === selected || l.b === selected));
      prog.textContent = `${known}/${cfg.nodes.length} recalled correctly`;
    }

    function sources(n) {
      if (!n.src || !n.src.length) return "";
      return `<div class="src">Source: ${n.src.map(([t, h]) => h ? `<a href="${h}" target="_blank">${t}</a>` : t).join(" · ")}</div>`;
    }

    function grade(id, g) { state[id] = g; save(key, state); paint(); }

    function select(id) {
      selected = id; const n = byId[id];
      const head = `<h3>${n.label}<span class="tag ${n.kind}">${KIND_LABEL[n.kind] || n.kind}</span></h3>`;
      if (recall) {
        panel.innerHTML = head + `<p class="cmap-prompt">Out loud, in 30 seconds: what is it, why does it matter, and (if blue) what is the formula and a typical number?</p>
          <div class="row"><button class="primary reveal">Reveal</button></div>`;
        panel.querySelector(".reveal").onclick = () => {
          panel.innerHTML = head + n.body + sources(n) +
            `<div class="row"><button class="g-ok">✓ I had it</button><button class="g-no">✗ Not yet</button></div>`;
          panel.querySelector(".g-ok").onclick = () => { grade(id, "known"); pickNext(); };
          panel.querySelector(".g-no").onclick = () => { grade(id, "weak"); pickNext(); };
        };
      } else {
        panel.innerHTML = head + n.body + sources(n);
      }
      paint();
      if (window.matchMedia("(max-width:680px)").matches) panel.scrollIntoView({ behavior: "smooth", block: "start" });
    }

    function pickNext() {
      const pool = cfg.nodes.filter(n => state[n.id] !== "known" && n.id !== selected);
      if (pool.length) select(pool[Math.floor(Math.random() * pool.length)].id);
      else panel.innerHTML = `<h3>Every node recalled ✓</h3><p>Come back in 2–3 days and run recall mode again. That spaced second pass is what moves this into long-term memory.</p>`;
    }

    root.querySelector(".rc").onchange = e => { recall = e.target.checked; if (selected) select(selected); };
    root.querySelector(".rand").onclick = () => select(cfg.nodes[Math.floor(Math.random() * cfg.nodes.length)].id);
    root.querySelector(".weakbtn").onclick = () => {
      const w = cfg.nodes.filter(n => state[n.id] === "weak");
      if (w.length) select(w[Math.floor(Math.random() * w.length)].id);
      else panel.innerHTML = `<p class="cmap-prompt">No weak nodes yet. Turn on recall mode and grade yourself first.</p>`;
    };
    root.querySelector(".reset").onclick = () => { Object.keys(state).forEach(k => delete state[k]); save(key, state); paint(); };
    paint();
  }

  window.ConceptMap = { render };
})();
