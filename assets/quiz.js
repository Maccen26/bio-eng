/* Quiz: retrieval practice with immediate feedback.

   Quiz.render(el, questions, { id: "week1" })

   Question types:
     { type: "mc",  q, options: [..], answer: <index>, why }
     { type: "num", q, answer: <number>, unit, tol: 0.15 (relative), why }
         accepts 1.5e-7, 1.5*10^-7, 1.5x10^-7, 1,5e-7
     { type: "recall", q, answer: "<model answer HTML>" }   (say it, reveal, self-grade)

   Authoring rule: in "mc" questions every option has the same number of words,
   and the correct position varies, so formatting never gives the answer away. */
(function () {
  const CSS = `
  .quiz{counter-reset:q}
  .qz{background:var(--surface);border:1px solid var(--rule);border-radius:var(--radius);padding:14px 16px;margin:12px 0}
  .qz .qt{margin:0 0 .6em}
  .qz .qt::before{counter-increment:q;content:counter(q) ". ";font-family:var(--sans);font-weight:700;color:var(--accent)}
  .qz .opts{display:grid;gap:6px}
  .qz .opt{text-align:left;font-family:var(--serif);font-size:.95rem;padding:9px 12px;line-height:1.35}
  .qz .opt.ok{background:var(--good-soft);border-color:var(--good)}
  .qz .opt.no{background:var(--bad-soft);border-color:var(--bad)}
  .qz .fb{margin-top:10px;font-size:.93rem;display:none}
  .qz .fb.show{display:block}
  .qz .fb .verdict{font-family:var(--sans);font-weight:700}
  .qz .fb .verdict.ok{color:var(--good)} .qz .fb .verdict.no{color:var(--bad)}
  .qz .numrow{display:flex;gap:8px;flex-wrap:wrap;align-items:center}
  .qz .numrow input{width:180px}
  .qz .tag{font-family:var(--sans);font-size:.68rem;letter-spacing:.05em;text-transform:uppercase;color:var(--muted);margin-left:6px}
  .quiz-score{font-family:var(--sans);font-size:.9rem;position:sticky;bottom:10px;background:var(--surface);border:1px solid var(--rule);border-radius:var(--radius);padding:8px 12px;display:inline-block}`;

  function injectCss() {
    if (document.getElementById("quiz-css")) return;
    const s = document.createElement("style"); s.id = "quiz-css"; s.textContent = CSS; document.head.appendChild(s);
  }

  function parseNum(str) {
    if (str == null) return NaN;
    let s = String(str).trim().replace(/\s+/g, "").replace(/·|×|x|\*/gi, "*").replace(/,/g, ".");
    s = s.replace(/\*10\^?\(?(-?\d+)\)?/, "e$1").replace(/^10\^?\(?(-?\d+)\)?$/, "1e$1");
    const v = Number(s);
    return v;
  }

  function fmt(x) {
    if (x === 0) return "0";
    const a = Math.abs(x);
    if (a >= 1e5 || a < 1e-3) return x.toExponential(2).replace("e+", "e");
    return String(+x.toPrecision(3));
  }

  function render(root, questions, opts) {
    injectCss();
    let correct = 0, answered = 0;
    root.classList.add("quiz");
    const score = document.createElement("div");
    score.className = "quiz-score no-print";
    const upd = () => { score.textContent = `Score: ${correct} / ${answered} answered · ${questions.length} questions`; };

    questions.forEach(q => {
      const box = document.createElement("div"); box.className = "qz";
      const tag = q.type === "num" ? "calculate" : q.type === "recall" ? "say it out loud" : "choose";
      box.innerHTML = `<p class="qt">${q.q}<span class="tag">${tag}</span></p>`;
      const fb = document.createElement("div"); fb.className = "fb";
      const done = (ok, extra) => {
        answered++; if (ok) correct++; upd();
        fb.innerHTML = `<span class="verdict ${ok ? "ok" : "no"}">${ok ? "Correct." : "Not quite."}</span> ${extra || ""} ${q.why || ""}`;
        fb.classList.add("show");
      };

      if (q.type === "mc") {
        const wrap = document.createElement("div"); wrap.className = "opts";
        q.options.forEach((o, i) => {
          const b = document.createElement("button"); b.className = "opt"; b.innerHTML = o;
          b.onclick = () => {
            if (box.dataset.done) return; box.dataset.done = 1;
            wrap.children[q.answer].classList.add("ok");
            if (i !== q.answer) b.classList.add("no");
            done(i === q.answer);
          };
          wrap.appendChild(b);
        });
        box.appendChild(wrap);
      } else if (q.type === "num") {
        const row = document.createElement("div"); row.className = "numrow";
        row.innerHTML = `<input type="text" inputmode="decimal" placeholder="e.g. 1.5e-7"> <span class="small">${q.unit || ""}</span> <button>Check</button>`;
        const inp = row.querySelector("input");
        const check = () => {
          if (box.dataset.done) return;
          const v = parseNum(inp.value);
          if (!isFinite(v)) { fb.innerHTML = `<span class="small">Couldn't read that number. Try a format like 2.3e-5.</span>`; fb.classList.add("show"); return; }
          box.dataset.done = 1;
          const tol = q.tol ?? 0.15;
          const ok = Math.abs(v - q.answer) <= tol * Math.abs(q.answer);
          done(ok, `Expected ≈ <b>${fmt(q.answer)}</b> ${q.unit || ""}.`);
        };
        row.querySelector("button").onclick = check;
        inp.addEventListener("keydown", e => { if (e.key === "Enter") check(); });
        box.appendChild(row);
      } else if (q.type === "recall") {
        const row = document.createElement("div"); row.className = "numrow";
        row.innerHTML = `<button class="primary">Reveal model answer</button>`;
        row.querySelector("button").onclick = () => {
          row.innerHTML = `<button class="g-ok">✓ I said all of that</button><button class="g-no">✗ I missed parts</button>`;
          fb.innerHTML = q.answer; fb.classList.add("show");
          row.querySelector(".g-ok").onclick = () => { if (!box.dataset.done) { box.dataset.done = 1; answered++; correct++; upd(); row.remove(); } };
          row.querySelector(".g-no").onclick = () => { if (!box.dataset.done) { box.dataset.done = 1; answered++; upd(); row.remove(); } };
        };
        box.appendChild(row);
      }
      box.appendChild(fb);
      root.appendChild(box);
    });
    root.appendChild(score); upd();
  }

  window.Quiz = { render, parseNum, fmt };
})();
