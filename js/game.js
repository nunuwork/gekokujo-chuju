// ===== 設定 =====
const CLEAR_COUNT = 10; // 何問正解でランクアップするか
const HINTS_PER_RANK = 3; // 身分ごとに使えるヒントの回数

// 身分（ランク）。levels = 出題レベル
const RANKS = [
  { name: "農民",     dev: 50, levels: [1],    msg: "田畑を耕す日々。学問で身を立て、乱世に名をあげよ！" },
  { name: "足軽",     dev: 51, levels: [1],    msg: "槍を手に取り、ついに武士の世界へ足をふみ入れた！" },
  { name: "足軽組頭", dev: 52, levels: [1, 2], msg: "足軽たちをたばねる組頭に出世！家臣も持つようになった。" },
  { name: "馬廻",     dev: 53, levels: [2],    msg: "主君の馬のそばを守る、えりすぐりの武士に選ばれた！" },
  { name: "侍大将",   dev: 55, levels: [2],    msg: "一軍をひきいる侍大将となった！" },
  { name: "部将",     dev: 57, levels: [3],    msg: "いくつもの軍をまとめる部将に出世した！" },
  { name: "城主",     dev: 59, levels: [3],    msg: "ついに一城の主となった！" },
  { name: "国持大名", dev: 61, levels: [4],    msg: "一国を治める大名となった！あとは天下統一のみ！" },
];
const GOAL = { name: "天下人", dev: 63 };

const BETRAYAL_FROM = 2;     // 謀反が起きはじめる身分（足軽組頭）
const BETRAYAL_RATE = 0.12;  // 謀反の起きる確率
const HEIR_FROM = 3;         // 後継が生まれうる身分（馬廻）
const HEIR_RATE = 0.10;      // 正解後に後継が生まれる確率
const HEIR_SURE = 6;         // この身分に上がるまでに生まれていなければ必ず生まれる（城主）
const HEIR_LIVES = 3;        // 後継によるやり直し回数

const TRAITORS = ["明智光秀", "松永久秀", "荒木村重", "陶晴賢", "小早川秀秋", "斎藤道三"];
const HEIR_NAMES = ["竹千代", "吉法師", "梵天丸", "日吉丸", "虎千代", "国千代"];
const LEVEL_DEV = { 1: "50〜52", 2: "53〜56", 3: "57〜60", 4: "61〜63" };

// ===== 状態 =====
let S = null;
const pools = {};

function newState() {
  return {
    stage: 0,
    progress: 0,
    heirName: null,
    lives: 0,
    current: null,
    betrayal: null,     // 謀反中なら家臣名
    lastBetrayal: false,
    mistakes: [],
    totalCorrect: 0,
    answered: false,
    hintsLeft: HINTS_PER_RANK,
    hintUsed: false,
  };
}

// ===== ユーティリティ =====
const $ = (id) => document.getElementById(id);
function shuffle(arr) {
  const a = arr.slice();
  for (let i = a.length - 1; i > 0; i--) {
    const j = Math.floor(Math.random() * (i + 1));
    [a[i], a[j]] = [a[j], a[i]];
  }
  return a;
}
function pick(arr) { return arr[Math.floor(Math.random() * arr.length)]; }

function drawQuestion(level) {
  if (!pools[level] || pools[level].length === 0) {
    pools[level] = shuffle(QUESTIONS.filter((q) => q.l === level));
  }
  return pools[level].pop();
}

