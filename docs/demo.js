"use strict";
const $ = selector => document.querySelector(selector);
const url = new URL(location.href);
let lang = url.searchParams.get("lang") === "zh" ? 1 : 0;
const t = pair => pair[lang];
const audio = $("audio");
const seek = $("#seek");
const scenes = [...recordings, ...examples];
let active, takeIndex, promptText, copyTimer;

function node(tag, content, cls) {
  const element = document.createElement(tag);
  if (content != null) element.textContent = content;
  if (cls) element.className = cls;
  return element;
}

function button(name, selected, action) {
  const item = node("button", name);
  item.type = "button";
  item.setAttribute("aria-pressed", selected);
  item.addEventListener("click", action);
  return item;
}

function route() {
  const [id, take] = location.hash.slice(1).split("/");
  active = scenes.find(scene => scene.id === id) || scenes[0];
  takeIndex = active.takes?.[Number(take) - 1] ? Number(take) - 1 : 0;
  render();
}

function select(scene, index = 0) {
  location.hash = scene.id + (index ? "/" + (index + 1) : "");
}

function displaySceneList(list) {
  $("#scenes").replaceChildren(...list.map((scene, i) => {
    const item = button("", scene === active, () => select(scene));
    const label = node("span");
    label.append(node("b", t(scene.title)), node("small", t(scene.cast)));
    item.append(node("span", String(i + 1).padStart(2, "0"), "number"), label);
    return item;
  }));
}

function displayExample(scene) {
  const take = scene.takes[takeIndex];
  const takes = $("#takes");
  takes.setAttribute("aria-label", t(["Direction", "表演指令"]));
  takes.replaceChildren(...scene.takes.map((item, i) =>
    button(t(item.title), takeIndex === i, () => select(scene, i))
  ));
  $("#note").textContent = t(scene.setting);
  const cast = [...new Set(scene.lines.map(([name]) => name[0]))];
  const prompt = [t(scene.setting)];
  const lines = scene.lines.map(([name, words], i) => {
    const line = node("div", null, "line speaker-" + cast.indexOf(name[0]));
    const cue = t(take.cues[i]);
    const quote = "“" + t(words) + "”";
    line.append(node("b", t(name)), node("span", cue), node("strong", quote));
    prompt.push(cue + (lang ? "" : " ") + quote);
    return line;
  });
  $("#script").replaceChildren(...lines);
  promptText = prompt.join("\n");
  if (audio.hasAttribute("src")) {
    audio.pause();
    audio.removeAttribute("src");
    audio.load();
  }
}

function displayRecording(scene) {
  $("#note").textContent = t(scene.note);
  promptText = scene.prompt;
  const original = node("div", scene.prompt, "original");
  original.lang = scene.language;
  $("#script").replaceChildren(node("h3", t(["Original prompt", "原始提示词"])), original);
  $("#file").href = scene.audio;
  if (audio.getAttribute("src") !== scene.audio) {
    audio.pause();
    audio.src = scene.audio;
    seek.value = 0;
    $("#end").textContent = time(scene.duration);
    $("#now").textContent = "0:00";
    drawWave(scene.peaks);
  }
  seek.setAttribute("aria-label", t(["Seek", "调整播放进度"]));
  setPlayLabel();
}

function render() {
  const listening = Boolean(active.audio);
  const focused = document.activeElement;
  const focusTake = $("#takes").contains(focused);
  const focusScene = $("#scenes").contains(focused);
  document.documentElement.lang = lang ? "zh-Hans" : "en";
  document.title = t(active.title) + " · LycheeAudio";
  document.querySelectorAll("[data-t]").forEach(el => el.textContent = t(el.dataset.t.split("|")));
  $("#language").textContent = t(["简体中文", "English"]);
  $("#language").lang = lang ? "en" : "zh-Hans";
  $("#architecture").href = "https://github.com/LycheeAILab/LycheeAudio/blob/main/ARCHITECTURE" + (lang ? ".zh-CN" : "") + ".md";
  $(".switcher").hidden = !recordings.length;
  $("#sound").setAttribute("aria-pressed", listening);
  $("#text").setAttribute("aria-pressed", !listening);
  $("#collection").textContent = listening ? t(["Recordings", "录音样例"]) : t(["Prompt examples", "提示词示例"]);
  $("#title").textContent = t(active.title);
  $("#takes").hidden = listening;
  $("#player").hidden = $("#file").hidden = !listening;
  $("#open").hidden = listening;
  $("#error").hidden = true;
  displaySceneList(listening ? recordings : examples);
  if (listening) displayRecording(active);
  else displayExample(active);
  clearTimeout(copyTimer);
  resetCopy();
  if (focusTake) $('#takes [aria-pressed="true"]')?.focus({preventScroll: true});
  if (focusScene) $('#scenes [aria-pressed="true"]')?.focus({preventScroll: true});
}

