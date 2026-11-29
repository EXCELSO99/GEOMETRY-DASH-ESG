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
      --negro: #050505;
      --negro-panel: #0c0c0c;
      --blanco: #ffffff;
      --gris-suave: #bdbdbd;
      --borde: rgba(255, 255, 255, 0.24);
      --borde-fuerte: #ffffff;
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
      background: var(--negro);
      color: var(--blanco);
      font-family: "Segoe UI", system-ui, -apple-system, Roboto, sans-serif;
    }

    #app-gd {
      position: relative;
      width: 100vw;
      height: 100vh;
      overflow: hidden;
      background: var(--negro);
    }

    canvas#lienzo-gd {
      display: block;
      width: 100%;
      height: 100%;
      touch-action: none;
    }

    /* HUD en partida */
    #hud-partida {
      position: absolute;
      top: 0;
      left: 0;
      right: 0;
      padding: 10px 14px;
      display: none;
      align-items: center;
      justify-content: space-between;
      gap: 8px;
      z-index: 15;
      pointer-events: none;
    }

    #hud-partida.activo {
      display: flex;
    }

    .grupo-hud {
      display: flex;
      align-items: center;
      gap: 6px;
      pointer-events: auto;
      flex-wrap: wrap;
    }

    .btn-hud {
      background: rgba(5, 5, 5, 0.9);
      border: 1.5px solid var(--borde);
      color: var(--blanco);
      border-radius: 8px;
      padding: 6px 10px;
      font-size: 11px;
      font-weight: 900;
      letter-spacing: 0.4px;
      cursor: pointer;
      text-transform: uppercase;
    }

    .btn-hud:hover,
    .btn-hud.activo {
      background: var(--blanco);
      color: var(--negro);
      border-color: var(--blanco);
    }

    .barra-avance {
      flex: 1;
      min-width: 110px;
      max-width: 430px;
      height: 18px;
      background: #050505;
      border: 1.5px solid var(--blanco);
      border-radius: 999px;
      overflow: hidden;
      position: relative;
    }

    #barra-avance-relleno {
      height: 100%;
      width: 0%;
      background: var(--blanco);
      transition: width 0.05s linear;
    }

    #porcentaje-avance {
      position: absolute;
      inset: 0;
      display: flex;
      align-items: center;
      justify-content: center;
      font-size: 11px;
      font-weight: 900;
      color: var(--blanco);
      mix-blend-mode: difference;
    }

    .etiqueta-hud {
      background: rgba(5, 5, 5, 0.9);
      border: 1.5px solid var(--borde);
      border-radius: 8px;
      padding: 6px 10px;
      font-size: 11px;
      font-weight: 900;
      color: var(--blanco);
      white-space: nowrap;
      text-transform: uppercase;
    }

    /* Cartel de broma / RobTop */
    #cartel-broma {
      position: absolute;
      top: 54px;
      left: 50%;
      transform: translateX(-50%);
      background: var(--blanco);
      color: var(--negro);
      border: 2px solid var(--negro);
      padding: 5px 14px;
      border-radius: 999px;
      font-size: 12px;
      font-weight: 900;
      z-index: 16;
      pointer-events: none;
      opacity: 0;
      transition: opacity 0.2s ease;
      white-space: nowrap;
      text-transform: uppercase;
    }

    #cartel-broma.visible {
      opacity: 1;
    }

    /* Pantallas de menú */
    .pantalla-menu {
      position: absolute;
      inset: 0;
      display: none;
      align-items: center;
      justify-content: center;
      padding: 14px;
      background: rgba(0, 0, 0, 0.92);
      z-index: 20;
      overflow-y: auto;
    }

    .pantalla-menu.activa {
      display: flex;
    }

    .panel-central {
      width: 100%;
      max-width: 920px;
      background: var(--negro-panel);
      border: 2px solid var(--blanco);
      border-radius: 18px;
      padding: 20px;
      box-shadow: 0 0 0 4px #050505, 0 24px 60px rgba(0, 0, 0, 0.85);
    }

    .logo-studio {
      text-align: center;
      margin-bottom: 12px;
    }

    .sello-studio {
      display: inline-block;
      font-size: 11px;
      font-weight: 900;
      letter-spacing: 2.2px;
      text-transform: uppercase;
      color: var(--negro);
      background: var(--blanco);
      padding: 4px 12px;
      border-radius: 999px;
      margin-bottom: 8px;
    }

    .titulo-gd {
      margin: 0;
      font-size: clamp(30px, 6.2vw, 52px);
      font-weight: 950;
      letter-spacing: 2px;
      text-transform: uppercase;
      color: var(--blanco);
      text-shadow: 0 0 18px rgba(255, 255, 255, 0.25);
    }

    .subtitulo-version {
      margin-top: 4px;
      font-size: clamp(13px, 2.8vw, 18px);
      font-weight: 900;
      letter-spacing: 2.5px;
      color: var(--gris-suave);
      text-transform: uppercase;
    }

    .grid-acciones {
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(165px, 1fr));
      gap: 10px;
      margin-top: 14px;
    }

    .btn-principal {
      border: 2px solid var(--blanco);
      border-radius: 12px;
      padding: 12px 14px;
      font-size: 13px;
      font-weight: 900;
      text-transform: uppercase;
      letter-spacing: 0.5px;
      cursor: pointer;
      color: var(--negro);
      background: var(--blanco);
      transition: transform 0.1s ease, background 0.12s ease, color 0.12s ease;
    }

    .btn-principal:hover {
      transform: translateY(-2px);
    }

    .btn-principal.invertido {
      background: var(--negro);
      color: var(--blanco);
    }

    .btn-principal.invertido:hover {
      background: var(--blanco);
      color: var(--negro);
    }

    .cabecera-seccion {
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 10px;
      margin-bottom: 12px;
      padding-bottom: 8px;
      border-bottom: 1px solid var(--borde);
      flex-wrap: wrap;
    }

    .cabecera-seccion h2 {
      margin: 0;
      font-size: 18px;
      text-transform: uppercase;
      letter-spacing: 0.8px;
    }

    /* Niveles */
    .grid-niveles {
      display: grid;
      grid-template-columns: repeat(auto-fill, minmax(205px, 1fr));
      gap: 10px;
      max-height: 62vh;
      overflow-y: auto;
      padding-right: 4px;
    }

    .card-nivel {
      background: #050505;
      border: 1.5px solid var(--borde);
      border-radius: 12px;
      padding: 12px;
      display: flex;
      flex-direction: column;
      gap: 7px;
      cursor: pointer;
      transition: transform 0.12s ease, border-color 0.14s ease, background 0.14s ease;
    }

    .card-nivel:hover {
      transform: translateY(-2px);
      border-color: var(--blanco);
      background: #141414;
    }

    .fila-nivel {
      display: flex;
      justify-content: space-between;
      align-items: center;
      gap: 6px;
    }

    .badge-num {
      font-size: 10px;
      font-weight: 900;
      padding: 2px 8px;
      border-radius: 999px;
      border: 1px solid var(--blanco);
      color: var(--blanco);
      text-transform: uppercase;
    }

    .badge-dif {
      font-size: 10px;
      font-weight: 900;
      padding: 2px 8px;
      border-radius: 999px;
      background: var(--blanco);
      color: var(--negro);
      text-transform: uppercase;
    }

    .titulo-nivel {
      font-size: 14px;
      font-weight: 900;
    }

    .meta-nivel {
      font-size: 11px;
      color: var(--gris-suave);
    }

    .barra-record-mini {
      height: 6px;
      border-radius: 999px;
      background: rgba(255, 255, 255, 0.16);
      overflow: hidden;
    }

    .barra-record-mini > div {
      height: 100%;
      background: var(--blanco);
    }

    /* Hangar */
    .hangar-layout {
      display: grid;
      grid-template-columns: 1fr 1.3fr;
      gap: 16px;
    }

    @media (max-width: 680px) {
      .hangar-layout {
        grid-template-columns: 1fr;
      }
    }

    .caja-cubo {
      background: #050505;
      border: 1.5px solid var(--blanco);
      border-radius: 14px;
      padding: 14px;
      display: flex;
      flex-direction: column;
      align-items: center;
      justify-content: center;
      gap: 8px;
    }

    .grilla-cubos {
      display: grid;
      grid-template-columns: repeat(4, 1fr);
      gap: 8px;
    }

    .btn-cubo {
      padding: 9px 6px;
      border-radius: 8px;
      border: 1.5px solid var(--borde);
      background: #050505;
      color: var(--blanco);
      font-size: 11px;
      font-weight: 900;
      cursor: pointer;
      text-transform: uppercase;
    }

    .btn-cubo.seleccionado {
      border-color: var(--blanco);
      background: var(--blanco);
      color: var(--negro);
    }

    .btn-cubo.bloqueado {
      opacity: 0.45;
    }

    .fila-colores {
      display: flex;
      flex-wrap: wrap;
      gap: 8px;
      margin-top: 6px;
    }

    .swatch {
      width: 32px;
      height: 32px;
      border-radius: 50%;
      border: 2px solid var(--borde);
      cursor: pointer;
      display: flex;
      align-items: center;
      justify-content: center;
      font-size: 10px;
      font-weight: 950;
    }

    .swatch.activo {
      border-color: var(--blanco);
      box-shadow: 0 0 0 2px #050505, 0 0 0 4px var(--blanco);
    }

    .swatch.bloqueado {
      opacity: 0.35;
    }

    /* Creador */
    .herramientas-editor {
      display: flex;
      gap: 6px;
      flex-wrap: wrap;
      margin-bottom: 10px;
    }

    .pista-editor {
      display: flex;
      gap: 4px;
      overflow-x: auto;
      padding: 10px;
      border: 1.5px solid var(--blanco);
      border-radius: 12px;
      background: #050505;
      margin-bottom: 10px;
    }

    .celda-editor {
      min-width: 44px;
      height: 44px;
      border: 1px solid var(--borde);
      border-radius: 8px;
      display: flex;
      align-items: center;
      justify-content: center;
      font-size: 12px;
      font-weight: 900;
      cursor: pointer;
      flex-shrink: 0;
      background: #0c0c0c;
      color: var(--blanco);
    }

    .celda-editor:hover {
      border-color: var(--blanco);
      background: #1d1d1d;
    }

    /* Ajustes */
    .grid-ajustes {
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(240px, 1fr));
      gap: 12px;
      max-height: 62vh;
      overflow-y: auto;
      padding-right: 4px;
    }

    .tarjeta-ajuste {
      background: #050505;
      border: 1.5px solid var(--borde);
      border-radius: 12px;
      padding: 12px;
      display: flex;
      flex-direction: column;
      gap: 8px;
    }

    .fila-control {
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 8px;
      font-size: 12px;
      font-weight: 700;
    }

    input[type="range"] {
      width: 100%;
      accent-color: var(--blanco);
    }

    /* Modal fin */
    #modal-fin {
      position: absolute;
      inset: 0;
      display: none;
      align-items: center;
      justify-content: center;
      padding: 16px;
      background: rgba(0, 0, 0, 0.78);
      z-index: 25;
    }

    #modal-fin.activo {
      display: flex;
    }

    .tarjeta-fin {
      width: 100%;
      max-width: 390px;
      background: var(--negro-panel);
      border: 2px solid var(--blanco);
      border-radius: 18px;
      padding: 22px;
      text-align: center;
    }

    .tarjeta-fin h3 {
      margin: 0 0 6px;
      font-size: 22px;
      text-transform: uppercase;
    }

    .tarjeta-fin p {
      margin: 0 0 16px;
      color: var(--gris-suave);
      font-size: 13px;
    }

    .ayuda-controles {
      margin-top: 12px;
      font-size: 11px;
      color: var(--gris-suave);
      text-align: center;
      line-height: 1.5;
    }
  </style>