// ===== 音声（ブラウザの読み上げ機能を使用） =====
function soundOn() {
  try { return localStorage.getItem("gekokujo-sound") !== "off"; } catch (e) { return true; }
}
function renderSoundBtn() {
  const b = $("sound-btn");
  if (!b) return;
  const on = soundOn();
  b.textContent = on ? "🔊 音声オン" : "🔇 音声オフ";
  b.setAttribute("aria-pressed", String(on));
}
function toggleSound() {
  const next = soundOn() ? "off" : "on";
  try { localStorage.setItem("gekokujo-sound", next); } catch (e) { /* 保存できない環境では無視 */ }
  renderSoundBtn();
  if (next === "on") speak("おんせい、オン", true); // 音が出るか確かめられるように
}
// 男性の声があれば優先して使う
const VOICE_ORDER = ["Hattori", "Otoya", "Ichiro", "Keita", "Kyoko", "O-Ren", "Haruka", "Ayumi", "Nanami"];
function pickVoice() {
  const voices = window.speechSynthesis.getVoices().filter((v) => v.lang && v.lang.replace("_", "-").startsWith("ja"));
  for (const name of VOICE_ORDER) {
    const v = voices.find((x) => x.name.includes(name));
    if (v) return v;
  }
  return voices[0] || null;
}
let lastUtterance = null; // 再生中に消されないよう保持しておく
function speak(text, force) {
  if ((!force && !soundOn()) || !("speechSynthesis" in window)) return;
  const synth = window.speechSynthesis;
  const u = new SpeechSynthesisUtterance(text);
  u.lang = "ja-JP";
  const v = pickVoice();
  if (v) u.voice = v;
  u.pitch = 0.6; // 低めの声で武将らしく
  u.rate = 0.85; // ゆっくり
  u.volume = 1;
  lastUtterance = u;
  if (synth.speaking || synth.pending) synth.cancel();
  synth.resume(); // 一時停止状態で止まっているブラウザ対策
  synth.speak(u);
}
// スマホでは最初の操作のときに読み上げを準備しておく必要がある
let speechUnlocked = false;
function unlockSpeech() {
  if (speechUnlocked || !("speechSynthesis" in window)) return;
  speechUnlocked = true;
  const u = new SpeechSynthesisUtterance(" ");
  u.volume = 0;
  window.speechSynthesis.speak(u);
}

function show(screenId) {
  document.querySelectorAll(".screen").forEach((el) => el.classList.add("hidden"));
  $(screenId).classList.remove("hidden");
}

function loadBest() {
  try { return parseInt(localStorage.getItem("gekokujo-best") || "-1", 10); } catch (e) { return -1; }
}
function saveBest(stage) {
  try { if (stage > loadBest()) localStorage.setItem("gekokujo-best", String(stage)); } catch (e) { /* 保存できない環境では無視 */ }
}
function rankNameOf(stage) { return stage >= RANKS.length ? GOAL.name : RANKS[stage].name; }

// ===== 画面描画 =====
const rankImg = (stage) => `img/rank${stage}.svg`;

function renderStatus() {
  const r = RANKS[S.stage];
  $("rank-img").src = rankImg(S.stage);
  $("rank-img").alt = `${r.name}のイラスト`;
  $("rank-name").textContent = r.name;
  $("rank-dev").textContent = `目安偏差値 ${r.dev}`;
  const next = S.stage + 1 < RANKS.length ? RANKS[S.stage + 1].name : "天下統一";
  $("next-rank").textContent = `次は「${next}」`;
  const pips = $("pips");
  pips.innerHTML = "";
  for (let i = 0; i < CLEAR_COUNT; i++) {
    const p = document.createElement("span");
    p.className = "pip" + (i < S.progress ? " on" : "");
    pips.appendChild(p);
  }
  $("heir").textContent = S.heirName
    ? `後継：${S.heirName}（やり直し 残り${S.lives}回）`
    : "後継：まだいない（まちがえると討ち死に）";
  $("heir").classList.toggle("has-heir", !!S.heirName);
  // 身分の道のり
  const road = $("road");
  road.innerHTML = "";
  [...RANKS.map((x) => x.name), "天下統一"].forEach((n, i) => {
    const s = document.createElement("span");
    s.textContent = n;
    s.className = i < S.stage ? "done" : i === S.stage ? "now" : "";
    road.appendChild(s);
  });
}

function askQuestion(level) {
  const q = drawQuestion(level);
  S.current = q;
  S.answered = false;
  $("q-meta").textContent = `【${q.c}】 難易度：目安偏差値${LEVEL_DEV[q.l]}`;
  $("q-text").textContent = q.q;
  $("banner").className = S.betrayal ? "banner betrayal" : "banner hidden";
  $("banner").textContent = S.betrayal ? `謀反！ ${S.betrayal} を討て！（むずかしい問題）` : "";
  const box = $("choices");
  box.innerHTML = "";
  shuffle([q.a, ...q.d]).forEach((text, i) => {
    const b = document.createElement("button");
    b.className = "choice";
    b.innerHTML = `<span class="num">${i + 1}</span>`;
    b.appendChild(document.createTextNode(text));
    b.addEventListener("click", () => answer(b, text));
    box.appendChild(b);
  });
  $("feedback").className = "feedback hidden";
  $("next-btn").classList.add("hidden");
  S.hintUsed = false;
  renderHint();
  renderStatus();
  show("play");
}

