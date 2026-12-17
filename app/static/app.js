const urlInput = document.getElementById("url");
const textInput = document.getElementById("text");
const fileInput = document.getElementById("file");
const analyzeBtn = document.getElementById("analyzeBtn");
const statusEl = document.getElementById("status");
const reportSection = document.getElementById("reportSection");
const clausesEl = document.getElementById("clauses");
const riskFilter = document.getElementById("riskFilter");
const categoryFilter = document.getElementById("categoryFilter");

let currentClauses = [];

function setStatus(message) {
  statusEl.textContent = message;
}

function riskClass(level) {
  return `risk-${level.toLowerCase()}`;
}

function renderClauses() {
  const risk = riskFilter.value;
  const category = categoryFilter.value;

  const filtered = currentClauses.filter((clause) => {
    const riskOk = !risk || clause.risk_level === risk;
    const categoryOk = !category || clause.category === category;
    return riskOk && categoryOk;
  });

  clausesEl.innerHTML = "";

  if (filtered.length === 0) {
    clausesEl.innerHTML = "<p>No clauses match the selected filters.</p>";
    return;
  }

  for (const clause of filtered) {
    const div = document.createElement("div");
    div.className = `clause ${clause.risk_level.toLowerCase()}`;

    div.innerHTML = `
      <div>
        <span class="risk-badge ${riskClass(clause.risk_level)}">
          ${clause.risk_level}
        </span>
        <strong>${clause.category}</strong>
      </div>
      <p>${clause.explanation}</p>
      <div class="quote">${clause.quote}</div>
    `;

    clausesEl.appendChild(div);
  }
}

function populateCategories(clauses) {
  const categories = [...new Set(clauses.map((c) => c.category))].sort();

  categoryFilter.innerHTML = '<option value="">All</option>';
  for (const category of categories) {
    const option = document.createElement("option");
    option.value = category;
    option.textContent = category;
    categoryFilter.appendChild(option);
  }
}

function renderReport(report) {
  currentClauses = report.clauses || [];
  populateCategories(currentClauses);
  renderClauses();
  reportSection.classList.remove("hidden");
}

async function analyze() {
  setStatus("Analyzing...");

  try {
    let response;

    if (fileInput.files.length > 0) {
      const formData = new FormData();
      formData.append("file", fileInput.files[0]);

      response = await fetch("/api/analyze/file", {
        method: "POST",
        body: formData,
      });
    } else {
      const payload = {};

      if (urlInput.value.trim()) {
        payload.url = urlInput.value.trim();
      } else if (textInput.value.trim()) {
        payload.text = textInput.value.trim();
      } else {
        setStatus("Provide a URL, paste text, or upload a file.");
        return;
      }

      response = await fetch("/api/analyze", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(payload),
      });
    }

    const data = await response.json();

    if (!response.ok) {
      setStatus(data.detail || "Analysis failed.");
      return;
    }

    setStatus("Analysis complete.");
    renderReport(data);
  } catch (error) {
    setStatus(`Error: ${error.message}`);
  }
}

analyzeBtn.addEventListener("click", analyze);
riskFilter.addEventListener("change", renderClauses);
categoryFilter.addEventListener("change", renderClauses);