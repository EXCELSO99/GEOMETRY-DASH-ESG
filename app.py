import os
from flask import Flask, Response

app = Flask(__name__)

HTML_JUEGO = r"""<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no" />
  <title>Geometry Dash — Versión Excelsos Studios Games</title>
  <style>
    :root {
      --panel: rgba(5, 16, 44, 0.92);
      --borde: rgba(255, 255, 255, 0.34);
      --verde: #6ee824;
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
      background: #041e54;
      color: #ffffff;
      font-family: "Trebuchet MS", "Segoe UI", system-ui, sans-serif;
    }

    #escena {
      position: relative;
      width: 100vw;
      height: 100vh;
      overflow: hidden;
    }

    canvas#lienzo {
      display: block;
      width: 100%;
      height: 100%;
      touch-action: none;
    }

    .btn {
      background: rgba(5, 16, 44, 0.86);
      border: 2px solid rgba(255, 255, 255, 0.45);
      color: #ffffff;
      border-radius: 10px;
      padding: 7px 12px;
      font-size: 11px;
      font-weight: 900;
      text-transform: uppercase;
      letter-spacing: 0.5px;
      cursor: pointer;
      box-shadow: 0 3px 0 rgba(0, 0, 0, 0.35);
    }

    .btn:active,
    .btn.activo {
      background: #ffffff;
      color: #051844;
    }

    .btn-verde {
      background: linear-gradient(180deg, #86f538 0%, #4ec914 100%);
      border: 2.5px solid #ffffff;
      color: #ffffff;
      text-shadow: 0 2px 0 #267a04;
      box-shadow: 0 5px 0 #267a04;
    }

    /* Menú principal */
    #menu-principal {
      position: absolute;
      inset: 0;
      z-index: 20;
      display: flex;
      flex-direction: column;
      justify-content: space-between;
      align-items: center;
      padding: 18px 16px 24px;
      background: radial-gradient(circle at 50% 35%, rgba(30, 136, 255, 0.25), rgba(3, 13, 38, 0.84));
    }

    #menu-principal.oculto {
      display: none;
    }

    .barra-top {
      width: 100%;
      max-width: 980px;
      display: flex;
      justify-content: space-between;
      align-items: center;
      gap: 8px;
      flex-wrap: wrap;
    }

    .titulo-wrap {
      text-align: center;
    }

    .titulo-gd {
      margin: 0;
      font-size: clamp(34px, 7vw, 66px);
      font-weight: 950;
      letter-spacing: 2px;
      text-transform: uppercase;
      -webkit-text-stroke: 2px #051947;
      text-shadow: 0 6px 0 #051947, 0 14px 26px rgba(0, 0, 0, 0.5);
      line-height: 1.02;
    }

    .sello-excelsos {
      display: inline-block;
      margin-top: 6px;
      padding: 3px 12px;
      border-radius: 999px;
      background: #ffd166;
      color: #051947;
      border: 2px solid #051947;
      font-size: 12px;
      font-weight: 950;
      text-transform: uppercase;
    }

    .centro-play {
      display: flex;
      align-items: center;
      justify-content: center;
      gap: 18px;
      flex-wrap: wrap;
    }

    .play-btn {
      width: 112px;
      height: 112px;
      border-radius: 26px;
      background: linear-gradient(180deg, #86f538 0%, #4ec914 100%);
      border: 3px solid #ffffff;
      box-shadow: 0 7px 0 #267a04, 0 16px 28px rgba(0, 0, 0, 0.45);
      display: flex;
      align-items: center;
      justify-content: center;
      cursor: pointer;
      transition: transform 0.1s ease;
    }

    .play-btn:hover {
      transform: scale(1.04);
    }

    .play-btn:active {
      transform: translateY(4px);
      box-shadow: 0 3px 0 #267a04;
    }

    .triangulo-play {
      width: 0;
      height: 0;
      margin-left: 8px;
      border-top: 25px solid transparent;
      border-bottom: 25px solid transparent;
      border-left: 44px solid #ffffff;
      filter: drop-shadow(0 3px 0 #267a04);
    }

    .cuadro-btn {
      width: 76px;
      height: 76px;
      border-radius: 18px;
      background: linear-gradient(180deg, #3b82f6 0%, #1d4ed8 100%);
      border: 2.5px solid #ffffff;
      box-shadow: 0 5px 0 #0d2673;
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

    .cuadro-btn:active {
      transform: translateY(3px);
      box-shadow: 0 2px 0 #0d2673;
    }

    /* Carrusel deslizable de 15 niveles */
    #pantalla-carrusel {
      position: absolute;
      inset: 0;
      z-index: 22;
      display: none;
      flex-direction: column;
      justify-content: space-between;
      padding: 16px;
      background: rgba(3, 12, 36, 0.9);
      backdrop-filter: blur(5px);
    }

    #pantalla-carrusel.visible {
      display: flex;
    }

    .carrusel-centro {
      flex: 1;
      display: flex;
      align-items: center;
      justify-content: center;
      gap: 10px;
      overflow: hidden;
    }

    .carrusel-pista {
      display: flex;
      gap: 16px;
      overflow-x: auto;
      scroll-snap-type: x mandatory;
      scroll-behavior: smooth;
      padding: 16px 20px;
      width: 100%;
      max-width: 940px;
      scrollbar-width: none;
    }

    .carrusel-pista::-webkit-scrollbar {
      display: none;
    }

    .tarjeta-nivel {
      min-width: min(325px, 84vw);
      scroll-snap-align: center;
      flex-shrink: 0;
      background: var(--panel);
      border: 2.5px solid rgba(255, 255, 255, 0.35);
      border-radius: 20px;
      padding: 16px;
      display: flex;
      flex-direction: column;
      gap: 8px;
      box-shadow: 0 12px 28px rgba(0, 0, 0, 0.5);
    }

    .tarjeta-nivel.demon-card {
      border-color: #f43f5e;
      box-shadow: 0 0 24px rgba(244, 63, 94, 0.25);
    }

    .fila-chips {
      display: flex;
      justify-content: space-between;
      align-items: center;
      font-size: 11px;
      font-weight: 900;
      text-transform: uppercase;
    }

    .chip {
      padding: 2px 8px;
      border-radius: 999px;
      background: #38bdf8;
      color: #051844;
      font-weight: 950;
    }

    .chip.nuevo {
      background: #ffd166;
    }

    .chip.demon {
      background: #f43f5e;
      color: #ffffff;
    }

    .barra-rec {
      height: 9px;
      background: rgba(255, 255, 255, 0.14);
      border-radius: 999px;
      overflow: hidden;
    }

    .barra-rec > div {
      height: 100%;
      background: linear-gradient(90deg, #6ee824, #22d3ee);
    }

    /* Ventanas modales */
    .modal-ventana {
      position: absolute;
      inset: 0;
      z-index: 24;
      display: none;
      align-items: center;
      justify-content: center;
      padding: 14px;
      background: rgba(3, 12, 36, 0.88);
      backdrop-filter: blur(6px);
      overflow-y: auto;
    }

    .modal-ventana.visible {
      display: flex;
    }

    .caja-ventana {
      width: 100%;
      max-width: 940px;
      background: var(--panel);
      border: 2.5px solid var(--borde);
      border-radius: 20px;
      padding: 18px;
      box-shadow: 0 18px 45px rgba(0, 0, 0, 0.65);
    }

    .encabezado-vent {
      display: flex;
      justify-content: space-between;
      align-items: center;
      gap: 10px;
      padding-bottom: 10px;
      margin-bottom: 14px;
      border-bottom: 1px solid rgba(255, 255, 255, 0.2);
    }

    .encabezado-vent h2 {
      margin: 0;
      font-size: 18px;
      text-transform: uppercase;
    }

    .paneles-build {
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(220px, 1fr));
      gap: 10px;
      margin-bottom: 12px;
    }

    .panel-pieza {
      background: rgba(0, 0, 0, 0.34);
      border: 1.5px solid rgba(255, 255, 255, 0.22);
      border-radius: 12px;
      padding: 10px;
    }

    .panel-pieza h3 {
      margin: 0 0 8px;
      font-size: 11px;
      text-transform: uppercase;
      color: #93c5fd;
    }

    .pista-edit {
      display: flex;
      gap: 4px;
      overflow-x: auto;
      padding: 10px;
      background: rgba(0, 0, 0, 0.42);
      border: 2px solid rgba(255, 255, 255, 0.25);
      border-radius: 12px;
      margin-bottom: 10px;
    }

    .celda-edit {
      min-width: 44px;
      height: 44px;
      border-radius: 8px;
      border: 1.5px solid rgba(255, 255, 255, 0.22);
      background: rgba(255, 255, 255, 0.06);
      display: flex;
      align-items: center;
      justify-content: center;
      font-weight: 900;
      cursor: pointer;
      flex-shrink: 0;
    }

    /* HUD partida y modo caminar/boss */
    #hud {
      position: absolute;
      top: 0;
      left: 0;
      right: 0;
      z-index: 15;
      display: none;
      align-items: center;
      justify-content: space-between;
      gap: 10px;
      padding: 10px 14px;
      pointer-events: none;
    }

    #hud.visible {
      display: flex;
    }

    .hud-lado {
      display: flex;
      gap: 6px;
      align-items: center;
      pointer-events: auto;
      flex-wrap: wrap;
    }

    .barra-avance {
      flex: 1;
      min-width: 110px;
      max-width: 420px;
      height: 18px;
      background: rgba(0, 0, 0, 0.48);
      border: 2px solid #ffffff;
      border-radius: 999px;
      overflow: hidden;
      position: relative;
    }

    #barra-avance-fill {
      height: 100%;
      width: 0%;
      background: linear-gradient(90deg, #6ee824, #22d3ee);
    }

    #pct-avance {
      position: absolute;
      inset: 0;
      display: flex;
      align-items: center;
      justify-content: center;
      font-size: 11px;
      font-weight: 900;
      text-shadow: 0 1px 3px rgba(0, 0, 0, 0.9);
    }

    .pill-dato {
      background: rgba(5, 16, 44, 0.86);
      border: 2px solid rgba(255, 255, 255, 0.35);
      border-radius: 10px;
      padding: 6px 10px;
      font-size: 11px;
      font-weight: 900;
      white-space: nowrap;
    }

    /* Controles táctiles para caminar / boss */
    #controles-caminar {
      position: absolute;
      bottom: 16px;
      left: 16px;
      right: 16px;
      z-index: 16;
      display: none;
      justify-content: space-between;
      align-items: center;
      pointer-events: none;
    }

    #controles-caminar.visible {
      display: flex;
    }

    .grupo-mover {
      display: flex;
      gap: 10px;
      pointer-events: auto;
    }

    .btn-caminar {
      width: 64px;
      height: 64px;
      border-radius: 16px;
      background: rgba(5, 16, 44, 0.88);
      border: 2.5px solid #ffffff;
      color: #ffffff;
      font-size: 18px;
      font-weight: 950;
      cursor: pointer;
      pointer-events: auto;
    }

    #modal-fin {
      position: absolute;
      inset: 0;
      z-index: 28;
      display: none;
      align-items: center;
      justify-content: center;
      padding: 16px;
      background: rgba(0, 0, 0, 0.72);
    }

    #modal-fin.visible {
      display: flex;
    }

    .caja-fin {
      width: 100%;
      max-width: 380px;
      background: var(--panel);
      border: 2.5px solid #ffffff;
      border-radius: 20px;
      padding: 20px;
      text-align: center;
    }
  </style>
</head>
<body>
  <div id="escena">
    <canvas id="lienzo"></canvas>

    <!-- HUD en partida -->
    <div id="hud">
      <div class="hud-lado">
        <button class="btn" id="hud-btn-salir">Niveles</button>
        <button class="btn" id="hud-btn-practica">Práctica: OFF</button>
        <button class="btn" id="hud-btn-ck" style="display:none;">+ Check</button>
        <button class="btn" id="hud-btn-audio">Audio: ON</button>
      </div>

      <div class="barra-avance">
        <div id="barra-avance-fill"></div>
        <div id="pct-avance">0%</div>
      </div>

      <div class="hud-lado">
        <span class="pill-dato" id="hud-monedas">🪙 0</span>
        <span class="pill-dato" id="hud-jumps">Jumps: 0</span>
        <span class="pill-dato" id="hud-intento">Intento 1</span>
      </div>
    </div>

    <!-- Controles caminar en Mapa / Boss -->
    <div id="controles-caminar">
      <div class="grupo-mover">
        <button class="btn-caminar" id="btn-izq">◀</button>
        <button class="btn-caminar" id="btn-der">▶</button>
      </div>
      <button class="btn-caminar btn-verde" id="btn-salto-caminar" style="width:82px;">SALTO</button>
    </div>

    <!-- Menú principal -->
    <div id="menu-principal">
      <div class="barra-top">
        <span class="btn" style="cursor:default;">Excelsos Studios Games</span>
        <div style="display:flex; gap:8px; align-items:center;">
          <span class="pill-dato" id="menu-monedas-total">🪙 Monedas: 0</span>
          <span class="pill-dato" id="menu-jumps-total">Jumps: 0</span>
          <button class="btn" id="btn-musica-menu">Música: ON</button>
        </div>
      </div>

      <div class="titulo-wrap">
        <h1 class="titulo-gd">Geometry Dash</h1>
        <div class="sello-excelsos">Versión Excelsos Studios Games</div>
      </div>

      <div class="centro-play">
        <button class="cuadro-btn" id="btn-abrir-iconos">Icon Kit</button>
        <button class="play-btn" id="btn-play-principal" aria-label="Jugar">
          <div class="triangulo-play"></div>
        </button>
        <button class="cuadro-btn" id="btn-abrir-ajustes">Ajustes</button>
      </div>

      <div style="display:flex; gap:10px; flex-wrap:wrap; justify-content:center;">
        <button class="btn btn-verde" id="btn-abrir-mapa">Mapa &amp; Boss (Caminar)</button>
        <button class="btn" id="btn-abrir-carrusel">15 Niveles + 3 Demons</button>
        <button class="btn" id="btn-abrir-creador">Crear Nivel</button>
      </div>
    </div>

    <!-- Carrusel deslizable de 15 niveles -->
    <div id="pantalla-carrusel">
      <div class="encabezado-vent" style="max-width:940px; width:100%; margin:0 auto 6px;">
        <h2>15 Niveles (Clásicos, Nuevos y 3 Demons)</h2>
        <button class="btn" id="btn-cerrar-carrusel">Menú</button>
      </div>

      <div class="carrusel-centro">
        <button class="btn" id="btn-carr-izq">◀</button>
        <div class="carrusel-pista" id="carrusel-pista"></div>
        <button class="btn" id="btn-carr-der">▶</button>
      </div>

      <div style="text-align:center; font-size:12px; opacity:0.88;">
        Desliza lateralmente o pulsa las flechas. Los Demons requieren monedas recolectadas en los niveles.
      </div>
    </div>

    <!-- Icon Kit -->
    <div id="modal-iconos" class="modal-ventana">
      <div class="caja-ventana" style="max-width:720px;">
        <div class="encabezado-vent">
          <h2>Icon Kit</h2>
          <button class="btn" id="btn-cerrar-iconos">Cerrar</button>
        </div>
        <div style="display:flex; gap:16px; align-items:center; flex-wrap:wrap;">
          <canvas id="previa-icono" width="110" height="110" style="background:rgba(0,0,0,0.35); border-radius:14px; border:2px solid rgba(255,255,255,0.25);"></canvas>
          <div style="flex:1; min-width:220px;">
            <div style="font-size:12px; font-weight:900; margin-bottom:6px;">Ícono de Cubo:</div>
            <div id="lista-iconos" style="display:flex; flex-wrap:wrap; gap:6px; margin-bottom:10px;"></div>
            <div style="font-size:12px; font-weight:900; margin-bottom:6px;">Color Principal:</div>
            <div id="paleta-1" style="display:flex; flex-wrap:wrap; gap:7px; margin-bottom:10px;"></div>
            <div style="font-size:12px; font-weight:900; margin-bottom:6px;">Color Secundario:</div>
            <div id="paleta-2" style="display:flex; flex-wrap:wrap; gap:7px;"></div>
          </div>
        </div>
      </div>
    </div>

    <!-- Creador con paneles -->
    <div id="modal-creador" class="modal-ventana">
      <div class="caja-ventana">
        <div class="encabezado-vent">
          <h2>Editor de Niveles — Paneles de Construcción</h2>
          <button class="btn" id="btn-cerrar-creador">Cerrar</button>
        </div>

        <div style="display:flex; gap:8px; flex-wrap:wrap; margin-bottom:12px;">
          <input id="nombre-custom" type="text" value="Nivel Excelsos Custom"
            style="flex:1; min-width:170px; background:rgba(0,0,0,0.45); border:2px solid rgba(255,255,255,0.35); border-radius:10px; padding:8px 10px; color:#fff; font-weight:800;" />
          <button class="btn btn-verde" id="btn-probar-custom">Probar Ahora</button>
          <button class="btn" id="btn-guardar-custom">Guardar Nivel</button>
        </div>

        <div class="paneles-build">
          <div class="panel-pieza">
            <h3>Panel 1: Obstáculos, Monedas y Orbes</h3>
            <div style="display:flex; flex-wrap:wrap; gap:6px;">
              <button class="btn activo" data-p="pincho">▲ Pincho</button>
              <button class="btn" data-p="bloque">■ Bloque</button>
              <button class="btn" data-p="orbe">● Orbe</button>
              <button class="btn" data-p="moneda">🪙 Moneda</button>
            </div>
          </div>

          <div class="panel-pieza">
            <h3>Panel 2: Portales de Modo</h3>
            <div style="display:flex; flex-wrap:wrap; gap:6px;">
              <button class="btn" data-p="portal_nave">✈ Nave</button>
              <button class="btn" data-p="portal_ola">〰 Ola</button>
              <button class="btn" data-p="portal_ufo">🛸 UFO</button>
              <button class="btn" data-p="portal_cubo">▣ Cubo</button>
            </div>
          </div>

          <div class="panel-pieza">
            <h3>Panel 3: Gravedad y Borrar</h3>
            <div style="display:flex; flex-wrap:wrap; gap:6px;">
              <button class="btn" data-p="portal_grav">↕ Gravedad</button>
              <button class="btn" data-p="vacio">✕ Borrar</button>
            </div>
          </div>
        </div>

        <div class="pista-edit" id="pista-edit"></div>
        <div id="msg-edit" style="font-size:12px; font-weight:800; min-height:16px;"></div>
      </div>
    </div>

    <!-- Ajustes -->
    <div id="modal-ajustes" class="modal-ventana">
      <div class="caja-ventana" style="max-width:480px;">
        <div class="encabezado-vent">
          <h2>Ajustes</h2>
          <button class="btn" id="btn-cerrar-ajustes">Cerrar</button>
        </div>
        <div style="display:flex; flex-direction:column; gap:12px; font-size:13px; font-weight:800;">
          <div style="display:flex; justify-content:space-between; align-items:center;">
            <span>Música y Ritmo</span>
            <button class="btn" id="aj-musica">ON</button>
          </div>
          <div style="display:flex; justify-content:space-between; align-items:center;">
            <span>Efectos de Sonido</span>
            <button class="btn" id="aj-sfx">ON</button>
          </div>
          <div style="display:flex; justify-content:space-between; align-items:center;">
            <span>Auto-Checkpoint en Práctica</span>
            <button class="btn" id="aj-autock">ON</button>
          </div>
          <div>
            <div style="display:flex; justify-content:space-between; margin-bottom:4px;">
              <span>Volumen</span>
              <span id="aj-vol-lbl">85%</span>
            </div>
            <input id="aj-vol" type="range" min="0" max="100" value="85" style="width:100%; accent-color:#6ee824;" />
          </div>
        </div>
      </div>
    </div>

    <!-- Modal fin / completado -->
    <div id="modal-fin">
      <div class="caja-fin">
        <h3 id="fin-titulo" style="margin:0 0 6px; font-size:22px; text-transform:uppercase;">¡Chocaste!</h3>
        <p id="fin-texto" style="margin:0 0 16px; color:#cbd5e1; font-size:13px;">0%</p>
        <div style="display:flex; gap:8px; justify-content:center; flex-wrap:wrap;">
          <button class="btn btn-verde" id="btn-fin-reintentar">Reintentar</button>
          <button class="btn" id="btn-fin-siguiente" style="display:none;">Siguiente</button>
          <button class="btn" id="btn-fin-niveles">Niveles</button>
        </div>
      </div>
    </div>
  </div>

  <script>
    class AudioGD {
      constructor() {
        this.ctx = null;
        this.musica = true;
        this.sfx = true;
        this.vol = 0.85;
        this.pasoPrev = -1;
        this.pasoMenu = 0;
        this.escala = [220, 261.63, 293.66, 329.63, 392, 440, 523.25, 587.33];
        setInterval(() => {
          if (modoPantalla === "menu" && this.musica && this.ctx && this.ctx.state === "running") {
            const t = this.ctx.currentTime;
            const seq = [4, 7, 5, 4, 2, 4, 5, 7];
            const osc = this.ctx.createOscillator();
            const g = this.ctx.createGain();
            osc.type = "sawtooth";
            osc.frequency.setValueAtTime(this.escala[seq[this.pasoMenu++ % seq.length]], t);
            g.gain.setValueAtTime(0.045 * this.vol, t);
            g.gain.exponentialRampToValueAtTime(0.001, t + 0.14);
            osc.connect(g); g.connect(this.ctx.destination);
            osc.start(t); osc.stop(t + 0.15);
          }
        }, 175);
      }

      despertar() {
        if (!this.ctx) {
          const AC = window.AudioContext || window.webkitAudioContext;
          if (AC) this.ctx = new AC();
        }
        if (this.ctx && this.ctx.state === "suspended") this.ctx.resume().catch(() => {});
      }

      resetPaso() { this.pasoPrev = -1; }

      seguirRitmo(mundoX, metaX, nivel) {
        if (!this.musica || !this.ctx) return;
        const dist = Math.max(0, mundoX - 150);
        const prog = Math.min(1, Math.max(0, dist / Math.max(1, metaX - 150)));
        const bpm = (nivel.bpm || 136) * (1 + prog * 0.12);
        const pxPaso = Math.max(36, (nivel.vel || 470) * (60 / bpm / 2));
        const paso = Math.floor(dist / pxPaso);
        if (paso <= this.pasoPrev) return;
        this.pasoPrev = paso;

        const t = this.ctx.currentTime;
        const pat = nivel.patron || [0, 2, 4, 7, 5, 4, 2, 4];
        const freq = this.escala[Math.abs(pat[(paso + Math.floor(prog * 3)) % pat.length]) % this.escala.length] * Math.pow(2, (nivel.trans || 0) / 12);

        const osc = this.ctx.createOscillator();
        const g = this.ctx.createGain();
        osc.type = nivel.onda || "sawtooth";
        osc.frequency.setValueAtTime(freq, t);
        g.gain.setValueAtTime(0.06 * this.vol, t);
        g.gain.exponentialRampToValueAtTime(0.001, t + 0.14);
        osc.connect(g); g.connect(this.ctx.destination);
        osc.start(t); osc.stop(t + 0.15);

        if (paso % 2 === 0) {
          const sub = this.ctx.createOscillator();
          const gs = this.ctx.createGain();
          sub.type = "sine";
          sub.frequency.setValueAtTime(140, t);
          sub.frequency.exponentialRampToValueAtTime(42, t + 0.11);
          gs.gain.setValueAtTime(0.13 * this.vol, t);
          gs.gain.exponentialRampToValueAtTime(0.001, t + 0.12);
          sub.connect(gs); gs.connect(this.ctx.destination);
          sub.start(t); sub.stop(t + 0.13);
        }
      }

      tono(f1, f2, dur, tipo = "square", amp = 0.09) {
        if (!this.sfx || !this.ctx) return;
        const t = this.ctx.currentTime;
        const osc = this.ctx.createOscillator();
        const g = this.ctx.createGain();
        osc.type = tipo;
        osc.frequency.setValueAtTime(f1, t);
        osc.frequency.exponentialRampToValueAtTime(f2, t + dur);
        g.gain.setValueAtTime(amp * this.vol, t);
        g.gain.exponentialRampToValueAtTime(0.001, t + dur);
        osc.connect(g); g.connect(this.ctx.destination);
        osc.start(t); osc.stop(t + dur + 0.01);
      }

      salto() { this.tono(280, 680, 0.1, "square", 0.09); }
      orbe() { this.tono(360, 1080, 0.16, "sawtooth", 0.11); }
      portal() { this.tono(440, 880, 0.15, "triangle", 0.1); }
      moneda() { this.tono(780, 1320, 0.14, "sine", 0.12); }
      muerte() { this.tono(190, 45, 0.24, "sawtooth", 0.16); }
      meta() {
        [523.25, 659.25, 783.99, 1046.5].forEach((f, i) => {
          setTimeout(() => this.tono(f, f * 1.02, 0.16, "triangle", 0.11), i * 80);
        });
      }
    }

    const ICONOS = ["c1", "c2", "c3", "c4", "c5"];
    const COLORES = ["#6ee824", "#22d3ee", "#ff2a85", "#ffd166", "#a855f7", "#ff6b35", "#ffffff"];

    function compilarObjetos(lista, celda, inicio = 680) {
      const objs = [];
      let x = inicio;
      let monedasAgregadas = 0;
      for (const tipo of lista) {
        if (tipo === "pincho") {
          objs.push({ tipo: "pincho", x, fila: 0 });
          x += celda * 4.2;
        } else if (tipo === "bloque") {
          objs.push({ tipo: "bloque", x, fila: 0 });
          objs.push({ tipo: "pincho", x, fila: 1 });
          x += celda * 4.6;
        } else if (tipo === "orbe") {
          objs.push({ tipo: "orbe", x, fila: 1.5 });
          objs.push({ tipo: "pincho", x: x + celda * 1.4, fila: 0 });
          x += celda * 5.2;
        } else if (tipo === "moneda" && monedasAgregadas < 3) {
          monedasAgregadas++;
          objs.push({ tipo: "moneda", idMoneda: `${monedasAgregadas}`, x, fila: 2.1, recogida: false });
          x += celda * 3.8;
        } else if (tipo === "portal_nave") {
          objs.push({ tipo: "portal_nave", x, fila: 0 });
          objs.push({ tipo: "bloque", x: x + celda * 3.5, fila: 0 });
          objs.push({ tipo: "bloque", x: x + celda * 6.5, fila: 3.4 });
          x += celda * 11.2;
        } else if (tipo === "portal_ola") {
          objs.push({ tipo: "portal_ola", x, fila: 0 });
          objs.push({ tipo: "pincho", x: x + celda * 3.4, fila: 0 });
          objs.push({ tipo: "pincho", x: x + celda * 6.2, fila: 2.5 });
          x += celda * 9.5;
        } else if (tipo === "portal_ufo") {
          objs.push({ tipo: "portal_ufo", x, fila: 0 });
          objs.push({ tipo: "bloque", x: x + celda * 3.6, fila: 1.2 });
          x += celda * 9.5;
        } else if (tipo === "portal_cubo") {
          objs.push({ tipo: "portal_cubo", x, fila: 0 });
          x += celda * 5.2;
        } else if (tipo === "portal_grav") {
          objs.push({ tipo: "portal_grav", x, fila: 0 });
          x += celda * 5.2;
        } else {
          x += celda * 2.4;
        }
      }
      return { objs, metaX: x + 350 };
    }

    // 15 niveles (12 clásicos/nuevos + 3 Demons desbloqueables con monedas)
    function crear15Niveles() {
      const specs = [
        { id: 1, nombre: "Stereo Pulse", clase: "Clásico", dif: "Fácil", reqMonedas: 0, bpm: 128, vel: 440, c1: "#0c5ce6", c2: "#062c7a", piso: "#051d52", onda: "triangle", trans: 0, patron: [0, 2, 4, 4, 2, 0, 3, 2], pasos: 118, dens: 0.25, nave: false, ola: false, ufo: false },
        { id: 2, nombre: "Back on Track", clase: "Clásico", dif: "Fácil", reqMonedas: 0, bpm: 132, vel: 455, c1: "#9333ea", c2: "#4c1d95", piso: "#2e1065", onda: "triangle", trans: 2, patron: [0, 3, 5, 4, 2, 4, 5, 7], pasos: 124, dens: 0.27, nave: true, ola: false, ufo: false },
        { id: 3, nombre: "Polargeist Dash", clase: "Clásico", dif: "Normal", reqMonedas: 0, bpm: 135, vel: 472, c1: "#0284c7", c2: "#0c4a6e", piso: "#082f49", onda: "sawtooth", trans: 4, patron: [0, 4, 2, 5, 4, 2, 1, 4], pasos: 132, dens: 0.29, nave: false, ola: true, ufo: false },
        { id: 4, nombre: "Dry Out Orbit", clase: "Clásico", dif: "Normal", reqMonedas: 0, bpm: 138, vel: 488, c1: "#dc2626", c2: "#7f1d1d", piso: "#450a0a", onda: "square", trans: 5, patron: [2, 4, 5, 7, 5, 4, 2, 0], pasos: 140, dens: 0.31, nave: true, ola: false, ufo: true },
        { id: 5, nombre: "Base After Base", clase: "Clásico", dif: "Normal", reqMonedas: 0, bpm: 140, vel: 500, c1: "#2563eb", c2: "#1e3a8a", piso: "#172554", onda: "sawtooth", trans: 3, patron: [0, 2, 5, 7, 5, 3, 2, 4], pasos: 146, dens: 0.32, nave: true, ola: true, ufo: false },
        { id: 6, nombre: "Can't Let Go", clase: "Clásico", dif: "Difícil", reqMonedas: 0, bpm: 144, vel: 515, c1: "#7c3aed", c2: "#4c1d95", piso: "#2e1065", onda: "square", trans: 6, patron: [4, 6, 7, 5, 3, 4, 2, 0], pasos: 154, dens: 0.34, nave: true, ola: false, ufo: true },
        { id: 7, nombre: "Excelsos Horizon", clase: "Nuevo", dif: "Normal", reqMonedas: 0, bpm: 142, vel: 510, c1: "#0d9488", c2: "#134e4a", piso: "#042f2e", onda: "sawtooth", trans: 3, patron: [0, 3, 5, 7, 6, 4, 2, 3], pasos: 158, dens: 0.34, nave: true, ola: true, ufo: false },
        { id: 8, nombre: "Neon Overdrive", clase: "Nuevo", dif: "Difícil", reqMonedas: 0, bpm: 146, vel: 525, c1: "#db2777", c2: "#831843", piso: "#500724", onda: "sawtooth", trans: 7, patron: [4, 5, 7, 5, 3, 4, 2, 0], pasos: 164, dens: 0.36, nave: true, ola: true, ufo: true },
        { id: 9, nombre: "Velocity Studio", clase: "Nuevo", dif: "Difícil", reqMonedas: 0, bpm: 150, vel: 540, c1: "#0891b2", c2: "#164e63", piso: "#083344", onda: "square", trans: 5, patron: [0, 4, 6, 7, 5, 3, 4, 6], pasos: 170, dens: 0.37, nave: true, ola: true, ufo: true },
        { id: 10, nombre: "Apex Geometry", clase: "Nuevo", dif: "Difícil", reqMonedas: 0, bpm: 152, vel: 550, c1: "#ea580c", c2: "#7c2d12", piso: "#431407", onda: "sawtooth", trans: 6, patron: [2, 5, 7, 6, 4, 2, 5, 7], pasos: 176, dens: 0.38, nave: true, ola: true, ufo: true },
        { id: 11, nombre: "Pulse Sanctum", clase: "Nuevo", dif: "Difícil", reqMonedas: 0, bpm: 154, vel: 560, c1: "#4f46e5", c2: "#312e81", piso: "#1e1b4b", onda: "triangle", trans: 8, patron: [0, 3, 6, 7, 5, 4, 2, 5], pasos: 182, dens: 0.39, nave: true, ola: true, ufo: true },
        { id: 12, nombre: "Excelsos Ascent", clase: "Nuevo", dif: "Difícil", reqMonedas: 0, bpm: 156, vel: 570, c1: "#059669", c2: "#064e3b", piso: "#022c22", onda: "sawtooth", trans: 7, patron: [4, 7, 5, 6, 3, 5, 7, 4], pasos: 188, dens: 0.40, nave: true, ola: true, ufo: true },
        // 3 Demons (id 13, 14, 15) desbloqueables por monedas
        { id: 13, nombre: "DEMON I: Crimson Rift", clase: "Demon", dif: "Easy Demon", reqMonedas: 3, bpm: 162, vel: 590, c1: "#9f1239", c2: "#4c0519", piso: "#28020d", onda: "sawtooth", trans: 8, patron: [7, 5, 7, 4, 6, 2, 5, 7], pasos: 198, dens: 0.42, nave: true, ola: true, ufo: true },
        { id: 14, nombre: "DEMON II: Obsidian Core", clase: "Demon", dif: "Medium Demon", reqMonedas: 6, bpm: 168, vel: 612, c1: "#881337", c2: "#2e0411", piso: "#180108", onda: "square", trans: 9, patron: [7, 6, 4, 7, 5, 3, 6, 7], pasos: 210, dens: 0.44, nave: true, ola: true, ufo: true },
        { id: 15, nombre: "DEMON III: Excelsos Lord", clase: "Demon", dif: "Hard Demon", reqMonedas: 10, bpm: 174, vel: 635, c1: "#be123c", c2: "#1f020b", piso: "#110006", onda: "sawtooth", trans: 10, patron: [7, 7, 5, 6, 4, 5, 7, 6], pasos: 225, dens: 0.46, nave: true, ola: true, ufo: true }
      ];

      return specs.map((s) => {
        const celda = 48;
        const lista = [];
        let seed = s.id * 137 + 29;
        const rnd = () => ((seed = (seed * 1664525 + 1013904223) % 4294967296) / 4294967296);

        // Colocar 3 monedas por nivel en posiciones alcanzables
        const posMonedas = new Set([
          Math.floor(s.pasos * 0.18),
          Math.floor(s.pasos * 0.56),
          Math.floor(s.pasos * 0.85)
        ]);

        for (let i = 0; i < s.pasos; i++) {
          if (posMonedas.has(i)) {
            lista.push("moneda");
          } else if (s.nave && i === Math.floor(s.pasos * 0.25)) {
            lista.push("portal_nave", "pincho", "bloque", "portal_cubo");
          } else if (s.ufo && i === Math.floor(s.pasos * 0.48)) {
            lista.push("portal_ufo", "bloque", "portal_cubo");
          } else if (s.ola && i === Math.floor(s.pasos * 0.72)) {
            lista.push("portal_ola", "pincho", "portal_cubo");
          } else if (rnd() < s.dens) {
            const r = Math.floor(rnd() * 3);
            lista.push(r === 0 ? "pincho" : r === 1 ? "bloque" : "orbe");
          } else {
            lista.push("vacio");
          }
        }
        const built = compilarObjetos(lista, celda, 680);
        return { ...s, celda, objetos: built.objs, metaX: built.metaX };
      });
    }

    const niveles15 = crear15Niveles();
    const audio = new AudioGD();
    let modoPantalla = "menu"; // "menu" | "jugando" | "mapa_boss"

    let datos = {
      records: {},
      monedasGanadas: {}, // { [nivelId]: ["1", "2"] }
      jumpsTotales: 0,
      icono: "c2",
      color1: "#6ee824",
      color2: "#22d3ee",
      customs: [],
      musica: true,
      sfx: true,
      vol: 0.85,
      autoCK: true
    };

    try {
      const saved = localStorage.getItem("gd_excelsos_v4");
      if (saved) datos = { ...datos, ...JSON.parse(saved) };
    } catch (_) {}

    function totalMonedas() {
      return Object.values(datos.monedasGanadas || {}).reduce((acc, arr) => acc + (Array.isArray(arr) ? arr.length : 0), 0);
    }

    function guardar() {
      try { localStorage.setItem("gd_excelsos_v4", JSON.stringify(datos)); } catch (_) {}
      audio.musica = datos.musica;
      audio.sfx = datos.sfx;
      audio.vol = datos.vol;
      document.getElementById("menu-monedas-total").textContent = `🪙 Monedas: ${totalMonedas()}`;
      document.getElementById("menu-jumps-total").textContent = `Jumps: ${datos.jumpsTotales}`;
    }
    guardar();

    function todosLosNiveles() {
      const extras = (datos.customs || []).map((c, i) => {
        const built = compilarObjetos(c.lista || [], 48, 620);
        return {
          id: 100 + i, nombre: c.nombre || `Custom ${i + 1}`, clase: "Nuevo", dif: "Custom", reqMonedas: 0,
          bpm: 140, vel: 485, c1: "#1d4ed8", c2: "#0f172a", piso: "#090d16",
          onda: "sawtooth", trans: 3, patron: [0, 2, 4, 5, 4, 2, 3, 5],
          celda: 48, objetos: built.objs, metaX: built.metaX
        };
      });
      return [...niveles15, ...extras];
    }

    const lienzo = document.getElementById("lienzo");
    const ctx = lienzo.getContext("2d");
    const previa = document.getElementById("previa-icono");
    const pctx = previa.getContext("2d");

    function ajustarCanvas() {
      const dpr = Math.min(window.devicePixelRatio || 1, 2);
      lienzo.width = Math.floor(window.innerWidth * dpr);
      lienzo.height = Math.floor(window.innerHeight * dpr);
      ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    }
    window.addEventListener("resize", ajustarCanvas);
    ajustarCanvas();

    function pisoY() {
      return window.innerHeight - Math.max(96, Math.floor(window.innerHeight * 0.2));
    }

    let nivelActual = null;
    let intento = 1;
    let jumpsNivel = 0;
    let practica = false;
    let ck = null;
    let ultimoAutoCK = 0;
    let pulsando = false;
    let moverIzq = false;
    let moverDer = false;
    let camX = 0;
    let jugador = { x: 150, y: 0, vy: 0, tam: 44, modo: "cubo", gravInv: false, enSuelo: false, rot: 0, muerto: false };

    // Estado del modo caminar en mapa + boss
    let caminante = { x: 120, y: 0, vy: 0, tam: 44, rot: 0, enSuelo: false, hpBoss: 100, proyectiles: [], cooldownBoss: 1.4 };
    let tPrev = performance.now();

    function dibujarCubo(c, cx, cy, tam, rot, ic, c1, c2) {
      c.save(); c.translate(cx, cy); c.rotate(rot);
      const m = tam / 2;
      c.fillStyle = c1; c.strokeStyle = "#061438"; c.lineWidth = 3;
      c.beginPath(); c.roundRect(-m, -m, tam, tam, 6); c.fill(); c.stroke();

      c.fillStyle = c2; c.strokeStyle = "#061438"; c.lineWidth = 2;
      if (ic === "c1") c.fillRect(-m * 0.5, -m * 0.45, tam * 0.4, tam * 0.4);
      else if (ic === "c2") {
        c.beginPath(); c.moveTo(0, -m * 0.52); c.lineTo(m * 0.52, 0); c.lineTo(0, m * 0.52); c.lineTo(-m * 0.52, 0); c.closePath();
        c.fill(); c.stroke();
      } else if (ic === "c3") {
        c.strokeRect(-m * 0.6, -m * 0.6, tam * 0.6, tam * 0.6);
        c.strokeRect(0, 0, tam * 0.35, tam * 0.35);
      } else if (ic === "c4") {
        c.beginPath(); c.arc(tam * 0.08, -tam * 0.04, tam * 0.22, 0, Math.PI * 2); c.fill(); c.stroke();
      } else {
        c.beginPath(); c.arc(0, 0, tam * 0.25, 0, Math.PI * 2); c.fill(); c.stroke();
      }
      c.restore();
    }

    function dibujarNave(c, cx, cy, tam, rot, c1, c2, gravInv) {
      c.save(); c.translate(cx, cy); c.rotate(rot);
      if (gravInv) c.scale(1, -1);
      c.fillStyle = c1; c.strokeStyle = "#ffffff"; c.lineWidth = 2.5;
      c.beginPath();
      c.moveTo(tam * 0.65, 0); c.lineTo(-tam * 0.52, -tam * 0.35); c.lineTo(-tam * 0.32, 0); c.lineTo(-tam * 0.52, tam * 0.35);
      c.closePath(); c.fill(); c.stroke();
      c.fillStyle = c2;
      c.beginPath(); c.arc(tam * 0.08, 0, tam * 0.14, 0, Math.PI * 2); c.fill();
      c.restore();
    }

    function dibujarOla(c, cx, cy, tam, rot, c1) {
      c.save(); c.translate(cx, cy); c.rotate(rot);
      c.fillStyle = c1; c.strokeStyle = "#ffffff"; c.lineWidth = 2.5;
      c.beginPath();
      c.moveTo(tam * 0.56, 0); c.lineTo(-tam * 0.48, -tam * 0.42); c.lineTo(-tam * 0.24, 0); c.lineTo(-tam * 0.48, tam * 0.42);
      c.closePath(); c.fill(); c.stroke();
      c.restore();
    }

    function dibujarUFO(c, cx, cy, tam, c1, c2) {
      c.save(); c.translate(cx, cy);
      c.fillStyle = "rgba(255,255,255,0.35)"; c.strokeStyle = "#ffffff"; c.lineWidth = 2;
      c.beginPath(); c.arc(0, -tam * 0.06, tam * 0.28, Math.PI, 0); c.fill(); c.stroke();
      c.fillStyle = c1;
      c.beginPath(); c.ellipse(0, tam * 0.05, tam * 0.55, tam * 0.22, 0, 0, Math.PI * 2); c.fill(); c.stroke();
      c.fillStyle = c2;
      c.beginPath(); c.arc(0, tam * 0.05, 3.5, 0, Math.PI * 2); c.fill();
      c.restore();
    }

    function cerrarModales() {
      document.querySelectorAll(".modal-ventana").forEach((m) => m.classList.remove("visible"));
      document.getElementById("pantalla-carrusel").classList.remove("visible");
    }

    function volverMenu() {
      modoPantalla = "menu";
      cerrarModales();
      document.getElementById("modal-fin").classList.remove("visible");
      document.getElementById("hud").classList.remove("visible");
      document.getElementById("controles-caminar").classList.remove("visible");
      document.getElementById("menu-principal").classList.remove("oculto");
      guardar();
    }

    function abrirCarrusel15() {
      cerrarModales();
      document.getElementById("menu-principal").classList.add("oculto");
      const pista = document.getElementById("carrusel-pista");
      pista.innerHTML = "";
      const monedasActuales = totalMonedas();

      todosLosNiveles().forEach((n) => {
        const rec = datos.records[n.id] || 0;
        const mGanadas = (datos.monedasGanadas[n.id] || []).length;
        const bloqueado = (n.reqMonedas || 0) > monedasActuales;
        const chipClase = n.clase === "Demon" ? "demon" : n.clase === "Nuevo" ? "nuevo" : "";

        const card = document.createElement("div");
        card.className = "tarjeta-nivel" + (n.clase === "Demon" ? " demon-card" : "");
        card.innerHTML = `
          <div class="fila-chips">
            <span>Nv.${n.id} · ${n.dif} · ${n.bpm} BPM</span>
            <span class="chip ${chipClase}">${n.clase}</span>
          </div>
          <div style="font-size:19px; font-weight:950;">${n.nombre}</div>
          <div style="font-size:12px; color:#cbd5e1;">Récord: ${rec}% · 🪙 ${mGanadas}/3</div>
          <div class="barra-rec"><div style="width:${rec}%"></div></div>
          ${bloqueado
            ? `<div style="font-size:12px; font-weight:900; color:#fda4af; margin-top:4px;">🔒 Requiere ${n.reqMonedas} monedas (tienes ${monedasActuales})</div>`
            : `<button class="btn btn-verde" style="margin-top:4px;">Jugar Nivel</button>`
          }
        `;
        if (!bloqueado) {
          card.querySelector("button").onclick = () => arrancarNivel(n.id, true);
        }
        pista.appendChild(card);
      });

      document.getElementById("pantalla-carrusel").classList.add("visible");
    }

    document.getElementById("btn-carr-izq").onclick = () => {
      document.getElementById("carrusel-pista").scrollBy({ left: -340, behavior: "smooth" });
    };
    document.getElementById("btn-carr-der").onclick = () => {
      document.getElementById("carrusel-pista").scrollBy({ left: 340, behavior: "smooth" });
    };

    function abrirModoMapaBoss() {
      cerrarModales();
      document.getElementById("menu-principal").classList.add("oculto");
      document.getElementById("modal-fin").classList.remove("visible");
      document.getElementById("hud").classList.add("visible");
      document.getElementById("controles-caminar").classList.add("visible");
      modoPantalla = "mapa_boss";

      const sy = pisoY();
      caminante.x = 120;
      caminante.y = sy - caminante.tam;
      caminante.vy = 0;
      caminante.rot = 0;
      caminante.enSuelo = true;
      caminante.hpBoss = 100;
      caminante.proyectiles = [];
      caminante.cooldownBoss = 1.2;
      document.getElementById("barra-avance-fill").style.width = "100%";
      document.getElementById("pct-avance").textContent = "BOSS: 100%";
      document.getElementById("hud-jumps").textContent = `Jumps: ${datos.jumpsTotales}`;
    }

    function renderIconKit() {
      const bIc = document.getElementById("lista-iconos");
      const b1 = document.getElementById("paleta-1");
      const b2 = document.getElementById("paleta-2");
      bIc.innerHTML = ""; b1.innerHTML = ""; b2.innerHTML = "";

      ICONOS.forEach((ic, idx) => {
        const b = document.createElement("button");
        b.className = "btn" + (datos.icono === ic ? " activo" : "");
        b.textContent = `Cubo ${idx + 1}`;
        b.onclick = () => { datos.icono = ic; guardar(); renderIconKit(); };
        bIc.appendChild(b);
      });

      COLORES.forEach((hex) => {
        const p1 = document.createElement("button");
        p1.style.cssText = `width:28px;height:28px;border-radius:50%;border:2px solid ${datos.color1===hex?"#fff":"rgba(255,255,255,0.35)"};background:${hex};cursor:pointer;`;
        p1.onclick = () => { datos.color1 = hex; guardar(); renderIconKit(); };
        b1.appendChild(p1);

        const p2 = document.createElement("button");
        p2.style.cssText = `width:28px;height:28px;border-radius:50%;border:2px solid ${datos.color2===hex?"#fff":"rgba(255,255,255,0.35)"};background:${hex};cursor:pointer;`;
        p2.onclick = () => { datos.color2 = hex; guardar(); renderIconKit(); };
        b2.appendChild(p2);
      });

      pctx.clearRect(0, 0, previa.width, previa.height);
      dibujarCubo(pctx, 55, 55, 54, 0, datos.icono, datos.color1, datos.color2);
    }

    let piezaSel = "pincho";
    let casillas = Array(36).fill("vacio");
    casillas[3] = "moneda"; casillas[6] = "pincho"; casillas[11] = "portal_nave"; casillas[16] = "bloque"; casillas[21] = "portal_ola"; casillas[26] = "moneda"; casillas[30] = "portal_cubo";
    const sim = { pincho: "▲", bloque: "■", orbe: "●", moneda: "🪙", portal_nave: "✈", portal_ola: "〰", portal_ufo: "🛸", portal_cubo: "▣", portal_grav: "↕", vacio: "·" };

    function renderEditor(msg = "") {
      document.querySelectorAll("[data-p]").forEach((btn) => {
        btn.classList.toggle("activo", btn.dataset.p === piezaSel);
        btn.onclick = () => { piezaSel = btn.dataset.p; renderEditor(""); };
      });
      const tira = document.getElementById("pista-edit");
      tira.innerHTML = "";
      casillas.forEach((val, i) => {
        const slot = document.createElement("div");
        slot.className = "celda-edit";
        slot.textContent = sim[val] || "·";
        slot.onclick = () => { casillas[i] = piezaSel; renderEditor(""); };
        tira.appendChild(slot);
      });
      document.getElementById("msg-edit").textContent = msg;
    }

    function syncAjustes() {
      document.getElementById("aj-musica").textContent = datos.musica ? "ON" : "OFF";
      document.getElementById("aj-sfx").textContent = datos.sfx ? "ON" : "OFF";
      document.getElementById("aj-autock").textContent = datos.autoCK ? "ON" : "OFF";
      document.getElementById("aj-vol").value = Math.round(datos.vol * 100);
      document.getElementById("aj-vol-lbl").textContent = `${Math.round(datos.vol * 100)}%`;
      document.getElementById("btn-musica-menu").textContent = `Música: ${datos.musica ? "ON" : "OFF"}`;
      document.getElementById("hud-btn-audio").textContent = `Audio: ${datos.musica || datos.sfx ? "ON" : "OFF"}`;
    }

    function arrancarNivel(id, resetInt) {
      const found = todosLosNiveles().find((x) => x.id === id);
      if (!found) return;
      nivelActual = found;
      if (resetInt) intento = 1;
      jumpsNivel = 0;
      ck = null;
      modoPantalla = "jugando";
      cerrarModales();
      document.getElementById("menu-principal").classList.add("oculto");
      document.getElementById("modal-fin").classList.remove("visible");
      document.getElementById("controles-caminar").classList.remove("visible");
      document.getElementById("hud").classList.add("visible");
      resetIntento();
    }

    function resetIntento() {
      const sy = pisoY();
      jugador.tam = Math.max(36, Math.min(48, Math.floor(nivelActual.celda * 0.92)));
      jugador.x = Math.min(170, Math.max(85, Math.floor(window.innerWidth * 0.18)));
      jugador.modo = "cubo";
      jugador.gravInv = false;
      jumpsNivel = 0;
      audio.resetPaso();

      if (practica && ck) {
        camX = ck.camX;
        jugador.y = Math.min(sy - jugador.tam, Math.max(14, ck.y));
        jugador.vy = ck.vy; jugador.rot = ck.rot; jugador.modo = ck.modo; jugador.gravInv = ck.gravInv;
        ultimoAutoCK = camX;
      } else {
        camX = 0; jugador.y = sy - jugador.tam; jugador.vy = 0; jugador.rot = 0; ultimoAutoCK = 0;
      }
      jugador.enSuelo = false; jugador.muerto = false;
      nivelActual.objetos.forEach((o) => (o.usado = false));

      const mGan = (datos.monedasGanadas[nivelActual.id] || []).length;
      document.getElementById("hud-monedas").textContent = `🪙 ${mGan}/3`;
      document.getElementById("hud-jumps").textContent = "Jumps: 0";
      document.getElementById("hud-intento").textContent = `Intento ${intento}`;
      document.getElementById("barra-avance-fill").style.width = "0%";
      document.getElementById("pct-avance").textContent = "0%";
    }

    function registrarSalto() {
      jumpsNivel++;
      datos.jumpsTotales++;
      guardar();
      document.getElementById("hud-jumps").textContent = `Jumps: ${jumpsNivel}`;
    }

    function saltar(esOrbe) {
      if (!jugador.enSuelo && !esOrbe) return;
      jugador.vy = (jugador.gravInv ? 1 : -1) * (esOrbe ? 760 : 670);
      jugador.enSuelo = false;
      registrarSalto();
      if (esOrbe) audio.orbe(); else audio.salto();
    }

    function terminar(gano, pct) {
      if (jugador.muerto) return;
      jugador.muerto = true;
      if (gano) {
        audio.meta();
        datos.records[nivelActual.id] = 100;
        guardar();
        document.getElementById("fin-titulo").textContent = "¡Nivel Completado!";
        document.getElementById("fin-texto").textContent = `${nivelActual.nombre} · Jumps: ${jumpsNivel} · 🪙 ${(datos.monedasGanadas[nivelActual.id] || []).length}/3`;
        const idx = niveles15.findIndex((n) => n.id === nivelActual.id);
        document.getElementById("btn-fin-siguiente").style.display = idx >= 0 && idx < niveles15.length - 1 ? "inline-block" : "none";
      } else {
        audio.muerte();
        if (!practica && pct > (datos.records[nivelActual.id] || 0)) {
          datos.records[nivelActual.id] = pct;
          guardar();
        }
        document.getElementById("fin-titulo").textContent = "¡Chocaste!";
        document.getElementById("fin-texto").textContent = `${pct}% · Intento ${intento} · Jumps: ${jumpsNivel}`;
        document.getElementById("btn-fin-siguiente").style.display = "none";
      }
      document.getElementById("modal-fin").classList.add("visible");
    }

    function actualizarMapaBoss(dt) {
      const sy = pisoY();
      const w = window.innerWidth;
      const spd = 310;
      if (moverIzq) { caminante.x -= spd * dt; caminante.rot -= 6.5 * dt; }
      if (moverDer) { caminante.x += spd * dt; caminante.rot += 6.5 * dt; }
      caminante.x = Math.max(40, Math.min(w - caminante.tam - 40, caminante.x));

      caminante.vy += 2100 * dt;
      caminante.y += caminante.vy * dt;
      if (caminante.y + caminante.tam >= sy) {
        caminante.y = sy - caminante.tam;
        caminante.vy = 0;
        caminante.enSuelo = true;
      } else {
        caminante.enSuelo = false;
      }

      // Boss en la zona derecha: ataca con ondas y recibe daño cuando caes encima o saltas sobre su núcleo
      const bossX = w - 150;
      const bossY = sy - 92;
      caminante.cooldownBoss -= dt;
      if (caminante.cooldownBoss <= 0) {
        caminante.cooldownBoss = 1.45;
        caminante.proyectiles.push({ x: bossX - 20, y: sy - 28, vx: -340 });
      }

      for (let i = caminante.proyectiles.length - 1; i >= 0; i--) {
        const pr = caminante.proyectiles[i];
        pr.x += pr.vx * dt;
        if (pr.x < -30) { caminante.proyectiles.splice(i, 1); continue; }
        if (Math.abs(pr.x - (caminante.x + caminante.tam / 2)) < 26 && Math.abs(pr.y - (caminante.y + caminante.tam / 2)) < 26) {
          audio.muerte();
          caminante.x = 120;
          caminante.proyectiles = [];
          break;
        }
      }

      // Golpear al Boss saltando encima
      if (
        caminante.x + caminante.tam > bossX - 24 &&
        caminante.x < bossX + 54 &&
        caminante.y + caminante.tam >= bossY - 12 &&
        caminante.y + caminante.tam <= bossY + 28 &&
        caminante.vy > 0
      ) {
        caminante.hpBoss = Math.max(0, caminante.hpBoss - 25);
        caminante.vy = -560;
        audio.orbe();
        document.getElementById("pct-avance").textContent = `BOSS: ${caminante.hpBoss}%`;
        document.getElementById("barra-avance-fill").style.width = `${caminante.hpBoss}%`;
        if (caminante.hpBoss <= 0) {
          audio.meta();
          caminante.hpBoss = 100;
          document.getElementById("pct-avance").textContent = "¡BOSS DERROTADO!";
        }
      }
    }

    function actualizar(dt) {
      if (modoPantalla === "mapa_boss") { actualizarMapaBoss(dt); return; }
      if (modoPantalla !== "jugando" || !nivelActual || jugador.muerto) return;

      const sy = pisoY();
      const celda = nivelActual.celda;
      const mx = camX + jugador.x;
      const pct = Math.min(100, Math.max(0, Math.floor(((mx - 150) / (nivelActual.metaX - 150)) * 100)));

      camX += nivelActual.vel * dt;
      audio.seguirRitmo(camX + jugador.x, nivelActual.metaX, nivelActual);

      if (practica && datos.autoCK && camX - ultimoAutoCK >= 650) {
        ultimoAutoCK = camX;
        ck = { camX, y: jugador.y, vy: jugador.vy, rot: jugador.rot, modo: jugador.modo, gravInv: jugador.gravInv };
      }

      const yAnt = jugador.y;
      const grav = 2150;

      if (jugador.modo === "ola") {
        const slope = nivelActual.vel * 0.92;
        jugador.vy = (pulsando ? -slope : slope) * (jugador.gravInv ? -1 : 1);
        jugador.y += jugador.vy * dt;
        if (jugador.y < 14) jugador.y = 14;
        if (jugador.y + jugador.tam >= sy) jugador.y = sy - jugador.tam;
        jugador.rot = (jugador.vy / Math.max(1, nivelActual.vel)) * 0.68;
      } else if (jugador.modo === "nave") {
        const s = jugador.gravInv ? -1 : 1;
        jugador.vy += (pulsando ? -1550 * s : 1250 * s) * dt;
        jugador.vy = Math.max(-440, Math.min(440, jugador.vy));
        jugador.y += jugador.vy * dt;
        if (jugador.y < 14) { jugador.y = 14; jugador.vy = 0; }
        if (jugador.y + jugador.tam >= sy) { jugador.y = sy - jugador.tam; jugador.vy = 0; }
        jugador.rot = (jugador.vy / 440) * 0.45;
      } else if (jugador.modo === "ufo") {
        jugador.vy += (jugador.gravInv ? -grav * 0.85 : grav * 0.85) * dt;
        jugador.y += jugador.vy * dt;
        if (jugador.y < 14) { jugador.y = 14; jugador.vy = 0; }
        if (jugador.y + jugador.tam >= sy) { jugador.y = sy - jugador.tam; jugador.vy = 0; }
        jugador.rot = 0;
      } else {
        jugador.vy += (jugador.gravInv ? -grav : grav) * dt;
        jugador.y += jugador.vy * dt;
        jugador.enSuelo = false;
        if (!jugador.gravInv && jugador.y + jugador.tam >= sy) { jugador.y = sy - jugador.tam; jugador.vy = 0; jugador.enSuelo = true; }
        else if (jugador.gravInv && jugador.y <= 18) { jugador.y = 18; jugador.vy = 0; jugador.enSuelo = true; }
        if (!jugador.enSuelo) jugador.rot += (jugador.gravInv ? -6.4 : 6.4) * dt;
        else {
          const q = Math.PI / 2;
          jugador.rot += (Math.round(jugador.rot / q) * q - jugador.rot) * Math.min(1, 18 * dt);
        }
        if (pulsando && jugador.enSuelo) saltar(false);
      }

      document.getElementById("barra-avance-fill").style.width = `${pct}%`;
      document.getElementById("pct-avance").textContent = `${pct}%`;

      if (camX + jugador.x >= nivelActual.metaX) { terminar(true, 100); return; }

      const pad = jugador.tam * 0.18;
      const jL = camX + jugador.x + pad, jR = camX + jugador.x + jugador.tam - pad, jT = jugador.y + pad, jB = jugador.y + jugador.tam - pad;

      for (const obj of nivelActual.objetos) {
        const ox = obj.x, oy = sy - (obj.fila + 1) * celda;
        if (ox + celda * 2 < jL - 100 || ox - celda * 2 > jR + 1200) continue;

        if (obj.tipo === "moneda" && !obj.usado) {
          const cy = sy - obj.fila * celda - celda * 0.5;
          if (Math.hypot(ox + celda * 0.5 - (camX + jugador.x + jugador.tam * 0.5), cy - (jugador.y + jugador.tam * 0.5)) < celda * 0.85) {
            obj.usado = true;
            audio.moneda();
            if (!datos.monedasGanadas[nivelActual.id]) datos.monedasGanadas[nivelActual.id] = [];
            if (!datos.monedasGanadas[nivelActual.id].includes(obj.idMoneda)) {
              datos.monedasGanadas[nivelActual.id].push(obj.idMoneda);
              guardar();
            }
            document.getElementById("hud-monedas").textContent = `🪙 ${(datos.monedasGanadas[nivelActual.id] || []).length}/3`;
          }
        } else if (["portal_nave", "portal_ola", "portal_ufo", "portal_cubo"].includes(obj.tipo)) {
          if (jR > ox && jL < ox + celda && jB > oy - celda * 1.4 && jT < oy + celda) {
            const nm = obj.tipo === "portal_nave" ? "nave" : obj.tipo === "portal_ola" ? "ola" : obj.tipo === "portal_ufo" ? "ufo" : "cubo";
            if (jugador.modo !== nm) { jugador.modo = nm; jugador.vy = 0; audio.portal(); }
          }
        } else if (obj.tipo === "portal_grav") {
          if (jR > ox && jL < ox + celda && jB > oy - celda * 1.4 && jT < oy + celda && !obj.usado) {
            obj.usado = true; jugador.gravInv = !jugador.gravInv; jugador.vy = 0; audio.portal();
          }
        } else if (obj.tipo === "bloque") {
          if (jR > ox && jL < ox + celda && jB > oy && jT < oy + celda) {
            if (jugador.modo === "cubo" && !jugador.gravInv && yAnt + jugador.tam <= oy + 14 && jugador.vy >= 0) {
              jugador.y = oy - jugador.tam; jugador.vy = 0; jugador.enSuelo = true;
            } else if (jugador.modo === "cubo" && jugador.gravInv && yAnt >= oy + celda - 14 && jugador.vy <= 0) {
              jugador.y = oy + celda; jugador.vy = 0; jugador.enSuelo = true;
            } else { terminar(false, pct); return; }
          }
        } else if (obj.tipo === "pincho") {
          if (jR > ox + celda * 0.24 && jL < ox + celda * 0.76 && jB > oy + celda * 0.25 && jT < oy + celda) {
            terminar(false, pct); return;
          }
        } else if (obj.tipo === "orbe") {
          const cx = ox + celda * 0.5, cy = sy - obj.fila * celda - celda * 0.5;
          if (Math.hypot(cx - (camX + jugador.x + jugador.tam * 0.5), cy - (jugador.y + jugador.tam * 0.5)) < celda * 0.78 && pulsando && !obj.usado) {
            obj.usado = true;
            if (jugador.modo === "nave" || jugador.modo === "ufo") { jugador.vy = (jugador.gravInv ? 1 : -1) * 430; registrarSalto(); audio.orbe(); }
            else saltar(true);
          }
        }
      }
    }

    function dibujar() {
      const w = window.innerWidth, h = window.innerHeight, sy = pisoY();
      if (modoPantalla === "menu") {
        ctx.fillStyle = "#08358a"; ctx.fillRect(0, 0, w, h);
        ctx.strokeStyle = "rgba(255,255,255,0.09)"; ctx.lineWidth = 1.5;
        const g = 60, off = -((performance.now() * 0.05) % g);
        for (let x = off; x < w; x += g) { ctx.beginPath(); ctx.moveTo(x, 0); ctx.lineTo(x, h); ctx.stroke(); }
        for (let y = 0; y < h; y += g) { ctx.beginPath(); ctx.moveTo(0, y); ctx.lineTo(w, y); ctx.stroke(); }
        return;
      }

      if (modoPantalla === "mapa_boss") {
        ctx.fillStyle = "#17092b"; ctx.fillRect(0, 0, w, sy);
        ctx.fillStyle = "#0d051a"; ctx.fillRect(0, sy, w, h - sy);
        ctx.strokeStyle = "#f43f5e"; ctx.lineWidth = 3;
        ctx.beginPath(); ctx.moveTo(0, sy); ctx.lineTo(w, sy); ctx.stroke();

        // Boss en el extremo derecho
        const bx = w - 150, by = sy - 92;
        ctx.fillStyle = "#f43f5e"; ctx.strokeStyle = "#ffffff"; ctx.lineWidth = 3;
        ctx.beginPath(); ctx.roundRect(bx - 24, by, 78, 92, 14); ctx.fill(); ctx.stroke();
        ctx.fillStyle = "#ffffff";
        ctx.beginPath(); ctx.arc(bx + 4, by + 34, 8, 0, Math.PI * 2); ctx.arc(bx + 28, by + 34, 8, 0, Math.PI * 2); ctx.fill();

        for (const pr of caminante.proyectiles) {
          ctx.fillStyle = "#ffd166";
          ctx.beginPath(); ctx.arc(pr.x, pr.y, 11, 0, Math.PI * 2); ctx.fill();
        }

        dibujarCubo(ctx, caminante.x + caminante.tam / 2, caminante.y + caminante.tam / 2, caminante.tam, caminante.rot, datos.icono, datos.color1, datos.color2);
        return;
      }

      if (!nivelActual) return;
      const celda = nivelActual.celda;
      const grad = ctx.createLinearGradient(0, 0, 0, sy);
      grad.addColorStop(0, nivelActual.c1); grad.addColorStop(1, nivelActual.c2);
      ctx.fillStyle = grad; ctx.fillRect(0, 0, w, sy);

      for (const obj of nivelActual.objetos) {
        const px = obj.x - camX, py = sy - (obj.fila + 1) * celda;
        if (px + celda * 2 < -50 || px - celda * 2 > w + 50) continue;
        if (obj.tipo === "bloque") {
          ctx.fillStyle = "rgba(6,14,38,0.9)"; ctx.strokeStyle = "#ffffff"; ctx.lineWidth = 2.5;
          ctx.beginPath(); ctx.roundRect(px, py, celda, celda, 5); ctx.fill(); ctx.stroke();
        } else if (obj.tipo === "pincho") {
          ctx.fillStyle = "#ffffff"; ctx.strokeStyle = "#061438"; ctx.lineWidth = 2;
          ctx.beginPath(); ctx.moveTo(px + celda * 0.14, py + celda); ctx.lineTo(px + celda * 0.5, py + celda * 0.16); ctx.lineTo(px + celda * 0.86, py + celda);
          ctx.closePath(); ctx.fill(); ctx.stroke();
        } else if (obj.tipo === "moneda") {
          const cy = sy - obj.fila * celda - celda * 0.5;
          ctx.fillStyle = obj.usado ? "rgba(255,209,102,0.22)" : "#ffd166";
          ctx.strokeStyle = "#ffffff"; ctx.lineWidth = 2.5;
          ctx.beginPath(); ctx.arc(px + celda * 0.5, cy, celda * 0.34, 0, Math.PI * 2); ctx.fill(); ctx.stroke();
        } else if (obj.tipo === "orbe") {
          const ox = px + celda * 0.5, oy = sy - obj.fila * celda - celda * 0.5;
          ctx.fillStyle = obj.usado ? "rgba(255,255,255,0.25)" : "#ffd166"; ctx.strokeStyle = "#ffffff"; ctx.lineWidth = 2;
          ctx.beginPath(); ctx.arc(ox, oy, celda * 0.32, 0, Math.PI * 2); ctx.fill(); ctx.stroke();
        } else if (obj.tipo.startsWith("portal_")) {
          ctx.strokeStyle = "#ffffff"; ctx.fillStyle = "rgba(255,255,255,0.16)"; ctx.lineWidth = 3;
          ctx.beginPath(); ctx.ellipse(px + celda * 0.5, py + celda * 0.2, celda * 0.34, celda * 1.1, 0, 0, Math.PI * 2); ctx.fill(); ctx.stroke();
        }
      }

      ctx.fillStyle = nivelActual.piso; ctx.fillRect(0, sy, w, h - sy);
      ctx.strokeStyle = "#ffffff"; ctx.lineWidth = 3;
      ctx.beginPath(); ctx.moveTo(0, sy); ctx.lineTo(w, sy); ctx.stroke();

      if (!jugador.muerto) {
        const cx = jugador.x + jugador.tam / 2, cy = jugador.y + jugador.tam / 2;
        if (jugador.modo === "nave") dibujarNave(ctx, cx, cy, jugador.tam, jugador.rot, datos.color1, datos.color2, jugador.gravInv);
        else if (jugador.modo === "ola") dibujarOla(ctx, cx, cy, jugador.tam, jugador.rot, datos.color1);
        else if (jugador.modo === "ufo") dibujarUFO(ctx, cx, cy, jugador.tam, datos.color1, datos.color2);
        else dibujarCubo(ctx, cx, cy, jugador.tam, jugador.rot, datos.icono, datos.color1, datos.color2);
      }
    }

    function loop(ahora) {
      const dt = Math.min(0.05, (ahora - tPrev) / 1000);
      tPrev = ahora;
      actualizar(dt);
      dibujar();
      requestAnimationFrame(loop);
    }
    requestAnimationFrame(loop);

    // Eventos UI
    document.getElementById("btn-play-principal").onclick = () => { audio.despertar(); arrancarNivel(1, true); };
    document.getElementById("btn-abrir-carrusel").onclick = () => { audio.despertar(); abrirCarrusel15(); };
    document.getElementById("btn-cerrar-carrusel").onclick = volverMenu;
    document.getElementById("btn-abrir-mapa").onclick = () => { audio.despertar(); abrirModoMapaBoss(); };
    document.getElementById("btn-abrir-iconos").onclick = () => { audio.despertar(); cerrarModales(); renderIconKit(); document.getElementById("modal-iconos").classList.add("visible"); };
    document.getElementById("btn-cerrar-iconos").onclick = () => document.getElementById("modal-iconos").classList.remove("visible");
    document.getElementById("btn-abrir-creador").onclick = () => { audio.despertar(); cerrarModales(); renderEditor(""); document.getElementById("modal-creador").classList.add("visible"); };
    document.getElementById("btn-cerrar-creador").onclick = () => document.getElementById("modal-creador").classList.remove("visible");
    document.getElementById("btn-abrir-ajustes").onclick = () => { audio.despertar(); cerrarModales(); syncAjustes(); document.getElementById("modal-ajustes").classList.add("visible"); };
    document.getElementById("btn-cerrar-ajustes").onclick = () => document.getElementById("modal-ajustes").classList.remove("visible");

    document.getElementById("btn-musica-menu").onclick = () => { audio.despertar(); datos.musica = !datos.musica; guardar(); syncAjustes(); };
    document.getElementById("aj-musica").onclick = () => { datos.musica = !datos.musica; guardar(); syncAjustes(); };
    document.getElementById("aj-sfx").onclick = () => { datos.sfx = !datos.sfx; guardar(); syncAjustes(); };
    document.getElementById("aj-autock").onclick = () => { datos.autoCK = !datos.autoCK; guardar(); syncAjustes(); };
    document.getElementById("aj-vol").oninput = (e) => { datos.vol = Number(e.target.value) / 100; guardar(); syncAjustes(); };

    document.getElementById("btn-probar-custom").onclick = () => {
      const nombre = (document.getElementById("nombre-custom").value || "Nivel Custom").trim();
      const built = compilarObjetos(casillas, 48, 600);
      nivelActual = { id: 999, nombre, clase: "Nuevo", dif: "Prueba", reqMonedas: 0, bpm: 140, vel: 485, c1: "#1d4ed8", c2: "#0f172a", piso: "#090d16", onda: "sawtooth", trans: 3, patron: [0, 2, 4, 5, 4, 2, 3, 5], celda: 48, objetos: built.objs, metaX: built.metaX };
      intento = 1; ck = null; modoPantalla = "jugando";
      cerrarModales(); document.getElementById("menu-principal").classList.add("oculto"); document.getElementById("hud").classList.add("visible");
      resetIntento();
    };

    document.getElementById("btn-guardar-custom").onclick = () => {
      const nombre = (document.getElementById("nombre-custom").value || "Nivel Excelsos Custom").trim();
      datos.customs.push({ nombre, lista: [...casillas] });
      guardar();
      renderEditor(`Guardado "${nombre}".`);
    };

    document.getElementById("hud-btn-salir").onclick = () => {
      if (modoPantalla === "mapa_boss") volverMenu();
      else abrirCarrusel15();
    };

    document.getElementById("hud-btn-practica").onclick = () => {
      practica = !practica;
      if (!practica) ck = null;
      const b = document.getElementById("hud-btn-practica");
      b.textContent = `Práctica: ${practica ? "ON" : "OFF"}`;
      b.classList.toggle("activo", practica);
      document.getElementById("hud-btn-ck").style.display = practica ? "inline-block" : "none";
    };

    document.getElementById("hud-btn-ck").onclick = () => {
      if (!practica || jugador.muerto) return;
      ck = { camX, y: jugador.y, vy: jugador.vy, rot: jugador.rot, modo: jugador.modo, gravInv: jugador.gravInv };
    };

    document.getElementById("hud-btn-audio").onclick = () => {
      const on = datos.musica || datos.sfx;
      datos.musica = !on; datos.sfx = !on; guardar(); syncAjustes();
    };

    document.getElementById("btn-fin-reintentar").onclick = () => {
      intento++;
      document.getElementById("modal-fin").classList.remove("visible");
      resetIntento();
    };

    document.getElementById("btn-fin-siguiente").onclick = () => {
      const idx = niveles15.findIndex((n) => n.id === nivelActual.id);
      if (idx >= 0 && idx < niveles15.length - 1) arrancarNivel(niveles15[idx + 1].id, true);
    };

    document.getElementById("btn-fin-niveles").onclick = () => {
      document.getElementById("modal-fin").classList.remove("visible");
      abrirCarrusel15();
    };

    // Controles caminar/boss
    const bIzq = document.getElementById("btn-izq");
    const bDer = document.getElementById("btn-der");
    const bSalt = document.getElementById("btn-salto-caminar");
    bIzq.onpointerdown = () => (moverIzq = true);
    bIzq.onpointerup = bIzq.onpointerleave = () => (moverIzq = false);
    bDer.onpointerdown = () => (moverDer = true);
    bDer.onpointerup = bDer.onpointerleave = () => (moverDer = false);
    bSalt.onpointerdown = () => {
      if (modoPantalla === "mapa_boss" && caminante.enSuelo) {
        caminante.vy = -670;
        caminante.enSuelo = false;
        registrarSalto();
        audio.salto();
      }
    };

    window.addEventListener("keydown", (e) => {
      if (e.code === "ArrowLeft" || e.code === "KeyA") moverIzq = true;
      if (e.code === "ArrowRight" || e.code === "KeyD") moverDer = true;
      if (e.code === "Space" || e.code === "ArrowUp" || e.code === "KeyW") {
        if (modoPantalla === "jugando") {
          e.preventDefault(); audio.despertar();
          if (!pulsando) {
            pulsando = true;
            if (jugador.modo === "cubo") saltar(false);
            else if (jugador.modo === "ufo") { jugador.vy = (jugador.gravInv ? 1 : -1) * 560; registrarSalto(); audio.salto(); }
          }
        } else if (modoPantalla === "mapa_boss") {
          e.preventDefault(); audio.despertar();
          if (caminante.enSuelo) { caminante.vy = -670; caminante.enSuelo = false; registrarSalto(); audio.salto(); }
        }
      }
    });

    window.addEventListener("keyup", (e) => {
      if (e.code === "ArrowLeft" || e.code === "KeyA") moverIzq = false;
      if (e.code === "ArrowRight" || e.code === "KeyD") moverDer = false;
      if (e.code === "Space" || e.code === "ArrowUp" || e.code === "KeyW") pulsando = false;
    });

    lienzo.addEventListener("pointerdown", (e) => {
      if (modoPantalla !== "jugando") return;
      e.preventDefault(); audio.despertar(); pulsando = true;
      if (jugador.modo === "cubo") saltar(false);
      else if (jugador.modo === "ufo") { jugador.vy = (jugador.gravInv ? 1 : -1) * 560; registrarSalto(); audio.salto(); }
    });

    window.addEventListener("pointerup", () => (pulsando = false));
    window.addEventListener("pointercancel", () => (pulsando = false));

    syncAjustes();
  </script>
</body>
</html>
"""


@app.route("/")
def inicio():
    return Response(HTML_JUEGO, mimetype="text/html; charset=utf-8")


@app.route("/salud")
def salud():
    return {"estado": "ok", "juego": "Geometry Dash — Versión Excelsos Studios Games"}


if __name__ == "__main__":
    puerto = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=puerto)
