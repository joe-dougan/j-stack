const LAYERS = ["all", "ops", "think", "plan", "build", "review", "test", "ship", "reflect", "safety"];

const state = {
  catalog: null,
  host: "cursor",
  layer: "all",
  query: "",
  selected: null,
  playbook: "",
};

const $ = (id) => document.getElementById(id);

function isLikelyIOS() {
  const ua = navigator.userAgent || "";
  if (/iPad|iPhone|iPod/.test(ua)) return true;
  return navigator.platform === "MacIntel" && navigator.maxTouchPoints > 1;
}

function canShare() {
  return typeof navigator.share === "function";
}

function initials(role) {
  return role
    .split(/[\s/]+/)
    .filter(Boolean)
    .slice(0, 2)
    .map((w) => w[0].toUpperCase())
    .join("");
}

function slash(id) {
  return state.host === "claude" ? `/j-stack:${id}` : `/${id}`;
}

function dispatchText(job) {
  const id = state.selected?.id || "j-office-hours";
  const cmd = slash(id);
  const body = (job || "").trim();
  return [
    `Load j-stack. Run ${cmd}.`,
    "Call this specialist only; do not load the rest of the team.",
    body ? `\n${body}` : "",
  ].join("\n");
}

function toast(msg) {
  let el = document.querySelector(".toast");
  if (!el) {
    el = document.createElement("div");
    el.className = "toast";
    document.body.appendChild(el);
  }
  el.textContent = msg;
  el.classList.add("on");
  setTimeout(() => el.classList.remove("on"), 1600);
}

function execCopy(text) {
  const ta = document.createElement("textarea");
  ta.value = text;
  ta.setAttribute("readonly", "");
  ta.style.position = "fixed";
  ta.style.top = "0";
  ta.style.left = "0";
  ta.style.opacity = "0";
  document.body.appendChild(ta);
  ta.focus();
  ta.select();
  ta.setSelectionRange(0, text.length);
  let ok = false;
  try {
    ok = document.execCommand("copy");
  } catch {
    ok = false;
  }
  document.body.removeChild(ta);
  return ok;
}

function showCopySheet(text) {
  const sheet = $("copy-sheet");
  const field = $("copy-sheet-text");
  field.value = text;
  sheet.hidden = false;
  field.focus();
  field.select();
}

function hideCopySheet() {
  $("copy-sheet").hidden = true;
}

async function copy(text) {
  if (isLikelyIOS() && canShare()) {
    try {
      await navigator.share({ title: "j-stack dispatch", text });
      toast("Opened share sheet");
      return;
    } catch (err) {
      if (err && err.name === "AbortError") return;
    }
  }
  try {
    await navigator.clipboard.writeText(text);
    toast("Copied dispatch");
    return;
  } catch {
    /* fall through */
  }
  if (execCopy(text)) {
    toast("Copied dispatch");
    return;
  }
  showCopySheet(text);
}

function syncSendLabel() {
  const btn = $("copy-job");
  if (!btn) return;
  btn.textContent = isLikelyIOS() && canShare() ? "Share dispatch" : "Copy dispatch";
}

function allBots() {
  const { skills, subagents } = state.catalog;
  const bots = [
    ...skills.map((s) => ({ ...s, kind: "skill" })),
    ...subagents.map((s) => ({
      ...s,
      kind: "agent",
      role: s.id.replace(/^j-/, "").replace(/-/g, " "),
      layer: "review",
      invoke: s.invoke,
      skip: s.readonly ? "When you need the parent to write files." : "When isolation is not worth the extra call.",
    })),
  ];
  return bots.filter((b) => {
    const q = state.query.toLowerCase();
    const hay = `${b.id} ${b.role} ${b.invoke}`.toLowerCase();
    const layerOk = state.layer === "all" || b.layer === state.layer || (b.kind === "agent" && state.layer === "review");
    return layerOk && (!q || hay.includes(q));
  });
}

function renderLayers() {
  const nav = $("layers");
  nav.innerHTML = "";
  LAYERS.forEach((layer) => {
    const btn = document.createElement("button");
    btn.type = "button";
    btn.textContent = layer;
    btn.className = layer === state.layer ? "on" : "";
    btn.addEventListener("click", () => {
      state.layer = layer;
      render();
    });
    nav.appendChild(btn);
  });
}