</head>
<body>
  <div id="app-gd">
    <canvas id="lienzo-gd"></canvas>
    <div id="cartel-broma">¡EXCELSOS STUDIOS GAMES!</div>

    <!-- HUD en partida -->
    <div id="hud-partida">
      <div class="grupo-hud">
        <button class="btn-hud" id="btn-hud-menu">Niveles</button>
        <button class="btn-hud" id="btn-hud-practica">Práctica: OFF</button>
        <button class="btn-hud" id="btn-hud-checkpoint" style="display:none;">Checkpoint</button>
        <button class="btn-hud" id="btn-hud-audio">Audio: ON</button>
      </div>

      <div class="barra-avance">
        <div id="barra-avance-relleno"></div>
        <div id="porcentaje-avance">0%</div>
      </div>

      <div class="grupo-hud">
        <span class="etiqueta-hud" id="hud-modo">CUBO · 1.00x</span>
        <span class="etiqueta-hud" id="hud-intento">Intento 1</span>
        <span class="etiqueta-hud" id="hud-nivel">Nv. 1</span>
      </div>
    </div>

    <!-- Menú principal -->
    <div id="pantalla-principal" class="pantalla-menu activa">
      <div class="panel-central">
        <div class="logo-studio">
          <div class="sello-studio">Excelsos Studios Games</div>
          <h1 class="titulo-gd">Geometry Dash</h1>
          <div class="subtitulo-version">Versión Excelsos Studios Games</div>
        </div>

        <p style="text-align:center; color:var(--gris-suave); margin:0 0 12px; font-size:13px;">
          Edición monocromática negro y blanco de <strong>Excelsos Studios Games</strong>: salto clásico, <strong>Beto (avioncito)</strong>, <strong>Ola (Wave)</strong>, <strong>UFO (Ovni)</strong>, portales de modo, gravedad y velocidad, 12 niveles con demos, creador, práctica con checkpoints, audio rítmico y hangar desbloqueable.
        </p>

        <div class="grid-acciones">
          <button class="btn-principal" id="btn-abrir-niveles">Jugar — 12 Niveles</button>
          <button class="btn-principal invertido" id="btn-abrir-hangar">Hangar y Colores</button>
          <button class="btn-principal invertido" id="btn-abrir-creador">Creador de Niveles</button>
          <button class="btn-principal invertido" id="btn-abrir-ajustes">Ajustes</button>
        </div>

        <div class="ayuda-controles">
          Toca o presiona Espacio/W/Arriba: salta en <strong>Cubo</strong>, vuela en <strong>Beto</strong>, haz zigzag en <strong>Ola</strong> o impulsa en el aire con <strong>UFO</strong>.
        </div>
      </div>
    </div>

    <!-- Selector de niveles -->
    <div id="pantalla-seleccion-nivel" class="pantalla-menu">
      <div class="panel-central">
        <div class="cabecera-seccion">
          <h2>Niveles &amp; Demos — Excelsos Studios Games</h2>
          <button class="btn-hud" id="btn-volver-principal-1">Volver</button>
        </div>
        <div class="grid-niveles" id="contenedor-niveles"></div>
      </div>
    </div>

    <!-- Hangar -->
    <div id="pantalla-hangar" class="pantalla-menu">
      <div class="panel-central">
        <div class="cabecera-seccion">
          <h2>Hangar y Colores — Excelsos Studios Games</h2>
          <button class="btn-hud" id="btn-volver-principal-2">Volver</button>
        </div>

        <div class="hangar-layout">
          <div class="caja-cubo">
            <canvas id="canvas-previa" width="136" height="136"></canvas>
            <div id="nombre-cubo-sel" style="font-weight:900; font-size:15px; text-transform:uppercase;">Estudio Excelsos</div>
            <div id="info-desbloqueo-sel" style="font-size:11px; color:var(--gris-suave);">Equipado</div>
          </div>

          <div>
            <div style="font-size:12px; font-weight:900; margin-bottom:6px; text-transform:uppercase;">Cubos (desbloquea completando niveles):</div>
            <div class="grilla-cubos" id="grilla-cubos"></div>

            <div style="font-size:12px; font-weight:900; margin:12px 0 4px; text-transform:uppercase;">Color principal:</div>
            <div class="fila-colores" id="fila-colores-prim"></div>

            <div style="font-size:12px; font-weight:900; margin:10px 0 4px; text-transform:uppercase;">Color secundario / detalle:</div>
            <div class="fila-colores" id="fila-colores-sec"></div>

            <div id="mensaje-hangar" style="margin-top:8px; font-size:11px; color:var(--blanco); min-height:16px; font-weight:800;"></div>
          </div>
        </div>
      </div>
    </div>

    <!-- Creador de niveles -->
    <div id="pantalla-creador" class="pantalla-menu">
      <div class="panel-central">
        <div class="cabecera-seccion">
          <h2>Creador de Niveles — Excelsos Studios Games</h2>
          <button class="btn-hud" id="btn-volver-principal-3">Volver</button>
        </div>

        <div style="display:flex; gap:8px; flex-wrap:wrap; margin-bottom:10px;">
          <input id="input-nombre-custom" type="text" value="Nivel Excelsos BW"
            style="flex:1; min-width:170px; background:#050505; border:1.5px solid var(--blanco); border-radius:10px; padding:8px 10px; color:#ffffff; font-weight:800;" />
          <button class="btn-principal" id="btn-probar-custom">Jugar Nivel Creado</button>
          <button class="btn-principal invertido" id="btn-guardar-custom">Guardar en Lista</button>
        </div>

        <div class="herramientas-editor">
          <button class="btn-hud activo" data-pincel="pincho">Pincho</button>
          <button class="btn-hud" data-pincel="bloque">Bloque</button>
          <button class="btn-hud" data-pincel="orbe">Orbe</button>
          <button class="btn-hud" data-pincel="portal_nave">Portal Beto</button>
          <button class="btn-hud" data-pincel="portal_ola">Portal Ola</button>
          <button class="btn-hud" data-pincel="portal_ufo">Portal UFO</button>
          <button class="btn-hud" data-pincel="portal_cubo">Portal Cubo</button>
          <button class="btn-hud" data-pincel="portal_grav">Portal Gravedad</button>
          <button class="btn-hud" data-pincel="portal_vel">Portal Turbo</button>
          <button class="btn-hud" data-pincel="vacio">Borrar</button>
        </div>

        <div class="pista-editor" id="pista-editor"></div>
        <div id="mensaje-editor" style="font-size:11px; color:var(--blanco); min-height:16px; font-weight:800;"></div>
      </div>
    </div>

    <!-- Menú de Ajustes -->
    <div id="pantalla-ajustes" class="pantalla-menu">
      <div class="panel-central">
        <div class="cabecera-seccion">
          <h2>Ajustes — Excelsos Studios Games</h2>
          <button class="btn-hud" id="btn-volver-principal-4">Volver</button>
        </div>

        <div class="grid-ajustes">
          <div class="tarjeta-ajuste">
            <div style="font-weight:950; font-size:13px; text-transform:uppercase;">Audio y Ritmo</div>
            <div class="fila-control">
              <span>Música rítmica al avance</span>
              <button class="btn-hud" id="aj-musica">ON</button>
            </div>
            <div class="fila-control">
              <span>Efectos (salto, orbe, choque)</span>
              <button class="btn-hud" id="aj-efectos">ON</button>
            </div>
            <div class="fila-control">
              <span>Volumen general</span>
              <span id="lbl-volumen">80%</span>
            </div>
            <input id="rng-volumen" type="range" min="0" max="100" value="80" />
          </div>

          <div class="tarjeta-ajuste">
            <div style="font-weight:950; font-size:13px; text-transform:uppercase;">Física y Maneras Dinámicas</div>
            <div class="fila-control">
              <span>Física dinámica al avanzar</span>
              <button class="btn-hud" id="aj-dinamica">ON</button>
            </div>
            <div class="fila-control">
              <span>Carteles de vida / broma</span>
              <button class="btn-hud" id="aj-bromas">ON</button>
            </div>
            <div class="fila-control">
              <span>Multiplicador de velocidad</span>
              <span id="lbl-vel">1.00x</span>
            </div>
            <input id="rng-vel" type="range" min="75" max="135" value="100" />
            <div class="fila-control">
              <span>Multiplicador de gravedad</span>
              <span id="lbl-grav">1.00x</span>
            </div>
            <input id="rng-grav" type="range" min="75" max="130" value="100" />
          </div>

          <div class="tarjeta-ajuste">
            <div style="font-weight:950; font-size:13px; text-transform:uppercase;">Visual y Práctica</div>
            <div class="fila-control">
              <span>Estela y partículas</span>
              <button class="btn-hud" id="aj-particulas">ON</button>
            </div>
            <div class="fila-control">
              <span>Cuadrícula reactiva</span>
              <button class="btn-hud" id="aj-cuadricula">ON</button>
            </div>
            <div class="fila-control">
              <span>Auto-Checkpoint en Práctica</span>
              <button class="btn-hud" id="aj-autock">ON</button>
            </div>
            <button class="btn-principal invertido" id="btn-reset-ajustes" style="margin-top:4px;">Restablecer Ajustes</button>
          </div>
        </div>
      </div>
    </div>

    <!-- Modal fin / victoria -->
    <div id="modal-fin">
      <div class="tarjeta-fin">
        <h3 id="fin-titulo">¡Chocaste!</h3>
        <p id="fin-detalle">0% alcanzado</p>
        <div style="display:flex; gap:8px; justify-content:center; flex-wrap:wrap;">
          <button class="btn-principal" id="btn-reintentar-nivel">Reintentar</button>
          <button class="btn-principal invertido" id="btn-nivel-siguiente" style="display:none;">Siguiente Nivel</button>
          <button class="btn-principal invertido" id="btn-ir-a-niveles">Niveles</button>
        </div>
      </div>
    </div>
  </div>

  <script>
    const AJUSTES_DEFECTO = {
      musica: true,
      efectos: true,
      volumen: 0.8,
      dinamica: true,
      bromas: true,
      multVel: 1.0,
      multGrav: 1.0,
      particulas: true,
      cuadricula: true,
      autoCheckpoint: true
    };

    const BROMAS_EXCELSOS = [
      "¡Excelsos Studios Games no perdona un pixel!",
      "¿Seguro que era ahí el salto?",
      "Blanco y negro, cero excusas: ¡dale!",
      "¡Beto despegó con todo!",
      "¡Modo Ola activado: puro filo!",
      "¡Qué ritmo lleva este avance!"
    ];

    class MotorRitmoExcelsos {
      constructor(ajustesRef) {
        this.aj = ajustesRef;
        this.ctx = null;
        this.ultimoPaso = -1;
        this.escala = [261.63, 293.66, 329.63, 392.00, 440.00, 523.25, 587.33, 659.25];
      }

      preparar() {
        if (!this.ctx) {
          const AudioC = window.AudioContext || window.webkitAudioContext;
          if (AudioC) this.ctx = new AudioC();
        }
        if (this.ctx && this.ctx.state === "suspended") {
          this.ctx.resume().catch(() => {});
        }
      }

      reiniciarPulso() {
        this.ultimoPaso = -1;
      }

      sincronizarAvance(mundoX, metaX, nivel) {
        if (!this.aj.musica || !this.ctx) return;
        const inicio = 150;
        const dist = Math.max(0, mundoX - inicio);
        const progreso = Math.min(1, Math.max(0, dist / Math.max(1, metaX - inicio)));
        const bpmEfectivo = (nivel.bpm || 132) * (1 + progreso * 0.15);
        const pxPorPulso = Math.max(38, (nivel.vel || 460) * (60 / bpmEfectivo / 2));
        const pasoActual = Math.floor(dist / pxPorPulso);

        if (pasoActual <= this.ultimoPaso) return;
        this.ultimoPaso = pasoActual;

        const t = this.ctx.currentTime;
        const patron = nivel.patron || [0, 2, 4, 5, 4, 2, 3, 4];
        const desp = Math.floor(progreso * 4);
        const grado = patron[(pasoActual + desp) % patron.length];
        const freq = this.escala[Math.abs(grado) % this.escala.length] * Math.pow(2, (nivel.nota || 0) / 12);

        const osc = this.ctx.createOscillator();
        const gain = this.ctx.createGain();
        osc.type = nivel.onda || "sawtooth";
        osc.frequency.setValueAtTime(freq, t);

        const flt = this.ctx.createBiquadFilter();
        flt.type = "lowpass";
        flt.frequency.setValueAtTime(1250 + progreso * 2500, t);

        gain.gain.setValueAtTime(0.055 * this.aj.volumen, t);
        gain.gain.exponentialRampToValueAtTime(0.001, t + 0.14);

        osc.connect(flt);
        flt.connect(gain);
        gain.connect(this.ctx.destination);
        osc.start(t);
        osc.stop(t + 0.15);

        if (pasoActual % 2 === 0) {
          const sub = this.ctx.createOscillator();
          const subG = this.ctx.createGain();
          sub.type = "sine";
          sub.frequency.setValueAtTime(freq * 0.5, t);
          sub.frequency.exponentialRampToValueAtTime(45, t + 0.11);
          subG.gain.setValueAtTime(0.11 * this.aj.volumen, t);
          subG.gain.exponentialRampToValueAtTime(0.001, t + 0.12);
          sub.connect(subG);
          subG.connect(this.ctx.destination);
          sub.start(t);
          sub.stop(t + 0.13);
        }
      }

      fxSalto() {
        if (!this.aj.efectos || !this.ctx) return;
        const t = this.ctx.currentTime;
        const osc = this.ctx.createOscillator();
        const gain = this.ctx.createGain();
        osc.type = "square";
        osc.frequency.setValueAtTime(260, t);
        osc.frequency.exponentialRampToValueAtTime(660, t + 0.11);
        gain.gain.setValueAtTime(0.09 * this.aj.volumen, t);
        gain.gain.exponentialRampToValueAtTime(0.001, t + 0.12);
        osc.connect(gain);
        gain.connect(this.ctx.destination);
        osc.start(t);
        osc.stop(t + 0.12);
      }

      fxOrbe() {
        if (!this.aj.efectos || !this.ctx) return;
        const t = this.ctx.currentTime;
        const osc = this.ctx.createOscillator();
        const gain = this.ctx.createGain();
        osc.type = "sawtooth";
        osc.frequency.setValueAtTime(340, t);
        osc.frequency.exponentialRampToValueAtTime(1040, t + 0.17);
        gain.gain.setValueAtTime(0.12 * this.aj.volumen, t);
        gain.gain.exponentialRampToValueAtTime(0.001, t + 0.18);
        osc.connect(gain);
        gain.connect(this.ctx.destination);
        osc.start(t);
        osc.stop(t + 0.18);
      }

      fxPortal() {
        if (!this.aj.efectos || !this.ctx) return;
        const t = this.ctx.currentTime;
        const osc = this.ctx.createOscillator();
        const gain = this.ctx.createGain();
        osc.type = "triangle";
        osc.frequency.setValueAtTime(420, t);
        osc.frequency.exponentialRampToValueAtTime(900, t + 0.16);
        gain.gain.setValueAtTime(0.11 * this.aj.volumen, t);
        gain.gain.exponentialRampToValueAtTime(0.001, t + 0.17);
        osc.connect(gain);
        gain.connect(this.ctx.destination);
        osc.start(t);
        osc.stop(t + 0.17);
      }

      fxChoque() {
        if (!this.aj.efectos || !this.ctx) return;
        const t = this.ctx.currentTime;
        const dur = 0.26;
        const len = Math.floor(this.ctx.sampleRate * dur);
        const buf = this.ctx.createBuffer(1, len, this.ctx.sampleRate);
        const ch = buf.getChannelData(0);
        for (let i = 0; i < len; i++) {
          ch[i] = (Math.random() * 2 - 1) * Math.pow(1 - i / len, 1.5);
        }
        const src = this.ctx.createBufferSource();
        src.buffer = buf;
        const flt = this.ctx.createBiquadFilter();
        flt.type = "lowpass";
        flt.frequency.setValueAtTime(1050, t);
        flt.frequency.exponentialRampToValueAtTime(120, t + dur);
        const gain = this.ctx.createGain();
        gain.gain.setValueAtTime(0.24 * this.aj.volumen, t);
        gain.gain.exponentialRampToValueAtTime(0.001, t + dur);
        src.connect(flt);
        flt.connect(gain);
        gain.connect(this.ctx.destination);
        src.start(t);
      }

      fxVictoria() {
        if (!this.aj.efectos || !this.ctx) return;
        const notas = [523.25, 659.25, 783.99, 1046.5];
        notas.forEach((f, idx) => {
          const t = this.ctx.currentTime + idx * 0.085;
          const osc = this.ctx.createOscillator();
          const gain = this.ctx.createGain();
          osc.type = "triangle";
          osc.frequency.setValueAtTime(f, t);
          gain.gain.setValueAtTime(0.12 * this.aj.volumen, t);
          gain.gain.exponentialRampToValueAtTime(0.001, t + 0.2);
          osc.connect(gain);
          gain.connect(this.ctx.destination);
          osc.start(t);
          osc.stop(t + 0.21);
        });
      }
    }

    const CUBOS_EXCELSOS = [
      { id: "clasico", nombre: "Cubo Clásico", req: 0 },
      { id: "excelsos", nombre: "Estudio Excelsos", req: 0 },
      { id: "cruz", nombre: "Marco Cruz", req: 1 },
      { id: "visor", nombre: "Visor Óptico", req: 2 },
      { id: "sierra", nombre: "Sierra Filo", req: 3 },
      { id: "prisma", nombre: "Prisma Doble", req: 4 },
      { id: "pulso", nombre: "Pulso Núcleo", req: 6 },
      { id: "rey", nombre: "Corona Excelsos", req: 9 }
    ];

    const PALETA_BW = [
      { hex: "#ffffff", textoOscuro: true, req: 0 },
      { hex: "#e5e5e5", textoOscuro: true, req: 0 },
      { hex: "#bdbdbd", textoOscuro: true, req: 1 },
      { hex: "#8e8e8e", textoOscuro: true, req: 2 },
      { hex: "#525252", textoOscuro: false, req: 3 },
      { hex: "#262626", textoOscuro: false, req: 5 },
      { hex: "#121212", textoOscuro: false, req: 7 },
      { hex: "#050505", textoOscuro: false, req: 8 }
    ];

    function construirObjetosDesdeLista(listaTipos, celda, inicioX = 680) {
      const objetos = [];
      let x = inicioX;
      listaTipos.forEach((tipo) => {
        if (tipo === "pincho") {
          objetos.push({ tipo: "pincho", x, fila: 0 });
          x += celda * 4.2;
        } else if (tipo === "bloque") {
          objetos.push({ tipo: "bloque", x, fila: 0 });
          objetos.push({ tipo: "pincho", x, fila: 1 });
          x += celda * 4.6;
        } else if (tipo === "orbe") {
          objetos.push({ tipo: "orbe", x, fila: 1.5 });
          objetos.push({ tipo: "pincho", x: x + celda * 1.4, fila: 0 });
          objetos.push({ tipo: "pincho", x: x + celda * 2.4, fila: 0 });
          x += celda * 5.4;
        } else if (tipo === "portal_nave") {
          objetos.push({ tipo: "portal_nave", x, fila: 0 });
          objetos.push({ tipo: "bloque", x: x + celda * 3.5, fila: 0 });
          objetos.push({ tipo: "bloque", x: x + celda * 6.5, fila: 3.5 });
          objetos.push({ tipo: "pincho", x: x + celda * 9.2, fila: 0 });
          x += celda * 11.5;
        } else if (tipo === "portal_ola") {
          objetos.push({ tipo: "portal_ola", x, fila: 0 });
          objetos.push({ tipo: "pincho", x: x + celda * 3.4, fila: 0 });
          objetos.push({ tipo: "pincho", x: x + celda * 6.2, fila: 2.6 });
          x += celda * 9.5;
        } else if (tipo === "portal_ufo") {
          objetos.push({ tipo: "portal_ufo", x, fila: 0 });
          objetos.push({ tipo: "bloque", x: x + celda * 3.5, fila: 1.2 });
          objetos.push({ tipo: "pincho", x: x + celda * 6.4, fila: 0 });
          x += celda * 9.8;
        } else if (tipo === "portal_cubo") {
          objetos.push({ tipo: "portal_cubo", x, fila: 0 });
          objetos.push({ tipo: "pincho", x: x + celda * 3.8, fila: 0 });
          x += celda * 5.8;
        } else if (tipo === "portal_grav") {
          objetos.push({ tipo: "portal_grav", x, fila: 0 });
          objetos.push({ tipo: "pincho", x: x + celda * 3.6, fila: 0 });
          x += celda * 5.6;
        } else if (tipo === "portal_vel") {
          objetos.push({ tipo: "portal_vel", x, fila: 0 });
          x += celda * 4.2;
        } else {
          x += celda * 2.5;
        }
      });
      return { objetos, metaX: x + 360 };
    }

    function generar12Niveles() {
      const base = [
        { id: 1, nombre: "Inicio Excelsos", dif: "Fácil", bpm: 126, vel: 430, onda: "triangle", nota: 0, patron: [0, 2, 4, 4, 2, 0, 3, 2], pasos: 120, dens: 0.24, conBeto: false, conOla: false, conUfo: false },
        { id: 2, nombre: "Beto Despega", dif: "Fácil", bpm: 130, vel: 445, onda: "triangle", nota: 1, patron: [0, 3, 5, 4, 2, 4, 5, 7], pasos: 125, dens: 0.26, conBeto: true, conOla: false, conUfo: false },
        { id: 3, nombre: "Onda Monocroma", dif: "Fácil", bpm: 134, vel: 465, onda: "sawtooth", nota: 2, patron: [0, 4, 2, 5, 4, 2, 1, 4], pasos: 135, dens: 0.29, conBeto: false, conOla: true, conUfo: false },
        { id: 4, nombre: "Vuelo de Beto", dif: "Normal", bpm: 138, vel: 485, onda: "square", nota: 4, patron: [2, 4, 5, 7, 5, 4, 2, 0], pasos: 145, dens: 0.31, conBeto: true, conOla: false, conUfo: true },
        { id: 5, nombre: "Vértice Blanco", dif: "Normal", bpm: 142, vel: 500, onda: "sawtooth", nota: 5, patron: [0, 3, 5, 7, 6, 4, 2, 3], pasos: 155, dens: 0.34, conBeto: false, conOla: true, conUfo: true },
        { id: 6, nombre: "Ritmo Studio", dif: "Difícil", bpm: 146, vel: 520, onda: "sawtooth", nota: 7, patron: [4, 5, 7, 5, 3, 4, 2, 0], pasos: 165, dens: 0.36, conBeto: true, conOla: true, conUfo: false },
        { id: 7, nombre: "Salto Crítico", dif: "Difícil", bpm: 150, vel: 538, onda: "square", nota: 3, patron: [0, 5, 2, 7, 4, 6, 3, 5], pasos: 175, dens: 0.38, conBeto: true, conOla: true, conUfo: true },
        { id: 8, nombre: "Beto Nocturno", dif: "Muy Difícil", bpm: 154, vel: 556, onda: "sawtooth", nota: 6, patron: [5, 7, 4, 6, 2, 5, 3, 7], pasos: 185, dens: 0.40, conBeto: true, conOla: true, conUfo: true },
        { id: 9, nombre: "Furia Geométrica", dif: "Muy Difícil", bpm: 158, vel: 575, onda: "square", nota: 8, patron: [7, 5, 7, 4, 6, 3, 5, 2], pasos: 195, dens: 0.42, conBeto: true, conOla: true, conUfo: true },
        { id: 10, nombre: "DEMO: Pulso Excelsos", dif: "Demo", bpm: 162, vel: 592, onda: "sawtooth", nota: 9, patron: [0, 7, 3, 6, 1, 7, 4, 6], pasos: 205, dens: 0.44, conBeto: true, conOla: true, conUfo: true },
        { id: 11, nombre: "DEMO: Vórtice Beto", dif: "Demo", bpm: 166, vel: 608, onda: "square", nota: 10, patron: [7, 4, 6, 2, 5, 7, 3, 6], pasos: 215, dens: 0.45, conBeto: true, conOla: true, conUfo: true },
        { id: 12, nombre: "DEMO FINAL: Excelsos", dif: "Demonio", bpm: 172, vel: 630, onda: "sawtooth", nota: 11, patron: [7, 6, 7, 4, 5, 2, 6, 7], pasos: 230, dens: 0.47, conBeto: true, conOla: true, conUfo: true }
      ];

      return base.map((cfg) => {
        const celda = 48;
        const tipos = [];
        let s = cfg.id * 131 + 37;
        const rnd = () => {
          s = (s * 1664525 + 1013904223) % 4294967296;
          return s / 4294967296;
        };

        for (let i = 0; i < cfg.pasos; i++) {
          if (cfg.conBeto && i === Math.floor(cfg.pasos * 0.22)) {
            tipos.push("portal_nave");
            tipos.push("pincho");
            tipos.push("bloque");
            tipos.push("portal_cubo");
          } else if (cfg.conUfo && i === Math.floor(cfg.pasos * 0.45)) {
            tipos.push("portal_ufo");
            tipos.push("bloque");
            tipos.push("portal_cubo");
          } else if (cfg.conOla && i === Math.floor(cfg.pasos * 0.68)) {
            tipos.push("portal_ola");
            tipos.push("pincho");
            tipos.push("portal_cubo");
          } else if (cfg.id >= 6 && i === Math.floor(cfg.pasos * 0.84)) {
            tipos.push("portal_grav");
            tipos.push("pincho");
            tipos.push("portal_grav");
          } else if (rnd() < cfg.dens) {
            const p = Math.floor(rnd() * 4);
            if (p === 0) tipos.push("pincho");
            else if (p === 1) tipos.push("bloque");
            else if (p === 2) tipos.push("orbe");
            else tipos.push("pincho");
          } else {
            tipos.push("vacio");
          }
        }

        const built = construirObjetosDesdeLista(tipos, celda, 680);
        return { ...cfg, celda, objetos: built.objetos, metaX: built.metaX };
      });
    }

    const CLAVE_SAVE = "gd_excelsos_bw_v1";
    const nivelesBase = generar12Niveles();

    let datos = {
      records: {},
      completados: [],
      cubo: "excelsos",
      color: "#ffffff",
      colorSec: "#050505",
      nivelesCustom: [],
      ajustes: { ...AJUSTES_DEFECTO }
    };

    try {
      const raw = localStorage.getItem(CLAVE_SAVE);
      if (raw) {
        const parsed = JSON.parse(raw);
        datos = {
          ...datos,
          ...parsed,
          ajustes: { ...AJUSTES_DEFECTO, ...(parsed.ajustes || {}) }
        };
      }
    } catch (_) {}

    function persistir() {
      try {
        localStorage.setItem(CLAVE_SAVE, JSON.stringify(datos));
      } catch (_) {}
    }

    const ritmoAudio = new MotorRitmoExcelsos(datos.ajustes);

    function estaDesbloqueado(req) {
      if (!req || req <= 0) return true;
      if (datos.completados.includes(req)) return true;
      return datos.completados.some((idComp) => idComp >= req);
    }

    function obtenerTodosLosNiveles() {
      const customFormateados = (datos.nivelesCustom || []).map((c, idx) => {
        const built = construirObjetosDesdeLista(c.casillas || [], 48, 620);
        return {
          id: 100 + idx,
          nombre: c.nombre || `Custom ${idx + 1}`,
          dif: "Custom",
          bpm: 138,
          vel: 480,
          onda: "triangle",
          nota: 3,
          patron: [0, 2, 4, 5, 4, 2, 3, 5],
          celda: 48,
          objetos: built.objetos,
          metaX: built.metaX
        };
      });
      return [...nivelesBase, ...customFormateados];
    }

    const lienzo = document.getElementById("lienzo-gd");
    const ctx = lienzo.getContext("2d");
    const canvasPrevia = document.getElementById("canvas-previa");
    const ctxPrevia = canvasPrevia.getContext("2d");

    function ajustarResolucion() {
      const dpr = Math.min(window.devicePixelRatio || 1, 2);
      lienzo.width = Math.floor(window.innerWidth * dpr);
      lienzo.height = Math.floor(window.innerHeight * dpr);
      ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    }
    window.addEventListener("resize", ajustarResolucion);
    ajustarResolucion();

    function sueloYActual() {
      return window.innerHeight - Math.max(96, Math.floor(window.innerHeight * 0.2));
    }

    let vista = "principal";
    let nivelActual = null;
    let intento = 1;
    let modoPractica = false;
    let checkpoint = null;
    let distUltimoAutoCK = 0;
    let presionado = false;
    let particulas = [];
    let estela = [];
    let camX = 0;
    let multDinamicoZona = 1.0;
    let tPrev = performance.now();
    let timerBroma = null;

    const jugador = {
      x: 150,
      y: 0,
      vy: 0,
      tam: 44,
      modo: "cubo", // "cubo" | "nave" (Beto) | "ola" (Wave) | "ufo" (Ovni)
      gravInv: false,
      enSuelo: true,
      rot: 0,
      muerto: false
    };

    function lanzarBroma(texto) {
      if (!datos.ajustes.bromas) return;
      const el = document.getElementById("cartel-broma");
      el.textContent = texto || BROMAS_EXCELSOS[Math.floor(Math.random() * BROMAS_EXCELSOS.length)];
      el.classList.add("visible");
      if (timerBroma) clearTimeout(timerBroma);
      timerBroma = setTimeout(() => el.classList.remove("visible"), 1850);
    }

    function irVista(nueva) {
      vista = nueva;
      document.getElementById("pantalla-principal").classList.toggle("activa", nueva === "principal");
      document.getElementById("pantalla-seleccion-nivel").classList.toggle("activa", nueva === "niveles");
      document.getElementById("pantalla-hangar").classList.toggle("activa", nueva === "hangar");
      document.getElementById("pantalla-creador").classList.toggle("activa", nueva === "creador");
      document.getElementById("pantalla-ajustes").classList.toggle("activa", nueva === "ajustes");
      document.getElementById("hud-partida").classList.toggle("activo", nueva === "jugando");

      if (nueva !== "jugando") {
        document.getElementById("modal-fin").classList.remove("activo");
        document.getElementById("cartel-broma").classList.remove("visible");
      }
      if (nueva === "niveles") pintarNiveles();
      if (nueva === "hangar") pintarHangar("");
      if (nueva === "creador") pintarEditor("");
      if (nueva === "ajustes") sincronizarUIajustes();
    }

    function dibujarBetoAvioncito(c, cx, cy, tam, angulo, colorPrim, colorSec, gravInv) {
      c.save();
      c.translate(cx, cy);
      c.rotate(angulo);
      if (gravInv) c.scale(1, -1);

      c.fillStyle = colorPrim;
      c.strokeStyle = "#ffffff";
      c.lineWidth = 2.5;
      c.beginPath();
      c.moveTo(tam * 0.65, 0);
      c.lineTo(-tam * 0.52, -tam * 0.36);
      c.lineTo(-tam * 0.32, 0);
      c.lineTo(-tam * 0.52, tam * 0.36);
      c.closePath();
      c.fill();
      c.stroke();

      c.fillStyle = colorSec || "#050505";
      c.beginPath();
      c.arc(tam * 0.08, -tam * 0.04, tam * 0.14, 0, Math.PI * 2);
      c.fill();

      c.restore();
    }

    function dibujarOla(c, cx, cy, tam, angulo, colorPrim) {
      c.save();
      c.translate(cx, cy);
      c.rotate(angulo);
      c.fillStyle = colorPrim;
      c.strokeStyle = "#ffffff";
      c.lineWidth = 2.5;
      c.beginPath();
      c.moveTo(tam * 0.56, 0);
      c.lineTo(-tam * 0.48, -tam * 0.42);
      c.lineTo(-tam * 0.24, 0);
      c.lineTo(-tam * 0.48, tam * 0.42);
      c.closePath();
      c.fill();
      c.stroke();
      c.restore();
    }

    function dibujarUFO(c, cx, cy, tam, colorPrim, colorSec) {
      c.save();
      c.translate(cx, cy);

      c.fillStyle = "rgba(255, 255, 255, 0.25)";
      c.strokeStyle = "#ffffff";
      c.lineWidth = 2;
      c.beginPath();
      c.arc(0, -tam * 0.06, tam * 0.3, Math.PI, 0);
      c.fill();
      c.stroke();

      c.fillStyle = colorPrim;
      c.beginPath();
      c.ellipse(0, tam * 0.05, tam * 0.56, tam * 0.22, 0, 0, Math.PI * 2);
      c.fill();
      c.stroke();

      c.fillStyle = colorSec || "#050505";
      c.beginPath();
      c.arc(-tam * 0.2, tam * 0.05, 3.2, 0, Math.PI * 2);
      c.arc(0, tam * 0.05, 3.2, 0, Math.PI * 2);
      c.arc(tam * 0.2, tam * 0.05, 3.2, 0, Math.PI * 2);
      c.fill();

      c.restore();
    }

    function dibujarCubo(c, cx, cy, tam, rot, idCubo, colorPrim, colorSec) {
      c.save();
      c.translate(cx, cy);
      c.rotate(rot);
      const m = tam / 2;
      c.fillStyle = colorPrim;
      c.strokeStyle = "#ffffff";
      c.lineWidth = 2.8;
      c.beginPath();
      c.roundRect(-m, -m, tam, tam, 6);
      c.fill();
      c.stroke();

      const detalle = colorSec === "#050505" ? "#050505" : colorSec;
      c.fillStyle = detalle;
      c.strokeStyle = "#ffffff";
      c.lineWidth = 2;

      if (idCubo === "clasico") {
        c.fillRect(-m * 0.52, -m * 0.45, tam * 0.42, tam * 0.42);
        c.strokeRect(-m * 0.52, -m * 0.45, tam * 0.42, tam * 0.42);
      } else if (idCubo === "excelsos") {
        c.beginPath();
        c.moveTo(0, -m * 0.56);
        c.lineTo(m * 0.56, 0);
        c.lineTo(0, m * 0.56);
        c.lineTo(-m * 0.56, 0);
        c.closePath();
        c.fill();
        c.stroke();
      } else if (idCubo === "cruz") {
        c.strokeRect(-m * 0.65, -m * 0.65, tam * 0.65, tam * 0.65);
        c.strokeRect(0, 0, tam * 0.35, tam * 0.35);
      } else if (idCubo === "visor") {
        c.beginPath();
        c.arc(tam * 0.08, -tam * 0.04, tam * 0.24, 0, Math.PI * 2);
        c.fill();
        c.stroke();
        c.fillStyle = "#ffffff";
        c.beginPath();
        c.arc(tam * 0.14, -tam * 0.09, tam * 0.08, 0, Math.PI * 2);
        c.fill();
      } else if (idCubo === "sierra") {
        c.fillRect(-m * 0.6, -m * 0.2, tam * 0.6, tam * 0.35);
        c.fillStyle = "#ffffff";
        c.fillRect(-m * 0.45, -m * 0.2, 6, 8);
        c.fillRect(-m * 0.1, -m * 0.2, 6, 8);
      } else if (idCubo === "prisma") {
        c.strokeRect(-m * 0.62, -m * 0.62, tam * 0.62, tam * 0.62);
        c.strokeRect(-m * 0.25, -m * 0.25, tam * 0.25, tam * 0.25);
      } else if (idCubo === "pulso") {
        c.beginPath();
        c.arc(-6, -3, 7, 0, Math.PI * 2);
        c.arc(6, -3, 7, 0, Math.PI * 2);
        c.lineTo(0, 11);
        c.closePath();
        c.fill();
      } else if (idCubo === "rey") {
        c.beginPath();
        c.moveTo(-12, -4);
        c.lineTo(-10, -14);
        c.lineTo(-3, -8);
        c.lineTo(0, -16);
        c.lineTo(3, -8);
        c.lineTo(10, -14);
        c.lineTo(12, -4);
        c.closePath();
        c.fill();
      }
      c.restore();
    }

    function pintarNiveles() {
      const box = document.getElementById("contenedor-niveles");
      box.innerHTML = "";
      obtenerTodosLosNiveles().forEach((n) => {
        const rec = datos.records[n.id] || 0;
        const etiquetaNum = n.id <= 12 ? `NIVEL ${n.id}` : "CUSTOM";
        const card = document.createElement("div");
        card.className = "card-nivel";
        card.innerHTML = `
          <div class="fila-nivel">
            <span class="badge-num">${etiquetaNum}</span>
            <span class="badge-dif">${n.dif}</span>
          </div>
          <div class="titulo-nivel">${n.nombre}</div>
          <div class="meta-nivel">${n.bpm} BPM · Récord: ${rec}%</div>
          <div class="barra-record-mini"><div style="width:${rec}%"></div></div>
        `;
        card.onclick = () => comenzarNivel(n.id, true);
        box.appendChild(card);
      });
    }

    function pintarHangar(aviso = "") {
      const gCubos = document.getElementById("grilla-cubos");
      const gColPrim = document.getElementById("fila-colores-prim");
      const gColSec = document.getElementById("fila-colores-sec");
      gCubos.innerHTML = "";
      gColPrim.innerHTML = "";
      gColSec.innerHTML = "";

      CUBOS_EXCELSOS.forEach((cb) => {
        const libre = estaDesbloqueado(cb.req);
        const btn = document.createElement("button");
        btn.className = "btn-cubo" + (datos.cubo === cb.id ? " seleccionado" : "") + (!libre ? " bloqueado" : "");
        btn.textContent = libre ? cb.nombre.split(" ")[0] : `NV.${cb.req}`;
        btn.onclick = () => {
          if (!libre) {
            pintarHangar(`Completa el Nivel ${cb.req} para desbloquear ${cb.nombre}.`);
            return;
          }
          datos.cubo = cb.id;
          persistir();
          pintarHangar(`${cb.nombre} equipado.`);
        };
        gCubos.appendChild(btn);
      });

      PALETA_BW.forEach((item) => {
        const libre = estaDesbloqueado(item.req);
        const sw = document.createElement("button");
        sw.className = "swatch" + (datos.color === item.hex ? " activo" : "") + (!libre ? " bloqueado" : "");
        sw.style.background = item.hex;
        sw.style.color = item.textoOscuro ? "#050505" : "#ffffff";
        sw.textContent = libre ? "" : `${item.req}`;
        sw.onclick = () => {
          if (!libre) {
            pintarHangar(`Tono bloqueado: completa el Nivel ${item.req}.`);
            return;
          }
          datos.color = item.hex;
          persistir();
          pintarHangar("Color principal actualizado.");
        };
        gColPrim.appendChild(sw);
      });

      PALETA_BW.forEach((item) => {
        const libre = estaDesbloqueado(item.req);
        const sw = document.createElement("button");
        sw.className = "swatch" + (datos.colorSec === item.hex ? " activo" : "") + (!libre ? " bloqueado" : "");
        sw.style.background = item.hex;
        sw.style.color = item.textoOscuro ? "#050505" : "#ffffff";
        sw.textContent = libre ? "" : `${item.req}`;
        sw.onclick = () => {
          if (!libre) {
            pintarHangar(`Detalle bloqueado: completa el Nivel ${item.req}.`);
            return;
          }
          datos.colorSec = item.hex;
          persistir();
          pintarHangar("Color secundario actualizado.");
        };
        gColSec.appendChild(sw);
      });

      const actual = CUBOS_EXCELSOS.find((c) => c.id === datos.cubo) || CUBOS_EXCELSOS[0];
      document.getElementById("nombre-cubo-sel").textContent = actual.nombre;
      document.getElementById("info-desbloqueo-sel").textContent =
        actual.req === 0 ? "Disponible desde el inicio" : `Desbloqueado por Nivel ${actual.req}`;
      document.getElementById("mensaje-hangar").textContent = aviso;

      ctxPrevia.clearRect(0, 0, canvasPrevia.width, canvasPrevia.height);
      dibujarCubo(ctxPrevia, 68, 68, 64, 0, datos.cubo, datos.color, datos.colorSec);
    }

    let pincelActivo = "pincho";
    let casillasEditor = Array(42).fill("vacio");
    casillasEditor[4] = "pincho";
    casillasEditor[10] = "portal_nave";
    casillasEditor[14] = "bloque";
    casillasEditor[18] = "portal_ola";
    casillasEditor[22] = "portal_ufo";
    casillasEditor[26] = "portal_cubo";
    casillasEditor[30] = "orbe";

    function pintarEditor(msg = "") {
      const pista = document.getElementById("pista-editor");
      pista.innerHTML = "";
      const etiquetas = {
        vacio: "·",
        pincho: "▲",
        bloque: "■",
        orbe: "●",
        portal_nave: "✈",
        portal_ola: "〰",
        portal_ufo: "🛸",
        portal_cubo: "▣",
        portal_grav: "↕",
        portal_vel: "⚡"
      };
      casillasEditor.forEach((val, idx) => {
        const c = document.createElement("div");
        c.className = "celda-editor";
        c.textContent = etiquetas[val] || "·";
        c.onclick = () => {
          casillasEditor[idx] = pincelActivo;
          pintarEditor("");
        };
        pista.appendChild(c);
      });
      document.getElementById("mensaje-editor").textContent = msg;
    }

    document.querySelectorAll("[data-pincel]").forEach((btn) => {
      btn.onclick = () => {
        pincelActivo = btn.dataset.pincel;
        document.querySelectorAll("[data-pincel]").forEach((b) => b.classList.toggle("activo", b === btn));
      };
    });

    document.getElementById("btn-probar-custom").onclick = () => {
      const nombre = (document.getElementById("input-nombre-custom").value || "Nivel Prueba").trim();
      const built = construirObjetosDesdeLista(casillasEditor, 48, 600);
      nivelActual = {
        id: 999,
        nombre,
        dif: "Prueba",
        bpm: 138,
        vel: 480,
        onda: "triangle",
        nota: 2,
        patron: [0, 2, 4, 5, 4, 2, 3, 5],
        celda: 48,
        objetos: built.objetos,
        metaX: built.metaX
      };
      intento = 1;
      checkpoint = null;
      irVista("jugando");
      resetIntento();
    };

    document.getElementById("btn-guardar-custom").onclick = () => {
      const nombre = (document.getElementById("input-nombre-custom").value || "Nivel Excelsos BW").trim();
      datos.nivelesCustom.push({ nombre, casillas: [...casillasEditor] });
      persistir();
      pintarEditor(`Nivel "${nombre}" guardado en tu lista.`);
    };

    function sincronizarUIajustes() {
      const aj = datos.ajustes;
      document.getElementById("aj-musica").textContent = aj.musica ? "ON" : "OFF";
      document.getElementById("aj-musica").classList.toggle("activo", aj.musica);
      document.getElementById("aj-efectos").textContent = aj.efectos ? "ON" : "OFF";
      document.getElementById("aj-efectos").classList.toggle("activo", aj.efectos);
      document.getElementById("aj-dinamica").textContent = aj.dinamica ? "ON" : "OFF";
      document.getElementById("aj-dinamica").classList.toggle("activo", aj.dinamica);
      document.getElementById("aj-bromas").textContent = aj.bromas ? "ON" : "OFF";
      document.getElementById("aj-bromas").classList.toggle("activo", aj.bromas);
      document.getElementById("aj-particulas").textContent = aj.particulas ? "ON" : "OFF";
      document.getElementById("aj-particulas").classList.toggle("activo", aj.particulas);
      document.getElementById("aj-cuadricula").textContent = aj.cuadricula ? "ON" : "OFF";
      document.getElementById("aj-cuadricula").classList.toggle("activo", aj.cuadricula);
      document.getElementById("aj-autock").textContent = aj.autoCheckpoint ? "ON" : "OFF";
      document.getElementById("aj-autock").classList.toggle("activo", aj.autoCheckpoint);

      document.getElementById("rng-volumen").value = Math.round(aj.volumen * 100);
      document.getElementById("lbl-volumen").textContent = `${Math.round(aj.volumen * 100)}%`;

      document.getElementById("rng-vel").value = Math.round(aj.multVel * 100);
      document.getElementById("lbl-vel").textContent = `${aj.multVel.toFixed(2)}x`;

      document.getElementById("rng-grav").value = Math.round(aj.multGrav * 100);
      document.getElementById("lbl-grav").textContent = `${aj.multGrav.toFixed(2)}x`;

      const hudAudio = document.getElementById("btn-hud-audio");
      if (hudAudio) hudAudio.textContent = aj.musica || aj.efectos ? "Audio: ON" : "Audio: OFF";
    }

    document.getElementById("aj-musica").onclick = () => {
      datos.ajustes.musica = !datos.ajustes.musica;
      persistir();
      sincronizarUIajustes();
    };
    document.getElementById("aj-efectos").onclick = () => {
      datos.ajustes.efectos = !datos.ajustes.efectos;
      persistir();
      sincronizarUIajustes();
    };
    document.getElementById("aj-dinamica").onclick = () => {
      datos.ajustes.dinamica = !datos.ajustes.dinamica;
      persistir();
      sincronizarUIajustes();
    };
    document.getElementById("aj-bromas").onclick = () => {
      datos.ajustes.bromas = !datos.ajustes.bromas;
      persistir();
      sincronizarUIajustes();
    };
    document.getElementById("aj-particulas").onclick = () => {
      datos.ajustes.particulas = !datos.ajustes.particulas;
      persistir();
      sincronizarUIajustes();
    };
    document.getElementById("aj-cuadricula").onclick = () => {
      datos.ajustes.cuadricula = !datos.ajustes.cuadricula;
      persistir();
      sincronizarUIajustes();
    };
    document.getElementById("aj-autock").onclick = () => {
      datos.ajustes.autoCheckpoint = !datos.ajustes.autoCheckpoint;
      persistir();
      sincronizarUIajustes();
    };
    document.getElementById("rng-volumen").oninput = (e) => {
      datos.ajustes.volumen = Number(e.target.value) / 100;
      persistir();
      sincronizarUIajustes();
    };
    document.getElementById("rng-vel").oninput = (e) => {
      datos.ajustes.multVel = Number(e.target.value) / 100;
      persistir();
      sincronizarUIajustes();
    };
    document.getElementById("rng-grav").oninput = (e) => {
      datos.ajustes.multGrav = Number(e.target.value) / 100;
      persistir();
      sincronizarUIajustes();
    };
    document.getElementById("btn-reset-ajustes").onclick = () => {
      datos.ajustes = { ...AJUSTES_DEFECTO };
      ritmoAudio.aj = datos.ajustes;
      persistir();
      sincronizarUIajustes();
    };

    function actualizarEtiquetaHUDmodo() {
      const etiquetasModo = {
        cubo: "CUBO",
        nave: "BETO ✈",
        ola: "OLA 〰",
        ufo: "UFO 🛸"
      };
      const nombreModo = etiquetasModo[jugador.modo] || "CUBO";
      const gravTxt = jugador.gravInv ? " · INV" : "";
      document.getElementById("hud-modo").textContent = `${nombreModo}${gravTxt} · ${multDinamicoZona.toFixed(2)}x`;
    }

    function comenzarNivel(id, resetIntentos) {
      const found = obtenerTodosLosNiveles().find((n) => n.id === id);
      if (!found) return;
      nivelActual = found;
      if (resetIntentos) intento = 1;
      checkpoint = null;
      document.getElementById("modal-fin").classList.remove("activo");
      irVista("jugando");
      resetIntento();
      lanzarBroma(`${nivelActual.nombre} · Excelsos Studios Games`);
    }

    function resetIntento() {
      const sy = sueloYActual();
      jugador.tam = Math.max(36, Math.min(48, Math.floor(nivelActual.celda * 0.92)));
      jugador.x = Math.min(170, Math.max(85, Math.floor(window.innerWidth * 0.18)));
      jugador.modo = "cubo";
      jugador.gravInv = false;
      multDinamicoZona = 1.0;
      ritmoAudio.reiniciarPulso();

      if (modoPractica && checkpoint) {
        camX = checkpoint.camX;
        jugador.y = Math.min(sy - jugador.tam, Math.max(14, checkpoint.y));
        jugador.vy = checkpoint.vy;
        jugador.rot = checkpoint.rot;
        jugador.modo = checkpoint.modo || "cubo";
        jugador.gravInv = !!checkpoint.gravInv;
        distUltimoAutoCK = camX;
      } else {
        camX = 0;
        jugador.y = sy - jugador.tam;
        jugador.vy = 0;
        jugador.rot = 0;
        distUltimoAutoCK = 0;
      }

      jugador.enSuelo = false;
      jugador.muerto = false;
      particulas = [];
      estela = [];
      nivelActual.objetos.forEach((o) => (o.usado = false));

      actualizarEtiquetaHUDmodo();
      document.getElementById("hud-nivel").textContent = `Nv.${nivelActual.id} · ${nivelActual.nombre}`;
      document.getElementById("hud-intento").textContent = `Intento ${intento}`;
      document.getElementById("barra-avance-relleno").style.width = "0%";
      document.getElementById("porcentaje-avance").textContent = "0%";
    }

    function guardarCheckpoint() {
      if (!modoPractica || jugador.muerto) return;
      checkpoint = {
        camX,
        y: jugador.y,
        vy: jugador.vy,
        rot: jugador.rot,
        modo: jugador.modo,
        gravInv: jugador.gravInv
      };
      chispas(jugador.x + jugador.tam / 2, jugador.y + jugador.tam / 2, "#ffffff", 10);
    }

    function chispas(x, y, color, cant) {
      if (!datos.ajustes.particulas) return;
      for (let i = 0; i < cant; i++) {
        const ang = Math.random() * Math.PI * 2;
        const vel = 70 + Math.random() * 230;
        particulas.push({
          x,
          y,
          vx: Math.cos(ang) * vel,
          vy: Math.sin(ang) * vel - 60,
          tam: 4 + Math.random() * 6,
          color,
          vida: 0.4 + Math.random() * 0.35
        });
      }
    }

    function saltarCubo(esOrbe) {
      if (!jugador.enSuelo && !esOrbe) return;
      const dir = jugador.gravInv ? 1 : -1;
      const imp = esOrbe ? 760 : 670;
      jugador.vy = dir * imp;
      jugador.enSuelo = false;
      if (esOrbe) {
        ritmoAudio.fxOrbe();
        chispas(jugador.x + jugador.tam / 2, jugador.y + jugador.tam / 2, "#ffffff", 12);
      } else {
        ritmoAudio.fxSalto();
      }
    }

    function impulsoUFO() {
      const dir = jugador.gravInv ? 1 : -1;
      jugador.vy = dir * 560;
      ritmoAudio.fxSalto();
      chispas(jugador.x + jugador.tam / 2, jugador.y + jugador.tam / 2, "#ffffff", 8);
    }

    function alChocar(pct) {
      if (jugador.muerto) return;
      jugador.muerto = true;
      ritmoAudio.fxChoque();
      chispas(jugador.x + jugador.tam / 2, jugador.y + jugador.tam / 2, "#ffffff", 26);
      lanzarBroma();

      if (!modoPractica && pct > (datos.records[nivelActual.id] || 0)) {
        datos.records[nivelActual.id] = pct;
        persistir();
      }

      document.getElementById("fin-titulo").textContent = "¡Chocaste!";
      document.getElementById("fin-detalle").textContent =
        `Alcanzaste el ${pct}% en el intento ${intento}${modoPractica ? " (Práctica)" : ""}.`;
      document.getElementById("btn-nivel-siguiente").style.display = "none";
      document.getElementById("modal-fin").classList.add("activo");
    }

    function alGanar() {
      if (jugador.muerto) return;
      jugador.muerto = true;
      ritmoAudio.fxVictoria();
      chispas(jugador.x + jugador.tam / 2, jugador.y + jugador.tam / 2, "#ffffff", 32);
      lanzarBroma("¡Nivel superado en blanco y negro!");

      datos.records[nivelActual.id] = 100;
      if (!datos.completados.includes(nivelActual.id)) {
        datos.completados.push(nivelActual.id);
      }
      persistir();

      document.getElementById("fin-titulo").textContent = "¡Nivel Completado!";
      document.getElementById("fin-detalle").textContent =
        `Superaste "${nivelActual.nombre}" en ${intento} intento(s).`;

      const idxActual = nivelesBase.findIndex((n) => n.id === nivelActual.id);
      document.getElementById("btn-nivel-siguiente").style.display =
        idxActual >= 0 && idxActual < nivelesBase.length - 1 ? "inline-block" : "none";
      document.getElementById("modal-fin").classList.add("activo");
    }

    function actualizar(dt) {
      if (vista !== "jugando" || !nivelActual) return;

      for (let i = particulas.length - 1; i >= 0; i--) {
        const p = particulas[i];
        p.x += p.vx * dt;
        p.y += p.vy * dt;
        p.vy += 680 * dt;
        p.vida -= dt;
        if (p.vida <= 0) particulas.splice(i, 1);
      }

      if (jugador.muerto) return;

      const sy = sueloYActual();
      const celda = nivelActual.celda;
      const mundoX = camX + jugador.x;
      const pct = Math.min(100, Math.max(0, Math.floor(((mundoX - 150) / (nivelActual.metaX - 150)) * 100)));

      if (datos.ajustes.dinamica) {
        if (pct >= 75) multDinamicoZona = 1.24;
        else if (pct >= 40) multDinamicoZona = 1.12;
        else multDinamicoZona = 1.0;

        if (nivelActual.id >= 4 && pct >= 52 && pct < 62 && jugador.modo === "cubo") {
          jugador.modo = "nave";
          jugador.vy = 0;
          ritmoAudio.fxPortal();
          lanzarBroma("¡Beto entra al tramo dinámico!");
        } else if (nivelActual.id >= 4 && pct >= 62 && jugador.modo === "nave") {
          jugador.modo = "cubo";
          jugador.vy = 0;
          ritmoAudio.fxPortal();
        }
      } else {
        multDinamicoZona = 1.0;
      }

      actualizarEtiquetaHUDmodo();

      const velEfectiva = nivelActual.vel * datos.ajustes.multVel * multDinamicoZona;
      camX += velEfectiva * dt;
      ritmoAudio.sincronizarAvance(camX + jugador.x, nivelActual.metaX, nivelActual);

      if (modoPractica && datos.ajustes.autoCheckpoint && camX - distUltimoAutoCK >= 650) {
        distUltimoAutoCK = camX;
        guardarCheckpoint();
      }

      const yAnt = jugador.y;
      const gravBase = 2150 * datos.ajustes.multGrav;

      if (jugador.modo === "ola") {
        const pendiente = velEfectiva * 0.92;
        jugador.vy = (presionado ? -pendiente : pendiente) * (jugador.gravInv ? -1 : 1);
        jugador.y += jugador.vy * dt;
        if (jugador.y < 14) jugador.y = 14;
        if (jugador.y + jugador.tam >= sy) jugador.y = sy - jugador.tam;
        jugador.rot = (jugador.vy / Math.max(1, velEfectiva)) * 0.68;
      } else if (jugador.modo === "nave") {
        const signoGrav = jugador.gravInv ? -1 : 1;
        const emp = presionado ? -1550 * signoGrav : 1250 * signoGrav;
        jugador.vy += emp * dt;
        jugador.vy = Math.max(-440, Math.min(440, jugador.vy));
        jugador.y += jugador.vy * dt;

        if (jugador.y < 14) {
          jugador.y = 14;
          jugador.vy = 0;
        }
        if (jugador.y + jugador.tam >= sy) {
          jugador.y = sy - jugador.tam;
          jugador.vy = 0;
        }
        jugador.rot = (jugador.vy / 440) * 0.45;
      } else if (jugador.modo === "ufo") {
        jugador.vy += (jugador.gravInv ? -gravBase * 0.85 : gravBase * 0.85) * dt;
        jugador.y += jugador.vy * dt;
        if (jugador.y < 14) {
          jugador.y = 14;
          jugador.vy = 0;
        }
        if (jugador.y + jugador.tam >= sy) {
          jugador.y = sy - jugador.tam;
          jugador.vy = 0;
        }
        jugador.rot = 0;
      } else {
        jugador.vy += (jugador.gravInv ? -gravBase : gravBase) * dt;
        jugador.y += jugador.vy * dt;

        jugador.enSuelo = false;
        if (!jugador.gravInv && jugador.y + jugador.tam >= sy) {
          jugador.y = sy - jugador.tam;
          jugador.vy = 0;
          jugador.enSuelo = true;
        } else if (jugador.gravInv && jugador.y <= 18) {
          jugador.y = 18;
          jugador.vy = 0;
          jugador.enSuelo = true;
        }

        if (!jugador.enSuelo) {
          jugador.rot += (jugador.gravInv ? -6.4 : 6.4) * dt;
        } else {
          const q = Math.PI / 2;
          const target = Math.round(jugador.rot / q) * q;
          jugador.rot += (target - jugador.rot) * Math.min(1, 18 * dt);
        }

        if (presionado && jugador.enSuelo) {
          saltarCubo(false);
        }
      }

      if (datos.ajustes.particulas) {
        estela.push({
          x: jugador.x + jugador.tam / 2,
          y: jugador.y + jugador.tam / 2,
          tam: jugador.tam * 0.65,
          alfa: 0.35
        });
        if (estela.length > 8) estela.shift();
        estela.forEach((e) => (e.alfa *= 0.86));
      } else {
        estela = [];
      }

      const mundoActual = camX + jugador.x;
      const pad = jugador.tam * 0.18;
      const jL = mundoActual + pad;
      const jR = mundoActual + jugador.tam - pad;
      const jT = jugador.y + pad;
      const jB = jugador.y + jugador.tam - pad;

      document.getElementById("barra-avance-relleno").style.width = `${pct}%`;
      document.getElementById("porcentaje-avance").textContent = `${pct}%`;

      if (mundoActual >= nivelActual.metaX) {
        alGanar();
        return;
      }

      for (const obj of nivelActual.objetos) {
        const ox = obj.x;
        const oy = sy - (obj.fila + 1) * celda;
        if (ox + celda * 2 < mundoActual - 100 || ox - celda * 2 > mundoActual + 1200) continue;

        if (
          obj.tipo === "portal_nave" ||
          obj.tipo === "portal_cubo" ||
          obj.tipo === "portal_ola" ||
          obj.tipo === "portal_ufo"
        ) {
          if (jR > ox && jL < ox + celda && jB > oy - celda * 1.4 && jT < oy + celda) {
            const nuevoModo =
              obj.tipo === "portal_nave"
                ? "nave"
                : obj.tipo === "portal_ola"
                ? "ola"
                : obj.tipo === "portal_ufo"
                ? "ufo"
                : "cubo";
            if (jugador.modo !== nuevoModo) {
              jugador.modo = nuevoModo;
              jugador.vy = 0;
              ritmoAudio.fxPortal();
              chispas(ox + celda / 2, oy + celda / 2, "#ffffff", 14);
              if (nuevoModo === "nave") lanzarBroma("¡Beto toma los mandos!");
              if (nuevoModo === "ola") lanzarBroma("¡Modo Ola!");
              if (nuevoModo === "ufo") lanzarBroma("¡Modo UFO!");
              actualizarEtiquetaHUDmodo();
            }
          }
        } else if (obj.tipo === "portal_grav") {
          if (jR > ox && jL < ox + celda && jB > oy - celda * 1.4 && jT < oy + celda && !obj.usado) {
            obj.usado = true;
            jugador.gravInv = !jugador.gravInv;
            jugador.vy = 0;
            ritmoAudio.fxPortal();
            chispas(ox + celda / 2, oy + celda / 2, "#ffffff", 14);
            actualizarEtiquetaHUDmodo();
          }
        } else if (obj.tipo === "portal_vel") {
          if (jR > ox && jL < ox + celda && jB > oy - celda * 1.4 && jT < oy + celda && !obj.usado) {
            obj.usado = true;
            multDinamicoZona = multDinamicoZona < 1.25 ? 1.32 : 1.0;
            ritmoAudio.fxPortal();
            lanzarBroma("¡Turbo en blanco y negro!");
            actualizarEtiquetaHUDmodo();
          }
        } else if (obj.tipo === "bloque") {
          if (jR > ox && jL < ox + celda && jB > oy && jT < oy + celda) {
            if (jugador.modo === "cubo" && !jugador.gravInv && yAnt + jugador.tam <= oy + 14 && jugador.vy >= 0) {
              jugador.y = oy - jugador.tam;
              jugador.vy = 0;
              jugador.enSuelo = true;
            } else if (jugador.modo === "cubo" && jugador.gravInv && yAnt >= oy + celda - 14 && jugador.vy <= 0) {
              jugador.y = oy + celda;
              jugador.vy = 0;
              jugador.enSuelo = true;
            } else {
              alChocar(pct);
              return;
            }
          }
        } else if (obj.tipo === "pincho") {
          if (jR > ox + celda * 0.24 && jL < ox + celda * 0.76 && jB > oy + celda * 0.25 && jT < oy + celda) {
            alChocar(pct);
            return;
          }
        } else if (obj.tipo === "orbe") {
          const cx = ox + celda * 0.5;
          const cy = sy - obj.fila * celda - celda * 0.5;
          const dist = Math.hypot(cx - (mundoActual + jugador.tam * 0.5), cy - (jugador.y + jugador.tam * 0.5));
          if (dist < celda * 0.78 && presionado && !obj.usado) {
            obj.usado = true;
            if (jugador.modo === "nave" || jugador.modo === "ufo") {
              jugador.vy = (jugador.gravInv ? 1 : -1) * 430;
              ritmoAudio.fxOrbe();
            } else {
              saltarCubo(true);
            }
          }
        }
      }
    }

    function dibujar() {
      if (vista !== "jugando" || !nivelActual) return;

      const w = window.innerWidth;
      const h = window.innerHeight;
      const sy = sueloYActual();
      const celda = nivelActual.celda;

      // Fondo negro con pulso blanco al compás
      const pulso = ritmoAudio.ultimoPaso >= 0 && ritmoAudio.ultimoPaso % 2 === 0 ? 0.09 : 0;
      ctx.fillStyle = "#050505";
      ctx.fillRect(0, 0, w, sy);

      if (pulso > 0) {
        ctx.fillStyle = `rgba(255, 255, 255, ${pulso})`;
        ctx.fillRect(0, 0, w, sy);
      }

      if (datos.ajustes.cuadricula) {
        ctx.strokeStyle = "rgba(255, 255, 255, 0.11)";
        ctx.lineWidth = 1;
        const grid = 64;
        const offX = -(camX * 0.35) % grid;
        for (let gx = offX; gx < w; gx += grid) {
          ctx.beginPath();
          ctx.moveTo(gx, 0);
          ctx.lineTo(gx, sy);
          ctx.stroke();
        }
        for (let gy = 0; gy < sy; gy += grid) {
          ctx.beginPath();
          ctx.moveTo(0, gy);
          ctx.lineTo(w, gy);
          ctx.stroke();
        }
      }

      const metaXScreen = nivelActual.metaX - camX;
      if (metaXScreen > -40 && metaXScreen < w + 40) {
        ctx.save();
        ctx.strokeStyle = "#ffffff";
        ctx.lineWidth = 4;
        ctx.setLineDash([10, 8]);
        ctx.beginPath();
        ctx.moveTo(metaXScreen, 0);
        ctx.lineTo(metaXScreen, sy);
        ctx.stroke();
        ctx.restore();
      }

      for (const obj of nivelActual.objetos) {
        const px = obj.x - camX;
        const py = sy - (obj.fila + 1) * celda;
        if (px + celda * 2 < -50 || px - celda * 2 > w + 50) continue;

        if (obj.tipo === "bloque") {
          ctx.fillStyle = "#0a0a0a";
          ctx.strokeStyle = "#ffffff";
          ctx.lineWidth = 2.5;
          ctx.beginPath();
          ctx.roundRect(px, py, celda, celda, 5);
          ctx.fill();
          ctx.stroke();

          ctx.strokeStyle = "rgba(255, 255, 255, 0.35)";
          ctx.lineWidth = 1.2;
          ctx.strokeRect(px + 8, py + 8, celda - 16, celda - 16);
        } else if (obj.tipo === "pincho") {
          ctx.fillStyle = "#ffffff";
          ctx.strokeStyle = "#050505";
          ctx.lineWidth = 2;
          ctx.beginPath();
          ctx.moveTo(px + celda * 0.14, py + celda);
          ctx.lineTo(px + celda * 0.5, py + celda * 0.16);
          ctx.lineTo(px + celda * 0.86, py + celda);
          ctx.closePath();
          ctx.fill();
          ctx.stroke();
        } else if (obj.tipo === "orbe") {
          const ox = px + celda * 0.5;
          const oy = sy - obj.fila * celda - celda * 0.5;
          ctx.save();
          ctx.fillStyle = obj.usado ? "rgba(255, 255, 255, 0.2)" : "#ffffff";
          ctx.strokeStyle = "#050505";
          ctx.lineWidth = 2;
          ctx.beginPath();
          ctx.arc(ox, oy, celda * 0.32, 0, Math.PI * 2);
          ctx.fill();
          ctx.stroke();
          ctx.restore();
        } else if (
          obj.tipo === "portal_nave" ||
          obj.tipo === "portal_ola" ||
          obj.tipo === "portal_ufo" ||
          obj.tipo === "portal_cubo" ||
          obj.tipo === "portal_grav" ||
          obj.tipo === "portal_vel"
        ) {
          ctx.save();
          ctx.strokeStyle = "#ffffff";
          ctx.fillStyle = "rgba(255, 255, 255, 0.14)";
          ctx.lineWidth = 3;
          ctx.beginPath();
          ctx.ellipse(px + celda * 0.5, py + celda * 0.2, celda * 0.34, celda * 1.1, 0, 0, Math.PI * 2);
          ctx.fill();
          ctx.stroke();
          ctx.restore();
        }
      }

      ctx.fillStyle = "#050505";
      ctx.fillRect(0, sy, w, h - sy);
      ctx.strokeStyle = "#ffffff";
      ctx.lineWidth = 3;
      ctx.beginPath();
      ctx.moveTo(0, sy);
      ctx.lineTo(w, sy);
      ctx.stroke();

      for (const e of estela) {
        ctx.save();
        ctx.globalAlpha = Math.max(0, e.alfa);
        ctx.fillStyle = datos.color;
        ctx.fillRect(e.x - e.tam / 2, e.y - e.tam / 2, e.tam, e.tam);
        ctx.restore();
      }

      if (!jugador.muerto) {
        if (jugador.modo === "nave") {
          dibujarBetoAvioncito(
            ctx,
            jugador.x + jugador.tam / 2,
            jugador.y + jugador.tam / 2,
            jugador.tam,
            jugador.rot,
            datos.color,
            datos.colorSec,
            jugador.gravInv
          );
        } else if (jugador.modo === "ola") {
          dibujarOla(
            ctx,
            jugador.x + jugador.tam / 2,
            jugador.y + jugador.tam / 2,
            jugador.tam,
            jugador.rot,
            datos.color
          );
        } else if (jugador.modo === "ufo") {
          dibujarUFO(
            ctx,
            jugador.x + jugador.tam / 2,
            jugador.y + jugador.tam / 2,
            jugador.tam,
            datos.color,
            datos.colorSec
          );
        } else {
          dibujarCubo(
            ctx,
            jugador.x + jugador.tam / 2,
            jugador.y + jugador.tam / 2,
            jugador.tam,
            jugador.rot,
            datos.cubo,
            datos.color,
            datos.colorSec
          );
        }
      }

      for (const p of particulas) {
        ctx.save();
        ctx.globalAlpha = Math.max(0, Math.min(1, p.vida * 1.8));
        ctx.fillStyle = p.color;
        ctx.fillRect(p.x - p.tam / 2, p.y - p.tam / 2, p.tam, p.tam);
        ctx.restore();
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

    document.getElementById("btn-abrir-niveles").onclick = () => {
      ritmoAudio.preparar();
      irVista("niveles");
    };
    document.getElementById("btn-abrir-hangar").onclick = () => {
      ritmoAudio.preparar();
      irVista("hangar");
    };
    document.getElementById("btn-abrir-creador").onclick = () => {
      ritmoAudio.preparar();
      irVista("creador");
    };
    document.getElementById("btn-abrir-ajustes").onclick = () => {
      ritmoAudio.preparar();
      irVista("ajustes");
    };
    document.getElementById("btn-volver-principal-1").onclick = () => irVista("principal");
    document.getElementById("btn-volver-principal-2").onclick = () => irVista("principal");
    document.getElementById("btn-volver-principal-3").onclick = () => irVista("principal");
    document.getElementById("btn-volver-principal-4").onclick = () => irVista("principal");

    document.getElementById("btn-hud-audio").onclick = () => {
      const activo = datos.ajustes.musica || datos.ajustes.efectos;
      datos.ajustes.musica = !activo;
      datos.ajustes.efectos = !activo;
      persistir();
      sincronizarUIajustes();
    };

    document.getElementById("btn-hud-practica").onclick = () => {
      modoPractica = !modoPractica;
      if (!modoPractica) checkpoint = null;
      const btn = document.getElementById("btn-hud-practica");
      btn.textContent = `Práctica: ${modoPractica ? "ON" : "OFF"}`;
      btn.classList.toggle("activo", modoPractica);
      document.getElementById("btn-hud-checkpoint").style.display = modoPractica ? "inline-block" : "none";
    };

    document.getElementById("btn-hud-checkpoint").onclick = guardarCheckpoint;
    document.getElementById("btn-hud-menu").onclick = () => irVista("niveles");

    document.getElementById("btn-reintentar-nivel").onclick = () => {
      intento++;
      document.getElementById("modal-fin").classList.remove("activo");
      resetIntento();
    };

    document.getElementById("btn-nivel-siguiente").onclick = () => {
      const idxActual = nivelesBase.findIndex((n) => n.id === nivelActual.id);
      if (idxActual >= 0 && idxActual < nivelesBase.length - 1) {
        comenzarNivel(nivelesBase[idxActual + 1].id, true);
      }
    };

    document.getElementById("btn-ir-a-niveles").onclick = () => irVista("niveles");

    window.addEventListener("keydown", (e) => {
      if (e.code === "Space" || e.code === "ArrowUp" || e.code === "KeyW") {
        if (vista === "jugando") {
          e.preventDefault();
          ritmoAudio.preparar();
          if (!presionado) {
            presionado = true;
            if (jugador.modo === "cubo") saltarCubo(false);
            else if (jugador.modo === "ufo") impulsoUFO();
          }
        }
      } else if (e.code === "KeyC" && vista === "jugando" && modoPractica) {
        guardarCheckpoint();
      }
    });

    window.addEventListener("keyup", (e) => {
      if (e.code === "Space" || e.code === "ArrowUp" || e.code === "KeyW") {
        presionado = false;
      }
    });

    lienzo.addEventListener("pointerdown", (e) => {
      if (vista !== "jugando") return;
      e.preventDefault();
      ritmoAudio.preparar();
      presionado = true;
      if (jugador.modo === "cubo") saltarCubo(false);
      else if (jugador.modo === "ufo") impulsoUFO();
    });

    window.addEventListener("pointerup", () => (presionado = false));
    window.addEventListener("pointercancel", () => (presionado = false));

    sincronizarUIajustes();
  </script>
</body>
</html>
"""


@app.route("/")
def inicio():
    return Response(HTML_JUEGO, mimetype="text/html; charset=utf-8")


@app.route("/salud")
def salud():
    return {
        "estado": "ok",
        "estudio": "Excelsos Studios Games",
        "juego": "Geometry Dash — Versión Excelsos Studios Games"
    }


if __name__ == "__main__":
    puerto = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=puerto)
