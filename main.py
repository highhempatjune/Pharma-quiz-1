html

<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>NURS 3307 Pharm Quiz</title>
<style>
  @import url('https://fonts.googleapis.com/css2?family=DM+Serif+Display:ital@0;1&family=DM+Sans:wght@300;400;500;600&display=swap');

  :root {
    --navy: #0B1D3A;
    --navy-mid: #142952;
    --blue: #1A5FBF;
    --blue-light: #2E7FE8;
    --gold: #E8A020;
    --gold-light: #F5C255;
    --white: #F7F9FC;
    --gray: #8A9BB5;
    --gray-light: #D0D9E8;
    --correct: #1D8A5E;
    --correct-bg: #E6F5EE;
    --wrong: #B03030;
    --wrong-bg: #FAEAEA;
    --reveal: #1A5FBF;
    --reveal-bg: #E6EEFA;
    --card-bg: #162244;
    --input-bg: #0F1A30;
  }

  * { box-sizing: border-box; margin: 0; padding: 0; }

  body {
    font-family: 'DM Sans', sans-serif;
    background: var(--navy);
    color: var(--white);
    min-height: 100vh;
    display: flex;
    flex-direction: column;
    align-items: center;
    padding: 0 16px 40px;
  }

  /* HEADER */
  .header {
    width: 100%;
    max-width: 700px;
    padding: 28px 0 20px;
    display: flex;
    align-items: center;
    justify-content: space-between;
    border-bottom: 1px solid rgba(255,255,255,0.08);
    margin-bottom: 28px;
  }
  .header-left h1 {
    font-family: 'DM Serif Display', serif;
    font-size: 22px;
    color: var(--white);
    letter-spacing: -0.3px;
  }
  .header-left p {
    font-size: 12px;
    color: var(--gray);
    margin-top: 3px;
    font-weight: 300;
  }
  .score-chip {
    background: var(--gold);
    color: var(--navy);
    font-size: 12px;
    font-weight: 600;
    padding: 6px 14px;
    border-radius: 20px;
    letter-spacing: 0.3px;
  }

  /* TOPIC SELECTOR */
  .topic-wrap {
    width: 100%;
    max-width: 700px;
    margin-bottom: 20px;
  }
  .topic-label {
    font-size: 11px;
    color: var(--gray);
    text-transform: uppercase;
    letter-spacing: 0.08em;
    margin-bottom: 10px;
    font-weight: 500;
  }
  .topic-grid {
    display: flex;
    flex-wrap: wrap;
    gap: 8px;
  }
  .topic-btn {
    padding: 7px 14px;
    border-radius: 20px;
    border: 1px solid rgba(255,255,255,0.12);
    background: transparent;
    color: var(--gray);
    font-size: 12px;
    font-family: 'DM Sans', sans-serif;
    cursor: pointer;
    transition: all 0.15s;
    font-weight: 400;
  }
  .topic-btn:hover { border-color: var(--blue-light); color: var(--white); }
  .topic-btn.active {
    background: var(--blue);
    border-color: var(--blue);
    color: var(--white);
    font-weight: 500;
  }
  .topic-btn.all-active {
    background: var(--gold);
    border-color: var(--gold);
    color: var(--navy);
    font-weight: 600;
  }

  /* QUESTION COUNT */
  .count-row {
    width: 100%;
    max-width: 700px;
    display: flex;
    gap: 8px;
    margin-bottom: 24px;
    align-items: center;
  }
  .count-label { font-size: 12px; color: var(--gray); margin-right: 4px; }
  .count-btn {
    padding: 6px 16px;
    border-radius: 20px;
    border: 1px solid rgba(255,255,255,0.12);
    background: transparent;
    color: var(--gray);
    font-size: 12px;
    font-family: 'DM Sans', sans-serif;
    cursor: pointer;
    transition: all 0.15s;
  }
  .count-btn:hover { border-color: var(--blue-light); color: var(--white); }
  .count-btn.active {
    background: var(--navy-mid);
    border-color: var(--blue-light);
    color: var(--white);
    font-weight: 500;
  }

  /* START BUTTON */
  .start-btn {
    width: 100%;
    max-width: 700px;
    padding: 16px;
    background: var(--blue);
    color: var(--white);
    border: none;
    border-radius: 12px;
    font-size: 15px;
    font-family: 'DM Sans', sans-serif;
    font-weight: 600;
    cursor: pointer;
    transition: background 0.15s;
    letter-spacing: 0.2px;
    margin-bottom: 32px;
  }
  .start-btn:hover { background: var(--blue-light); }
  .start-btn:disabled { background: var(--navy-mid); color: var(--gray); cursor: not-allowed; }

  /* PROGRESS BAR */
  .progress-wrap {
    width: 100%;
    max-width: 700px;
    margin-bottom: 24px;
    display: none;
  }
  .progress-info {
    display: flex;
    justify-content: space-between;
    font-size: 12px;
    color: var(--gray);
    margin-bottom: 8px;
  }
  .progress-track {
    height: 4px;
    background: rgba(255,255,255,0.08);
    border-radius: 2px;
    overflow: hidden;
  }
  .progress-fill {
    height: 100%;
    background: var(--gold);
    border-radius: 2px;
    transition: width 0.4s ease;
  }

  /* QUESTION CARD */
  .question-card {
    width: 100%;
    max-width: 700px;
    background: var(--card-bg);
    border-radius: 16px;
    padding: 28px;
    margin-bottom: 16px;
    border: 1px solid rgba(255,255,255,0.06);
    display: none;
    animation: fadeUp 0.3s ease;
  }
  @keyframes fadeUp {
    from { opacity: 0; transform: translateY(12px); }
    to { opacity: 1; transform: translateY(0); }
  }
  .q-topic {
    font-size: 10px;
    font-weight: 600;
    text-transform: uppercase;
    letter-spacing: 0.1em;
    color: var(--gold);
    margin-bottom: 14px;
  }
  .q-text {
    font-family: 'DM Serif Display', serif;
    font-size: 19px;
    line-height: 1.5;
    color: var(--white);
    margin-bottom: 24px;
  }
  .q-type-badge {
    display: inline-block;
    font-size: 10px;
    padding: 3px 8px;
    border-radius: 4px;
    background: rgba(255,255,255,0.08);
    color: var(--gray);
    margin-bottom: 14px;
    font-weight: 500;
    letter-spacing: 0.05em;
  }

  /* OPTIONS */
  .option {
    display: block;
    width: 100%;
    text-align: left;
    padding: 14px 18px;
    margin-bottom: 10px;
    border: 1px solid rgba(255,255,255,0.1);
    border-radius: 10px;
    background: rgba(255,255,255,0.03);
    color: var(--white);
    font-size: 14px;
    font-family: 'DM Sans', sans-serif;
    cursor: pointer;
    transition: all 0.15s;
    line-height: 1.5;
  }
  .option:hover:not(:disabled) {
    border-color: var(--blue-light);
    background: rgba(30,95,220,0.12);
  }
  .option.correct {
    background: var(--correct-bg);
    border-color: var(--correct);
    color: var(--correct);
    font-weight: 500;
  }
  .option.wrong {
    background: var(--wrong-bg);
    border-color: var(--wrong);
    color: var(--wrong);
  }
  .option.reveal {
    background: var(--reveal-bg);
    border-color: var(--reveal);
    color: var(--reveal);
    font-weight: 500;
  }
  .option:disabled { cursor: default; }

  /* EXPLANATION */
  .explanation {
    margin-top: 16px;
    padding: 14px 16px;
    background: rgba(255,255,255,0.04);
    border-radius: 10px;
    border-left: 3px solid var(--gold);
    font-size: 13px;
    color: rgba(247,249,252,0.8);
    line-height: 1.6;
    display: none;
  }
  .explanation.show { display: block; animation: fadeUp 0.2s ease; }
  .explanation strong { color: var(--gold-light); }

  /* LOADING */
  .loading-wrap {
    width: 100%;
    max-width: 700px;
    text-align: center;
    padding: 48px 0;
    display: none;
  }
  .loading-dots {
    display: flex;
    justify-content: center;
    gap: 8px;
    margin-bottom: 16px;
  }
  .dot {
    width: 8px; height: 8px;
    background: var(--blue-light);
    border-radius: 50%;
    animation: bounce 1.2s infinite;
  }
  .dot:nth-child(2) { animation-delay: 0.2s; background: var(--gold); }
  .dot:nth-child(3) { animation-delay: 0.4s; }
  @keyframes bounce {
    0%, 80%, 100% { transform: scale(0.7); opacity: 0.5; }
    40% { transform: scale(1); opacity: 1; }
  }
  .loading-text { font-size: 14px; color: var(--gray); font-weight: 300; }

  /* NAV BUTTONS */
  .nav-row {
    width: 100%;
    max-width: 700px;
    display: flex;
    gap: 10px;
    margin-top: 4px;
  }
  .nav-btn {
    flex: 1;
    padding: 14px;
    border-radius: 10px;
    border: none;
    font-size: 14px;
    font-family: 'DM Sans', sans-serif;
    font-weight: 600;
    cursor: pointer;
    transition: all 0.15s;
    display: none;
  }
  .btn-next { background: var(--blue); color: var(--white); }
  .btn-next:hover { background: var(--blue-light); }
  .btn-finish { background: var(--gold); color: var(--navy); }
  .btn-finish:hover { background: var(--gold-light); }
  .btn-new { background: var(--navy-mid); color: var(--white); border: 1px solid rgba(255,255,255,0.1); }
  .btn-new:hover { border-color: var(--blue-light); }

  /* RESULTS */
  .results-card {
    width: 100%;
    max-width: 700px;
    background: var(--card-bg);
    border-radius: 16px;
    padding: 32px 28px;
    display: none;
    animation: fadeUp 0.3s ease;
    border: 1px solid rgba(255,255,255,0.06);
  }
  .results-title {
    font-family: 'DM Serif Display', serif;
    font-size: 28px;
    margin-bottom: 6px;
  }
  .results-sub { font-size: 13px; color: var(--gray); margin-bottom: 28px; }
  .score-display {
    font-family: 'DM Serif Display', serif;
    font-size: 64px;
    color: var(--gold);
    line-height: 1;
    margin-bottom: 4px;
  }
  .score-pts { font-size: 14px; color: var(--gray); margin-bottom: 28px; }
  .stats-grid {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 12px;
    margin-bottom: 28px;
  }
  .stat-box {
    background: rgba(255,255,255,0.04);
    border-radius: 10px;
    padding: 16px 12px;
    text-align: center;
    border: 1px solid rgba(255,255,255,0.06);
  }
  .stat-num { font-size: 24px; font-weight: 600; color: var(--white); }
  .stat-lbl { font-size: 11px; color: var(--gray); margin-top: 3px; }
  .weak-section { margin-bottom: 24px; }
  .weak-title { font-size: 12px; color: var(--gray); text-transform: uppercase; letter-spacing: 0.08em; margin-bottom: 10px; font-weight: 500; }
  .weak-item {
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: 10px 14px;
    background: rgba(176,48,48,0.12);
    border-radius: 8px;
    margin-bottom: 6px;
    font-size: 13px;
    border: 1px solid rgba(176,48,48,0.2);
  }
  .weak-item span:last-child { color: var(--wrong); font-weight: 500; font-size: 12px; }
  .results-btn {
    width: 100%;
    padding: 15px;
    background: var(--blue);
    color: var(--white);
    border: none;
    border-radius: 10px;
    font-size: 15px;
    font-family: 'DM Sans', sans-serif;
    font-weight: 600;
    cursor: pointer;
    transition: background 0.15s;
  }
  .results-btn:hover { background: var(--blue-light); }

  /* ERROR */
  .error-box {
    background: rgba(176,48,48,0.15);
    border: 1px solid rgba(176,48,48,0.3);
    border-radius: 10px;
    padding: 16px;
    font-size: 13px;
    color: #F5A0A0;
    margin-top: 12px;
    display: none;
  }

  /* PERFECT SCORE */
  .perfect-banner {
    background: linear-gradient(135deg, rgba(232,160,32,0.2), rgba(26,95,191,0.2));
    border: 1px solid var(--gold);
    border-radius: 10px;
    padding: 14px 18px;
    text-align: center;
    font-size: 14px;
    color: var(--gold-light);
    margin-bottom: 20px;
    font-weight: 500;
    display: none;
  }
