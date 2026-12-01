import os
from flask import Flask, Response

app = Flask(__name__)

HTML_APP = r"""<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no" />
  <title>Geometry Dash Update — Excelsos Studios Games</title>
  <style>
    * {
      box-sizing: border-box;
      user-select: none;
      -webkit-tap-highlight-color: transparent;
    }

    html, body {
      margin: 0;
      padding: 0;
      width: 100%;
      height: 100%;
      overflow: hidden;
      background: #04143c;
      color: #ffffff;
      font-family: "Trebuchet MS", "Segoe UI", system-ui, sans-serif;
    }

    #wrap {
      position: relative;
      width: 100vw;
      height: 100vh;
      overflow: hidden;
    }

    canvas#c {
      display: block;
      width: 100%;
      height: 100%;
      touch-action: none;
    }

    .btn {
      background: linear-gradient(180deg, #1e56d6 0%, #0b2669 100%);
      border: 2px solid #ffffff;
      color: #ffffff;
      border-radius: 10px;
      padding: 7px 12px;
      font-size: 11px;
      font-weight: 900;
      text-transform: uppercase;
      cursor: pointer;
    }

    .btn-green {
      background: linear-gradient(180deg, #8df83c 0%, #4ec914 100%);
      color: #072102;
      border: 2px solid #ffffff;
      font-weight: 950;
    }

    .btn-gold {
      background: linear-gradient(180deg, #ffe082 0%, #f59e0b 100%);
      color: #1f1400;
      border: 2px solid #ffffff;
      font-weight: 950;
    }

    #menu {
      position: absolute;
      inset: 0;
      z-index: 10;
      display: flex;
      flex-direction: column;
      justify-content: space-between;
      align-items: center;
      padding: 16px;
      background: radial-gradient(circle at 50% 35%, rgba(26, 114, 255, 0.22), rgba(3, 12, 36, 0.82));
    }

    #menu.hide {
      display: none;
    }

    .title {
      margin: 0;
      font-size: clamp(32px, 7vw, 62px);
      font-weight: 950;
      text-transform: uppercase;
      letter-spacing: 2px;
      text-shadow: 0 5px 0 #041130;
    }

    .sub {
      margin-top: 6px;
      font-size: 12px;
      font-weight: 800;
      color: #ffd166;
    }

    .lv-grid {
      width: 100%;
      max-width: 920px;
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(210px, 1fr));
      gap: 10px;
      max-height: 56vh;
      overflow-y: auto;
      padding: 4px;
    }

    .card {
      background: rgba(7, 22, 62, 0.92);
      border: 2px solid rgba(255, 255, 255, 0.35);
      border-radius: 16px;
      padding: 12px;
      display: flex;
      flex-direction: column;
      gap: 6px;
    }

    .card.demon {
      border-color: #fb7185;
      background: rgba(66, 10, 28, 0.92);
    }

    #hud {
      position: absolute;
      top: 0;
      left: 0;
      right: 0;
      z-index: 12;
      display: none;
      align-items: center;
      justify-content: space-between;
      gap: 8px;
      padding: 8px 12px;
      pointer-events: none;
    }

    #hud.show {
      display: flex;
    }

    .hud-left, .hud-right {
      display: flex;
      gap: 6px;
      align-items: center;
      pointer-events: auto;
    }

    .bar {
      flex: 1;
      max-width: 380px;
      height: 16px;
      border-radius: 999px;
      background: rgba(0, 0, 0, 0.5);
      border: 2px solid #ffffff;
      overflow: hidden;
      position: relative;
    }

    #bar-fill {
      width: 0%;
      height: 100%;
      background: linear-gradient(90deg, #6ee824, #22d3ee);
    }

    #bar-txt {
      position: absolute;
      inset: 0;
      display: flex;
      align-items: center;
      justify-content: center;
      font-size: 10px;
      font-weight: 950;
    }

    .pill {
      background: rgba(4, 14, 40, 0.88);
      border: 1.5px solid rgba(255, 255, 255, 0.35);
      border-radius: 8px;
      padding: 5px 8px;
      font-size: 11px;
      font-weight: 900;
    }

    #castle-bar {
      position: absolute;
      bottom: 14px;
      left: 14px;
      right: 14px;
      z-index: 14;
      display: none;
      justify-content: space-between;
      align-items: center;
      pointer-events: none;
    }

    #castle-bar.show {
      display: flex;
    }

    .c-btn {
      width: 60px;
      height: 60px;
      border-radius: 15px;
      background: rgba(5, 16, 46, 0.92);
      border: 2px solid #ffffff;
      color: #ffffff;
      font-size: 18px;
      font-weight: 950;
      pointer-events: auto;
      cursor: pointer;
    }

    #end {
      position: absolute;
      inset: 0;
      z-index: 20;
      display: none;
      align-items: center;
      justify-content: center;
      background: rgba(0, 0, 0, 0.72);
      padding: 16px;
    }

    #end.show {
      display: flex;
    }

    .end-box {
      width: 100%;
      max-width: 340px;
      background: #071845;
      border: 2.5px solid #ffffff;
      border-radius: 18px;
      padding: 18px;
      text-align: center;
    }
  </style>
</head>
<body>
  <div id="wrap">
    <canvas id="c"></canvas>

    <div id="hud">
      <div class="hud-left">
        <button class="btn" id="b-menu">Menú</button>
        <button class="btn" id="b-prac">Práctica: OFF</button>
        <button class="btn" id="b-ck" style="display:none;">+ Check</button>
      </div>
      <div class="bar">
        <div id="bar-fill"></div>
        <div id="bar-txt">0%</div>
      </div>
      <div class="hud-right">
        <span class="pill" id="h-coins">🪙 0/3</span>
        <span class="pill" id="h-att">Intento 1</span>
      </div>
    </div>

    <div id="castle-bar">
      <div style="display:flex; gap:8px; pointer-events:auto;">
        <button class="c-btn" id="m-l">◀</button>
        <button class="c-btn" id="m-r">▶</button>
        <button class="btn btn-gold" id="m-sw" style="height:60px;">Mario / Luigi</button>
      </div>
      <button class="c-btn btn-green" id="m-j" style="width:84px; font-size:13px;">SALTAR</button>
    </div>

    <div id="menu">
      <div style="text-align:center;">
        <h1 class="title">Geometry Dash</h1>
        <div class="sub">Física corregida · Avance continuo · Niveles 3D · 7 Etapas Mario &amp; Luigi + Boss</div>
      </div>

      <div class="lv-grid" id="lv-list"></div>

      <div style="display:flex; gap:10px; flex-wrap:wrap; justify-content:center;">
        <button class="btn btn-gold" id="b-castle">Castillo Mario &amp; Luigi (7 Etapas + Boss)</button>
        <button class="btn" id="b-sound">Audio: ON</button>
      </div>
    </div>

    <div id="end">
      <div class="end-box">
        <h3 id="end-t" style="margin:0 0 6px; font-size:21px;">¡Chocaste!</h3>
        <p id="end-d" style="margin:0 0 14px; font-size:13px; color:#cbd5e1;">0%</p>
        <div style="display:flex; gap:8px; justify-content:center;">
          <button class="btn btn-green" id="b-retry">Reintentar</button>
          <button class="btn" id="b-back">Niveles</button>
        </div>
      </div>
    </div>
  </div>

  <script>
    const canvas = document.getElementById("c");
    const ctx = canvas.getContext("2d");

    function resize() {
      const dpr = Math.min(window.devicePixelRatio || 1, 2);
      canvas.width = Math.floor(window.innerWidth * dpr);
      canvas.height = Math.floor(window.innerHeight * dpr);
      ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    }
    window.addEventListener("resize", resize);
    resize();

    // Sonido simple y limpio
    let audioCtx = null, soundOn = true;
    function beep(f1, f2, dur, type = "square") {
      if (!soundOn) return;
      if (!audioCtx) {
        const AC = window.AudioContext || window.webkitAudioContext;
        if (AC) audioCtx = new AC();
      }
      if (!audioCtx) return;
      if (audioCtx.state === "suspended") audioCtx.resume().catch(() => {});
      const t = audioCtx.currentTime;
      const o = audioCtx.createOscillator();
      const g = audioCtx.createGain();
      o.type = type;
      o.frequency.setValueAtTime(f1, t);
      o.frequency.exponentialRampToValueAtTime(Math.max(30, f2), t + dur);
      g.gain.setValueAtTime(0.08, t);
      g.gain.exponentialRampToValueAtTime(0.001, t + dur);
      o.connect(g); g.connect(audioCtx.destination);
      o.start(t); o.stop(t + dur + 0.01);
    }

    // Física calibrada estilo Geometry Dash:
    // Velocidad horizontal constante, gravedad fuerte y salto seco sin sensación flotante
    const CELL = 46;
    const RUN_SPEED = 450;   // px/seg avance automático
    const GRAVITY = 2850;    // px/seg^2 caída firme
    const JUMP_VEL = -775;   // impulso de salto
    const PAD_VEL = -1020;   // impulso amarillo
    const ORB_VEL = -830;    // impulso en orbe

    function floorY() {
      return window.innerHeight - Math.max(90, Math.floor(window.innerHeight * 0.18));
    }

    function buildLevel(id, name, tema, demon, reqCoins, pattern) {
      const objs = [];
      let x = 620;
      let coinNum = 1;
      for (const p of pattern) {
        if (p === "s") {
          objs.push({ t: "spike", x, row: 0 });
          x += CELL * 4.5;
        } else if (p === "b") {
          objs.push({ t: "block", x, row: 0 });
          objs.push({ t: "spike", x, row: 1 });
          x += CELL * 4.8;
        } else if (p === "step") {
          objs.push({ t: "block", x, row: 0 });
          objs.push({ t: "block", x: x + CELL * 2.2, row: 1 });
          objs.push({ t: "block", x: x + CELL * 4.4, row: 2 });
          x += CELL * 7.2;
        } else if (p === "pad") {
          objs.push({ t: "pad", x, row: 0 });
          objs.push({ t: "spike", x: x + CELL * 2.4, row: 0 });
          x += CELL * 6.0;
        } else if (p === "orb") {
          objs.push({ t: "orb", x, row: 1.4 });
          objs.push({ t: "spike", x: x + CELL * 1.5, row: 0 });
          x += CELL * 5.6;
        } else if (p === "coin" && coinNum <= 3) {
          objs.push({ t: "block", x, row: 0 });
          objs.push({ t: "block", x: x + CELL * 2.2, row: 1.3 });
          objs.push({ t: "coin", id: coinNum++, x: x + CELL * 2.2, row: 2.5, got: false });
          objs.push({ t: "spike", x: x + CELL * 2.2, row: 0 });
          x += CELL * 6.5;
        } else if (p === "ship") {
          objs.push({ t: "p_ship", x, row: 0 });
          objs.push({ t: "block", x: x + CELL * 4.0, row: 0 });
          objs.push({ t: "block", x: x + CELL * 7.5, row: 3.2 });
          objs.push({ t: "p_cube", x: x + CELL * 11.5, row: 0 });
          x += CELL * 14.0;
        } else if (p === "wave") {
          objs.push({ t: "p_wave", x, row: 0 });
          objs.push({ t: "spike", x: x + CELL * 3.8, row: 0 });
          objs.push({ t: "spike", x: x + CELL * 7.2, row: 2.3 });
          objs.push({ t: "p_cube", x: x + CELL * 10.8, row: 0 });
          x += CELL * 13.2;
        } else if (p === "ball") {
          objs.push({ t: "p_ball", x, row: 0 });
          objs.push({ t: "spike", x: x + CELL * 4.2, row: 0 });
          objs.push({ t: "p_cube", x: x + CELL * 8.2, row: 0 });
          x += CELL * 10.6;
        } else {
          x += CELL * 2.5;
        }
      }
      return { id, name, tema, demon, reqCoins, objs, endX: x + 350 };
    }

    const LEVELS = [
      buildLevel(1, "Skyline 3D", "ciudad", false, 0, ["s", "b", "coin", "pad", "orb", "step", "s", "coin", "b", "s", "coin", "step", "s"]),
      buildLevel(2, "Selva Profunda 3D", "selva", false, 0, ["s", "coin", "pad", "ship", "b", "coin", "orb", "step", "s", "coin", "s", "b"]),
      buildLevel(3, "Torres Neón 3D", "ciudad", false, 0, ["s", "orb", "coin", "ball", "pad", "coin", "wave", "step", "s", "coin", "b", "s"]),
      buildLevel(4, "Ruinas Verdes 3D", "selva", false, 0, ["b", "coin", "pad", "ship", "coin", "orb", "ball", "s", "coin", "wave", "step", "s"]),
      buildLevel(5, "Demon I: Torre Roja", "ciudad", true, 3, ["s", "orb", "coin", "wave", "b", "coin", "ball", "pad", "ship", "coin", "step", "s", "b"]),
      buildLevel(6, "Demon II: Selva Oscura", "selva", true, 6, ["b", "coin", "wave", "orb", "coin", "ship", "ball", "pad", "coin", "step", "s", "b", "s"])
    ];

    let state = {
      records: {},
      coinsByLv: {},
      bossWins: 0
    };
    try {
      const raw = localStorage.getItem("gd_clean_v1");
      if (raw) state = { ...state, ...JSON.parse(raw) };
    } catch (_) {}

    function saveState() {
      try { localStorage.setItem("gd_clean_v1", JSON.stringify(state)); } catch (_) {}
    }

    function totalCoins() {
      return Object.values(state.coinsByLv || {}).reduce((acc, arr) => acc + (Array.isArray(arr) ? arr.length : 0), 0);
    }

    let modeScreen = "menu"; // "menu" | "play" | "castle"
    let curLv = null;
    let camX = 0;
    let attempt = 1;
    let practice = false;
    let checkpoint = null;
    let holding = false;

    let player = {
      x: 150,
      y: 0,
      vy: 0,
      sz: 40,
      mode: "cube", // "cube" | "ship" | "wave" | "ball"
      inv: false,
      onGround: false,
      rot: 0,
      dead: false
    };

    // 7 etapas del castillo (1..6 recorrido con pinchos, 7 = Boss)
    let castle = {
      stage: 1,
      luigi: false,
      px: 100,
      py: 0,
      vy: 0,
      onGround: true,
      camX: 0,
      moveL: false,
      moveR: false,
      bossHP: 100,
      shots: [],
      cd: 1.2
    };

    function renderMenu() {
      const list = document.getElementById("lv-list");
      list.innerHTML = "";
      const coins = totalCoins();
      LEVELS.forEach((lv) => {
        const rec = state.records[lv.id] || 0;
        const got = (state.coinsByLv[lv.id] || []).length;
        const locked = lv.reqCoins > coins;
        const el = document.createElement("div");
        el.className = "card" + (lv.demon ? " demon" : "");
        el.innerHTML = `
          <div style="display:flex; justify-content:space-between; font-size:11px; font-weight:900;">
            <span>NV.${lv.id} · ${lv.tema.toUpperCase()}</span>
            <span>${lv.demon ? "DEMON" : "NIVEL"}</span>
          </div>
          <div style="font-size:16px; font-weight:950;">${lv.name}</div>
          <div style="font-size:12px; color:#cbd5e1;">Récord: ${rec}% · 🪙 ${got}/3</div>
          ${locked
            ? `<div style="font-size:12px; color:#fda4af; font-weight:900;">Bloqueado (${lv.reqCoins} 🪙)</div>`
            : `<button class="btn btn-green">Jugar</button>`
          }
        `;
        if (!locked) {
          el.querySelector("button").onclick = () => startLevel(lv.id, true);
        }
        list.appendChild(el);
      });
    }
    renderMenu();

    function showMenu() {
      modeScreen = "menu";
      holding = false;
      document.getElementById("menu").classList.remove("hide");
      document.getElementById("hud").classList.remove("show");
      document.getElementById("castle-bar").classList.remove("show");
      document.getElementById("end").classList.remove("show");
      renderMenu();
    }

    function resetLevelRun() {
      const fy = floorY();
      player.sz = 40;
      player.x = Math.min(160, Math.max(80, Math.floor(window.innerWidth * 0.2)));
      player.mode = "cube";
      player.inv = false;
      player.dead = false;
      player.onGround = false;

      if (practice && checkpoint) {
        camX = checkpoint.camX;
        player.y = checkpoint.y;
        player.vy = checkpoint.vy;
        player.rot = checkpoint.rot;
        player.mode = checkpoint.mode;
        player.inv = checkpoint.inv;
      } else {
        camX = 0;
        player.y = fy - player.sz;
        player.vy = 0;
        player.rot = 0;
      }

      curLv.objs.forEach((o) => { if (o.t === "coin") o.got = false; });
      document.getElementById("h-coins").textContent = `🪙 ${(state.coinsByLv[curLv.id] || []).length}/3`;
      document.getElementById("h-att").textContent = `Intento ${attempt}`;
      document.getElementById("bar-fill").style.width = "0%";
      document.getElementById("bar-txt").textContent = "0%";
    }

    function startLevel(id, resetAtt) {
      const lv = LEVELS.find((x) => x.id === id);
      if (!lv) return;
      curLv = lv;
      if (resetAtt) attempt = 1;
      checkpoint = null;
      modeScreen = "play";
      document.getElementById("menu").classList.add("hide");
      document.getElementById("castle-bar").classList.remove("show");
      document.getElementById("end").classList.remove("show");
      document.getElementById("hud").classList.add("show");
      resetLevelRun();
    }

    function loadCastleStage(num) {
      const fy = floorY();
      castle.stage = num;
      castle.luigi = num % 2 === 0;
      castle.px = 100;
      castle.py = fy - 44;
      castle.vy = 0;
      castle.onGround = true;
      castle.camX = 0;
      castle.bossHP = 100;
      castle.shots = [];
      castle.cd = 1.2;
      document.getElementById("h-coins").textContent = `${castle.luigi ? "LUIGI" : "MARIO"} · ${num}/7`;
      document.getElementById("bar-fill").style.width = `${Math.round((num / 7) * 100)}%`;
      document.getElementById("bar-txt").textContent = num === 7 ? "BOSS FINAL" : `ETAPA ${num}/7`;
    }

    function startCastle() {
      modeScreen = "castle";
      document.getElementById("menu").classList.add("hide");
      document.getElementById("end").classList.remove("show");
      document.getElementById("hud").classList.add("show");
      document.getElementById("castle-bar").classList.add("show");
      loadCastleStage(1);
    }

    function finishRun(win, pct) {
      if (player.dead) return;
      player.dead = true;
      holding = false;
      if (win) {
        beep(523, 1046, 0.22, "triangle");
        state.records[curLv.id] = 100;
        saveState();
        document.getElementById("end-t").textContent = "¡Nivel Completado!";
        document.getElementById("end-d").textContent = `${curLv.name} · 100%`;
      } else {
        beep(180, 45, 0.24, "sawtooth");
        if (!practice && pct > (state.records[curLv.id] || 0)) {
          state.records[curLv.id] = pct;
          saveState();
        }
        document.getElementById("end-t").textContent = "¡Chocaste!";
        document.getElementById("end-d").textContent = `${pct}% · Intento ${attempt}`;
      }
      document.getElementById("end").classList.add("show");
    }

    function doJump(vel) {
      if (!player.onGround && vel === JUMP_VEL) return;
      player.vy = player.inv ? -vel : vel;
      player.onGround = false;
      beep(310, 660, 0.09, "square");
    }

    function onPressDown() {
      if (modeScreen !== "play" || player.dead) return;
      holding = true;
      if (player.mode === "cube") doJump(JUMP_VEL);
      else if (player.mode === "ball" && player.onGround) {
        player.inv = !player.inv;
        player.onGround = false;
        beep(400, 720, 0.09, "triangle");
      }
    }

    function onPressUp() {
      holding = false;
    }

    function updatePlay(dt) {
      const fy = floorY();
      const prevY = player.y;

      // Avance horizontal constante
      camX += RUN_SPEED * dt;
      const worldX = camX + player.x;
      const pct = Math.min(100, Math.max(0, Math.floor(((worldX - 150) / (curLv.endX - 150)) * 100)));
      document.getElementById("bar-fill").style.width = `${pct}%`;
      document.getElementById("bar-txt").textContent = `${pct}%`;

      if (worldX >= curLv.endX) {
        finishRun(true, 100);
        return;
      }

      if (player.mode === "wave") {
        player.vy = (holding ? -RUN_SPEED * 0.95 : RUN_SPEED * 0.95) * (player.inv ? -1 : 1);
        player.y += player.vy * dt;
        player.y = Math.max(12, Math.min(fy - player.sz, player.y));
        player.rot = (player.vy / RUN_SPEED) * 0.65;
      } else if (player.mode === "ship") {
        const dir = player.inv ? -1 : 1;
        player.vy += (holding ? -1950 * dir : 1650 * dir) * dt;
        player.vy = Math.max(-460, Math.min(460, player.vy));
        player.y += player.vy * dt;
        if (player.y < 12) { player.y = 12; player.vy = 0; }
        if (player.y + player.sz >= fy) { player.y = fy - player.sz; player.vy = 0; }
        player.rot = (player.vy / 460) * 0.42;
      } else if (player.mode === "ball") {
        player.vy += (player.inv ? -GRAVITY : GRAVITY) * dt;
        player.y += player.vy * dt;
        player.onGround = false;
        if (!player.inv && player.y + player.sz >= fy) {
          player.y = fy - player.sz; player.vy = 0; player.onGround = true;
        } else if (player.inv && player.y <= 16) {
          player.y = 16; player.vy = 0; player.onGround = true;
        }
        player.rot += (player.inv ? -10 : 10) * dt;
      } else {
        // Cubo con gravedad firme y salto limpio
        player.vy += (player.inv ? -GRAVITY : GRAVITY) * dt;
        player.y += player.vy * dt;
        player.onGround = false;

        if (!player.inv && player.y + player.sz >= fy) {
          player.y = fy - player.sz;
          player.vy = 0;
          player.onGround = true;
        } else if (player.inv && player.y <= 16) {
          player.y = 16;
          player.vy = 0;
          player.onGround = true;
        }

        if (!player.onGround) {
          player.rot += (player.inv ? -7.5 : 7.5) * dt;
        } else {
          const step = Math.PI / 2;
          player.rot = Math.round(player.rot / step) * step;
          if (holding) doJump(JUMP_VEL);
        }
      }

      const pad = player.sz * 0.2;
      const pL = worldX + pad;
      const pR = worldX + player.sz - pad;
      const pT = player.y + pad;
      const pB = player.y + player.sz - pad;

      for (const o of curLv.objs) {
        const ox = o.x;
        const oy = fy - (o.row + 1) * CELL;
        if (ox + CELL * 2 < pL - 80 || ox - CELL * 2 > pR + 900) continue;

        if (o.t === "coin" && !o.got) {
          const cy = fy - o.row * CELL - CELL * 0.5;
          if (Math.hypot(ox + CELL * 0.5 - (worldX + player.sz * 0.5), cy - (player.y + player.sz * 0.5)) < CELL * 0.85) {
            o.got = true;
            beep(880, 1480, 0.14, "sine");
            if (!state.coinsByLv[curLv.id]) state.coinsByLv[curLv.id] = [];
            if (!state.coinsByLv[curLv.id].includes(o.id)) {
              state.coinsByLv[curLv.id].push(o.id);
              saveState();
            }
            document.getElementById("h-coins").textContent = `🪙 ${(state.coinsByLv[curLv.id] || []).length}/3`;
          }
        } else if (o.t === "p_ship" || o.t === "p_wave" || o.t === "p_ball" || o.t === "p_cube") {
          if (pR > ox && pL < ox + CELL && pB > oy - CELL && pT < oy + CELL) {
            const nextM = o.t.replace("p_", "");
            if (player.mode !== nextM) {
              player.mode = nextM;
              player.vy = 0;
              beep(460, 920, 0.12, "triangle");
            }
          }
        } else if (o.t === "pad") {
          if (pR > ox && pL < ox + CELL && pB > oy + CELL * 0.6 && pT < oy + CELL) {
            player.vy = player.inv ? -PAD_VEL : PAD_VEL;
            player.onGround = false;
            beep(340, 980, 0.14, "triangle");
          }
        } else if (o.t === "orb") {
          const cx = ox + CELL * 0.5;
          const cy = fy - o.row * CELL - CELL * 0.5;
          if (holding && Math.hypot(cx - (worldX + player.sz * 0.5), cy - (player.y + player.sz * 0.5)) < CELL * 0.8) {
            player.vy = player.inv ? -ORB_VEL : ORB_VEL;
            player.onGround = false;
            holding = false;
            beep(420, 1100, 0.14, "sawtooth");
          }
        } else if (o.t === "block") {
          if (pR > ox && pL < ox + CELL && pB > oy && pT < oy + CELL) {
            if (!player.inv && prevY + player.sz <= oy + 16 && player.vy >= 0) {
              player.y = oy - player.sz;
              player.vy = 0;
              player.onGround = true;
            } else {
              finishRun(false, pct);
              return;
            }
          }
        } else if (o.t === "spike") {
          if (pR > ox + CELL * 0.25 && pL < ox + CELL * 0.75 && pB > oy + CELL * 0.28 && pT < oy + CELL) {
            finishRun(false, pct);
            return;
          }
        }
      }
    }

    function updateCastle(dt) {
      const fy = floorY();
      const spd = 330;
      if (castle.moveL) castle.px -= spd * dt;
      if (castle.moveR) castle.px += spd * dt;
      castle.px = Math.max(40, Math.min(1620, castle.px));

      castle.vy += GRAVITY * 0.85 * dt;
      castle.py += castle.vy * dt;
      castle.onGround = false;
      if (castle.py + 44 >= fy) {
        castle.py = fy - 44;
        castle.vy = 0;
        castle.onGround = true;
      }

      castle.camX = Math.max(0, Math.min(1700 - window.innerWidth, castle.px - window.innerWidth * 0.32));

      if (castle.stage < 7) {
        const sx = 720 + (castle.stage % 3) * 140;
        if (Math.abs(castle.px + 22 - (sx + 23)) < 24 && castle.py + 44 > fy - 28) {
          beep(180, 50, 0.2, "sawtooth");
          castle.px = 100;
          return;
        }
        if (castle.px >= 1460) {
          beep(520, 880, 0.14, "triangle");
          loadCastleStage(castle.stage + 1);
        }
      } else {
        const bx = 1320, by = fy - 110;
        castle.cd -= dt;
        if (castle.cd <= 0) {
          castle.cd = 1.25;
          castle.shots.push({ x: bx - 16, y: fy - 30, vx: -360 });
        }
        for (let i = castle.shots.length - 1; i >= 0; i--) {
          const s = castle.shots[i];
          s.x += s.vx * dt;
          if (s.x < castle.camX - 40) { castle.shots.splice(i, 1); continue; }
          if (Math.hypot(s.x - (castle.px + 22), s.y - (castle.py + 22)) < 28) {
            beep(180, 50, 0.2, "sawtooth");
            castle.px = 100;
            castle.shots = [];
            break;
          }
        }
        if (castle.px + 44 > bx - 20 && castle.px < bx + 65 && castle.py + 44 >= by - 10 && castle.py + 44 <= by + 30 && castle.vy > 0) {
          castle.bossHP = Math.max(0, castle.bossHP - 25);
          castle.vy = JUMP_VEL;
          beep(440, 960, 0.14, "square");
          document.getElementById("bar-txt").textContent = `BOSS HP: ${castle.bossHP}%`;
          if (castle.bossHP <= 0) {
            beep(523, 1046, 0.25, "triangle");
            state.bossWins++;
            saveState();
            document.getElementById("bar-txt").textContent = "¡BOSS DERROTADO! (7/7)";
            castle.bossHP = 100;
            castle.px = 100;
          }
        }
      }
    }

    function drawScenery(w, fy, scroll, tema) {
      if (tema === "selva") {
        const step = 180;
        const off = -(scroll * 0.35) % step;
        for (let x = off - step; x < w + step; x += step) {
          ctx.fillStyle = "rgba(6, 95, 70, 0.65)";
          ctx.fillRect(x + 45, fy - 150, 26, 150);
          ctx.fillStyle = "#10b981";
          ctx.beginPath();
          ctx.arc(x + 58, fy - 158, 44, 0, Math.PI * 2);
          ctx.fill();
        }
      } else {
        const step = 175;
        const off = -(scroll * 0.35) % step;
        for (let x = off - step; x < w + step; x += step) {
          const idx = Math.abs(Math.floor((x + scroll * 0.35) / step));
          const bh = 105 + ((idx * 53) % 115);
          ctx.fillStyle = "rgba(11, 22, 58, 0.85)";
          ctx.strokeStyle = "rgba(147, 197, 253, 0.35)";
          ctx.lineWidth = 2;
          ctx.fillRect(x + 25, fy - bh, 86, bh);
          ctx.strokeRect(x + 25, fy - bh, 86, bh);
          // Cara 3D superior
          ctx.fillStyle = "rgba(96, 165, 250, 0.25)";
          ctx.beginPath();
          ctx.moveTo(x + 25, fy - bh);
          ctx.lineTo(x + 40, fy - bh - 14);
          ctx.lineTo(x + 126, fy - bh - 14);
          ctx.lineTo(x + 111, fy - bh);
          ctx.closePath();
          ctx.fill();
        }
      }
    }

    function drawMarioLuigi(cx, cy, isLuigi) {
      ctx.save();
      ctx.translate(cx, cy);
      ctx.fillStyle = "#2563eb";
      ctx.fillRect(-12, 0, 24, 20);
      ctx.fillStyle = "#fed7aa";
      ctx.beginPath(); ctx.arc(0, -10, 11, 0, Math.PI * 2); ctx.fill();
      ctx.fillStyle = isLuigi ? "#16a34a" : "#dc2626";
      ctx.beginPath(); ctx.arc(0, -14, 12, Math.PI, 0); ctx.fill();
      ctx.fillRect(0, -15, 16, 4);
      ctx.restore();
    }

    function draw() {
      const w = window.innerWidth, h = window.innerHeight, fy = floorY();
      if (modeScreen === "menu") {
        const g = ctx.createLinearGradient(0, 0, 0, h);
        g.addColorStop(0, "#0c42b0"); g.addColorStop(1, "#031233");
        ctx.fillStyle = g; ctx.fillRect(0, 0, w, h);
        return;
      }

      if (modeScreen === "castle") {
        const g = ctx.createLinearGradient(0, 0, 0, fy);
        g.addColorStop(0, castle.luigi ? "#065f46" : "#7f1d1d");
        g.addColorStop(1, "#090d16");
        ctx.fillStyle = g; ctx.fillRect(0, 0, w, fy);
        drawScenery(w, fy, castle.camX, "ciudad");

        ctx.fillStyle = "#111827"; ctx.fillRect(0, fy, w, h - fy);
        ctx.strokeStyle = "#ffd166"; ctx.lineWidth = 3;
        ctx.beginPath(); ctx.moveTo(0, fy); ctx.lineTo(w, fy); ctx.stroke();

        if (castle.stage < 7) {
          const sx = 720 + (castle.stage % 3) * 140 - castle.camX;
          ctx.fillStyle = "#ffffff";
          ctx.beginPath(); ctx.moveTo(sx + 6, fy); ctx.lineTo(sx + 23, fy - 34); ctx.lineTo(sx + 40, fy); ctx.closePath(); ctx.fill();
          ctx.strokeStyle = "#6ee824"; ctx.lineWidth = 3;
          ctx.strokeRect(1460 - castle.camX, fy - 82, 40, 82);
        } else {
          const bx = 1320 - castle.camX, by = fy - 110;
          ctx.fillStyle = "#f43f5e"; ctx.strokeStyle = "#ffffff"; ctx.lineWidth = 3;
          ctx.beginPath(); ctx.roundRect(bx - 20, by, 85, 110, 14); ctx.fill(); ctx.stroke();
          for (const s of castle.shots) {
            ctx.fillStyle = "#ffd166";
            ctx.beginPath(); ctx.arc(s.x - castle.camX, s.y, 10, 0, Math.PI * 2); ctx.fill();
          }
        }

        drawMarioLuigi(castle.px - castle.camX + 22, castle.py + 22, castle.luigi);
        return;
      }

      if (!curLv) return;
      const g = ctx.createLinearGradient(0, 0, 0, fy);
      if (curLv.demon) { g.addColorStop(0, "#9f1239"); g.addColorStop(1, "#1f020b"); }
      else if (curLv.tema === "selva") { g.addColorStop(0, "#0f766e"); g.addColorStop(1, "#042f2e"); }
      else { g.addColorStop(0, "#1d4ed8"); g.addColorStop(1, "#06102e"); }
      ctx.fillStyle = g; ctx.fillRect(0, 0, w, fy);

      drawScenery(w, fy, camX, curLv.tema);

      for (const o of curLv.objs) {
        const px = o.x - camX;
        const py = fy - (o.row + 1) * CELL;
        if (px + CELL * 2 < -40 || px - CELL * 2 > w + 40) continue;

        if (o.t === "block") {
          ctx.fillStyle = "rgba(5, 15, 42, 0.92)";
          ctx.strokeStyle = "#ffffff";
          ctx.lineWidth = 2.5;
          ctx.beginPath(); ctx.roundRect(px, py, CELL, CELL, 5); ctx.fill(); ctx.stroke();
        } else if (o.t === "spike") {
          ctx.fillStyle = "#ffffff";
          ctx.beginPath();
          ctx.moveTo(px + CELL * 0.15, py + CELL);
          ctx.lineTo(px + CELL * 0.5, py + CELL * 0.18);
          ctx.lineTo(px + CELL * 0.85, py + CELL);
          ctx.closePath();
          ctx.fill();
        } else if (o.t === "pad") {
          ctx.fillStyle = "#ffd166";
          ctx.fillRect(px + 6, py + CELL * 0.72, CELL - 12, CELL * 0.28);
        } else if (o.t === "orb") {
          ctx.fillStyle = "#22d3ee"; ctx.strokeStyle = "#ffffff"; ctx.lineWidth = 2;
          ctx.beginPath(); ctx.arc(px + CELL * 0.5, fy - o.row * CELL - CELL * 0.5, CELL * 0.3, 0, Math.PI * 2); ctx.fill(); ctx.stroke();
        } else if (o.t === "coin") {
          ctx.fillStyle = o.got ? "rgba(255,209,102,0.22)" : "#ffd166";
          ctx.strokeStyle = "#ffffff"; ctx.lineWidth = 2;
          ctx.beginPath(); ctx.arc(px + CELL * 0.5, fy - o.row * CELL - CELL * 0.5, CELL * 0.34, 0, Math.PI * 2); ctx.fill(); ctx.stroke();
        } else if (o.t.startsWith("p_")) {
          ctx.strokeStyle = "#ffffff"; ctx.lineWidth = 3;
          ctx.beginPath(); ctx.ellipse(px + CELL * 0.5, py + CELL * 0.2, CELL * 0.32, CELL * 1.05, 0, 0, Math.PI * 2); ctx.stroke();
        }
      }

      ctx.fillStyle = "#081433";
      ctx.fillRect(0, fy, w, h - fy);
      ctx.strokeStyle = "#ffffff";
      ctx.lineWidth = 3;
      ctx.beginPath(); ctx.moveTo(0, fy); ctx.lineTo(w, fy); ctx.stroke();

      if (!player.dead) {
        ctx.save();
        ctx.translate(player.x + player.sz / 2, player.y + player.sz / 2);
        ctx.rotate(player.rot);
        if (player.mode === "ship") {
          ctx.fillStyle = "#6ee824"; ctx.strokeStyle = "#ffffff"; ctx.lineWidth = 2;
          ctx.beginPath(); ctx.moveTo(22, 0); ctx.lineTo(-18, -13); ctx.lineTo(-10, 0); ctx.lineTo(-18, 13); ctx.closePath(); ctx.fill(); ctx.stroke();
        } else if (player.mode === "wave") {
          ctx.fillStyle = "#22d3ee"; ctx.strokeStyle = "#ffffff"; ctx.lineWidth = 2;
          ctx.beginPath(); ctx.moveTo(20, 0); ctx.lineTo(-16, -15); ctx.lineTo(-8, 0); ctx.lineTo(-16, 15); ctx.closePath(); ctx.fill(); ctx.stroke();
        } else if (player.mode === "ball") {
          ctx.fillStyle = "#ffd166"; ctx.strokeStyle = "#ffffff"; ctx.lineWidth = 2.5;
          ctx.beginPath(); ctx.arc(0, 0, player.sz * 0.45, 0, Math.PI * 2); ctx.fill(); ctx.stroke();
        } else {
          const half = player.sz / 2;
          ctx.fillStyle = "#6ee824"; ctx.strokeStyle = "#04102e"; ctx.lineWidth = 3;
          ctx.beginPath(); ctx.roundRect(-half, -half, player.sz, player.sz, 5); ctx.fill(); ctx.stroke();
          ctx.fillStyle = "#22d3ee";
          ctx.fillRect(-half * 0.5, -half * 0.4, 8, 8);
          ctx.fillRect(half * 0.15, -half * 0.4, 8, 8);
          ctx.fillRect(-half * 0.45, half * 0.15, 20, 6);
        }
        ctx.restore();
      }
    }

    let last = performance.now();
    function tick(now) {
      const dt = Math.min(0.05, (now - last) / 1000);
      last = now;
      if (modeScreen === "play") updatePlay(dt);
      else if (modeScreen === "castle") updateCastle(dt);
      draw();
      requestAnimationFrame(tick);
    }
    requestAnimationFrame(tick);

    document.getElementById("b-castle").onclick = startCastle;
    document.getElementById("b-sound").onclick = () => {
      soundOn = !soundOn;
      document.getElementById("b-sound").textContent = `Audio: ${soundOn ? "ON" : "OFF"}`;
    };
    document.getElementById("b-menu").onclick = showMenu;
    document.getElementById("b-prac").onclick = () => {
      practice = !practice;
      if (!practice) checkpoint = null;
      document.getElementById("b-prac").textContent = `Práctica: ${practice ? "ON" : "OFF"}`;
      document.getElementById("b-ck").style.display = practice ? "inline-block" : "none";
    };
    document.getElementById("b-ck").onclick = () => {
      if (practice && !player.dead) {
        checkpoint = { camX, y: player.y, vy: player.vy, rot: player.rot, mode: player.mode, inv: player.inv };
      }
    };
    document.getElementById("b-retry").onclick = () => {
      attempt++;
      document.getElementById("end").classList.remove("show");
      resetLevelRun();
    };
    document.getElementById("b-back").onclick = showMenu;

    document.getElementById("m-l").onpointerdown = () => (castle.moveL = true);
    document.getElementById("m-l").onpointerup = document.getElementById("m-l").onpointerleave = () => (castle.moveL = false);
    document.getElementById("m-r").onpointerdown = () => (castle.moveR = true);
    document.getElementById("m-r").onpointerup = document.getElementById("m-r").onpointerleave = () => (castle.moveR = false);
    document.getElementById("m-sw").onclick = () => {
      castle.luigi = !castle.luigi;
      document.getElementById("h-coins").textContent = `${castle.luigi ? "LUIGI" : "MARIO"} · ${castle.stage}/7`;
    };
    document.getElementById("m-j").onpointerdown = () => {
      if (modeScreen === "castle" && castle.onGround) {
        castle.vy = JUMP_VEL;
        castle.onGround = false;
        beep(310, 660, 0.09, "square");
      }
    };

    window.addEventListener("keydown", (e) => {
      if (e.code === "ArrowLeft" || e.code === "KeyA") castle.moveL = true;
      if (e.code === "ArrowRight" || e.code === "KeyD") castle.moveR = true;
      if (e.code === "Space" || e.code === "ArrowUp" || e.code === "KeyW") {
        e.preventDefault();
        if (modeScreen === "play") onPressDown();
        else if (modeScreen === "castle" && castle.onGround) {
          castle.vy = JUMP_VEL;
          castle.onGround = false;
          beep(310, 660, 0.09, "square");
        }
      }
    });
    window.addEventListener("keyup", (e) => {
      if (e.code === "ArrowLeft" || e.code === "KeyA") castle.moveL = false;
      if (e.code === "ArrowRight" || e.code === "KeyD") castle.moveR = false;
      if (e.code === "Space" || e.code === "ArrowUp" || e.code === "KeyW") onPressUp();
    });

    canvas.addEventListener("pointerdown", (e) => {
      if (modeScreen === "play") { e.preventDefault(); onPressDown(); }
    });
    window.addEventListener("pointerup", onPressUp);
    window.addEventListener("pointercancel", onPressUp);
  </script>
</body>
</html>
"""


@app.route("/")
def index():
    return Response(HTML_APP, mimetype="text/html; charset=utf-8")


@app.route("/health")
def health():
    return {"status": "ok", "game": "Geometry Dash Update — Excelsos Studios Games"}


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