function renderList() {
  const list = $("bot-list");
  list.innerHTML = "";
  const bots = allBots();
  $("team-count").textContent = `${bots.length}`;

  let lastKind = "";
  bots.forEach((bot) => {
    if (bot.kind !== lastKind) {
      lastKind = bot.kind;
      const label = document.createElement("div");
      label.className = "section-label";
      label.textContent = bot.kind === "skill" ? "Specialists" : "Subagents";
      list.appendChild(label);
    }
    const btn = document.createElement("button");
    btn.type = "button";
    btn.className = "bot" + (state.selected?.id === bot.id && state.selected?.kind === bot.kind ? " on" : "");
    btn.innerHTML = `
      <span class="avatar">${initials(bot.role)}</span>
      <span>
        <div class="bot-name">${bot.role}</div>
        <div class="bot-role">${bot.id}</div>
      </span>
      <span class="pill">${bot.kind === "agent" ? "isolated" : bot.layer}</span>
    `;
    btn.addEventListener("click", () => select(bot));
    list.appendChild(btn);
  });
}

function renderHero(bot) {
  const hostHint =
    state.host === "claude"
      ? "Claude plugin command"
      : "Cursor / user-skills command";
  const shareLabel = isLikelyIOS() && canShare() ? "Share load prompt" : "Copy load prompt";
  $("hero").innerHTML = `
    <p class="kicker" style="color:var(--dim);font-size:11px;letter-spacing:.16em;text-transform:uppercase;margin:0 0 10px">
      ${bot.kind === "agent" ? "Isolated subagent" : "Specialist"} · ${bot.layer || "review"}
    </p>
    <h1>${bot.role}</h1>
    <p>${bot.invoke}</p>
    <div class="hero-row">
      <code class="cmd" id="cmd">${slash(bot.id)}</code>
      <button class="ghost" type="button" id="copy-cmd">Copy command</button>
      <button class="ghost" type="button" id="copy-prompt">${shareLabel}</button>
    </div>
  `;
  $("copy-cmd").addEventListener("click", () => copy(slash(bot.id)));
  $("copy-prompt").addEventListener("click", () => copy(dispatchText($("job").value)));
  $("compose-to").textContent = `Message ${bot.role} like a teammate`;
  $("compose-host").textContent = hostHint;
  syncSendLabel();
}

function renderSheet(bot) {
  $("sheet").innerHTML = `
    <article class="card">
      <h2>When to call</h2>
      <p>${bot.invoke}</p>
    </article>
    <article class="card">
      <h2>When to skip</h2>
      <p>${bot.skip}</p>
    </article>
    <article class="card playbook" id="playbook">${state.playbook || "Loading playbook…"}</article>
  `;
}

async function select(bot) {
  state.selected = bot;
  state.playbook = "";
  render();
  const kind = bot.kind === "agent" ? "agent" : "skill";
  try {
    const res = await fetch(`/api/${kind}/${bot.id}`);
    const data = await res.json();
    state.playbook = data.markdown || data.error || "";
  } catch (err) {
    state.playbook = String(err);
  }
  renderSheet(bot);
}

function render() {
  if (!state.catalog) return;
  renderLayers();
  renderList();
  if (state.selected) {
    renderHero(state.selected);
    renderSheet(state.selected);
  }
}

async function boot() {
  const catalog = await (await fetch("/api/catalog")).json();
  state.catalog = catalog;
  state.selected = catalog.skills[0];
  if (isLikelyIOS()) {
    $("ios-banner").hidden = false;
  }
  $("copy-sheet-close").addEventListener("click", hideCopySheet);
  $("copy-sheet").addEventListener("click", (e) => {
    if (e.target === $("copy-sheet")) hideCopySheet();
  });
  document.querySelectorAll(".host-switch button").forEach((btn) => {
    btn.addEventListener("click", () => {
      state.host = btn.dataset.host;
      document.querySelectorAll(".host-switch button").forEach((b) => b.classList.toggle("on", b === btn));
      render();
    });
  });
  $("search").addEventListener("input", (e) => {
    state.query = e.target.value;
    renderList();
  });
  $("copy-job").addEventListener("click", () => copy(dispatchText($("job").value)));
  $("job").addEventListener("keydown", (e) => {
    if (e.key === "Enter" && !e.shiftKey) {
      e.preventDefault();
      copy(dispatchText($("job").value));
    }
  });
  syncSendLabel();
  await select(state.selected);
}

boot().catch((err) => {
  $("hero").innerHTML = `<p>Could not load catalog: ${err}</p>`;
});