</style>
</head>
<body>

<div class="header">
  <div class="header-left">
    <h1>NURS 3307 Pharm Quiz</h1>
    <p>UTTyler · Exam 1 · AI-powered — fresh questions every time</p>
  </div>
  <div class="score-chip" id="scoreChip">0 / 0</div>
</div>

<!-- SETUP -->
<div id="setupArea" style="width:100%;max-width:700px">
  <div class="topic-wrap">
    <div class="topic-label">Select topics</div>
    <div class="topic-grid" id="topicGrid"></div>
  </div>

  <div class="count-row">
    <span class="count-label">Questions:</span>
    <button class="count-btn active" onclick="setCount(10, this)">10</button>
    <button class="count-btn" onclick="setCount(25, this)">25</button>
    <button class="count-btn" onclick="setCount(50, this)">50</button>
  </div>

  <button class="start-btn" id="startBtn" onclick="startQuiz()">Generate fresh quiz →</button>
</div>

<!-- LOADING -->
<div class="loading-wrap" id="loadingWrap">
  <div class="loading-dots">
    <div class="dot"></div><div class="dot"></div><div class="dot"></div>
  </div>
  <div class="loading-text" id="loadingText">Generating fresh questions...</div>
</div>

<!-- PROGRESS -->
<div class="progress-wrap" id="progressWrap">
  <div class="progress-info">
    <span id="progressLabel">Question 1 of 10</span>
    <span id="progressScore">Score: 0 pts</span>
  </div>
  <div class="progress-track"><div class="progress-fill" id="progressFill" style="width:0%"></div></div>
