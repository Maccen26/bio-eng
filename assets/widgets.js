/* Widget.formula: a live "play with the formula" calculator.

   Widget.formula(el, {
     title: "Diffusion time",
     formula: "t ≈ x² / (2D)",                      // shown as-is (HTML ok)
     inputs: [{ id: "x", label: "distance x", unit: "m", min: 1e-9, max: 1, value: 1e-4, log: true }],
     compute: v => [{ label: "time t", value: v.x ** 2 / (2 * 1e-9), unit: "s" }],
     note: "optional HTML under the widget"
   });

   log: true gives a logarithmic slider (use for anything spanning orders of magnitude).
   Each input also has a text box: type an exact value (1e-6, 5*10^-3 ...). */
(function () {
  const CSS = `
  .fw{background:var(--surface);border:1px solid var(--rule);border-left:4px solid var(--quant);border-radius:var(--radius);padding:14px 16px;margin:14px 0}
  .fw h3{margin:0 0 .2em;font-size:1.02rem}
  .fw .eq{font-family:var(--mono);font-size:.92rem;color:var(--quant);margin-bottom:.6em}
  .fw .in{display:grid;grid-template-columns:minmax(120px,190px) 1fr 120px;gap:4px 12px;align-items:center;font-family:var(--sans);font-size:.83rem;margin:6px 0}
  .fw .in input[type=text]{width:120px;font-size:.85rem;padding:4px 6px}
  .fw .out{display:flex;flex-wrap:wrap;gap:8px 22px;margin-top:10px;padding-top:10px;border-top:1px dashed var(--rule)}
  .fw .out div{font-family:var(--sans);font-size:.8rem;color:var(--muted)}
  .fw .out b{display:block;font-family:var(--mono);font-size:1.12rem;color:var(--ink);font-weight:600}
  .fw .note{font-size:.88rem;color:var(--muted);margin-top:8px}
  @media (max-width:600px){.fw .in{grid-template-columns:1fr 110px}.fw .in input[type=range]{grid-column:1/-1;order:3}}`;

  function injectCss() {
    if (document.getElementById("fw-css")) return;
    const s = document.createElement("style"); s.id = "fw-css"; s.textContent = CSS; document.head.appendChild(s);
  }

  function fmt(x) {
    if (typeof x === "string") return x;
    if (!isFinite(x)) return "—";
    if (x === 0) return "0";
    const a = Math.abs(x);
    if (a >= 1e5 || a < 1e-3) {
      const [m, e] = x.toExponential(2).split("e");
      return `${m} × 10<sup>${+e}</sup>`;
    }
    return String(+x.toPrecision(3));
  }

  function parse(s) {
    s = String(s).trim().replace(/\s+/g, "").replace(/×|x|\*/gi, "*").replace(/,/g, ".");
    s = s.replace(/\*10\^?\(?(-?\d+)\)?/, "e$1");
    return Number(s);
  }

  function formula(root, cfg) {
    injectCss();
    const box = document.createElement("div"); box.className = "fw";
    box.innerHTML = `<h3>${cfg.title}</h3>${cfg.formula ? `<div class="eq">${cfg.formula}</div>` : ""}`;
    const vals = {};
    const STEPS = 1000;

    cfg.inputs.forEach(inp => {
      vals[inp.id] = inp.value;
      const row = document.createElement("div"); row.className = "in";
      row.innerHTML = `<label>${inp.label}${inp.unit ? ` <span class="small">[${inp.unit}]</span>` : ""}</label>
        <input type="range" min="0" max="${STEPS}" step="1"><input type="text">`;
      const range = row.querySelector("input[type=range]"), text = row.querySelector("input[type=text]");
      const toSlider = v => inp.log
        ? Math.round((Math.log10(v) - Math.log10(inp.min)) / (Math.log10(inp.max) - Math.log10(inp.min)) * STEPS)
        : Math.round((v - inp.min) / (inp.max - inp.min) * STEPS);
      const fromSlider = s => {
        let v = inp.log
          ? 10 ** (Math.log10(inp.min) + s / STEPS * (Math.log10(inp.max) - Math.log10(inp.min)))
          : inp.min + s / STEPS * (inp.max - inp.min);
        if (inp.step) v = Math.round(v / inp.step) * inp.step;
        return +v.toPrecision(3);
      };
      const showText = v => { text.value = (Math.abs(v) >= 1e5 || (Math.abs(v) < 1e-3 && v !== 0)) ? v.toExponential(2) : String(v); };
      range.value = toSlider(inp.value); showText(inp.value);
      range.oninput = () => { vals[inp.id] = fromSlider(+range.value); showText(vals[inp.id]); update(); };
      text.onchange = () => { const v = parse(text.value); if (isFinite(v)) { vals[inp.id] = v; range.value = toSlider(v); update(); } };
      box.appendChild(row);
    });

    const out = document.createElement("div"); out.className = "out"; box.appendChild(out);
    if (cfg.note) { const n = document.createElement("div"); n.className = "note"; n.innerHTML = cfg.note; box.appendChild(n); }

    function update() {
      const res = cfg.compute({ ...vals });
      out.innerHTML = res.map(r => `<div>${r.label}<b>${fmt(r.value)} ${r.unit || ""}</b>${r.note ? `<span>${r.note}</span>` : ""}</div>`).join("");
    }
    update();
    root.appendChild(box);
  }

  window.Widget = { formula, fmt };
})();
