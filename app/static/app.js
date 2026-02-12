const registerForm = document.getElementById("registerForm");
const analyzeForm = document.getElementById("analyzeForm");
const entriesForm = document.getElementById("entriesForm");
const userIdSpan = document.getElementById("userId");
const userIdInput = document.getElementById("userIdInput");
const entriesList = document.getElementById("entriesList");
const detailedResults = document.getElementById("detailedResults");
const registerOutput = document.getElementById("registerOutput");

registerForm.addEventListener("submit", async (e) => {
  e.preventDefault();
  const email = document.getElementById("regEmail").value.trim();
  const user_id = document.getElementById("regUserId").value.trim() || null;
  
  const res = await fetch("/users/register", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ email, user_id })
  });
  const data = await res.json();
  if (!res.ok) {
    alert("Error: " + (data.detail || JSON.stringify(data)));
    return;
  }
  userIdSpan.textContent = data.user_id;
  userIdInput.value = data.user_id;
  document.getElementById("entriesUserId").value = data.user_id;
  registerOutput.style.display = "block";
  document.getElementById("regEmail").value = "";
  document.getElementById("regUserId").value = "";
});

analyzeForm.addEventListener("submit", async (e) => {
  e.preventDefault();
  const user_id = userIdInput.value.trim();
  const text = document.getElementById("entryText").value.trim();
  
  if (!user_id || !text) {
    alert("Please fill in all fields");
    return;
  }

  analyzeForm.style.opacity = "0.6";
  analyzeForm.style.pointerEvents = "none";

  const res = await fetch("/journal/analyze", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ user_id, text })
  });
  
  analyzeForm.style.opacity = "1";
  analyzeForm.style.pointerEvents = "auto";

  const data = await res.json();
  
  if (!res.ok) {
    alert("Error: " + (data.detail || JSON.stringify(data)));
    return;
  }

  // Display detailed results
  displayDetailedAnalysis(data);
  document.getElementById("entryText").value = "";
});

function displayDetailedAnalysis(data) {
  detailedResults.style.display = "block";

  // Emotion Grid
  const emotionGrid = document.getElementById("emotionGrid");
  emotionGrid.innerHTML = "";
  const scores = data.analysis.scores;
  
  Object.entries(scores).forEach(([emotion, score]) => {
    const bar = document.createElement("div");
    bar.className = "emotion-bar";
    const percentage = (score * 100).toFixed(0);
    bar.innerHTML = `
      <div class="emotion-bar-label">${emotion.charAt(0).toUpperCase() + emotion.slice(1)}</div>
      <div class="emotion-bar-fill" style="width: ${percentage}%"></div>
      <div class="emotion-bar-value">${(score * 100).toFixed(1)}%</div>
    `;
    emotionGrid.appendChild(bar);
  });

  // Risk Assessment
  const riskBadgeClass = `risk-${data.risk.risk_level}`;
  document.getElementById("riskAssessment").innerHTML = `
    <div class="insight-card">
      <strong>Risk Level:</strong> <span class="risk-badge ${riskBadgeClass}">${data.risk.risk_level.toUpperCase()}</span><br>
      <strong>Risk Score:</strong> ${(data.risk.risk_score * 100).toFixed(1)}%
    </div>
  `;

  // Advanced Analysis
  if (data.advanced_analysis) {
    const adv = data.advanced_analysis;
    
    // Text Insights
    const textInsights = document.getElementById("textInsights");
    textInsights.innerHTML = `
      <div class="insight-card">
        <strong>Sentiment:</strong> ${adv.sentiment.label} (${(adv.sentiment.score * 100).toFixed(0)}%)<br>
        <strong>Word Count:</strong> ${adv.text_metrics.word_count}<br>
        <strong>Complexity:</strong> ${adv.text_metrics.language_depth} (Grade ${adv.text_metrics.text_complexity})<br>
        <strong>Sentences:</strong> ${adv.text_metrics.sentence_count}
      </div>
    `;

    // Keywords
    const keywordsDiv = document.getElementById("keywords");
    let keywordHTML = '<div class="insight-card">';
    if (adv.keywords.health_topics.length > 0) {
      keywordHTML += `<strong>Topics:</strong> ${adv.keywords.health_topics.join(", ")}<br>`;
    }
    if (adv.keywords.top_keywords.length > 0) {
      keywordHTML += `<strong>Key Terms:</strong> ${adv.keywords.top_keywords.map(k => k.word).join(", ")}`;
    }
    keywordHTML += '</div>';
    keywordsDiv.innerHTML = keywordHTML;

    // Recommendations
    const recDiv = document.getElementById("recommendations");
    recDiv.innerHTML = adv.insights.map(i => `<div class="insight-card">${i}</div>`).join("");
  }

  // Scroll to results
  detailedResults.scrollIntoView({ behavior: "smooth" });
}

entriesForm.addEventListener("submit", async (e) => {
  e.preventDefault();
  const userId = document.getElementById("entriesUserId").value.trim();
  
  if (!userId) {
    alert("Please enter a User ID");
    return;
  }

  const res = await fetch(`/journal/entries/${userId}`);
  const data = await res.json();
  
  if (!res.ok) {
    entriesList.innerHTML = `<div class="entry"><p style="color: #d32f2f;">Error: ${data.detail || "Failed to load entries"}</p></div>`;
    return;
  }
  
  entriesList.innerHTML = "";
  
  if (data.length === 0) {
    entriesList.innerHTML = '<div class="entry"><p style="color: #6b7280;">No entries yet. Write your first journal entry to get started!</p></div>';
    return;
  }

  data.forEach((entry) => {
    const div = document.createElement("div");
    div.className = "entry";
    const date = new Date(entry.created_at);
    div.innerHTML = `
      <div class="meta">📅 ${date.toLocaleDateString()} at ${date.toLocaleTimeString()}</div>
      <div class="entry-content">${escapeHtml(entry.content)}</div>
    `;
    entriesList.appendChild(div);
  });
});

function escapeHtml(text) {
  const map = {
    '&': '&amp;',
    '<': '&lt;',
    '>': '&gt;',
    '"': '&quot;',
    "'": '&#039;'
  };
  return text.replace(/[&<>"']/g, m => map[m]);
}