</div>

<!-- QUESTION CARD -->
<div class="question-card" id="questionCard">
  <div class="q-topic" id="qTopic"></div>
  <div class="q-type-badge" id="qTypeBadge"></div>
  <div class="q-text" id="qText"></div>
  <div id="optionsWrap"></div>
  <div class="explanation" id="explanation"></div>
  <div class="error-box" id="errorBox">⚠ Could not parse question. Tap Next to continue.</div>
</div>

<div class="nav-row">
  <button class="nav-btn btn-next" id="nextBtn" onclick="nextQ()">Next question →</button>
  <button class="nav-btn btn-finish" id="finishBtn" onclick="showResults()">See results</button>
  <button class="nav-btn btn-new" id="newBtn" onclick="resetQuiz()">New quiz</button>
</div>

<!-- RESULTS -->
<div class="results-card" id="resultsCard">
  <div class="results-title">Quiz complete 🎓</div>
  <div class="results-sub" id="resultsSub"></div>
  <div class="score-display" id="scoreDisplay"></div>
  <div class="score-pts" id="scorePts"></div>
  <div class="perfect-banner" id="perfectBanner">🏆 Perfect score! You are ready for the exam!</div>
  <div class="stats-grid">
    <div class="stat-box"><div class="stat-num" id="rCorrect">0</div><div class="stat-lbl">correct</div></div>
    <div class="stat-box"><div class="stat-num" id="rWrong">0</div><div class="stat-lbl">missed</div></div>
    <div class="stat-box"><div class="stat-num" id="rPts">0</div><div class="stat-lbl">points (×2)</div></div>
  </div>
  <div class="weak-section" id="weakSection"></div>
  <button class="results-btn" onclick="resetQuiz()">Start new quiz with fresh questions</button>