$("#language").onclick = () => {
  lang = 1 - lang;
  const next = new URL(location.href);
  next.searchParams.set("lang", lang ? "zh" : "en");
  history.replaceState(null, "", next);
  render();
};
$("#sound").onclick = () => select(recordings[0]);
$("#text").onclick = () => select(examples[0]);

function resetCopy() {
  $("#copyButton use").setAttribute("href", "#copy");
  $("#copyButton span").textContent = t(["Copy prompt", "复制提示词"]);
  $("#hint").textContent = active.audio ? t(["The prompt is shown in its original language.", "本页保留了生成音频时使用的提示词原文。"]) :
    t(["Switch takes to change the delivery. Copy a prompt into the online studio to try it.", "切换演法，对比每句的表演指令。将提示词复制到在线工作台即可试用。"]);
}

$("#copyButton").onclick = async () => {
  clearTimeout(copyTimer);
  try {
    await navigator.clipboard.writeText(promptText);
    $("#copyButton use").setAttribute("href", "#check");
    $("#copyButton span").textContent = t(["Copied", "已复制"]);
    $("#hint").textContent = t(["Full prompt copied.", "已复制完整提示词。"]);
    copyTimer = setTimeout(resetCopy, 2400);
  } catch {
    const box = node("textarea", promptText);
    box.readOnly = true;
    box.setAttribute("aria-label", t(["Select and copy the prompt", "请选择并复制提示词"]));
    $("#hint").replaceChildren(box);
    box.select();
  }
};

function drawWave(peaks) {
  const wave = $("#waveform");
  const d = peaks.map((peak, i) => {
    const h = 2 + 22 * Math.min(1, peak);
    return "M" + ((i + .5) * 600 / peaks.length) + " " + (25 - h) + "v" + 2 * h;
  }).join("");
  const bars = document.createElementNS("http://www.w3.org/2000/svg", "path");
  bars.setAttribute("d", d);
  bars.setAttribute("stroke-width", 350 / peaks.length);
  wave.replaceChildren(bars, bars.cloneNode());
  wave.style.setProperty("--played", "0%");
}

function time(seconds) {
  return Math.floor(seconds / 60) + ":" + String(Math.floor(seconds % 60)).padStart(2, "0");
}

function setPlayLabel() {
  $("#play use").setAttribute("href", audio.paused ? "#triangle" : "#pause");
  $("#play").setAttribute("aria-label", audio.paused ? t(["Play", "播放"]) : t(["Pause", "暂停"]));
}

function syncTime() {
  if (!Number.isFinite(audio.duration) || audio.duration <= 0) return;
  seek.value = audio.currentTime / audio.duration * 100;
  $("#now").textContent = time(audio.currentTime);
  $("#end").textContent = time(audio.duration);
  $("#waveform").style.setProperty("--played", seek.value + "%");
  seek.setAttribute("aria-valuetext", time(audio.currentTime) + " / " + time(audio.duration));
}

function playbackError() {
  if (!active.audio) return;
  $("#error").hidden = false;
  $("#error").textContent = t(["Cannot play this recording here. Open the audio file below.", "当前无法播放，请打开下方的原始音频。"]);
}

$("#play").onclick = async () => {
  if (!audio.paused) return audio.pause();
  $("#error").hidden = true;
  try { await audio.play(); }
  catch (err) { if (err.name !== "AbortError") playbackError(); }
};
seek.oninput = () => {
  if (Number.isFinite(audio.duration)) audio.currentTime = audio.duration * seek.value / 100;
};
audio.onpause = audio.onplay = audio.onended = setPlayLabel;
audio.onloadedmetadata = audio.ontimeupdate = syncTime;
audio.onerror = playbackError;
window.addEventListener("hashchange", route);
window.addEventListener("pagehide", () => audio.pause());
route();