function renderHint() {
  const b = $("hint-btn");
  b.textContent = `ヒント（のこり${S.hintsLeft}回）`;
  b.disabled = S.answered || S.hintUsed || S.hintsLeft <= 0;
}

// ヒント：まちがいの選択肢を2つ消す
function useHint() {
  if (S.answered || S.hintUsed || S.hintsLeft <= 0) return;
  S.hintUsed = true;
  S.hintsLeft--;
  const wrong = shuffle([...document.querySelectorAll(".choice")].filter((b) => b.textContent.slice(1) !== S.current.a));
  wrong.slice(0, 2).forEach((b) => { b.disabled = true; b.classList.add("eliminated"); });
  renderHint();
}

function nextTurn() {
  const r = RANKS[S.stage];
  if (S.stage >= BETRAYAL_FROM && !S.lastBetrayal && Math.random() < BETRAYAL_RATE) {
    S.betrayal = pick(TRAITORS);
    S.lastBetrayal = true;
    const level = Math.min(Math.max(...r.levels) + 1, 4);
    showEvent("謀反", `家臣・${S.betrayal} が裏切った！`,
      "むずかしい問題に正解して謀反をしずめよ！\nまちがえると討ち死に（後継がいればやり直し）。",
      "迎え撃つ！", () => askQuestion(level), "betrayal", "img/betrayal.svg");
    return;
  }
  S.lastBetrayal = false;
  S.betrayal = null;
  askQuestion(pick(r.levels));
}

function answer(btn, text) {
  if (S.answered) return;
  S.answered = true;
  const q = S.current;
  const ok = text === q.a;
  document.querySelectorAll(".choice").forEach((b) => {
    b.disabled = true;
    if (b.textContent.slice(1) === q.a) b.classList.add("correct");
  });
  if (!ok) btn.classList.add("wrong");
  renderHint();

  const fb = $("feedback");
  let head;
  if (ok) {
    S.progress++;
    S.totalCorrect++;
    head = S.betrayal ? `見事！ ${S.betrayal} の謀反をしずめた！` : "正解！";
    fb.className = "feedback ok";
  } else {
    S.mistakes.push(q);
    speak("むねんじゃ");
    head = `ざんねん… 正解は「${q.a}」`;
    fb.className = "feedback ng";
  }
  fb.innerHTML = "";
  const h = document.createElement("strong");
  h.textContent = head;
  const e = document.createElement("p");
  e.textContent = q.e;
  fb.append(h, e);
  renderStatus();

  const next = $("next-btn");
  next.classList.remove("hidden");
  next.textContent = "次へ";
  next.onclick = () => (ok ? afterCorrect() : afterWrong());
  next.focus();
}

function afterCorrect() {
  S.betrayal = null;
  if (S.progress >= CLEAR_COUNT) return promote();
  if (!S.heirName && S.stage >= HEIR_FROM && Math.random() < HEIR_RATE) return heirBorn(nextTurn);
  nextTurn();
}

function afterWrong() {
  const traitor = S.betrayal;
  S.betrayal = null;
  if (S.lives > 0) {
    S.lives--;
    const why = traitor ? `${traitor} の謀反にやぶれ、討ち死に…。` : "戦に敗れ、討ち死に…。";
    showEvent("家督相続", why,
      `しかし後継の${S.heirName}が家督を継いだ！\n身分と手がらはそのまま。やり直し 残り${S.lives}回。`,
      "再起する！", nextTurn, "heir", "img/heir.svg");
    return;
  }
  gameOver(traitor);
}

function promote() {
  S.stage++;
  S.progress = 0;
  S.hintsLeft = HINTS_PER_RANK;
  saveBest(S.stage);
  if (S.stage >= RANKS.length) return gameClear();
  const r = RANKS[S.stage];
  showEvent("出世", `「${r.name}」に出世！`, `${r.msg}\n問題のレベル：目安偏差値${r.dev}`, "進む", () => {
    if (!S.heirName && S.stage >= HEIR_SURE) return heirBorn(nextTurn);
    nextTurn();
  }, "promote", rankImg(S.stage));
}