</div>

<script>
const TOPICS = [
  "Understanding Prescriptions",
  "Pharmaceutics",
  "Pharmacokinetics",
  "Pharmacodynamics",
  "Safe Dosage & Medication Errors",
  "Med Admin & Abbreviations",
  "Injectable Medications & Insulin",
  "Powdered Medications",
  "IV Therapy & Osmolarity"
];

let selectedTopics = new Set(TOPICS);
let questionCount = 10;
let questions = [];
let current = 0;
let answers = [];
let score = 0;
let topicErrors = {};

// Build topic buttons
const grid = document.getElementById('topicGrid');
const allBtn = document.createElement('button');
allBtn.className = 'topic-btn all-active';
allBtn.textContent = 'All topics';
allBtn.onclick = () => {
  selectedTopics = new Set(TOPICS);
  document.querySelectorAll('.topic-btn:not(:first-child)').forEach(b => b.classList.add('active'));
  allBtn.classList.add('all-active');
};
grid.appendChild(allBtn);

TOPICS.forEach(t => {
  const b = document.createElement('button');
  b.className = 'topic-btn active';
  b.textContent = t;
  b.onclick = () => {
    if (selectedTopics.has(t)) {
      if (selectedTopics.size > 1) { selectedTopics.delete(t); b.classList.remove('active'); allBtn.classList.remove('all-active'); }
    } else {
      selectedTopics.add(t);
      b.classList.add('active');
      if (selectedTopics.size === TOPICS.length) allBtn.classList.add('all-active');
    }
  };
  grid.appendChild(b);
});

