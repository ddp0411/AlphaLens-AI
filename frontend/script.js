async function callApi(url, btn) {
  btn.disabled = true;
  try {
    const res = await fetch(url);
    const data = await res.json();
    if (!res.ok) throw new Error(data.detail || res.statusText);
    return data;
  } finally {
    btn.disabled = false;
  }
}

async function getRecommendation() {
  const symbol = document.getElementById("symbol").value.trim();
  const out = document.getElementById("recOut");
  if (!symbol) return;
  out.innerHTML = "<p>Working… (fetching data, analysing risk, generating advice)</p>";
  try {
    const d = await callApi(`/recommendation/run?symbol=${encodeURIComponent(symbol)}`, document.getElementById("recBtn"));
    out.innerHTML = "";
    const add = (title, text) => {
      const h = document.createElement("h3"); h.textContent = title;
      const p = document.createElement("pre"); p.textContent = text;
      out.append(h, p);
    };
    add("Recommendation", d.recommendation);
    add("Risk summary", d.risk_summary);
    add("Stock data", JSON.stringify(d.stock_info, null, 2));
  } catch (e) {
    out.textContent = "Error: " + e.message;
  }
}

async function askQuestion() {
  const q = document.getElementById("query").value.trim();
  const out = document.getElementById("askOut");
  if (!q) return;
  out.textContent = "Thinking…";
  try {
    const d = await callApi(`/insights/ask?query=${encodeURIComponent(q)}`, document.getElementById("askBtn"));
    out.textContent = d.answer;
  } catch (e) {
    out.textContent = "Error: " + e.message;
  }
}
