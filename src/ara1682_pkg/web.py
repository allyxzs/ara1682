PAGINA_HTML = """<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>ARA 1682 · Laser and Photonics Notebook</title><style>
*{box-sizing:border-box}body{margin:0;font-family:system-ui,Segoe UI,Roboto,sans-serif;background:radial-gradient(900px 500px at 85% -10%,#4ade8033,transparent),#070b16;color:#eef2ff}
.wrap{max-width:1080px;margin:auto;padding:22px}header{display:flex;flex-wrap:wrap;gap:14px;align-items:center;justify-content:space-between}
.pill{display:inline-block;padding:6px 14px;border:1px solid #4ade8088;border-radius:999px;color:#4ade80;font-weight:700;letter-spacing:.08em}
.langs button{background:#ffffff14;color:#eef2ff;border:1px solid #ffffff2a;border-radius:999px;padding:8px 16px;cursor:pointer;font-weight:700}
.langs button.on{background:#4ade80;color:#0b1020;border-color:#4ade80}
h1{font-size:clamp(30px,5vw,52px);margin:14px 0 6px;line-height:1.05}.sub{color:#aeb9d4;max-width:720px;font-size:17px}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(290px,1fr));gap:18px;margin-top:22px}
.card{background:linear-gradient(160deg,#ffffff14,#ffffff07);border:1px solid #ffffff1f;border-radius:24px;padding:22px;backdrop-filter:blur(8px);box-shadow:0 18px 40px #0008}
.hero svg{width:100%;height:auto;display:block}.big{font-size:clamp(38px,6vw,62px);font-weight:800;color:#4ade80;word-break:break-word}
.field{display:block;margin:14px 0}.field span{display:block;color:#c6d0ea;margin-bottom:6px;font-weight:600}
input{width:100%;padding:13px 15px;border-radius:14px;border:1px solid #ffffff2a;background:#0b1226;color:#fff;font-size:17px}
.btn{background:#4ade80;color:#0b1020;border:0;border-radius:999px;padding:13px 24px;font-weight:800;cursor:pointer;font-size:16px;margin:8px 8px 0 0}
.btn.ghost{background:#ffffff14;color:#eef2ff;border:1px solid #ffffff2a}
.bar-row{display:grid;grid-template-columns:minmax(90px,1fr) 2fr auto;gap:10px;align-items:center;margin:12px 0;font-size:14px}
.bar{height:14px;background:#ffffff14;border-radius:999px;overflow:hidden}.bar i{display:block;height:100%;width:0;background:linear-gradient(90deg,#4ade80,#ffffffcc);border-radius:999px;transition:width .4s}
.note{color:#aeb9d4;line-height:1.55}footer{color:#7f8cab;padding:22px 4px;font-size:14px}
@media(max-width:560px){.bar-row{grid-template-columns:1fr auto}.bar{grid-column:1/-1;order:3}}
</style></head><body><div class="wrap">
<header><span class="pill">ARA 1682 · Python</span><nav class="langs">
<button data-lang="en">EN</button><button data-lang="pt">PT</button><button data-lang="es">ES</button></nav></header>
<h1 data-i18n="title"></h1><p class="sub" data-i18n="subtitle"></p>
<div class="grid">
<section class="card hero"><svg viewBox="0 0 300 190" role="img"><path d="M15 150 C90 40 140 170 205 70 S275 45 290 40" fill="none" stroke="#334155" stroke-width="14" stroke-linecap="round"/><path d="M15 150 C90 40 140 170 205 70 S275 45 290 40" fill="none" stroke="#4ade80" stroke-width="4" stroke-linecap="round" stroke-dasharray="10 14"/><circle cx="15" cy="150" r="10" fill="#fff"/><circle cx="290" cy="40" r="10" fill="#4ade80"/></svg>
<p class="note" data-i18n="note"></p><p class="note" data-i18n="disclaimer"></p></section>
<section class="card"><label class="field"><span data-i18n="in0"></span><input id="in0" type="number" step="any" value="1550"></label><label class="field"><span data-i18n="in1"></span><input id="in1" type="number" step="any" value="10"></label><label class="field"><span data-i18n="in2"></span><input id="in2" type="number" step="any" value="20"></label>
<button class="btn" id="calc" data-i18n="calculate"></button><button class="btn ghost" id="demoBtn" data-i18n="demo"></button>
<p class="note" data-i18n="resultLabel"></p><div class="big" id="result">–</div>
<h3 data-i18n="breakdown"></h3><div class="bar-row"><span data-i18n="part0"></span><div class="bar"><i id="bar0"></i></div><b id="val0">–</b></div><div class="bar-row"><span data-i18n="part1"></span><div class="bar"><i id="bar1"></i></div><b id="val1">–</b></div><div class="bar-row"><span data-i18n="part2"></span><div class="bar"><i id="bar2"></i></div><b id="val2">–</b></div></section>
</div><footer><span data-i18n="privacy"></span> · ara1682 · 127.0.0.1:16820</footer></div>
<script>
const I18N={"en": {"title": "Laser and Photonics Notebook", "subtitle": "Computes photon energy, fiber attenuation (0.2 dB/km) and the optical power that survives the trip through the fiber.", "note": "Photon energy E = 1240/λ eV; loss = 0.2 dB/km.", "disclaimer": "Educational notebook only — never look into a laser beam; follow official laser-safety rules.", "resultLabel": "Output power (mW)", "calculate": "Calculate", "result": "Result", "breakdown": "Breakdown", "demo": "Load demo", "privacy": "Local only · 127.0.0.1 · no account · no telemetry", "how": "How it works", "share": "Share of total", "in0": "Wavelength (nm)", "in1": "Input power (mW)", "in2": "Fiber length (km)", "part0": "Photon energy (eV)", "part1": "Loss (dB)", "part2": "Output (mW)"}, "pt": {"title": "Caderno de Laser e Fotônica", "subtitle": "Calcula a energia do fóton, a atenuação da fibra (0,2 dB/km) e a potência óptica que sobrevive à viagem pela fibra.", "note": "Energia do fóton E = 1240/λ eV; perda = 0,2 dB/km.", "disclaimer": "Caderno educacional — nunca olhe para um feixe de laser; siga as regras oficiais de segurança.", "resultLabel": "Potência de saída (mW)", "calculate": "Calcular", "result": "Resultado", "breakdown": "Detalhamento", "demo": "Carregar demo", "privacy": "Somente local · 127.0.0.1 · sem conta · sem telemetria", "how": "Como funciona", "share": "Parte do total", "in0": "Comprimento de onda (nm)", "in1": "Potência de entrada (mW)", "in2": "Comprimento da fibra (km)", "part0": "Energia do fóton (eV)", "part1": "Perda (dB)", "part2": "Saída (mW)"}, "es": {"title": "Cuaderno de Láser y Fotónica", "subtitle": "Calcula la energía del fotón, la atenuación de la fibra (0,2 dB/km) y la potencia óptica que sobrevive al viaje por la fibra.", "note": "Energía del fotón E = 1240/λ eV; pérdida = 0,2 dB/km.", "disclaimer": "Cuaderno educativo — nunca mires un haz láser; sigue las reglas oficiales de seguridad.", "resultLabel": "Potencia de salida (mW)", "calculate": "Calcular", "result": "Resultado", "breakdown": "Desglose", "demo": "Cargar demo", "privacy": "Solo local · 127.0.0.1 · sin cuenta · sin telemetría", "how": "Cómo funciona", "share": "Parte del total", "in0": "Longitud de onda (nm)", "in1": "Potencia de entrada (mW)", "in2": "Longitud de la fibra (km)", "part0": "Energía del fotón (eV)", "part1": "Pérdida (dB)", "part2": "Salida (mW)"}};let lang=localStorage.getItem("ara1682-lang")||"en";if(!I18N[lang])lang="en";
function fmt(v){return Math.abs(v)>=1000||(Math.abs(v)<0.01&&v!==0)?v.toExponential(3):v.toFixed(2)}
function apply(){document.documentElement.lang=lang==="pt"?"pt-BR":lang;
document.querySelectorAll("[data-i18n]").forEach(e=>e.textContent=I18N[lang][e.dataset.i18n]);
document.querySelectorAll(".langs button").forEach(b=>b.classList.toggle("on",b.dataset.lang===lang));}
document.querySelectorAll(".langs button").forEach(b=>b.onclick=()=>{lang=b.dataset.lang;localStorage.setItem("ara1682-lang",lang);apply();});
async function calc(){const body={x:+document.getElementById("in0").value,y:+document.getElementById("in1").value,z:+document.getElementById("in2").value};
const r=await fetch("/api/calc",{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify(body)});const d=await r.json();
document.getElementById("result").textContent=fmt(d.value);
const mx=Math.max(...d.parts.map(Math.abs),1e-9);
d.parts.forEach((p,i)=>{document.getElementById("bar"+i).style.width=(Math.abs(p)/mx*100)+"%";document.getElementById("val"+i).textContent=fmt(p);});}
document.getElementById("calc").onclick=calc;
document.getElementById("demoBtn").onclick=async()=>{const d=await (await fetch("/api/demo")).json();
["x","y","z"].forEach((k,i)=>document.getElementById("in"+i).value=d.inputs[k]);calc();};
apply();calc();
</script></body></html>"""