function setCount(n, el) {
  questionCount = n;
  document.querySelectorAll('.count-btn').forEach(b => b.classList.remove('active'));
  el.classList.add('active');
}

const SYSTEM_PROMPT = `You are an expert pharmacology nursing professor creating exam questions for NURS 3307 at UT Tyler. Generate questions that match the exact format and difficulty of the real exam.

CRITICAL RULES:
1. Return ONLY valid JSON — no markdown, no backticks, no explanation outside JSON
2. Each question must be genuinely different — vary scenarios, drug names, numbers, clinical contexts
3. Use real clinical scenarios, real drug names, real patient situations
4. Questions should reflect UT Tyler's blueprint emphasis: calculations, clinical judgment, safety
5. Never repeat a question that was already asked in this session
6. Mix question types: multiple choice, select-all-that-apply (mark with type:"SATA"), clinical scenarios
7. For calculations, use different numbers and drugs each time
8. Include exam traps: similar-sounding terms, contraindicated vs indicated, first action questions

Return this exact JSON structure:
{
  "questions": [
    {
      "topic": "topic name",
      "type": "MCQ" or "SATA",
      "question": "question text",
      "options": ["A. option1", "B. option2", "C. option3", "D. option4"],
      "correct": [0] for MCQ (array with one index) or [0,2] for SATA (array with multiple indices),
      "explanation": "detailed explanation of why the answer is correct and why others are wrong"
    }
  ]
}`;

function buildUserPrompt(topics, count, previousQs) {
  const topicList = Array.from(topics).join(', ');
  const prevList = previousQs.length > 0 ? `\n\nDO NOT repeat these questions already asked:\n${previousQs.slice(-15).join('\n')}` : '';
  
  return `Generate exactly ${count} unique pharmacology exam questions covering these topics: ${topicList}.

Topic distribution guidelines:
- Pharmacokinetics: include half-life, ADME, onset/peak/duration, trough/peak levels
- Pharmacodynamics: therapeutic effects, ADRs, agonists vs antagonists
- Pharmaceutics: absorption rate order by drug form
- Safe Dosage: 6 rights, medication errors (all 12 types), prescription components
- Med Admin: military time conversions, metric/household conversions, abbreviations (AC, PC, PRN, STAT, QID, BID, TID, SL, ID)
- Injectable Meds: IM sites (ventrogluteal preferred), injection angles, insulin types, clear before cloudy rule, needle gauge
- Powdered Meds: reconstitution technique, labeling requirements
- IV Therapy: phlebitis vs infiltration vs extravasation (signs and treatment), speed shock vs fluid overload vs allergic reaction, osmolarity (isotonic/hypotonic/hypertonic solutions with specific examples), advantages and complications
- Understanding Prescriptions: generic vs brand, schedule II-V controlled substances

Include a mix of:
- Clinical scenarios with patient presentations
- Select all that apply (SATA) questions — at least 2-3 per quiz
- Calculation questions with different drugs and numbers each time
- Trap questions that test careful reading
- Priority/first action questions${prevList}

Make every question feel like it came from the real UT Tyler exam. Use UT Tyler's professor's exact phrasing patterns.`;
}

