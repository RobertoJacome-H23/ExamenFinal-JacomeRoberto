const API_URL = "http://localhost:8000/optimizar";


const tbody = document.getElementById("tbody");
const capacidadEl = document.getElementById("capacidad");
const btnAdd = document.getElementById("btn-add");
const btnCalc = document.getElementById("btn-calc");
const btnClear = document.getElementById("btn-clear");
const btnEx1 = document.getElementById("btn-example1");
const btnEx2 = document.getElementById("btn-example2");
const btnEx3 = document.getElementById("btn-example3");
const resultadoEl = document.getElementById("resultado");
const canvas = document.getElementById("grafico");
const ctx = canvas.getContext("2d");

function addRow({ nombre = "", peso = "", ganancia = "" } = {}) {
  const tr = document.createElement("tr");
  tr.innerHTML = `
    <td><input type="text" placeholder="ID/Nombre" value="\${nombre}"></td>
    <td><input type="number" min="0" placeholder="Costo" value="\${peso}"></td>
    <td><input type="number" min="0" placeholder="Ganancia" value="\${ganancia}"></td>
    <td><button class="danger btn-del">Eliminar</button></td>
  `;
  tr.querySelector(".btn-del").addEventListener("click", () => tr.remove());
  tbody.appendChild(tr);
}

function tableToData() {
  const rows = Array.from(tbody.querySelectorAll("tr"));
  return rows.map(r => {
    const [nombre, peso, ganancia] = Array.from(r.querySelectorAll("input")).map(i => i.value);
    return {
      nombre: (nombre || "").trim() || "SinNombre",
      peso: Number(peso),
      ganancia: Number(ganancia)
    };
  }).filter(o => !Number.isNaN(o.peso) && !Number.isNaN(o.ganancia));
}

function clearTable() {
  tbody.innerHTML = "";
}

function setResult({ seleccionados, ganancia_total, peso_total }) {
  resultadoEl.innerHTML = `
    <div><strong>Seleccionados:</strong> { ${seleccionados.join(", ")} }</div>
    <div><strong>Ganancia total:</strong> <span class="ok">\${ganancia_total}</span></div>
    <div><strong>Peso total:</strong> \${peso_total}</div>
  `;
}

function setError(msg) {
  resultadoEl.innerHTML = `<span style="color:#ef4444;font-weight:700">Error:</span> \${msg}`;
}


function drawBarChart(items) {

  ctx.clearRect(0, 0, canvas.width, canvas.height);
  if (!items || !items.length) return;

  const padding = 40;
  const labelSpace = 140;
  const chartW = canvas.width - padding * 2 - labelSpace;
  const chartH = canvas.height - padding * 2;


  const maxVal = Math.max(1, ...items.flatMap(d => [d.peso, d.ganancia]));
  const yScale = chartH / maxVal;


  ctx.strokeStyle = "#94a3b8";
  ctx.beginPath();
  ctx.moveTo(padding + labelSpace, canvas.height - padding);
  ctx.lineTo(padding + labelSpace + chartW, canvas.height - padding);
  ctx.moveTo(padding + labelSpace, canvas.height - padding);
  ctx.lineTo(padding + labelSpace, padding);
  ctx.stroke();

 
  const groupWidth = chartW / items.length;
  const barWidth = Math.max(10, (groupWidth - 16) / 2);

  items.forEach((d, i) => {
    const x0 = padding + labelSpace + i * groupWidth + 8;
    const costH = d.peso * yScale;
    const gainH = d.ganancia * yScale;

 
    ctx.fillStyle = "#22d3ee";
    ctx.fillRect(x0, canvas.height - padding - costH, barWidth, costH);

  
    ctx.fillStyle = "#10b981";
    ctx.fillRect(x0 + barWidth + 4, canvas.height - padding - gainH, barWidth, gainH);

  
    ctx.fillStyle = "#e5e7eb";
    ctx.font = "12px sans-serif";
    const label = d.nombre.length > 12 ? d.nombre.slice(0, 12) + "…" : d.nombre;
    ctx.fillText(label, x0 - 4, canvas.height - padding + 14);

 
    ctx.fillStyle = "#94a3b8";
    ctx.font = "11px monospace";
    ctx.fillText(String(d.peso), x0, canvas.height - padding - costH - 6);
    ctx.fillText(String(d.ganancia), x0 + barWidth + 4, canvas.height - padding - gainH - 6);
  });


  ctx.fillStyle = "#e5e7eb";
  ctx.font = "12px sans-serif";
  ctx.fillText("Costo", padding, padding + 12);
  ctx.fillText("Ganancia", padding, padding + 28);
  ctx.fillStyle = "#22d3ee"; ctx.fillRect(padding + 56, padding + 3, 14, 8);
  ctx.fillStyle = "#10b981"; ctx.fillRect(padding + 56, padding + 19, 14, 8);
}