function heirBorn(then) {
  S.heirName = pick(HEIR_NAMES);
  S.lives = HEIR_LIVES;
  showEvent("慶事", `後継の「${S.heirName}」が生まれた！`,
    `これからは、まちがえても${HEIR_LIVES}回までやり直せる。`, "めでたい！", then, "heir", "img/heir.svg");
}

function showEvent(tag, title, body, btnText, then, kind, img) {
  $("ev-img").src = img || "img/rank0.svg";
  $("ev-img").alt = title;
  $("ev-tag").textContent = tag;
  $("ev-title").textContent = title;
  $("ev-body").textContent = body;
  $("event").className = `screen event ${kind || ""}`;
  const b = $("ev-btn");
  b.textContent = btnText;
  b.onclick = then;
  show("event");
  b.focus();
}

function renderReview(listId) {
  const ul = $(listId);
  ul.innerHTML = "";
  if (S.mistakes.length === 0) {
    const li = document.createElement("li");
    li.textContent = "まちがえた問題はありません。見事！";
    ul.appendChild(li);
    return;
  }
  S.mistakes.forEach((q) => {
    const li = document.createElement("li");
    const qq = document.createElement("div");
    qq.textContent = `【${q.c}】${q.q}`;
    const aa = document.createElement("div");
    aa.className = "ans";
    aa.textContent = `答え：${q.a}　${q.e}`;
    li.append(qq, aa);
    ul.appendChild(li);
  });
}

function gameOver(traitor) {
  saveBest(S.stage);
  $("over-img").src = traitor ? "img/betrayal.svg" : rankImg(S.stage);
  $("over-title").textContent = traitor ? `${traitor} の謀反により討ち死に…` : "討ち死に…";
  $("over-body").textContent = `最終身分：${RANKS[S.stage].name}（目安偏差値${RANKS[S.stage].dev}）／正解数 ${S.totalCorrect}問`;
  renderReview("over-review");
  show("over");
}

function gameClear() {
  $("clear-body").textContent = `農民から身を起こし、ついに天下統一！（目安偏差値${GOAL.dev}）\n正解数 ${S.totalCorrect}問／まちがい ${S.mistakes.length}問`;
  renderReview("clear-review");
  show("clear");
}

function startGame() {
  unlockSpeech();
  S = newState();
  Object.keys(pools).forEach((k) => delete pools[k]);
  showEvent("出陣", "農民からの出発", RANKS[0].msg + `\n${CLEAR_COUNT}問正解するごとに身分が上がる。`, "はじめる", nextTurn, "promote", rankImg(0));
}

function renderTitle() {
  const best = loadBest();
  $("best").textContent = best >= 0 ? `これまでの最高：${rankNameOf(best)}` : "";
  show("title");
}

// ===== 起動 =====
document.addEventListener("DOMContentLoaded", () => {
  $("start-btn").addEventListener("click", startGame);
  $("hint-btn").addEventListener("click", useHint);
  $("sound-btn").addEventListener("click", toggleSound);
  renderSoundBtn();
  if ("speechSynthesis" in window) {
    window.speechSynthesis.getVoices(); // 声の一覧を先に読み込んでおく
    window.speechSynthesis.addEventListener?.("voiceschanged", () => window.speechSynthesis.getVoices());
  }
  document.querySelectorAll(".restart").forEach((b) => b.addEventListener("click", startGame));
  document.querySelectorAll(".to-title").forEach((b) => b.addEventListener("click", renderTitle));
  // キーボード操作：1〜4で解答、Enterで次へ
  document.addEventListener("keydown", (ev) => {
    if ($("play").classList.contains("hidden")) return;
    if (!S.answered && (ev.key === "h" || ev.key === "H")) useHint();
    if (!S.answered && ["1", "2", "3", "4"].includes(ev.key)) {
      const b = document.querySelectorAll(".choice")[Number(ev.key) - 1];
      if (b) b.click();
    }
  });
  renderTitle();
});