let previousQuestions = [];

async function startQuiz() {
  if (selectedTopics.size === 0) return;
  
  document.getElementById('setupArea').style.display = 'none';
  document.getElementById('loadingWrap').style.display = 'block';
  document.getElementById('startBtn').disabled = true;
  
  const loadingMessages = [
    "Generating fresh questions...",
    "Building clinical scenarios...",
    "Mixing up question types...",
    "Almost ready..."
  ];
  let msgIdx = 0;
  const msgInterval = setInterval(() => {
    msgIdx = (msgIdx + 1) % loadingMessages.length;
    document.getElementById('loadingText').textContent = loadingMessages[msgIdx];
  }, 1500);

  try {
    const response = await fetch("https://api.anthropic.com/v1/messages", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        model: "claude-sonnet-4-20250514",
        max_tokens: 1000,
        system: SYSTEM_PROMPT,
        messages: [{ role: "user", content: buildUserPrompt(selectedTopics, questionCount, previousQuestions) }]
      })
    });

    clearInterval(msgInterval);
    const data = await response.json();
    const raw = data.content.map(i => i.text || "").join("");
    
    // Clean and parse JSON
    const cleaned = raw.replace(/```json|```/g, '').trim();
    const parsed = JSON.parse(cleaned);
    questions = parsed.questions.slice(0, questionCount);
    
    // Store questions to avoid repeats
    previousQuestions.push(...questions.map(q => q.question.substring(0, 80)));
    
    answers = new Array(questions.length).fill(null);
    current = 0;
    score = 0;
    topicErrors = {};

    document.getElementById('loadingWrap').style.display = 'none';
    document.getElementById('progressWrap').style.display = 'block';
    document.getElementById('questionCard').style.display = 'block';
    
    renderQuestion();
  } catch(err) {
    clearInterval(msgInterval);
    document.getElementById('loadingText').textContent = '⚠ Error generating questions. Please try again.';
    document.getElementById('startBtn').disabled = false;
    setTimeout(() => {
      document.getElementById('loadingWrap').style.display = 'none';
      document.getElementById('setupArea').style.display = 'block';
    }, 2000);
  }
}