btnAdd.addEventListener("click", () => addRow({ nombre: "", peso: 0, ganancia: 0 }));
btnClear.addEventListener("click", () => { capacidadEl.value = 0; clearTable(); resultadoEl.innerHTML = "<p>-- Esperando cálculo --</p>"; drawBarChart([]); });

btnEx1.addEventListener("click", () => {
  capacidadEl.value = 10000;
  clearTable();
  [
    { nombre: "Fondo_A", peso: 2000, ganancia: 1500 },
    { nombre: "Fondo_B", peso: 4000, ganancia: 3500 },
    { nombre: "Fondo_C", peso: 5000, ganancia: 4000 },
    { nombre: "Fondo_D", peso: 3000, ganancia: 2500 },
    { nombre: "Fondo_E", peso: 1500, ganancia: 1800 },
  ].forEach(addRow);
  drawBarChart(tableToData());
});

btnEx2.addEventListener("click", () => {
  capacidadEl.value = 8000;
  clearTable();
  [
    { nombre: "Acción_X", peso: 1000, ganancia: 800 },
    { nombre: "Acción_Y", peso: 2500, ganancia: 2200 },
    { nombre: "Acción_Z", peso: 3000, ganancia: 2800 },
    { nombre: "Bono_P", peso: 4000, ganancia: 3000 },
    { nombre: "Bono_Q", peso: 1500, ganancia: 1200 },
  ].forEach(addRow);
  drawBarChart(tableToData());
});

btnEx3.addEventListener("click", () => {
  capacidadEl.value = 5000;
  clearTable();
  [
    { nombre: "Cripto_1", peso: 500, ganancia: 700 },
    { nombre: "Cripto_2", peso: 800, ganancia: 1000 },
    { nombre: "ETF_1", peso: 1500, ganancia: 1300 },
    { nombre: "ETF_2", peso: 2000, ganancia: 1800 },
    { nombre: "NFT_Alpha", peso: 3000, ganancia: 2500 },
  ].forEach(addRow);
  drawBarChart(tableToData());
});

btnCalc.addEventListener("click", async () => {
  const capacidad = Number(capacidadEl.value);
  const objetos = tableToData();

  if (Number.isNaN(capacidad) || capacidad < 0) {
    setError("La capacidad debe ser un número >= 0.");
    return;
  }
  if (!objetos.length) {
    setError("Agrega al menos un proyecto.");
    return;
  }

  try {
    const r = await fetch(API_URL, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ capacidad, objetos })
    });
    const data = await r.json();
    if (!r.ok) throw new Error(data.detail || "Error desconocido del servidor");
    setResult(data);
  } catch (err) {
    setError(err.message);
  }

  drawBarChart(objetos);
});


(function preload() {
  clearTable();
  [
    { nombre: "A", peso: 2000, ganancia: 1500 },
    { nombre: "B", peso: 4000, ganancia: 3500 },
    { nombre: "C", peso: 5000, ganancia: 4000 },
    { nombre: "D", peso: 3000, ganancia: 2500 },
  ].forEach(addRow);
  drawBarChart(tableToData());
})();
