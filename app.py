import os
from flask import Flask, Response

app = Flask(__name__)

HTML_APP = r"""<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no" />
  <title>Geometry Dash 3D — Excelsos Studios Games</title>
  <style>
    :root {
      --panel: rgba(5, 16, 46, 0.94);
      --border: rgba(255, 255, 255, 0.35);
      --green: #6ee824;
      --gold: #ffd166;
      --cyan: #22d3ee;
      --demon: #f43f5e;
    }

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
      background: #031133;
      color: #ffffff;
      font-family: "Trebuchet MS", "Segoe UI", system-ui, sans-serif;
    }

    #viewport {
      position: relative;
      width: 100vw;
      height: 100vh;
      overflow: hidden;
    }

    canvas#stage {
      display: block;
      width: 100%;
      height: 100%;
      touch-action: none;
    }

    .btn {
      background: linear-gradient(180deg, #1b4fc2 0%, #0b2669 100%);
      border: 2px solid #ffffff;
      color: #ffffff;
      border-radius: 11px;
      padding: 7px 12px;
      font-size: 11px;
      font-weight: 950;
      text-transform: uppercase;
      letter-spacing: 0.5px;
      cursor: pointer;
      box-shadow: 0 3px 0 #051236;
    }

    .btn:active,
    .btn.active {
      background: #ffffff;
      color: #051644;
    }

    .btn-green {
      background: linear-gradient(180deg, #8df83c 0%, #4ec914 100%);
      border: 2.5px solid #ffffff;
      color: #ffffff;
      text-shadow: 0 2px 0 #237304;
      box-shadow: 0 5px 0 #237304;
    }

    .btn-gold {
      background: linear-gradient(180deg, #ffe082 0%, #f59e0b 100%);
      border: 2px solid #ffffff;
      color: #1f1400;
      box-shadow: 0 4px 0 #92400e;
    }

    /* Splash */
    #splash {
      position: absolute;
      inset: 0;
      z-index: 40;
      background: radial-gradient(circle at 50% 40%, #0d47c4 0%, #031133 100%);
      display: flex;
      flex-direction: column;
      align-items: center;
      justify-content: center;
      gap: 14px;
      padding: 20px;
      text-align: center;
    }

    #splash.hidden {
      display: none;
    }

    .splash-title {
      font-size: clamp(32px, 7vw, 62px);
      font-weight: 950;
      text-transform: uppercase;
      letter-spacing: 2px;
      -webkit-text-stroke: 2px #031133;
      text-shadow: 0 6px 0 #031133;
    }

    .splash-bar {
      width: min(330px, 84vw);
      height: 16px;
      border-radius: 999px;
      border: 2.5px solid #ffffff;
      background: rgba(0, 0, 0, 0.45);
      overflow: hidden;
    }

    #splash-fill {
      width: 0%;
      height: 100%;
      background: linear-gradient(90deg, #6ee824, #22d3ee);
    }

    /* Menú principal */
    #main-menu {
      position: absolute;
      inset: 0;
      z-index: 20;
      display: none;
      flex-direction: column;
      justify-content: space-between;
      align-items: center;
      padding: 14px;
      background: radial-gradient(circle at 50% 35%, rgba(28, 118, 255, 0.16), rgba(3, 12, 36, 0.72));
    }

    #main-menu.visible {
      display: flex;
    }

    .top-strip {
      width: 100%;
      max-width: 1040px;
      display: flex;
      justify-content: space-between;
      align-items: center;
      gap: 6px;
      flex-wrap: wrap;
    }

    .stat-chip {
      background: rgba(4, 14, 40, 0.88);
      border: 2px solid rgba(255, 255, 255, 0.35);
      border-radius: 999px;
      padding: 5px 10px;
      font-size: 11px;
      font-weight: 900;
      white-space: nowrap;
    }

    .main-logo {
      margin: 0;
      font-size: clamp(32px, 6.8vw, 64px);
      font-weight: 950;
      letter-spacing: 2px;
      text-transform: uppercase;
      -webkit-text-stroke: 2px #04143a;
      text-shadow: 0 6px 0 #04143a, 0 14px 26px rgba(0, 0, 0, 0.55);
      line-height: 1.02;
    }

    .studio-tag {
      display: inline-block;
      margin-top: 5px;
      padding: 3px 12px;
      border-radius: 999px;
      background: #ffd166;
      color: #04143a;
      border: 2px solid #04143a;
      font-size: 11px;
      font-weight: 950;
      text-transform: uppercase;
    }

    .hub-row {
      display: flex;
      align-items: center;
      justify-content: center;
      gap: 16px;
      flex-wrap: wrap;
    }

    .play-big {
      width: 108px;
      height: 108px;
      border-radius: 28px;
      background: linear-gradient(180deg, #8df83c 0%, #4ec914 100%);
      border: 3.5px solid #ffffff;
      box-shadow: 0 8px 0 #237304, 0 16px 28px rgba(0, 0, 0, 0.5);
      display: flex;
      align-items: center;
      justify-content: center;
      cursor: pointer;
    }

    .play-tri {
      width: 0;
      height: 0;
      margin-left: 8px;
      border-top: 24px solid transparent;
      border-bottom: 24px solid transparent;
      border-left: 42px solid #ffffff;
      filter: drop-shadow(0 3px 0 #237304);
    }

    .sq-btn {
      width: 74px;
      height: 74px;
      border-radius: 20px;
      background: linear-gradient(180deg, #3b82f6 0%, #1d4ed8 100%);
      border: 3px solid #ffffff;
      box-shadow: 0 6px 0 #0b2266;
      color: #ffffff;
      font-size: 10px;
      font-weight: 950;
      text-transform: uppercase;
      display: flex;
      align-items: center;
      justify-content: center;
      text-align: center;
      cursor: pointer;
    }

    /* Carrusel horizontal deslizable */
    #carousel-screen {
      position: absolute;
      inset: 0;
      z-index: 22;
      display: none;
      flex-direction: column;
      justify-content: space-between;
      padding: 14px 10px 16px;
      background: rgba(3, 12, 36, 0.92);
      backdrop-filter: blur(6px);
    }

    #carousel-screen.visible {
      display: flex;
    }

    .carousel-main {
      flex: 1;
      display: flex;
      align-items: center;
      justify-content: center;
      gap: 6px;
      width: 100%;
      overflow: hidden;
    }

    .carousel-track {
      display: flex;
      gap: 14px;
      overflow-x: auto;
      scroll-snap-type: x mandatory;
      scroll-behavior: smooth;
      padding: 12px calc(50vw - min(155px, 40vw));
      width: 100%;
      scrollbar-width: none;
    }

    .carousel-track::-webkit-scrollbar {
      display: none;
    }

    .lv-card {
      width: min(310px, 80vw);
      min-width: min(310px, 80vw);
      scroll-snap-align: center;
      flex-shrink: 0;
      background: linear-gradient(180deg, rgba(13, 43, 115, 0.96) 0%, rgba(5, 16, 46, 0.98) 100%);
      border: 3px solid rgba(255, 255, 255, 0.42);
      border-radius: 22px;
      padding: 15px;
      display: flex;
      flex-direction: column;
      gap: 8px;
      box-shadow: 0 14px 30px rgba(0, 0, 0, 0.55);
    }

    .lv-card.demon {
      border-color: #f43f5e;
      background: linear-gradient(180deg, rgba(136, 19, 55, 0.94) 0%, rgba(36, 4, 16, 0.98) 100%);
    }

    .lv-top {
      display: flex;
      justify-content: space-between;
      align-items: center;
      font-size: 11px;
      font-weight: 900;
      text-transform: uppercase;
    }

    .badge {
      padding: 2px 8px;
      border-radius: 999px;
      font-weight: 950;
      color: #04143a;
      background: #ffd166;
    }

    .badge.demon {
      background: #f43f5e;
      color: #ffffff;
    }

    .bar-bg {
      height: 10px;
      border-radius: 999px;
      background: rgba(0, 0, 0, 0.45);
      border: 1.5px solid rgba(255, 255, 255, 0.25);
      overflow: hidden;
    }

    .bar-bg > div {
      height: 100%;
      background: linear-gradient(90deg, #6ee824, #22d3ee);
    }

    /* Modales */
    .modal-bg {
      position: absolute;
      inset: 0;
      z-index: 25;
      display: none;
      align-items: center;
      justify-content: center;
      padding: 12px;
      background: rgba(3, 12, 36, 0.9);
      backdrop-filter: blur(6px);
      overflow-y: auto;
    }

    .modal-bg.visible {
      display: flex;
    }

    .modal-card {
      width: 100%;
      max-width: 940px;
      max-height: 92vh;
      overflow-y: auto;
      background: var(--panel);
      border: 2.5px solid var(--border);
      border-radius: 22px;
      padding: 16px;
    }

    .modal-top {
      display: flex;
      justify-content: space-between;
      align-items: center;
      gap: 8px;
      padding-bottom: 10px;
      margin-bottom: 12px;
      border-bottom: 1px solid rgba(255, 255, 255, 0.2);
    }

    .modal-top h2 {
      margin: 0;
      font-size: 17px;
      text-transform: uppercase;
    }

    .icon-grid {
      display: grid;
      grid-template-columns: repeat(auto-fill, minmax(76px, 1fr));
      gap: 8px;
      max-height: 220px;
      overflow-y: auto;
    }

    .icon-item {
      background: rgba(255, 255, 255, 0.06);
      border: 2px solid rgba(255, 255, 255, 0.25);
      border-radius: 12px;
      padding: 6px 4px;
      display: flex;
      flex-direction: column;
      align-items: center;
      gap: 4px;
      cursor: pointer;
      font-size: 10px;
      font-weight: 900;
      text-align: center;
    }

    .icon-item.sel {
      border-color: #6ee824;
      background: rgba(110, 232, 36, 0.2);
    }

    .icon-item.lock {
      opacity: 0.55;
      border-color: #f43f5e;
    }

    .swatch-list {
      display: flex;
      flex-wrap: wrap;
      gap: 7px;
      margin-top: 6px;
    }

    .swatch {
      width: 28px;
      height: 28px;
      border-radius: 50%;
      border: 2px solid rgba(255, 255, 255, 0.4);
      cursor: pointer;
      position: relative;
    }

    .swatch.sel {
      box-shadow: 0 0 0 3px #6ee824;
      border-color: #ffffff;
    }

    .swatch.lock::after {
      content: "🔒";
      position: absolute;
      inset: 0;
      display: flex;
      align-items: center;
      justify-content: center;
      font-size: 11px;
    }

    .build-panels {
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(210px, 1fr));
      gap: 8px;
      margin-bottom: 10px;
    }

    .build-box {
      background: rgba(0, 0, 0, 0.35);
      border: 1.5px solid rgba(255, 255, 255, 0.2);
      border-radius: 12px;
      padding: 9px;
    }

    .build-box h3 {
      margin: 0 0 7px;
      font-size: 11px;
      text-transform: uppercase;
      color: #93c5fd;
    }

    .ed-wrap {
      overflow-x: auto;
      background: rgba(0, 0, 0, 0.48);
      border: 2px solid rgba(255, 255, 255, 0.25);
      border-radius: 12px;
      padding: 8px;
      margin-bottom: 8px;
    }

    .ed-row {
      display: flex;
      gap: 4px;
      margin-bottom: 4px;
    }

    .ed-cell {
      min-width: 40px;
      height: 40px;
      border-radius: 7px;
      border: 1px solid rgba(255, 255, 255, 0.2);
      background: rgba(255, 255, 255, 0.05);
      display: flex;
      align-items: center;
      justify-content: center;
      font-size: 14px;
      font-weight: 900;
      cursor: pointer;
      flex-shrink: 0;
    }

    /* HUD */
    #hud {
      position: absolute;
      top: 0;
      left: 0;
      right: 0;
      z-index: 15;
      display: none;
      align-items: center;
      justify-content: space-between;
      gap: 8px;
      padding: 8px 10px;
      pointer-events: none;
    }

    #hud.visible {
      display: flex;
    }

    .hud-side {
      display: flex;
      gap: 5px;
      align-items: center;
      pointer-events: auto;
      flex-wrap: wrap;
    }

    .hud-prog {
      flex: 1;
      min-width: 90px;
      max-width: 400px;
      height: 16px;
      border-radius: 999px;
      background: rgba(0, 0, 0, 0.52);
      border: 2px solid #ffffff;
      overflow: hidden;
      position: relative;
    }

    #hud-fill {
      width: 0%;
      height: 100%;
      background: linear-gradient(90deg, #6ee824, #22d3ee);
    }

    #hud-pct {
      position: absolute;
      inset: 0;
      display: flex;
      align-items: center;
      justify-content: center;
      font-size: 10px;
      font-weight: 950;
      text-shadow: 0 1px 3px #000000;
    }

    .hud-pill {
      background: rgba(4, 14, 40, 0.86);
      border: 1.5px solid rgba(255, 255, 255, 0.35);
      border-radius: 9px;
      padding: 5px 8px;
      font-size: 10px;
      font-weight: 900;
      white-space: nowrap;
    }

    /* Controles castillo Mario & Luigi (7 etapas + Boss) */
    #castle-pad {
      position: absolute;
      bottom: 14px;
      left: 14px;
      right: 14px;
      z-index: 18;
      display: none;
      justify-content: space-between;
      align-items: center;
      gap: 8px;
      flex-wrap: wrap;
      pointer-events: none;
    }

    #castle-pad.visible {
      display: flex;
    }

    .pad-btn {
      width: 62px;
      height: 62px;
      border-radius: 16px;
      background: rgba(5, 16, 46, 0.9);
      border: 2.5px solid #ffffff;
      color: #ffffff;
      font-size: 18px;
      font-weight: 950;
      pointer-events: auto;
      cursor: pointer;
    }

    #end-modal {
      position: absolute;
      inset: 0;
      z-index: 30;
      display: none;
      align-items: center;
      justify-content: center;
      padding: 16px;
      background: rgba(0, 0, 0, 0.74);
    }

    #end-modal.visible {
      display: flex;
    }

    .end-card {
      width: 100%;
      max-width: 370px;
      background: var(--panel);
      border: 3px solid #ffffff;
      border-radius: 22px;
      padding: 20px;
      text-align: center;
    }
  </style>
</head>
<body>
  <div id="viewport">
    <canvas id="stage"></canvas>

    <div id="splash">
      <div class="splash-title">Geometry Dash</div>
      <div class="studio-tag">Excelsos Studios Games · 3D &amp; Mario/Luigi</div>
      <div class="splash-bar"><div id="splash-fill"></div></div>
      <div id="splash-txt" style="font-size:12px; font-weight:900;">CARGANDO...</div>
      <button class="btn btn-green" id="btn-splash-go" style="display:none; font-size:14px; padding:11px 24px;">ENTRAR</button>
    </div>

    <div id="hud">
      <div class="hud-side">
        <button class="btn" id="hud-menu">Menú</button>
        <button class="btn" id="hud-practice">Práctica: OFF</button>
        <button class="btn" id="hud-ck" style="display:none;">+ Check</button>
        <button class="btn" id="hud-audio">Audio: ON</button>
      </div>
      <div class="hud-prog">
        <div id="hud-fill"></div>
        <div id="hud-pct">0%</div>
      </div>
      <div class="hud-side">
        <span class="hud-pill" id="hud-coins">🪙 0/3</span>
        <span class="hud-pill" id="hud-jumps">Jumps: 0</span>
        <span class="hud-pill" id="hud-att">Intento 1</span>
      </div>
    </div>

    <!-- Controles modo Castillo Mario & Luigi (7 etapas hasta el Boss) -->
    <div id="castle-pad">
      <div style="display:flex; gap:8px; pointer-events:auto;">
        <button class="pad-btn" id="c-left">◀</button>
        <button class="pad-btn" id="c-right">▶</button>
        <button class="btn btn-gold" id="c-switch" style="height:62px;">Mario / Luigi</button>
      </div>
      <button class="pad-btn btn-green" id="c-jump" style="width:86px; font-size:13px;">SALTAR</button>
    </div>

    <div id="main-menu">
      <div class="top-strip">
        <span class="stat-chip">EXCELSOS STUDIOS GAMES</span>
        <div style="display:flex; gap:6px; flex-wrap:wrap;">
          <span class="stat-chip" id="st-stars">⭐ 0</span>
          <span class="stat-chip" id="st-coins">🪙 0</span>
          <span class="stat-chip" id="st-jumps">Jumps: 0</span>
          <button class="btn" id="btn-top-music">Música: ON</button>
        </div>
      </div>

      <div style="text-align:center;">
        <h1 class="main-logo">Geometry Dash</h1>
        <div class="studio-tag">15 Nuevos Niveles 3D · Mario &amp; Luigi Castle</div>
      </div>

      <div class="hub-row">
        <button class="sq-btn" id="open-icons">ICON KIT</button>
        <button class="play-big" id="btn-play" aria-label="Jugar"><div class="play-tri"></div></button>
        <button class="sq-btn" id="open-editor">CREAR</button>
      </div>

      <div style="display:flex; gap:8px; flex-wrap:wrap; justify-content:center; max-width:980px;">
        <button class="btn btn-green" id="open-carousel">15 Niveles 3D + 3 Demons</button>
        <button class="btn btn-gold" id="open-castle">Castillo Mario &amp; Luigi (7 Etapas + Boss)</button>
        <button class="btn" id="open-vault">Bóveda &amp; Misiones</button>
        <button class="btn" id="open-settings">Ajustes</button>
      </div>
    </div>

    <div id="carousel-screen">
      <div class="modal-top" style="max-width:960px; width:100%; margin:0 auto;">
        <h2>15 Niveles 3D (Edificios, Selva y 3 Demons)</h2>
        <button class="btn" id="close-carousel">Menú</button>
      </div>
      <div class="carousel-main">
        <button class="btn" id="arr-l" style="padding:12px 10px;">◀</button>
        <div class="carousel-track" id="carousel-track"></div>
        <button class="btn" id="arr-r" style="padding:12px 10px;">▶</button>
      </div>
      <div style="text-align:center; font-size:11px; color:#cbd5e1;">
        Desliza lateralmente. Las monedas escondidas en rutas altas desbloquean los 3 Demons.
      </div>
    </div>

    <div id="modal-icons" class="modal-bg">
      <div class="modal-card">
        <div class="modal-top">
          <h2>Icon Kit (24 Cubos y Colores)</h2>
          <button class="btn" id="close-icons">Cerrar</button>
        </div>
        <div style="display:flex; gap:14px; align-items:center; flex-wrap:wrap; margin-bottom:10px;">
          <canvas id="prev-canvas" width="92" height="92" style="background:rgba(0,0,0,0.4); border-radius:16px; border:2px solid rgba(255,255,255,0.3);"></canvas>
          <div>
            <div id="prev-name" style="font-size:15px; font-weight:950;">Cubo 01</div>
            <div id="prev-req" style="font-size:12px; color:#ffd166;">Desbloqueado</div>
          </div>
        </div>
        <div class="icon-grid" id="icon-grid"></div>
        <div style="font-size:11px; font-weight:900; margin:10px 0 4px;">Color Principal:</div>
        <div class="swatch-list" id="sw-1"></div>
        <div style="font-size:11px; font-weight:900; margin:10px 0 4px;">Color Secundario:</div>
        <div class="swatch-list" id="sw-2"></div>
      </div>
    </div>

    <div id="modal-editor" class="modal-bg">
      <div class="modal-card">
        <div class="modal-top">
          <h2>Editor de Niveles</h2>
          <button class="btn" id="close-editor">Cerrar</button>
        </div>
        <div style="display:flex; gap:8px; flex-wrap:wrap; margin-bottom:10px;">
          <input id="ed-name" type="text" value="Nivel Excelsos 3D"
            style="flex:1; min-width:160px; background:rgba(0,0,0,0.45); border:2px solid rgba(255,255,255,0.35); border-radius:10px; padding:7px 10px; color:#fff; font-weight:800;" />
          <button class="btn btn-green" id="ed-test">Probar</button>
          <button class="btn" id="ed-save">Guardar</button>
        </div>
        <div class="build-panels">
          <div class="build-box">
            <h3>Obstáculos, Monedas y Orbes</h3>
            <div style="display:flex; flex-wrap:wrap; gap:5px;">
              <button class="btn active" data-tool="pincho">▲ Pincho</button>
              <button class="btn" data-tool="bloque">■ Bloque 3D</button>
              <button class="btn" data-tool="pad">⏫ Pad</button>
              <button class="btn" data-tool="orbe">● Orbe</button>
              <button class="btn" data-tool="moneda">🪙 Moneda</button>
            </div>
          </div>
          <div class="build-box">
            <h3>Portales</h3>
            <div style="display:flex; flex-wrap:wrap; gap:5px;">
              <button class="btn" data-tool="portal_nave">✈ Nave</button>
              <button class="btn" data-tool="portal_ola">〰 Ola</button>
              <button class="btn" data-tool="portal_ufo">🛸 UFO</button>
              <button class="btn" data-tool="portal_ball">⚽ Bola</button>
              <button class="btn" data-tool="portal_cubo">▣ Cubo</button>
            </div>
          </div>
          <div class="build-box">
            <h3>Gravedad y Borrar</h3>
            <div style="display:flex; flex-wrap:wrap; gap:5px;">
              <button class="btn" data-tool="portal_grav">↕ Gravedad</button>
              <button class="btn" data-tool="vacio">✕ Borrar</button>
            </div>
          </div>
        </div>
        <div class="ed-wrap" id="ed-grid"></div>
        <div id="ed-msg" style="font-size:12px; font-weight:900; min-height:16px;"></div>
      </div>
    </div>

    <div id="modal-vault" class="modal-bg">
      <div class="modal-card" style="max-width:560px;">
        <div class="modal-top">
          <h2>Bóveda &amp; Misiones</h2>
          <button class="btn" id="close-vault">Cerrar</button>
        </div>
        <div style="display:flex; gap:8px; margin-bottom:12px;">
          <input id="vault-code" type="text" placeholder="Código secreto (ej. MARIO3D)"
            style="flex:1; background:rgba(0,0,0,0.45); border:2px solid rgba(255,255,255,0.35); border-radius:10px; padding:7px 10px; color:#fff; font-weight:800;" />
          <button class="btn btn-gold" id="btn-vault-redeem">Canjear</button>
        </div>
        <div id="vault-msg" style="font-size:12px; color:#ffd166; margin-bottom:10px; font-weight:900;"></div>
        <div id="vault-quests" style="display:flex; flex-direction:column; gap:8px;"></div>
      </div>
    </div>

    <div id="modal-settings" class="modal-bg">
      <div class="modal-card" style="max-width:480px;">
        <div class="modal-top">
          <h2>Ajustes</h2>
          <button class="btn" id="close-settings">Cerrar</button>
        </div>
        <div style="display:flex; flex-direction:column; gap:12px; font-size:13px; font-weight:800;">
          <div style="display:flex; justify-content:space-between; align-items:center;">
            <span>Música y Ritmo</span>
            <button class="btn" id="s-music">ON</button>
          </div>
          <div style="display:flex; justify-content:space-between; align-items:center;">
            <span>Efectos de Sonido</span>
            <button class="btn" id="s-sfx">ON</button>
          </div>
          <div style="display:flex; justify-content:space-between; align-items:center;">
            <span>Auto-Retry</span>
            <button class="btn" id="s-retry">OFF</button>
          </div>
          <div style="display:flex; justify-content:space-between; align-items:center;">
            <span>Auto-Checkpoint Práctica</span>
            <button class="btn" id="s-autock">ON</button>
          </div>
          <div style="display:flex; justify-content:space-between; align-items:center;">
            <span>Mostrar Hitboxes</span>
            <button class="btn" id="s-hb">OFF</button>
          </div>
          <div>
            <div style="display:flex; justify-content:space-between; margin-bottom:4px;">
              <span>Volumen</span>
              <span id="s-vol-lbl">85%</span>
            </div>
            <input id="s-vol" type="range" min="0" max="100" value="85" style="width:100%; accent-color:#6ee824;" />
          </div>
        </div>
      </div>
    </div>

    <div id="end-modal">
      <div class="end-card">
        <h3 id="end-title" style="margin:0 0 6px; font-size:22px; text-transform:uppercase;">¡Chocaste!</h3>
        <p id="end-desc" style="margin:0 0 16px; color:#cbd5e1; font-size:13px;">0%</p>
        <div style="display:flex; gap:8px; justify-content:center; flex-wrap:wrap;">
          <button class="btn btn-green" id="end-retry">Reintentar</button>
          <button class="btn" id="end-next" style="display:none;">Siguiente</button>
          <button class="btn" id="end-list">Niveles</button>
        </div>
      </div>
    </div>
  </div>

  <script>
    class AudioGD {
      constructor() {
        this.ctx = null;
        this.music = true;
        this.sfx = true;
        this.vol = 0.85;
        this.stepPrev = -1;
        this.menuStep = 0;
        this.menuNotes = [440, 523.25, 659.25, 523.25, 587.33, 659.25, 783.99, 659.25, 349.23, 440, 523.25, 659.25, 392, 493.88, 587.33, 659.25];
        this.scale = [220, 261.63, 293.66, 329.63, 392, 440, 523.25, 587.33, 659.25];
        setInterval(() => {
          if (screen === "menu" && this.music && this.ctx && this.ctx.state === "running") {
            const t = this.ctx.currentTime;
            const osc = this.ctx.createOscillator();
            const g = this.ctx.createGain();
            osc.type = "sawtooth";
            osc.frequency.setValueAtTime(this.menuNotes[this.menuStep++ % this.menuNotes.length], t);
            g.gain.setValueAtTime(0.05 * this.vol, t);
            g.gain.exponentialRampToValueAtTime(0.001, t + 0.16);
            osc.connect(g); g.connect(this.ctx.destination);
            osc.start(t); osc.stop(t + 0.17);
          }
        }, 170);
      }
      unlock() {
        if (!this.ctx) {
          const AC = window.AudioContext || window.webkitAudioContext;
          if (AC) this.ctx = new AC();
        }
        if (this.ctx && this.ctx.state === "suspended") this.ctx.resume().catch(() => {});
      }
      resetStep() { this.stepPrev = -1; }
      follow(mx, metaX, lv) {
        if (!this.music || !this.ctx) return;
        const dist = Math.max(0, mx - 150);
        const prog = Math.min(1, Math.max(0, dist / Math.max(1, metaX - 150)));
        const bpm = (lv.bpm || 138) * (1 + prog * 0.1);
        const pxStep = Math.max(36, (lv.vel || 475) * (60 / bpm / 2));
        const step = Math.floor(dist / pxStep);
        if (step <= this.stepPrev) return;
        this.stepPrev = step;
        const t = this.ctx.currentTime;
        const pat = lv.pat || [0, 2, 4, 7, 5, 4, 2, 4];
        const freq = this.scale[Math.abs(pat[(step + Math.floor(prog * 3)) % pat.length]) % this.scale.length] * Math.pow(2, (lv.tr || 0) / 12);
        const osc = this.ctx.createOscillator();
        const g = this.ctx.createGain();
        osc.type = lv.wave || "sawtooth";
        osc.frequency.setValueAtTime(freq, t);
        g.gain.setValueAtTime(0.06 * this.vol, t);
        g.gain.exponentialRampToValueAtTime(0.001, t + 0.14);
        osc.connect(g); g.connect(this.ctx.destination);
        osc.start(t); osc.stop(t + 0.15);
        if (step % 2 === 0) {
          const k = this.ctx.createOscillator();
          const gk = this.ctx.createGain();
          k.type = "sine";
          k.frequency.setValueAtTime(145, t);
          k.frequency.exponentialRampToValueAtTime(42, t + 0.11);
          gk.gain.setValueAtTime(0.14 * this.vol, t);
          gk.gain.exponentialRampToValueAtTime(0.001, t + 0.12);
          k.connect(gk); gk.connect(this.ctx.destination);
          k.start(t); k.stop(t + 0.13);
        }
      }
      beep(f1, f2, d, tp = "square", a = 0.09) {
        if (!this.sfx || !this.ctx) return;
        const t = this.ctx.currentTime;
        const osc = this.ctx.createOscillator();
        const g = this.ctx.createGain();
        osc.type = tp;
        osc.frequency.setValueAtTime(f1, t);
        osc.frequency.exponentialRampToValueAtTime(f2, t + d);
        g.gain.setValueAtTime(a * this.vol, t);
        g.gain.exponentialRampToValueAtTime(0.001, t + d);
        osc.connect(g); g.connect(this.ctx.destination);
        osc.start(t); osc.stop(t + d + 0.01);
      }
      jump() { this.beep(290, 690, 0.1, "square", 0.09); }
      orb() { this.beep(380, 1120, 0.16, "sawtooth", 0.11); }
      pad() { this.beep(320, 960, 0.15, "triangle", 0.11); }
      portal() { this.beep(440, 880, 0.15, "triangle", 0.1); }
      coin() { this.beep(820, 1420, 0.15, "sine", 0.13); }
      crash() { this.beep(190, 42, 0.25, "sawtooth", 0.17); }
      win() { [523.25, 659.25, 783.99, 1046.5].forEach((f, i) => setTimeout(() => this.beep(f, f * 1.02, 0.16, "triangle", 0.12), i * 80)); }
    }

    const CUBES = Array.from({ length: 24 }, (_, i) => {
      let reqType = "free", reqVal = 0, label = "Libre";
      if (i >= 4 && i < 10) { reqType = "stars"; reqVal = (i - 3) * 3; label = `${reqVal} ⭐`; }
      else if (i >= 10 && i < 16) { reqType = "coins"; reqVal = (i - 9) * 2; label = `${reqVal} 🪙`; }
      else if (i >= 16 && i < 20) { reqType = "jumps"; reqVal = (i - 15) * 120; label = `${reqVal} Jumps`; }
      else if (i >= 20) { reqType = "demons"; reqVal = i - 19; label = `${reqVal} Demon`; }
      return { index: i, name: `Cubo ${String(i + 1).padStart(2, "0")}`, reqType, reqVal, label };
    });

    const COLORS = [
      { hex: "#6ee824", reqType: "free", reqVal: 0 },
      { hex: "#22d3ee", reqType: "free", reqVal: 0 },
      { hex: "#ffd166", reqType: "free", reqVal: 0 },
      { hex: "#ffffff", reqType: "free", reqVal: 0 },
      { hex: "#ff2a85", reqType: "coins", reqVal: 2 },
      { hex: "#a855f7", reqType: "coins", reqVal: 4 },
      { hex: "#ff6b35", reqType: "stars", reqVal: 6 },
      { hex: "#38bdf8", reqType: "stars", reqVal: 10 },
      { hex: "#f43f5e", reqType: "coins", reqVal: 8 },
      { hex: "#10b981", reqType: "jumps", reqVal: 200 },
      { hex: "#facc15", reqType: "coins", reqVal: 12 },
      { hex: "#0f172a", reqType: "demons", reqVal: 1 }
    ];

    function buildObjs(tokens, cell, startX = 680) {
      const objs = [];
      let x = startX, cIdx = 0;
      for (const tk of tokens) {
        if (tk === "pincho") { objs.push({ tipo: "pincho", x, fila: 0 }); x += cell * 4.2; }
        else if (tk === "bloque") { objs.push({ tipo: "bloque", x, fila: 0 }); objs.push({ tipo: "pincho", x, fila: 1 }); x += cell * 4.6; }
        else if (tk === "escalera") {
          objs.push({ tipo: "bloque", x, fila: 0 });
          objs.push({ tipo: "bloque", x: x + cell * 2.2, fila: 1 });
          objs.push({ tipo: "bloque", x: x + cell * 4.4, fila: 2 });
          x += cell * 6.8;
        } else if (tk === "pasadizo_moneda" && cIdx < 3) {
          cIdx++;
          objs.push({ tipo: "bloque", x, fila: 0 });
          objs.push({ tipo: "bloque", x: x + cell * 2.2, fila: 1.4 });
          objs.push({ tipo: "bloque", x: x + cell * 4.4, fila: 2.6 });
          objs.push({ tipo: "moneda", idMoneda: `${cIdx}`, x: x + cell * 4.4, fila: 3.7, usado: false });
          objs.push({ tipo: "pincho", x: x + cell * 4.4, fila: 0 });
          x += cell * 7.6;
        } else if (tk === "orbe") { objs.push({ tipo: "orbe", x, fila: 1.5 }); objs.push({ tipo: "pincho", x: x + cell * 1.4, fila: 0 }); x += cell * 5.2; }
        else if (tk === "pad") { objs.push({ tipo: "pad", x, fila: 0 }); objs.push({ tipo: "pincho", x: x + cell * 2.1, fila: 0 }); x += cell * 5.5; }
        else if (tk === "portal_nave") { objs.push({ tipo: "portal_nave", x, fila: 0 }); objs.push({ tipo: "bloque", x: x + cell * 3.6, fila: 0 }); objs.push({ tipo: "bloque", x: x + cell * 6.8, fila: 3.3 }); x += cell * 11.2; }
        else if (tk === "portal_ola") { objs.push({ tipo: "portal_ola", x, fila: 0 }); objs.push({ tipo: "pincho", x: x + cell * 3.4, fila: 0 }); objs.push({ tipo: "pincho", x: x + cell * 6.4, fila: 2.5 }); x += cell * 9.6; }
        else if (tk === "portal_ufo") { objs.push({ tipo: "portal_ufo", x, fila: 0 }); objs.push({ tipo: "bloque", x: x + cell * 3.8, fila: 1.2 }); x += cell * 9.5; }
        else if (tk === "portal_ball") { objs.push({ tipo: "portal_ball", x, fila: 0 }); objs.push({ tipo: "pincho", x: x + cell * 3.8, fila: 0 }); x += cell * 8.8; }
        else if (tk === "portal_cubo") { objs.push({ tipo: "portal_cubo", x, fila: 0 }); x += cell * 5.2; }
        else if (tk === "portal_grav") { objs.push({ tipo: "portal_grav", x, fila: 0 }); x += cell * 5.2; }
        else x += cell * 2.4;
      }
      return { objs, metaX: x + 360 };
    }

    // 15 niveles nuevos con escenografía 3D: ciudades/edificios, selva, neón y 3 Demons
    function create15Levels3D() {
      const specs = [
        { id: 1, nombre: "Metro Skyline 3D", clase: "Nuevo", dif: "Easy", tema: "ciudad", stars: 1, reqMonedas: 0, bpm: 128, vel: 440, c1: "#0e47b8", c2: "#04153b", piso: "#061942", wave: "triangle", tr: 0, pat: [0, 2, 4, 4, 2, 0, 3, 2], pasos: 112, dens: 0.25, nave: false, ola: false, ufo: false, ball: false },
        { id: 2, nombre: "Canopy Jungle 3D", clase: "Nuevo", dif: "Easy", tema: "selva", stars: 2, reqMonedas: 0, bpm: 132, vel: 455, c1: "#0f766e", c2: "#052e16", piso: "#063b22", wave: "triangle", tr: 2, pat: [0, 3, 5, 4, 2, 4, 5, 7], pasos: 118, dens: 0.27, nave: true, ola: false, ufo: false, ball: false },
        { id: 3, nombre: "Tower District 3D", clase: "Nuevo", dif: "Normal", tema: "ciudad", stars: 3, reqMonedas: 0, bpm: 135, vel: 472, c1: "#1d4ed8", c2: "#091336", piso: "#0a1947", wave: "sawtooth", tr: 4, pat: [0, 4, 2, 5, 4, 2, 1, 4], pasos: 124, dens: 0.29, nave: false, ola: true, ufo: false, ball: false },
        { id: 4, nombre: "Emerald Ruins 3D", clase: "Nuevo", dif: "Normal", tema: "selva", stars: 4, reqMonedas: 0, bpm: 138, vel: 488, c1: "#15803d", c2: "#052e16", piso: "#05331d", wave: "square", tr: 5, pat: [2, 4, 5, 7, 5, 4, 2, 0], pasos: 132, dens: 0.31, nave: true, ola: false, ufo: true, ball: false },
        { id: 5, nombre: "Neon Megapolis 3D", clase: "Nuevo", dif: "Hard", tema: "ciudad", stars: 5, reqMonedas: 0, bpm: 140, vel: 500, c1: "#2563eb", c2: "#0b132b", piso: "#0d1b42", wave: "sawtooth", tr: 3, pat: [0, 2, 5, 7, 5, 3, 2, 4], pasos: 138, dens: 0.32, nave: true, ola: false, ufo: false, ball: true },
        { id: 6, nombre: "Deep Amazon 3D", clase: "Nuevo", dif: "Hard", tema: "selva", stars: 6, reqMonedas: 0, bpm: 144, vel: 515, c1: "#047857", c2: "#022c22", piso: "#033326", wave: "square", tr: 6, pat: [4, 6, 7, 5, 3, 4, 2, 0], pasos: 144, dens: 0.34, nave: true, ola: false, ufo: true, ball: true },
        { id: 7, nombre: "Skybridge 3D", clase: "Nuevo", dif: "Harder", tema: "ciudad", stars: 7, reqMonedas: 0, bpm: 146, vel: 525, c1: "#0369a1", c2: "#082f49", piso: "#072840", wave: "sawtooth", tr: 5, pat: [0, 4, 6, 7, 5, 3, 4, 6], pasos: 150, dens: 0.35, nave: true, ola: true, ufo: false, ball: true },
        { id: 8, nombre: "Temple Canopy 3D", clase: "Nuevo", dif: "Hard", tema: "selva", stars: 6, reqMonedas: 0, bpm: 144, vel: 520, c1: "#0d9488", c2: "#042f2e", piso: "#053635", wave: "sawtooth", tr: 3, pat: [0, 3, 5, 7, 6, 4, 2, 3], pasos: 152, dens: 0.35, nave: true, ola: true, ufo: false, ball: true },
        { id: 9, nombre: "Cyber Towers 3D", clase: "Nuevo", dif: "Harder", tema: "ciudad", stars: 7, reqMonedas: 0, bpm: 148, vel: 535, c1: "#3730a3", c2: "#090d26", piso: "#0e1438", wave: "sawtooth", tr: 7, pat: [4, 5, 7, 5, 3, 4, 2, 0], pasos: 158, dens: 0.37, nave: true, ola: true, ufo: true, ball: false },
        { id: 10, nombre: "Vines & Totems 3D", clase: "Nuevo", dif: "Harder", tema: "selva", stars: 8, reqMonedas: 0, bpm: 150, vel: 548, c1: "#166534", c2: "#051f11", piso: "#072916", wave: "square", tr: 6, pat: [2, 5, 7, 6, 4, 2, 5, 7], pasos: 164, dens: 0.38, nave: true, ola: true, ufo: true, ball: true },
        { id: 11, nombre: "Apex Citadel 3D", clase: "Nuevo", dif: "Insane", tema: "ciudad", stars: 8, reqMonedas: 0, bpm: 154, vel: 562, c1: "#1e40af", c2: "#060c24", piso: "#081233", wave: "sawtooth", tr: 8, pat: [0, 3, 6, 7, 5, 4, 2, 5], pasos: 170, dens: 0.39, nave: true, ola: true, ufo: true, ball: true },
        { id: 12, nombre: "Excelsos Jungle 3D", clase: "Nuevo", dif: "Insane", tema: "selva", stars: 9, reqMonedas: 0, bpm: 158, vel: 575, c1: "#065f46", c2: "#021f18", piso: "#032920", wave: "sawtooth", tr: 7, pat: [4, 7, 5, 6, 3, 5, 7, 4], pasos: 176, dens: 0.40, nave: true, ola: true, ufo: true, ball: true },
        { id: 13, nombre: "DEMON I: Crimson Spire 3D", clase: "Demon", dif: "Easy Demon", tema: "ciudad", stars: 10, reqMonedas: 3, bpm: 164, vel: 595, c1: "#9f1239", c2: "#2b0310", piso: "#380515", wave: "sawtooth", tr: 8, pat: [7, 5, 7, 4, 6, 2, 5, 7], pasos: 186, dens: 0.42, nave: true, ola: true, ufo: true, ball: true },
        { id: 14, nombre: "DEMON II: Obsidian Wilds 3D", clase: "Demon", dif: "Medium Demon", tema: "selva", stars: 10, reqMonedas: 6, bpm: 170, vel: 615, c1: "#881337", c2: "#1f020b", piso: "#29030f", wave: "square", tr: 9, pat: [7, 6, 4, 7, 5, 3, 6, 7], pasos: 196, dens: 0.44, nave: true, ola: true, ufo: true, ball: true },
        { id: 15, nombre: "DEMON III: Excelsos Overlord 3D", clase: "Demon", dif: "Hard Demon", tema: "ciudad", stars: 10, reqMonedas: 10, bpm: 176, vel: 640, c1: "#be123c", c2: "#160108", piso: "#1f020c", wave: "sawtooth", tr: 10, pat: [7, 7, 5, 6, 4, 5, 7, 6], pasos: 210, dens: 0.46, nave: true, ola: true, ufo: true, ball: true }
      ];
      return specs.map((s) => {
        const cell = 48, tokens = [];
        let seed = s.id * 157 + 41;
        const rnd = () => ((seed = (seed * 1664525 + 1013904223) % 4294967296) / 4294967296);
        const c1 = Math.floor(s.pasos * 0.19), c2 = Math.floor(s.pasos * 0.54), c3 = Math.floor(s.pasos * 0.84);
        for (let i = 0; i < s.pasos; i++) {
          if (i === c1 || i === c2 || i === c3) tokens.push("pasadizo_moneda");
          else if (s.nave && i === Math.floor(s.pasos * 0.26)) tokens.push("portal_nave", "pincho", "bloque", "portal_cubo");
          else if (s.ball && i === Math.floor(s.pasos * 0.42)) tokens.push("portal_ball", "pincho", "portal_cubo");
          else if (s.ufo && i === Math.floor(s.pasos * 0.62)) tokens.push("portal_ufo", "bloque", "portal_cubo");
          else if (s.ola && i === Math.floor(s.pasos * 0.76)) tokens.push("portal_ola", "pincho", "portal_cubo");
          else if (rnd() < s.dens) {
            const r = rnd();
            if (r < 0.32) tokens.push("pincho");
            else if (r < 0.54) tokens.push("bloque");
            else if (r < 0.72) tokens.push("escalera");
            else if (r < 0.86) tokens.push("orbe");
            else tokens.push("pad");
          } else tokens.push("vacio");
        }
        const built = buildObjs(tokens, cell, 680);
        return { ...s, cell, objetos: built.objs, metaX: built.metaX };
      });
    }

    const LEVELS = create15Levels3D();
    const audio = new AudioGD();
    let screen = "splash";

    let save = {
      records: {},
      coinsByLv: {},
      jumps: 0,
      castleStage: 1, // 1 a 7 (etapa 7 es el Boss)
      bossWins: 0,
      claimed: [],
      codes: [],
      cubeIdx: 0,
      c1: "#6ee824",
      c2: "#22d3ee",
      customs: [],
      music: true,
      sfx: true,
      vol: 0.85,
      autoRetry: false,
      autoCK: true,
      hb: false
    };

    try {
      const raw = localStorage.getItem("gd_excelsos_3d_v1");
      if (raw) save = { ...save, ...JSON.parse(raw) };
    } catch (_) {}

    function totalCoins() { return Object.values(save.coinsByLv || {}).reduce((s, a) => s + (Array.isArray(a) ? a.length : 0), 0); }
    function totalStars() { return LEVELS.reduce((s, lv) => s + ((save.records[lv.id] || 0) >= 100 ? lv.stars : 0), 0); }
    function demonsWon() { return [13, 14, 15].filter((id) => (save.records[id] || 0) >= 100).length; }
    function unlocked(t, v) {
      if (t === "free") return true;
      if (t === "stars") return totalStars() >= v;
      if (t === "coins") return totalCoins() >= v;
      if (t === "jumps") return save.jumps >= v;
      if (t === "demons") return demonsWon() >= v;
      return true;
    }

    function persist() {
      try { localStorage.setItem("gd_excelsos_3d_v1", JSON.stringify(save)); } catch (_) {}
      audio.music = save.music; audio.sfx = save.sfx; audio.vol = save.vol;
      document.getElementById("st-stars").textContent = `⭐ ${totalStars()}`;
      document.getElementById("st-coins").textContent = `🪙 ${totalCoins()}`;
      document.getElementById("st-jumps").textContent = `Jumps: ${save.jumps}`;
    }
    persist();

    function allLevels() {
      const ex = (save.customs || []).map((c, i) => {
        const objs = [], cell = 48;
        let cIdx = 0;
        (c.cols || []).forEach((col, ci) => {
          const x = 640 + ci * cell * 3.4;
          if (col.top && col.top !== "vacio") {
            if (col.top === "moneda" && cIdx < 3) { cIdx++; objs.push({ tipo: "moneda", idMoneda: `${cIdx}`, x, fila: 2.6, usado: false }); }
            else objs.push({ tipo: col.top, x, fila: 2.2 });
          }
          if (col.bot && col.bot !== "vacio") {
            if (col.bot === "moneda" && cIdx < 3) { cIdx++; objs.push({ tipo: "moneda", idMoneda: `${cIdx}`, x, fila: 0.5, usado: false }); }
            else objs.push({ tipo: col.bot, x, fila: 0 });
          }
        });
        return {
          id: 100 + i, nombre: c.name || `Custom ${i + 1}`, clase: "Nuevo", dif: "Custom", tema: "ciudad", stars: 3, reqMonedas: 0,
          bpm: 142, vel: 495, c1: "#1d4ed8", c2: "#0f172a", piso: "#090d16", wave: "sawtooth", tr: 3, pat: [0, 2, 4, 5, 4, 2, 3, 5],
          cell, objetos: objs, metaX: 640 + Math.max(12, (c.cols || []).length) * cell * 3.4 + 340
        };
      });
      return [...LEVELS, ...ex];
    }

    const stage = document.getElementById("stage");
    const ctx = stage.getContext("2d");
    const prevC = document.getElementById("prev-canvas");
    const pCtx = prevC.getContext("2d");

    function resize() {
      const dpr = Math.min(window.devicePixelRatio || 1, 2);
      stage.width = Math.floor(window.innerWidth * dpr);
      stage.height = Math.floor(window.innerHeight * dpr);
      ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    }
    window.addEventListener("resize", resize);
    resize();

    function floorY() { return window.innerHeight - Math.max(92, Math.floor(window.innerHeight * 0.19)); }

    const bgCritters = Array.from({ length: 14 }, (_, i) => ({
      x: (i * 170) % 1400, yR: 0.15 + ((i * 37) % 68) / 100, sz: 20 + (i % 4) * 9,
      spd: 55 + (i % 5) * 26, rot: i * 0.7, rSpd: (i % 2 === 0 ? 1 : -1) * (0.8 + (i % 3) * 0.5), kind: i % 3
    }));

    function drawCube(c, cx, cy, sz, rot, idx, c1, c2) {
      c.save(); c.translate(cx, cy); c.rotate(rot);
      const h = sz / 2;
      c.fillStyle = c1; c.strokeStyle = "#04102e"; c.lineWidth = 3;
      c.beginPath(); c.roundRect(-h, -h, sz, sz, 6); c.fill(); c.stroke();
      c.fillStyle = c2; c.strokeStyle = "#04102e"; c.lineWidth = 2;
      const p = idx % 8;
      if (p === 0) { c.fillRect(-h * 0.52, -h * 0.42, sz * 0.24, sz * 0.24); c.fillRect(h * 0.1, -h * 0.42, sz * 0.24, sz * 0.24); c.fillRect(-h * 0.48, h * 0.12, sz * 0.54, sz * 0.18); }
      else if (p === 1) { c.beginPath(); c.moveTo(0, -h * 0.58); c.lineTo(h * 0.58, 0); c.lineTo(0, h * 0.58); c.lineTo(-h * 0.58, 0); c.closePath(); c.fill(); c.stroke(); }
      else if (p === 2) { c.fillRect(-h * 0.62, -h * 0.28, sz * 0.62, sz * 0.26); c.strokeRect(-h * 0.62, -h * 0.28, sz * 0.62, sz * 0.26); }
      else if (p === 3) { c.fillRect(-h * 0.16, -h * 0.64, sz * 0.16, sz * 0.64); c.fillRect(-h * 0.64, -h * 0.16, sz * 0.64, sz * 0.16); }
      else if (p === 4) { c.beginPath(); c.arc(0, 0, sz * 0.28, 0, Math.PI * 2); c.fill(); c.stroke(); c.fillStyle = c1; c.beginPath(); c.arc(0, 0, sz * 0.12, 0, Math.PI * 2); c.fill(); }
      else if (p === 5) { for (let a = 0; a < 4; a++) { c.save(); c.rotate((a * Math.PI) / 4); c.fillRect(-h * 0.45, -h * 0.45, sz * 0.45, sz * 0.45); c.restore(); } }
      else if (p === 6) { c.beginPath(); c.moveTo(-h * 0.4, -h * 0.55); c.lineTo(h * 0.15, -h * 0.05); c.lineTo(-h * 0.05, h * 0.05); c.lineTo(h * 0.42, h * 0.55); c.lineTo(-h * 0.12, h * 0.06); c.lineTo(h * 0.06, -h * 0.04); c.closePath(); c.fill(); }
      else { c.beginPath(); c.moveTo(-h * 0.55, h * 0.35); c.lineTo(-h * 0.55, -h * 0.35); c.lineTo(-h * 0.2, 0); c.lineTo(0, -h * 0.45); c.lineTo(h * 0.2, 0); c.lineTo(h * 0.55, -h * 0.35); c.lineTo(h * 0.55, h * 0.35); c.closePath(); c.fill(); c.stroke(); }
      c.restore();
    }

    // Personajes Mario y Luigi estilizados para las 7 etapas del castillo
    function drawMarioOrLuigi(c, cx, cy, sz, isLuigi) {
      const hat = isLuigi ? "#16a34a" : "#dc2626";
      const shirt = isLuigi ? "#22c55e" : "#ef4444";
      const overalls = "#2563eb";
      const skin = "#fed7aa";
      const h = sz / 2;

      c.save(); c.translate(cx, cy);
      // Cuerpo / overol
      c.fillStyle = overalls; c.strokeStyle = "#090d16"; c.lineWidth = 2.5;
      c.beginPath(); c.roundRect(-h * 0.55, -h * 0.05, sz * 0.55, h * 1.05, 6); c.fill(); c.stroke();
      // Camisa / brazos
      c.fillStyle = shirt;
      c.fillRect(-h * 0.72, -h * 0.02, sz * 0.72, h * 0.42);
      // Cabeza
      c.fillStyle = skin;
      c.beginPath(); c.arc(0, -h * 0.42, h * 0.46, 0, Math.PI * 2); c.fill(); c.stroke();
      // Gorra con visera
      c.fillStyle = hat;
      c.beginPath(); c.arc(0, -h * 0.52, h * 0.48, Math.PI, 0); c.fill(); c.stroke();
      c.fillRect(-h * 0.1, -h * 0.56, h * 0.72, h * 0.16);
      // Bigote
      c.fillStyle = "#451a03";
      c.fillRect(h * 0.05, -h * 0.28, h * 0.36, h * 0.12);
      c.restore();
    }

    function drawShip(c, cx, cy, sz, rot, c1, c2, inv) {
      c.save(); c.translate(cx, cy); c.rotate(rot); if (inv) c.scale(1, -1);
      c.fillStyle = c1; c.strokeStyle = "#ffffff"; c.lineWidth = 2.5;
      c.beginPath(); c.moveTo(sz * 0.65, 0); c.lineTo(-sz * 0.52, -sz * 0.36); c.lineTo(-sz * 0.32, 0); c.lineTo(-sz * 0.52, sz * 0.36); c.closePath(); c.fill(); c.stroke();
      c.fillStyle = c2; c.beginPath(); c.arc(sz * 0.08, 0, sz * 0.15, 0, Math.PI * 2); c.fill();
      c.restore();
    }

    function drawWave(c, cx, cy, sz, rot, c1) {
      c.save(); c.translate(cx, cy); c.rotate(rot);
      c.fillStyle = c1; c.strokeStyle = "#ffffff"; c.lineWidth = 2.5;
      c.beginPath(); c.moveTo(sz * 0.56, 0); c.lineTo(-sz * 0.48, -sz * 0.42); c.lineTo(-sz * 0.24, 0); c.lineTo(-sz * 0.48, sz * 0.42); c.closePath(); c.fill(); c.stroke();
      c.restore();
    }

    function drawUFO(c, cx, cy, sz, c1, c2) {
      c.save(); c.translate(cx, cy);
      c.fillStyle = "rgba(255,255,255,0.35)"; c.strokeStyle = "#ffffff"; c.lineWidth = 2;
      c.beginPath(); c.arc(0, -sz * 0.06, sz * 0.28, Math.PI, 0); c.fill(); c.stroke();
      c.fillStyle = c1; c.beginPath(); c.ellipse(0, sz * 0.05, sz * 0.55, sz * 0.22, 0, 0, Math.PI * 2); c.fill(); c.stroke();
      c.fillStyle = c2; c.beginPath(); c.arc(0, sz * 0.05, 3.5, 0, Math.PI * 2); c.fill();
      c.restore();
    }

    function drawBall(c, cx, cy, sz, rot, c1, c2) {
      c.save(); c.translate(cx, cy); c.rotate(rot);
      c.fillStyle = c1; c.strokeStyle = "#ffffff"; c.lineWidth = 2.5;
      c.beginPath(); c.arc(0, 0, sz * 0.46, 0, Math.PI * 2); c.fill(); c.stroke();
      c.fillStyle = c2;
      for (let i = 0; i < 6; i++) { const a = (i * Math.PI) / 3; c.beginPath(); c.arc(Math.cos(a) * sz * 0.24, Math.sin(a) * sz * 0.24, 3.2, 0, Math.PI * 2); c.fill(); }
      c.restore();
    }

    // Escenografía con efecto 3D (edificios con cara lateral/techo en perspectiva o selva con árboles/lianas en profundidad)
    function draw3DScenery(c, w, sy, scrollX, theme) {
      if (theme === "selva") {
        // Capa lejana 3D de selva
        const farW = 140, offFar = -(scrollX * 0.2) % farW;
        for (let x = offFar - farW; x < w + farW; x += farW) {
          c.fillStyle = "rgba(4, 58, 42, 0.55)";
          c.fillRect(x + 28, sy - 220, 44, 220);
          c.beginPath(); c.arc(x + 50, sy - 225, 56, 0, Math.PI * 2); c.fill();
        }
        // Capa media 3D con volumen
        const midW = 210, offMid = -(scrollX * 0.42) % midW;
        for (let x = offMid - midW; x < w + midW; x += midW) {
          c.fillStyle = "rgba(6, 95, 70, 0.72)";
          c.fillRect(x + 40, sy - 155, 34, 155);
          c.fillStyle = "#10b981";
          c.beginPath(); c.arc(x + 57, sy - 165, 48, 0, Math.PI * 2); c.fill();
          c.strokeStyle = "rgba(255,255,255,0.22)"; c.lineWidth = 2; c.stroke();
        }
      } else {
        // Capa lejana 3D de edificios
        const bFar = 130, offF = -(scrollX * 0.18) % bFar;
        for (let x = offF - bFar; x < w + bFar; x += bFar) {
          const bh = 140 + ((Math.abs(Math.floor((x + scrollX * 0.18) / bFar)) * 47) % 120);
          c.fillStyle = "rgba(15, 23, 42, 0.58)";
          c.fillRect(x + 15, sy - bh, 78, bh);
          // Cara 3D derecha
          c.fillStyle = "rgba(56, 189, 248, 0.16)";
          c.beginPath();
          c.moveTo(x + 93, sy - bh); c.lineTo(x + 111, sy - bh - 14);
          c.lineTo(x + 111, sy - 14); c.lineTo(x + 93, sy);
          c.closePath(); c.fill();
        }
        // Edificios cercanos con techo/profundidad 3D y ventanas
        const bNear = 190, offN = -(scrollX * 0.38) % bNear;
        for (let x = offN - bNear; x < w + bNear; x += bNear) {
          const idx = Math.abs(Math.floor((x + scrollX * 0.38) / bNear));
          const bh = 110 + ((idx * 63) % 130);
          c.fillStyle = "rgba(9, 17, 46, 0.82)";
          c.strokeStyle = "rgba(147, 197, 253, 0.38)";
          c.lineWidth = 2;
          c.fillRect(x + 24, sy - bh, 92, bh);
          c.strokeRect(x + 24, sy - bh, 92, bh);

          // Cara superior 3D
          c.fillStyle = "rgba(96, 165, 250, 0.28)";
          c.beginPath();
          c.moveTo(x + 24, sy - bh); c.lineTo(x + 42, sy - bh - 16);
          c.lineTo(x + 134, sy - bh - 16); c.lineTo(x + 116, sy - bh);
          c.closePath(); c.fill(); c.stroke();

          // Ventanas
          c.fillStyle = "rgba(255, 209, 102, 0.35)";
          for (let wy = sy - bh + 18; wy < sy - 20; wy += 28) {
            c.fillRect(x + 38, wy, 14, 12);
            c.fillRect(x + 64, wy, 14, 12);
            c.fillRect(x + 90, wy, 14, 12);
          }
        }
      }
    }

    let loadP = 0;
    const spInt = setInterval(() => {
      loadP = Math.min(100, loadP + 16);
      document.getElementById("splash-fill").style.width = `${loadP}%`;
      if (loadP >= 100) {
        clearInterval(spInt);
        document.getElementById("splash-txt").textContent = "LISTO";
        document.getElementById("btn-splash-go").style.display = "inline-block";
      }
    }, 80);

    document.getElementById("btn-splash-go").onclick = () => {
      audio.unlock();
      document.getElementById("splash").classList.add("hidden");
      goMenu();
    };

    function closeAll() {
      document.querySelectorAll(".modal-bg").forEach((m) => m.classList.remove("visible"));
      document.getElementById("carousel-screen").classList.remove("visible");
    }

    function goMenu() {
      screen = "menu";
      closeAll();
      document.getElementById("end-modal").classList.remove("visible");
      document.getElementById("hud").classList.remove("visible");
      document.getElementById("castle-pad").classList.remove("visible");
      document.getElementById("main-menu").classList.add("visible");
      persist();
    }

    function openCarousel() {
      closeAll();
      document.getElementById("main-menu").classList.remove("visible");
      const track = document.getElementById("carousel-track");
      track.innerHTML = "";
      const coins = totalCoins();
      allLevels().forEach((lv) => {
        const rec = save.records[lv.id] || 0;
        const earned = save.coinsByLv[lv.id] || [];
        const locked = (lv.reqMonedas || 0) > coins;
        const card = document.createElement("div");
        card.className = "lv-card" + (lv.clase === "Demon" ? " demon" : "");
        card.innerHTML = `
          <div class="lv-top">
            <span>Nv.${lv.id} · ${lv.tema.toUpperCase()}</span>
            <span class="badge ${lv.clase === "Demon" ? "demon" : ""}">${lv.clase}</span>
          </div>
          <div style="font-size:19px; font-weight:950;">${lv.nombre}</div>
          <div style="font-size:12px; font-weight:800;">${lv.clase === "Demon" ? "😈" : "😀"} ${lv.dif} · ⭐ ${lv.stars} · ${lv.bpm} BPM</div>
          <div style="font-size:12px; color:#cbd5e1;">Récord: ${rec}% · 🪙 ${earned.length}/3</div>
          <div class="bar-bg"><div style="width:${rec}%"></div></div>
          ${locked
            ? `<div style="font-size:12px; font-weight:900; color:#fda4af;">🔒 Requiere ${lv.reqMonedas} 🪙 (tienes ${coins})</div>`
            : `<button class="btn btn-green">Jugar Nivel</button>`
          }
        `;
        if (!locked) card.querySelector("button").onclick = () => startLv(lv.id, true);
        track.appendChild(card);
      });
      document.getElementById("carousel-screen").classList.add("visible");
    }

    document.getElementById("arr-l").onclick = () => document.getElementById("carousel-track").scrollBy({ left: -320, behavior: "smooth" });
    document.getElementById("arr-r").onclick = () => document.getElementById("carousel-track").scrollBy({ left: 320, behavior: "smooth" });

    function renderIconKit() {
      const grid = document.getElementById("icon-grid"), s1 = document.getElementById("sw-1"), s2 = document.getElementById("sw-2");
      grid.innerHTML = ""; s1.innerHTML = ""; s2.innerHTML = "";
      CUBES.forEach((cb) => {
        const ok = unlocked(cb.reqType, cb.reqVal);
        const item = document.createElement("div");
        item.className = "icon-item" + (save.cubeIdx === cb.index ? " sel" : "") + (!ok ? " lock" : "");
        const mc = document.createElement("canvas"); mc.width = 42; mc.height = 42;
        drawCube(mc.getContext("2d"), 21, 21, 30, 0, cb.index, save.c1, save.c2);
        item.appendChild(mc);
        const lb = document.createElement("div"); lb.textContent = ok ? cb.name : `🔒 ${cb.label}`;
        item.appendChild(lb);
        item.onclick = () => {
          document.getElementById("prev-name").textContent = cb.name;
          document.getElementById("prev-req").textContent = ok ? "Desbloqueado" : `Requiere: ${cb.label}`;
          if (ok) { save.cubeIdx = cb.index; persist(); renderIconKit(); }
        };
        grid.appendChild(item);
      });
      COLORS.forEach((sw) => {
        const ok = unlocked(sw.reqType, sw.reqVal);
        const b1 = document.createElement("button");
        b1.className = "swatch" + (save.c1 === sw.hex ? " sel" : "") + (!ok ? " lock" : "");
        b1.style.background = sw.hex;
        b1.onclick = () => { if (!ok) { document.getElementById("prev-req").textContent = `Bloqueado (${sw.reqVal} ${sw.reqType})`; return; } save.c1 = sw.hex; persist(); renderIconKit(); };
        s1.appendChild(b1);
        const b2 = document.createElement("button");
        b2.className = "swatch" + (save.c2 === sw.hex ? " sel" : "") + (!ok ? " lock" : "");
        b2.style.background = sw.hex;
        b2.onclick = () => { if (!ok) { document.getElementById("prev-req").textContent = `Bloqueado (${sw.reqVal} ${sw.reqType})`; return; } save.c2 = sw.hex; persist(); renderIconKit(); };
        s2.appendChild(b2);
      });
      pCtx.clearRect(0, 0, prevC.width, prevC.height);
      drawCube(pCtx, 46, 46, 50, 0, save.cubeIdx, save.c1, save.c2);
    }

    let tool = "pincho";
    let cols = Array.from({ length: 28 }, () => ({ top: "vacio", bot: "vacio" }));
    cols[3].bot = "pincho"; cols[6].bot = "pad"; cols[7].top = "moneda"; cols[11].bot = "portal_nave"; cols[19].bot = "portal_ola"; cols[23].top = "moneda"; cols[25].bot = "portal_cubo";
    const T_ICON = { pincho: "▲", bloque: "■", pad: "⏫", orbe: "●", moneda: "🪙", portal_nave: "✈", portal_ola: "〰", portal_ufo: "🛸", portal_ball: "⚽", portal_cubo: "▣", portal_grav: "↕", vacio: "·" };

    function renderEditor(msg = "") {
      document.querySelectorAll("[data-tool]").forEach((b) => { b.classList.toggle("active", b.dataset.tool === tool); b.onclick = () => { tool = b.dataset.tool; renderEditor(""); }; });
      const g = document.getElementById("ed-grid"); g.innerHTML = "";
      ["top", "bot"].forEach((lane) => {
        const r = document.createElement("div"); r.className = "ed-row";
        cols.forEach((c) => {
          const sl = document.createElement("div"); sl.className = "ed-cell"; sl.textContent = T_ICON[c[lane]] || "·";
          sl.onclick = () => { c[lane] = tool; renderEditor(""); };
          r.appendChild(sl);
        });
        g.appendChild(r);
      });
      document.getElementById("ed-msg").textContent = msg;
    }

    function renderVault() {
      const box = document.getElementById("vault-quests"); box.innerHTML = "";
      const qs = [
        { id: "q1", t: "Completa 100 Jumps", ok: save.jumps >= 100, rew: "+150 Jumps" },
        { id: "q2", t: "Consigue 3 Monedas en pasadizos 3D", ok: totalCoins() >= 3, rew: "Demon I listo" },
        { id: "q3", t: "Cruza las 7 etapas del Castillo y vence al Boss", ok: save.bossWins >= 1, rew: "+250 Jumps" }
      ];
      qs.forEach((q) => {
        const cl = save.claimed.includes(q.id);
        const row = document.createElement("div");
        row.style.cssText = "background:rgba(255,255,255,0.06);border:1.5px solid rgba(255,255,255,0.25);border-radius:12px;padding:10px;display:flex;justify-content:space-between;align-items:center;gap:8px;";
        row.innerHTML = `<div><div style="font-weight:900;font-size:13px;">${q.t}</div><div style="font-size:11px;color:#ffd166;">${q.rew}</div></div><button class="btn ${q.ok && !cl ? "btn-green" : ""}">${cl ? "Listo" : q.ok ? "Reclamar" : "Pendiente"}</button>`;
        row.querySelector("button").onclick = () => { if (q.ok && !cl) { save.claimed.push(q.id); save.jumps += 150; persist(); renderVault(); } };
        box.appendChild(row);
      });
    }

    let lvNow = null, att = 1, lvJumps = 0, prac = false, ck = null, autoCKX = 0, hold = false, mL = false, mR = false, camX = 0, sparks = [];
    let p = { x: 150, y: 0, vy: 0, sz: 42, mode: "cubo", inv: false, ground: false, rot: 0, dead: false };

    // Estado del Castillo Mario y Luigi (7 etapas: 1..6 recorrido con pinchos/plataformas, 7 = Boss)
    let castle = {
      stage: 1, // 1..7
      luigi: false,
      camX: 0,
      px: 110,
      py: 0,
      vy: 0,
      ground: true,
      bossHP: 100,
      shots: [],
      cd: 1.3
    };

    function boom(x, y, col, n) {
      for (let i = 0; i < n; i++) {
        const a = Math.random() * Math.PI * 2, sp = 90 + Math.random() * 230;
        sparks.push({ x, y, vx: Math.cos(a) * sp, vy: Math.sin(a) * sp - 60, sz: 4 + Math.random() * 5, col, life: 0.45 });
      }
    }

    function startLv(id, resetA) {
      const lv = allLevels().find((x) => x.id === id); if (!lv) return;
      lvNow = lv; if (resetA) att = 1; lvJumps = 0; ck = null; screen = "playing";
      closeAll(); document.getElementById("main-menu").classList.remove("visible"); document.getElementById("end-modal").classList.remove("visible"); document.getElementById("castle-pad").classList.remove("visible"); document.getElementById("hud").classList.add("visible");
      resetRun();
    }

    function resetRun() {
      const sy = floorY();
      p.sz = Math.max(34, Math.min(46, Math.floor(lvNow.cell * 0.9)));
      p.x = Math.min(165, Math.max(76, Math.floor(window.innerWidth * 0.2)));
      p.mode = "cubo"; p.inv = false; lvJumps = 0; audio.resetStep();
      if (prac && ck) { camX = ck.camX; p.y = Math.min(sy - p.sz, Math.max(14, ck.y)); p.vy = ck.vy; p.rot = ck.rot; p.mode = ck.mode; p.inv = ck.inv; autoCKX = camX; }
      else { camX = 0; p.y = sy - p.sz; p.vy = 0; p.rot = 0; autoCKX = 0; }
      p.ground = false; p.dead = false; sparks = [];
      lvNow.objetos.forEach((o) => (o.usado = false));
      document.getElementById("hud-coins").textContent = `🪙 ${(save.coinsByLv[lvNow.id] || []).length}/3`;
      document.getElementById("hud-jumps").textContent = "Jumps: 0";
      document.getElementById("hud-att").textContent = `Intento ${att}`;
      document.getElementById("hud-fill").style.width = "0%";
      document.getElementById("hud-pct").textContent = "0%";
    }

    function loadCastleStage(stNum) {
      const sy = floorY();
      castle.stage = stNum;
      // Alterna automáticamente entre Mario (impares) y Luigi (pares), y permite cambiar con botón/tecla
      castle.luigi = (stNum % 2 === 0);
      castle.camX = 0;
      castle.px = 110;
      castle.py = sy - 44;
      castle.vy = 0;
      castle.ground = true;
      castle.bossHP = 100;
      castle.shots = [];
      castle.cd = 1.25;
      const who = castle.luigi ? "LUIGI" : "MARIO";
      document.getElementById("hud-coins").textContent = `${who} · Etapa ${stNum}/7`;
      document.getElementById("hud-fill").style.width = `${Math.round((stNum / 7) * 100)}%`;
      document.getElementById("hud-pct").textContent = stNum === 7 ? "BOSS FINAL" : `ETAPA ${stNum}/7`;
    }

    function startCastle() {
      closeAll();
      document.getElementById("main-menu").classList.remove("visible");
      document.getElementById("end-modal").classList.remove("visible");
      document.getElementById("hud").classList.add("visible");
      document.getElementById("castle-pad").classList.add("visible");
      screen = "castle";
      loadCastleStage(1);
    }

    function countJump() { lvJumps++; save.jumps++; persist(); document.getElementById("hud-jumps").textContent = `Jumps: ${lvJumps}`; }
    function jumpAct(orb = false) {
      if (!p.ground && !orb) return;
      p.vy = (p.inv ? 1 : -1) * (orb ? 760 : 675); p.ground = false; countJump();
      if (orb) audio.orb(); else audio.jump();
    }

    function endRun(win, pct) {
      if (p.dead) return; p.dead = true;
      if (win) {
        audio.win(); boom(p.x + p.sz / 2, p.y + p.sz / 2, "#6ee824", 26);
        save.records[lvNow.id] = 100; persist();
        document.getElementById("end-title").textContent = "¡Completado!";
        document.getElementById("end-desc").textContent = `${lvNow.nombre} · Jumps: ${lvJumps} · 🪙 ${(save.coinsByLv[lvNow.id] || []).length}/3`;
        const idx = LEVELS.findIndex((n) => n.id === lvNow.id);
        document.getElementById("end-next").style.display = idx >= 0 && idx < LEVELS.length - 1 ? "inline-block" : "none";
        document.getElementById("end-modal").classList.add("visible");
      } else {
        audio.crash(); boom(p.x + p.sz / 2, p.y + p.sz / 2, save.c1, 22);
        if (!prac && pct > (save.records[lvNow.id] || 0)) { save.records[lvNow.id] = pct; persist(); }
        if (save.autoRetry) { att++; setTimeout(() => resetRun(), 250); return; }
        document.getElementById("end-title").textContent = "¡Chocaste!";
        document.getElementById("end-desc").textContent = `${pct}% · Intento ${att} · Jumps: ${lvJumps}`;
        document.getElementById("end-next").style.display = "none";
        document.getElementById("end-modal").classList.add("visible");
      }
    }

    function updCastle(dt) {
      const sy = floorY();
      const spd = 320;
      if (mL) castle.px -= spd * dt;
      if (mR) castle.px += spd * dt;
      castle.px = Math.max(40, Math.min(1650, castle.px));

      castle.vy += 2100 * dt;
      castle.py += castle.vy * dt;
      castle.ground = false;
      if (castle.py + 44 >= sy) { castle.py = sy - 44; castle.vy = 0; castle.ground = true; }

      castle.camX = Math.max(0, Math.min(1750 - window.innerWidth, castle.px - window.innerWidth * 0.34));

      // Pinchos en etapas 1..6 para avanzar al portal de la siguiente etapa
      if (castle.stage < 7) {
        const spikeX = 760 + (castle.stage % 3) * 140;
        if (Math.abs(castle.px + 20 - (spikeX + 24)) < 24 && castle.py + 44 > sy - 26) {
          audio.crash();
          castle.px = 110;
          return;
        }
        const gateX = 1480;
        if (castle.px >= gateX) {
          audio.portal();
          loadCastleStage(castle.stage + 1);
        }
      } else {
        // Etapa 7: Boss final del castillo
        const bx = 1320, by = sy - 116;
        castle.cd -= dt;
        if (castle.cd <= 0) {
          castle.cd = 1.3;
          castle.shots.push({ x: bx - 18, y: sy - 32, vx: -370 });
        }
        for (let i = castle.shots.length - 1; i >= 0; i--) {
          const s = castle.shots[i];
          s.x += s.vx * dt;
          if (s.x < castle.camX - 50) { castle.shots.splice(i, 1); continue; }
          if (Math.abs(s.x - (castle.px + 22)) < 26 && Math.abs(s.y - (castle.py + 22)) < 26) {
            audio.crash();
            castle.px = 110;
            castle.shots = [];
            break;
          }
        }
        if (castle.px + 44 > bx - 25 && castle.px < bx + 65 && castle.py + 44 >= by - 10 && castle.py + 44 <= by + 34 && castle.vy > 0) {
          castle.bossHP = Math.max(0, castle.bossHP - 25);
          castle.vy = -590;
          audio.orb();
          document.getElementById("hud-pct").textContent = `BOSS HP: ${castle.bossHP}%`;
          if (castle.bossHP <= 0) {
            audio.win();
            save.bossWins++;
            persist();
            document.getElementById("hud-pct").textContent = "¡BOSS DERROTADO! (7/7)";
            castle.bossHP = 100;
            castle.px = 110;
          }
        }
      }
    }

    function update(dt) {
      for (let i = sparks.length - 1; i >= 0; i--) { const s = sparks[i]; s.x += s.vx * dt; s.y += s.vy * dt; s.vy += 680 * dt; s.life -= dt; if (s.life <= 0) sparks.splice(i, 1); }
      if (screen === "menu" || screen === "splash") {
        const w = window.innerWidth;
        for (const r of bgCritters) { r.x += r.spd * dt; r.rot += r.rSpd * dt; if (r.x > w + 60) r.x = -50; }
        return;
      }
      if (screen === "castle") { updCastle(dt); return; }
      if (screen !== "playing" || !lvNow || p.dead) return;

      const sy = floorY(), cell = lvNow.cell, mx = camX + p.x;
      const pct = Math.min(100, Math.max(0, Math.floor(((mx - 150) / (lvNow.metaX - 150)) * 100)));
      camX += lvNow.vel * dt;
      audio.follow(camX + p.x, lvNow.metaX, lvNow);

      if (prac && save.autoCK && camX - autoCKX >= 650) { autoCKX = camX; ck = { camX, y: p.y, vy: p.vy, rot: p.rot, mode: p.mode, inv: p.inv }; }
      const yP = p.y, grav = 2150;

      if (p.mode === "ola") {
        p.vy = (hold ? -lvNow.vel * 0.92 : lvNow.vel * 0.92) * (p.inv ? -1 : 1); p.y += p.vy * dt;
        if (p.y < 14) p.y = 14; if (p.y + p.sz >= sy) p.y = sy - p.sz; p.rot = (p.vy / Math.max(1, lvNow.vel)) * 0.68;
      } else if (p.mode === "nave") {
        const s = p.inv ? -1 : 1; p.vy += (hold ? -1550 * s : 1250 * s) * dt; p.vy = Math.max(-440, Math.min(440, p.vy)); p.y += p.vy * dt;
        if (p.y < 14) { p.y = 14; p.vy = 0; } if (p.y + p.sz >= sy) { p.y = sy - p.sz; p.vy = 0; } p.rot = (p.vy / 440) * 0.45;
      } else if (p.mode === "ufo") {
        p.vy += (p.inv ? -grav * 0.85 : grav * 0.85) * dt; p.y += p.vy * dt;
        if (p.y < 14) { p.y = 14; p.vy = 0; } if (p.y + p.sz >= sy) { p.y = sy - p.sz; p.vy = 0; } p.rot = 0;
      } else if (p.mode === "ball") {
        p.vy += (p.inv ? -grav * 1.15 : grav * 1.15) * dt; p.y += p.vy * dt; p.ground = false;
        if (!p.inv && p.y + p.sz >= sy) { p.y = sy - p.sz; p.vy = 0; p.ground = true; }
        else if (p.inv && p.y <= 18) { p.y = 18; p.vy = 0; p.ground = true; }
        p.rot += (p.inv ? -9 : 9) * dt;
      } else {
        p.vy += (p.inv ? -grav : grav) * dt; p.y += p.vy * dt; p.ground = false;
        if (!p.inv && p.y + p.sz >= sy) { p.y = sy - p.sz; p.vy = 0; p.ground = true; }
        else if (p.inv && p.y <= 18) { p.y = 18; p.vy = 0; p.ground = true; }
        if (!p.ground) p.rot += (p.inv ? -6.4 : 6.4) * dt;
        else { const q = Math.PI / 2; p.rot += (Math.round(p.rot / q) * q - p.rot) * Math.min(1, 18 * dt); }
        if (hold && p.ground) jumpAct(false);
      }

      document.getElementById("hud-fill").style.width = `${pct}%`;
      document.getElementById("hud-pct").textContent = `${pct}%`;
      if (camX + p.x >= lvNow.metaX) { endRun(true, 100); return; }

      const pad = p.sz * 0.18, jL = camX + p.x + pad, jR = camX + p.x + p.sz - pad, jT = p.y + pad, jB = p.y + p.sz - pad;
      for (const obj of lvNow.objetos) {
        const ox = obj.x, oy = sy - (obj.fila + 1) * cell;
        if (ox + cell * 2 < jL - 100 || ox - cell * 2 > jR + 1200) continue;
        if (obj.tipo === "moneda" && !obj.usado) {
          const cy = sy - obj.fila * cell - cell * 0.5;
          if (Math.hypot(ox + cell * 0.5 - (camX + p.x + p.sz * 0.5), cy - (p.y + p.sz * 0.5)) < cell * 0.88) {
            obj.usado = true; audio.coin();
            if (!save.coinsByLv[lvNow.id]) save.coinsByLv[lvNow.id] = [];
            if (!save.coinsByLv[lvNow.id].includes(obj.idMoneda)) { save.coinsByLv[lvNow.id].push(obj.idMoneda); persist(); }
            document.getElementById("hud-coins").textContent = `🪙 ${(save.coinsByLv[lvNow.id] || []).length}/3`;
          }
        } else if (["portal_nave", "portal_ola", "portal_ufo", "portal_ball", "portal_cubo"].includes(obj.tipo)) {
          if (jR > ox && jL < ox + cell && jB > oy - cell * 1.4 && jT < oy + cell) { const nm = obj.tipo.replace("portal_", ""); if (p.mode !== nm) { p.mode = nm; p.vy = 0; audio.portal(); } }
        } else if (obj.tipo === "portal_grav") {
          if (jR > ox && jL < ox + cell && jB > oy - cell * 1.4 && jT < oy + cell && !obj.usado) { obj.usado = true; p.inv = !p.inv; p.vy = 0; audio.portal(); }
        } else if (obj.tipo === "pad") {
          if (jR > ox && jL < ox + cell && jB > oy + cell * 0.65 && jT < oy + cell && !obj.usado) { obj.usado = true; p.vy = (p.inv ? 1 : -1) * 910; p.ground = false; audio.pad(); }
        } else if (obj.tipo === "bloque") {
          if (jR > ox && jL < ox + cell && jB > oy && jT < oy + cell) {
            if ((p.mode === "cubo" || p.mode === "ball") && !p.inv && yP + p.sz <= oy + 15 && p.vy >= 0) { p.y = oy - p.sz; p.vy = 0; p.ground = true; }
            else if ((p.mode === "cubo" || p.mode === "ball") && p.inv && yP >= oy + cell - 15 && p.vy <= 0) { p.y = oy + cell; p.vy = 0; p.ground = true; }
            else { endRun(false, pct); return; }
          }
        } else if (obj.tipo === "pincho") {
          if (jR > ox + cell * 0.24 && jL < ox + cell * 0.76 && jB > oy + cell * 0.25 && jT < oy + cell) { endRun(false, pct); return; }
        } else if (obj.tipo === "orbe") {
          const cx = ox + cell * 0.5, cy = sy - obj.fila * cell - cell * 0.5;
          if (Math.hypot(cx - (camX + p.x + p.sz * 0.5), cy - (p.y + p.sz * 0.5)) < cell * 0.78 && hold && !obj.usado) {
            obj.usado = true;
            if (p.mode === "nave" || p.mode === "ufo") { p.vy = (p.inv ? 1 : -1) * 440; countJump(); audio.orb(); }
            else if (p.mode === "ball") { p.inv = !p.inv; p.vy = 0; countJump(); audio.orb(); }
            else jumpAct(true);
          }
        }
      }
    }

    function draw() {
      const w = window.innerWidth, h = window.innerHeight, sy = floorY();
      if (screen === "menu" || screen === "splash") {
        const g = ctx.createLinearGradient(0, 0, 0, h); g.addColorStop(0, "#0a3fa8"); g.addColorStop(1, "#031233");
        ctx.fillStyle = g; ctx.fillRect(0, 0, w, h);
        ctx.strokeStyle = "rgba(255,255,255,0.08)"; ctx.lineWidth = 1.5;
        const gr = 58, off = -((performance.now() * 0.05) % gr);
        for (let x = off; x < w; x += gr) { ctx.beginPath(); ctx.moveTo(x, 0); ctx.lineTo(x, h); ctx.stroke(); }
        for (let y = 0; y < h; y += gr) { ctx.beginPath(); ctx.moveTo(0, y); ctx.lineTo(w, y); ctx.stroke(); }
        ctx.save(); ctx.globalAlpha = 0.32;
        for (const r of bgCritters) {
          const ry = h * r.yR;
          if (r.kind === 0) drawCube(ctx, r.x, ry, r.sz, r.rot, r.sz % 8, "#22d3ee", "#ffd166");
          else if (r.kind === 1) drawShip(ctx, r.x, ry, r.sz, Math.sin(r.rot) * 0.25, "#6ee824", "#ffffff", false);
          else drawUFO(ctx, r.x, ry, r.sz, "#ff2a85", "#ffd166");
        }
        ctx.restore();
        return;
      }

      if (screen === "castle") {
        const g = ctx.createLinearGradient(0, 0, 0, sy);
        g.addColorStop(0, castle.luigi ? "#065f46" : "#7f1d1d");
        g.addColorStop(1, "#090d16");
        ctx.fillStyle = g; ctx.fillRect(0, 0, w, sy);
        draw3DScenery(ctx, w, sy, castle.camX, "ciudad");

        ctx.fillStyle = "#111827"; ctx.fillRect(0, sy, w, h - sy);
        ctx.strokeStyle = "#ffd166"; ctx.lineWidth = 3;
        ctx.beginPath(); ctx.moveTo(0, sy); ctx.lineTo(w, sy); ctx.stroke();

        if (castle.stage < 7) {
          const spikeX = 760 + (castle.stage % 3) * 140 - castle.camX;
          ctx.fillStyle = "#ffffff";
          ctx.beginPath(); ctx.moveTo(spikeX + 6, sy); ctx.lineTo(spikeX + 24, sy - 34); ctx.lineTo(spikeX + 42, sy); ctx.closePath(); ctx.fill();

          const gx = 1480 - castle.camX;
          ctx.strokeStyle = "#6ee824"; ctx.lineWidth = 3;
          ctx.strokeRect(gx, sy - 86, 42, 86);
        } else {
          const bx = 1320 - castle.camX, by = sy - 116;
          ctx.fillStyle = "#f43f5e"; ctx.strokeStyle = "#ffffff"; ctx.lineWidth = 3;
          ctx.beginPath(); ctx.roundRect(bx - 25, by, 90, 116, 16); ctx.fill(); ctx.stroke();
          ctx.fillStyle = "#ffd166";
          ctx.beginPath(); ctx.arc(bx + 6, by + 38, 10, 0, Math.PI * 2); ctx.arc(bx + 36, by + 38, 10, 0, Math.PI * 2); ctx.fill();
          for (const s of castle.shots) {
            ctx.fillStyle = "#ffd166";
            ctx.beginPath(); ctx.arc(s.x - castle.camX, s.y, 11, 0, Math.PI * 2); ctx.fill();
          }
        }

        drawMarioOrLuigi(ctx, castle.px - castle.camX + 22, castle.py + 22, 44, castle.luigi);
        return;
      }

      if (!lvNow) return;
      const cell = lvNow.cell, g = ctx.createLinearGradient(0, 0, 0, sy);
      g.addColorStop(0, lvNow.c1); g.addColorStop(1, lvNow.c2); ctx.fillStyle = g; ctx.fillRect(0, 0, w, sy);

      draw3DScenery(ctx, w, sy, camX, lvNow.tema);

      for (const obj of lvNow.objetos) {
        const px = obj.x - camX, py = sy - (obj.fila + 1) * cell;
        if (px + cell * 2 < -50 || px - cell * 2 > w + 50) continue;
        if (obj.tipo === "bloque") {
          ctx.fillStyle = "rgba(4,12,34,0.92)"; ctx.strokeStyle = "#ffffff"; ctx.lineWidth = 2.5;
          ctx.beginPath(); ctx.roundRect(px, py, cell, cell, 5); ctx.fill(); ctx.stroke();
          // Detalle de profundidad 3D en bloque
          ctx.fillStyle = "rgba(255,255,255,0.18)";
          ctx.beginPath(); ctx.moveTo(px, py); ctx.lineTo(px + 9, py - 9); ctx.lineTo(px + cell + 9, py - 9); ctx.lineTo(px + cell, py); ctx.closePath(); ctx.fill();
        } else if (obj.tipo === "pincho") {
          ctx.fillStyle = "#ffffff"; ctx.strokeStyle = "#04102e"; ctx.lineWidth = 2;
          ctx.beginPath(); ctx.moveTo(px + cell * 0.14, py + cell); ctx.lineTo(px + cell * 0.5, py + cell * 0.16); ctx.lineTo(px + cell * 0.86, py + cell);
          ctx.closePath(); ctx.fill(); ctx.stroke();
        } else if (obj.tipo === "pad") {
          ctx.fillStyle = "#ffd166"; ctx.strokeStyle = "#ffffff"; ctx.lineWidth = 2;
          ctx.beginPath(); ctx.roundRect(px + 6, py + cell * 0.72, cell - 12, cell * 0.28, 4); ctx.fill(); ctx.stroke();
        } else if (obj.tipo === "moneda") {
          const cy = sy - obj.fila * cell - cell * 0.5;
          ctx.fillStyle = obj.usado ? "rgba(255,209,102,0.22)" : "#ffd166"; ctx.strokeStyle = "#ffffff"; ctx.lineWidth = 2.5;
          ctx.beginPath(); ctx.arc(px + cell * 0.5, cy, cell * 0.36, 0, Math.PI * 2); ctx.fill(); ctx.stroke();
        } else if (obj.tipo === "orbe") {
          const ox = px + cell * 0.5, oy = sy - obj.fila * cell - cell * 0.5;
          ctx.fillStyle = obj.usado ? "rgba(255,255,255,0.25)" : "#22d3ee"; ctx.strokeStyle = "#ffffff"; ctx.lineWidth = 2;
          ctx.beginPath(); ctx.arc(ox, oy, cell * 0.32, 0, Math.PI * 2); ctx.fill(); ctx.stroke();
        } else if (obj.tipo.startsWith("portal_")) {
          ctx.strokeStyle = "#ffffff"; ctx.fillStyle = "rgba(255,255,255,0.18)"; ctx.lineWidth = 3;
          ctx.beginPath(); ctx.ellipse(px + cell * 0.5, py + cell * 0.2, cell * 0.34, cell * 1.15, 0, 0, Math.PI * 2); ctx.fill(); ctx.stroke();
        }
        if (save.hb) { ctx.strokeStyle = "#ff2a85"; ctx.lineWidth = 1.5; ctx.strokeRect(px + 6, py + 6, cell - 12, cell - 12); }
      }

      ctx.fillStyle = lvNow.piso; ctx.fillRect(0, sy, w, h - sy);
      ctx.strokeStyle = "#ffffff"; ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(0, sy); ctx.lineTo(w, sy); ctx.stroke();

      if (!p.dead) {
        const cx = p.x + p.sz / 2, cy = p.y + p.sz / 2;
        if (p.mode === "nave") drawShip(ctx, cx, cy, p.sz, p.rot, save.c1, save.c2, p.inv);
        else if (p.mode === "ola") drawWave(ctx, cx, cy, p.sz, p.rot, save.c1);
        else if (p.mode === "ufo") drawUFO(ctx, cx, cy, p.sz, save.c1, save.c2);
        else if (p.mode === "ball") drawBall(ctx, cx, cy, p.sz, p.rot, save.c1, save.c2);
        else drawCube(ctx, cx, cy, p.sz, p.rot, save.cubeIdx, save.c1, save.c2);
      }

      for (const s of sparks) { ctx.save(); ctx.globalAlpha = Math.max(0, s.life * 2); ctx.fillStyle = s.col; ctx.fillRect(s.x - s.sz / 2, s.y - s.sz / 2, s.sz, s.sz); ctx.restore(); }
    }

    let prev = performance.now();
    function loop(now) { const dt = Math.min(0.05, (now - prev) / 1000); prev = now; update(dt); draw(); requestAnimationFrame(loop); }
    requestAnimationFrame(loop);

    function syncSet() {
      document.getElementById("s-music").textContent = save.music ? "ON" : "OFF";
      document.getElementById("s-sfx").textContent = save.sfx ? "ON" : "OFF";
      document.getElementById("s-retry").textContent = save.autoRetry ? "ON" : "OFF";
      document.getElementById("s-autock").textContent = save.autoCK ? "ON" : "OFF";
      document.getElementById("s-hb").textContent = save.hb ? "ON" : "OFF";
      document.getElementById("s-vol").value = Math.round(save.vol * 100);
      document.getElementById("s-vol-lbl").textContent = `${Math.round(save.vol * 100)}%`;
      document.getElementById("btn-top-music").textContent = `Música: ${save.music ? "ON" : "OFF"}`;
      document.getElementById("hud-audio").textContent = `Audio: ${save.music || save.sfx ? "ON" : "OFF"}`;
    }

    document.getElementById("btn-play").onclick = () => { audio.unlock(); openCarousel(); };
    document.getElementById("open-carousel").onclick = () => { audio.unlock(); openCarousel(); };
    document.getElementById("close-carousel").onclick = goMenu;
    document.getElementById("open-castle").onclick = () => { audio.unlock(); startCastle(); };
    document.getElementById("open-icons").onclick = () => { audio.unlock(); closeAll(); renderIconKit(); document.getElementById("modal-icons").classList.add("visible"); };
    document.getElementById("close-icons").onclick = () => document.getElementById("modal-icons").classList.remove("visible");
    document.getElementById("open-editor").onclick = () => { audio.unlock(); closeAll(); renderEditor(""); document.getElementById("modal-editor").classList.add("visible"); };
    document.getElementById("close-editor").onclick = () => document.getElementById("modal-editor").classList.remove("visible");
    document.getElementById("open-vault").onclick = () => { audio.unlock(); closeAll(); renderVault(); document.getElementById("modal-vault").classList.add("visible"); };
    document.getElementById("close-vault").onclick = () => document.getElementById("modal-vault").classList.remove("visible");
    document.getElementById("open-settings").onclick = () => { audio.unlock(); closeAll(); syncSet(); document.getElementById("modal-settings").classList.add("visible"); };
    document.getElementById("close-settings").onclick = () => document.getElementById("modal-settings").classList.remove("visible");

    document.getElementById("btn-vault-redeem").onclick = () => {
      const code = (document.getElementById("vault-code").value || "").trim().toUpperCase();
      if (!code) return;
      if (save.codes.includes(code)) { document.getElementById("vault-msg").textContent = "Código ya canjeado."; return; }
      save.codes.push(code); save.jumps += 250; persist();
      document.getElementById("vault-msg").textContent = `Código "${code}" aceptado: +250 Jumps.`;
    };

    document.getElementById("btn-top-music").onclick = () => { audio.unlock(); save.music = !save.music; persist(); syncSet(); };
    document.getElementById("s-music").onclick = () => { save.music = !save.music; persist(); syncSet(); };
    document.getElementById("s-sfx").onclick = () => { save.sfx = !save.sfx; persist(); syncSet(); };
    document.getElementById("s-retry").onclick = () => { save.autoRetry = !save.autoRetry; persist(); syncSet(); };
    document.getElementById("s-autock").onclick = () => { save.autoCK = !save.autoCK; persist(); syncSet(); };
    document.getElementById("s-hb").onclick = () => { save.hb = !save.hb; persist(); syncSet(); };
    document.getElementById("s-vol").oninput = (e) => { save.vol = Number(e.target.value) / 100; persist(); syncSet(); };

    document.getElementById("ed-test").onclick = () => {
      const name = (document.getElementById("ed-name").value || "Custom").trim();
      save.customs.push({ name, cols: JSON.parse(JSON.stringify(cols)) });
      const nid = 100 + save.customs.length - 1; persist(); startLv(nid, true);
    };
    document.getElementById("ed-save").onclick = () => {
      const name = (document.getElementById("ed-name").value || "Excelsos 3D").trim();
      save.customs.push({ name, cols: JSON.parse(JSON.stringify(cols)) }); persist(); renderEditor(`Guardado "${name}".`);
    };

    document.getElementById("hud-menu").onclick = goMenu;
    document.getElementById("hud-practice").onclick = () => {
      prac = !prac; if (!prac) ck = null;
      const b = document.getElementById("hud-practice"); b.textContent = `Práctica: ${prac ? "ON" : "OFF"}`; b.classList.toggle("active", prac);
      document.getElementById("hud-ck").style.display = prac ? "inline-block" : "none";
    };
    document.getElementById("hud-ck").onclick = () => { if (prac && !p.dead) ck = { camX, y: p.y, vy: p.vy, rot: p.rot, mode: p.mode, inv: p.inv }; };
    document.getElementById("hud-audio").onclick = () => { const on = save.music || save.sfx; save.music = !on; save.sfx = !on; persist(); syncSet(); };

    document.getElementById("end-retry").onclick = () => { att++; document.getElementById("end-modal").classList.remove("visible"); resetRun(); };
    document.getElementById("end-next").onclick = () => { const idx = LEVELS.findIndex((n) => n.id === lvNow.id); if (idx >= 0 && idx < LEVELS.length - 1) startLv(LEVELS[idx + 1].id, true); };
    document.getElementById("end-list").onclick = () => { document.getElementById("end-modal").classList.remove("visible"); openCarousel(); };

    document.getElementById("c-left").onpointerdown = () => (mL = true);
    document.getElementById("c-left").onpointerup = document.getElementById("c-left").onpointerleave = () => (mL = false);
    document.getElementById("c-right").onpointerdown = () => (mR = true);
    document.getElementById("c-right").onpointerup = document.getElementById("c-right").onpointerleave = () => (mR = false);
    document.getElementById("c-switch").onclick = () => {
      castle.luigi = !castle.luigi;
      document.getElementById("hud-coins").textContent = `${castle.luigi ? "LUIGI" : "MARIO"} · Etapa ${castle.stage}/7`;
    };
    document.getElementById("c-jump").onpointerdown = () => {
      if (screen === "castle" && castle.ground) { castle.vy = -690; castle.ground = false; countJump(); audio.jump(); }
    };

    function pressMain() {
      if (p.mode === "cubo") jumpAct(false);
      else if (p.mode === "ufo") { p.vy = (p.inv ? 1 : -1) * 560; countJump(); audio.jump(); }
      else if (p.mode === "ball" && p.ground) { p.inv = !p.inv; p.ground = false; countJump(); audio.jump(); }
    }

    window.addEventListener("keydown", (e) => {
      if (e.code === "ArrowLeft" || e.code === "KeyA") mL = true;
      if (e.code === "ArrowRight" || e.code === "KeyD") mR = true;
      if (e.code === "Space" || e.code === "ArrowUp" || e.code === "KeyW") {
        if (screen === "playing") { e.preventDefault(); audio.unlock(); if (!hold) { hold = true; pressMain(); } }
        else if (screen === "castle" && castle.ground) { e.preventDefault(); audio.unlock(); castle.vy = -690; castle.ground = false; countJump(); audio.jump(); }
      }
    });
    window.addEventListener("keyup", (e) => {
      if (e.code === "ArrowLeft" || e.code === "KeyA") mL = false;
      if (e.code === "ArrowRight" || e.code === "KeyD") mR = false;
      if (e.code === "Space" || e.code === "ArrowUp" || e.code === "KeyW") hold = false;
    });

    stage.addEventListener("pointerdown", (e) => { if (screen !== "playing") return; e.preventDefault(); audio.unlock(); hold = true; pressMain(); });
    window.addEventListener("pointerup", () => (hold = false));
    window.addEventListener("pointercancel", () => (hold = false));

    syncSet();
  </script>
</body>
</html>
"""


@app.route("/")
def index():
    return Response(HTML_APP, mimetype="text/html; charset=utf-8")


@app.route("/health")
def health():
    return {"status": "ok", "game": "Geometry Dash 3D — Excelsos Studios Games"}


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