function renderQuestion() {
  const q = questions[current];
  const total = questions.length;
  
  // Progress
  document.getElementById('progressLabel').textContent = `Question ${current+1} of ${total}`;
  document.getElementById('progressScore').textContent = `Score: ${score*2} pts`;
  document.getElementById('progressFill').style.width = `${((current)/total)*100}%`;
  document.getElementById('scoreChip').textContent = `${score*2} / ${total*2}`;
  
  // Question
  document.getElementById('qTopic').textContent = q.topic;
  document.getElementById('qTypeBadge').textContent = q.type === 'SATA' ? 'Select all that apply' : 'Multiple choice';
  document.getElementById('qText').textContent = q.question;
  document.getElementById('explanation').className = 'explanation';
  document.getElementById('explanation').innerHTML = '';
  document.getElementById('errorBox').style.display = 'none';
  
  // Options
  const wrap = document.getElementById('optionsWrap');
  wrap.innerHTML = '';
  
  const answered = answers[current];
  
  if (q.type === 'SATA') {
    // SATA — checkboxes
    const checkState = answered || new Array(q.options.length).fill(false);
    const submitted = answered !== null;
    
    q.options.forEach((opt, i) => {
      const label = document.createElement('label');
      label.style.cssText = `display:flex;align-items:flex-start;gap:12px;padding:12px 16px;margin-bottom:10px;border:1px solid rgba(255,255,255,0.1);border-radius:10px;background:rgba(255,255,255,0.03);cursor:${submitted?'default':'pointer'};transition:all 0.15s;`;
      
      const cb = document.createElement('input');
      cb.type = 'checkbox';
      cb.checked = checkState[i];
      cb.disabled = submitted;
      cb.style.cssText = 'margin-top:2px;width:16px;height:16px;flex-shrink:0;accent-color:#2E7FE8;cursor:pointer;';
      
      const span = document.createElement('span');
      span.textContent = opt;
      span.style.cssText = 'font-size:14px;line-height:1.5;color:#F7F9FC;';
      
      if (submitted) {
        const isCorrect = q.correct.includes(i);
        const wasChecked = checkState[i];
        if (isCorrect && wasChecked) { label.style.background='#E6F5EE'; label.style.borderColor='#1D8A5E'; span.style.color='#1D8A5E'; }
        else if (isCorrect && !wasChecked) { label.style.background='#E6EEFA'; label.style.borderColor='#1A5FBF'; span.style.color='#1A5FBF'; }
        else if (!isCorrect && wasChecked) { label.style.background='#FAEAEA'; label.style.borderColor='#B03030'; span.style.color='#B03030'; }
      } else {
        label.onmouseenter = () => { label.style.borderColor='#2E7FE8'; label.style.background='rgba(30,95,220,0.1)'; };
        label.onmouseleave = () => { label.style.borderColor='rgba(255,255,255,0.1)'; label.style.background='rgba(255,255,255,0.03)'; };
      }
      
      label.appendChild(cb);
      label.appendChild(span);
      wrap.appendChild(label);
    });
    
    if (!submitted) {
      const submitBtn = document.createElement('button');
      submitBtn.textContent = 'Submit answer';
      submitBtn.style.cssText = 'width:100%;padding:13px;background:#1A5FBF;color:white;border:none;border-radius:10px;font-size:14px;font-family:DM Sans,sans-serif;font-weight:600;cursor:pointer;margin-top:6px;';
      submitBtn.onclick = () => {
        const checks = Array.from(wrap.querySelectorAll('input[type=checkbox]')).map(c => c.checked);
        submitSATA(checks);
      };
      wrap.appendChild(submitBtn);
    } else {
      showExplanation(q);
      updateNav();
    }
  } else {
    // MCQ
    q.options.forEach((opt, i) => {
      const btn = document.createElement('button');
      btn.className = 'option';
      btn.textContent = opt;
      
      if (answered !== null) {
        btn.disabled = true;
        if (i === q.correct[0]) btn.classList.add(answered[0] === i ? 'correct' : 'reveal');
        else if (answered[0] === i) btn.classList.add('wrong');
      } else {
        btn.onclick = () => selectMCQ(i);
      }
      wrap.appendChild(btn);
    });
    
    if (answered !== null) {
      showExplanation(q);
      updateNav();
    }
  }
}

function selectMCQ(i) {
  const q = questions[current];
  answers[current] = [i];
  if (i === q.correct[0]) {
    score++;
    topicErrors[q.topic] = (topicErrors[q.topic] || {correct:0, wrong:0});
    topicErrors[q.topic].correct++;
  } else {
    topicErrors[q.topic] = topicErrors[q.topic] || {correct:0, wrong:0};
    topicErrors[q.topic].wrong++;
  }
  renderQuestion();
}

