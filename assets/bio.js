/* Bio: small molecular-biology toolkit shared by the lessons.

   Data + pure functions:
     Bio.CODON[dna_codon] -> one-letter amino acid ("*" = stop)
     Bio.translate(dna)   -> { codons:[..], aa:"MV..*" }  (frame 1, coding strand)
     Bio.synonyms(aa)     -> number of codons for that amino acid
     Bio.orfs(dna)        -> [{frame, start, length_aa}]  ATG..stop, forward strand
     Bio.AA[x]            -> { name, cls, mass }  (mass = free amino acid, g/mol)
     Bio.peptide(seq)     -> { mass, zAcid, zNeutral, hp, warnings }

   Widgets:
     Bio.mutationLab(el, { original, presets })  compare original vs mutated DNA
     Bio.peptideLab(el, { seq })                  mass, charge, m/z and HP sequence */
(function () {
  const B = "TCAG";
  const AAS = "FFLLSSSSYY**CC*WLLLLPPPPHHQQRRRRIIIMTTTTNNKKSSRRVVVVAAAADDEEGGGG";
  const CODON = {};
  for (let i = 0; i < 4; i++) for (let j = 0; j < 4; j++) for (let k = 0; k < 4; k++)
    CODON[B[i] + B[j] + B[k]] = AAS[16 * i + 4 * j + k];

  // Free amino-acid molar masses (g/mol). F,G,K,A,E,L values match the BIO3 exercise sheet.
  const AA = {
    G: { name: "Gly", cls: "aliphatic (tiny)", mass: 75.067 },
    A: { name: "Ala", cls: "aliphatic", mass: 89.094 },
    V: { name: "Val", cls: "aliphatic", mass: 117.148 },
    L: { name: "Leu", cls: "aliphatic", mass: 131.175 },
    I: { name: "Ile", cls: "aliphatic", mass: 131.175 },
    M: { name: "Met", cls: "aliphatic (S)", mass: 149.208 },
    P: { name: "Pro", cls: "aliphatic (ring)", mass: 115.132 },
    F: { name: "Phe", cls: "aromatic", mass: 165.192 },
    W: { name: "Trp", cls: "aromatic", mass: 204.228 },
    Y: { name: "Tyr", cls: "aromatic", mass: 181.191 },
    S: { name: "Ser", cls: "polar", mass: 105.093 },
    T: { name: "Thr", cls: "polar", mass: 119.120 },
    C: { name: "Cys", cls: "polar (SH)", mass: 121.154 },
    N: { name: "Asn", cls: "polar", mass: 132.119 },
    Q: { name: "Gln", cls: "polar", mass: 146.146 },
    D: { name: "Asp", cls: "acidic (−)", mass: 133.104 },
    E: { name: "Glu", cls: "acidic (−)", mass: 147.130 },
    K: { name: "Lys", cls: "basic (+)", mass: 146.19 },
    R: { name: "Arg", cls: "basic (+)", mass: 174.204 },
    H: { name: "His", cls: "basic (+)", mass: 155.156 },
  };
  const HYDROPHOBIC = new Set("AVLIMFWYC");
  const AMBIGUOUS_HP = new Set("GP");
  const WATER = 18.015, PROTON = 1.008;

  const clean = s => String(s).toUpperCase().replace(/U/g, "T").replace(/[^ACGT]/g, "");

  function translate(dna) {
    const s = clean(dna), codons = [];
    let aa = "";
    for (let i = 0; i + 3 <= s.length; i += 3) { const c = s.slice(i, i + 3); codons.push(c); aa += CODON[c]; }
    return { codons, aa };
  }
  const synonyms = a => Object.values(CODON).filter(x => x === a).length;

  function orfs(dna) {
    const s = clean(dna), out = [];
    for (let i = 0; i + 3 <= s.length; i++) {
      if (s.slice(i, i + 3) !== "ATG") continue;
      for (let j = i; j + 3 <= s.length; j += 3) {
        if (CODON[s.slice(j, j + 3)] === "*") { out.push({ frame: (i % 3) + 1, start: i + 1, length_aa: (j - i) / 3 }); break; }
      }
    }
    return out;
  }

  function peptide(seq) {
    const s = String(seq).toUpperCase().replace(/[^A-Z]/g, "").split("").filter(c => AA[c]);
    const mass = s.reduce((m, c) => m + AA[c].mass, 0) - WATER * Math.max(0, s.length - 1);
    const count = ch => s.filter(c => ch.includes(c)).length;
    const zAcid = s.length ? 1 + count("KRH") : 0;                        // N-terminus + basic side chains
    const zNeutral = s.length ? 1 - 1 + count("KR") - count("DE") : 0;     // termini cancel, His ~neutral
    const hp = s.map(c => (HYDROPHOBIC.has(c) ? "H" : "P")).join("");
    const warnings = s.filter(c => AMBIGUOUS_HP.has(c));
    return { residues: s, mass, zAcid, zNeutral, hp, warnings };
  }

  /* ---------- widgets ---------- */
  const CSS = `
  .bio{background:var(--surface);border:1px solid var(--rule);border-left:4px solid var(--quant);border-radius:var(--radius);padding:14px 16px;margin:14px 0;font-family:var(--sans);font-size:.85rem}
  .bio h3{font-family:var(--serif);margin:0 0 .4em;font-size:1.02rem}
  .bio textarea,.bio input[type=text]{width:100%;font-size:.85rem}
  .bio .lbl{color:var(--muted);margin:.6em 0 .2em}
  .bio .strip{display:flex;flex-wrap:wrap;gap:3px;font-family:var(--mono);font-size:.78rem;margin:.3em 0}
  .bio .cd{display:flex;flex-direction:column;align-items:center;border:1px solid var(--rule);border-radius:5px;padding:2px 4px;min-width:38px}
  .bio .cd b{font-size:.95rem}
  .bio .cd.diff{border-color:var(--accent);background:var(--accent-soft)}
  .bio .cd.stop{background:var(--bad-soft)}
  .bio .verdict{font-size:.95rem;margin-top:.6em;padding:8px 10px;border-radius:8px;background:var(--core-soft)}
  .bio .presets{display:flex;flex-wrap:wrap;gap:6px;margin:.5em 0}
  .bio table{font-size:.82rem}`;
  function injectCss() {
    if (document.getElementById("bio-css")) return;
    const s = document.createElement("style"); s.id = "bio-css"; s.textContent = CSS; document.head.appendChild(s);
  }

  function strip(codons, other) {
    return `<div class="strip">${codons.map((c, i) => {
      const a = CODON[c] || "?"; const d = other && other[i] !== c;
      return `<span class="cd${d ? " diff" : ""}${a === "*" ? " stop" : ""}">${c}<b>${a}</b></span>`;
    }).join("")}</div>`;
  }

  function classify(o, m) {
    const so = clean(o), sm = clean(m);
    if (so === sm) return "No change yet. Edit the mutated sequence (or pick a preset).";
    const d = sm.length - so.length;
    if (d % 3 !== 0) return `<b>Frameshift</b> (${d > 0 ? "insertion" : "deletion"} of ${Math.abs(d)} nt, not a multiple of 3). Every codon downstream is read in a new frame, so the protein is garbled from that point and usually hits an early stop.`;
    if (d !== 0) return `<b>In-frame ${d > 0 ? "insertion" : "deletion"}</b> of ${Math.abs(d) / 3} codon(s). Amino acids are added or removed, but the reading frame downstream is kept.`;
    const A = translate(so).aa, M = translate(sm).aa, out = [];
    for (let i = 0; i < A.length; i++) {
      if (A[i] === M[i]) { if (so.slice(3 * i, 3 * i + 3) !== sm.slice(3 * i, 3 * i + 3)) out.push(`codon ${i + 1}: <b>silent</b> (${A[i]} → ${M[i]}, the genetic code is redundant)`); continue; }
      if (M[i] === "*") out.push(`codon ${i + 1}: <b>nonsense</b> (${A[i]} → stop). The protein is truncated here.`);
      else if (A[i] === "*") out.push(`codon ${i + 1}: <b>stop lost</b>. Translation reads on past the old end.`);
      else out.push(`codon ${i + 1}: <b>missense</b> ${AA[A[i]].name} (${AA[A[i]].cls}) → ${AA[M[i]].name} (${AA[M[i]].cls})`);
    }
    return out.join("<br>");
  }

  function mutationLab(root, cfg) {
    injectCss();
    const box = document.createElement("div"); box.className = "bio";
    box.innerHTML = `<h3>${cfg.title || "Mutation lab: what does a DNA change do to the protein?"}</h3>
      <div class="lbl">Original coding strand (read from the first base, in triplets)</div><textarea rows="2" class="o"></textarea>
      <div class="lbl">Mutated copy: edit it directly</div><textarea rows="2" class="m"></textarea>
      <div class="presets"></div><div class="res"></div>`;
    const o = box.querySelector(".o"), m = box.querySelector(".m"), res = box.querySelector(".res");
    o.value = cfg.original; m.value = cfg.original;
    (cfg.presets || []).forEach(p => {
      const b = document.createElement("button"); b.textContent = p.label;
      b.onclick = () => { m.value = p.seq; upd(); }; box.querySelector(".presets").appendChild(b);
    });
    function upd() {
      const T = translate(o.value), U = translate(m.value);
      res.innerHTML = `<div class="lbl">Original → protein <b>${T.aa}</b></div>${strip(T.codons)}
        <div class="lbl">Mutated → protein <b>${U.aa}</b></div>${strip(U.codons, T.codons)}
        <div class="verdict">${classify(o.value, m.value)}</div>`;
    }
    o.oninput = upd; m.oninput = upd; upd();
    root.appendChild(box);
  }

  function peptideLab(root, cfg) {
    injectCss();
    const box = document.createElement("div"); box.className = "bio";
    box.innerHTML = `<h3>${cfg.title || "Peptide lab: mass, charge, m/z and HP sequence"}</h3>
      <div class="lbl">Peptide (one-letter code)</div><input type="text" class="s"><div class="res"></div>`;
    const s = box.querySelector(".s"), res = box.querySelector(".res"); s.value = cfg.seq;
    function upd() {
      const p = peptide(s.value);
      if (!p.residues.length) { res.innerHTML = ""; return; }
      const bonds = Math.max(0, p.residues.length - 1);
      const mz = (p.mass + p.zAcid * PROTON) / p.zAcid;
      res.innerHTML = `<table><tr><th>Residue</th>${p.residues.map(c => `<td><b>${c}</b></td>`).join("")}</tr>
        <tr><th>Class</th>${p.residues.map(c => `<td class="small">${AA[c].cls}</td>`).join("")}</tr>
        <tr><th>HP</th>${p.residues.map(c => `<td><b>${HYDROPHOBIC.has(c) ? "H" : "P"}</b></td>`).join("")}</tr></table>
        <div>Mass = Σ free amino acids − ${bonds} × 18.015 (one water per peptide bond) = <b>${p.mass.toFixed(2)} g/mol</b></div>
        <div>Charge at very acidic pH (N-terminus + K, R, H): <b>+${p.zAcid}</b> · at pH ≈ 7: <b>${p.zNeutral >= 0 ? "+" : ""}${p.zNeutral}</b></div>
        <div>m/z at acidic pH = (M + z·1.008)/z = <b>${mz.toFixed(2)}</b></div>
        <div>HP sequence: <b style="font-family:var(--mono)">${p.hp}</b>${p.warnings.length ? ` <span class="small">(G and P are borderline. Check the convention your exam uses.)</span>` : ""}</div>`;
    }
    s.oninput = upd; upd();
    root.appendChild(box);
  }

  window.Bio = { CODON, AA, translate, synonyms, orfs, peptide, mutationLab, peptideLab, injectCss };
})();