function submitSATA(checks) {
  const q = questions[current];
  answers[current] = checks;
  
  const selectedIndices = checks.map((c,i) => c ? i : -1).filter(i => i >= 0);
  const correctSet = new Set(q.correct);
  const selectedSet = new Set(selectedIndices);
  const isFullyCorrect = q.correct.every(i => selectedSet.has(i)) && selectedIndices.every(i => correctSet.has(i));
  
  if (isFullyCorrect) {
    score++;
    topicErrors[q.topic] = topicErrors[q.topic] || {correct:0, wrong:0};
    topicErrors[q.topic].correct++;
  } else {
    topicErrors[q.topic] = topicErrors[q.topic] || {correct:0, wrong:0};
    topicErrors[q.topic].wrong++;
  }
  renderQuestion();
}

function showExplanation(q) {
  const el = document.getElementById('explanation');
  el.innerHTML = `<strong>Explanation:</strong> ${q.explanation}`;
  el.classList.add('show');
}

function updateNav() {
  const total = questions.length;
  const allAnswered = answers.every(a => a !== null);
  document.getElementById('nextBtn').style.display = (current < total-1) ? 'block' : 'none';
  document.getElementById('finishBtn').style.display = allAnswered ? 'block' : 'none';
}

function nextQ() {
  if (current < questions.length - 1) {
    current++;
    document.getElementById('questionCard').style.animation = 'none';
    setTimeout(() => {
      document.getElementById('questionCard').style.animation = 'fadeUp 0.3s ease';
      renderQuestion();
    }, 10);
    document.getElementById('nextBtn').style.display = 'none';
    document.getElementById('finishBtn').style.display = 'none';
  }
}

function showResults() {
  document.getElementById('questionCard').style.display = 'none';
  document.getElementById('progressWrap').style.display = 'none';
  document.getElementById('nextBtn').style.display = 'none';
  document.getElementById('finishBtn').style.display = 'none';
  
  const total = questions.length;
  const pct = Math.round((score/total)*100);
  const wrong = total - score;
  
  document.getElementById('scoreDisplay').textContent = pct + '%';
  document.getElementById('scorePts').textContent = `${score*2} out of ${total*2} points`;
  document.getElementById('resultsSub').textContent = `${total} questions · ${Array.from(selectedTopics).join(', ')}`;
  document.getElementById('rCorrect').textContent = score;
  document.getElementById('rWrong').textContent = wrong;
  document.getElementById('rPts').textContent = score*2;
  document.getElementById('scoreChip').textContent = `${score*2} / ${total*2}`;
  
  if (pct === 100) {
    document.getElementById('perfectBanner').style.display = 'block';
  }
  
  // Weak topics
  const weakSection = document.getElementById('weakSection');
  const weakTopics = Object.entries(topicErrors)
    .filter(([,v]) => v.wrong > 0)
    .sort((a,b) => b[1].wrong - a[1].wrong);
  
  if (weakTopics.length > 0) {
    weakSection.innerHTML = `<div class="weak-title">Topics to review</div>` +
      weakTopics.map(([t,v]) => `<div class="weak-item"><span>${t}</span><span>${v.wrong} missed</span></div>`).join('');
  } else {
    weakSection.innerHTML = `<div style="padding:12px;background:rgba(29,138,94,0.15);border-radius:8px;font-size:13px;color:#6FCCA0;border:1px solid rgba(29,138,94,0.3)">All topics correct — outstanding! 🎉</div>`;
  }
  
  document.getElementById('resultsCard').style.display = 'block';
  document.getElementById('newBtn').style.display = 'block';
}

function resetQuiz() {
  questions = [];
  current = 0;
  answers = [];
  score = 0;
  topicErrors = {};
  
  document.getElementById('resultsCard').style.display = 'none';
  document.getElementById('questionCard').style.display = 'none';
  document.getElementById('progressWrap').style.display = 'none';
  document.getElementById('nextBtn').style.display = 'none';
  document.getElementById('finishBtn').style.display = 'none';
  document.getElementById('newBtn').style.display = 'none';
  document.getElementById('perfectBanner').style.display = 'none';
  document.getElementById('scoreChip').textContent = '0 / 0';
  document.getElementById('startBtn').disabled = false;
  document.getElementById('setupArea').style.display = 'block';
}
</script>
</body>
</html>
