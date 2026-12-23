"""Un regalo de amor. Ejecuta:  python amor.py"""
import base64
import json
import webbrowser
from pathlib import Path

# ====== PERSONALIZA AQUÍ ======
PARA = "Mi amor"
DE = "Quien te quiere mucho"
CARTA = ("Quería regalarte algo hecho especialmente para ti.\n"
         "Gracias por tu sonrisa, por tu forma de ser y por cada momento juntos.\n"
         "Contigo hasta un día cualquiera se vuelve bonito.\n"
         "Te quiero muchísimo.")
RAZONES = ["Tu sonrisa me alegra el día", "Me escuchas de verdad", "Me haces reír",
           "Eres increíble tal como eres", "Contigo me siento en casa", "Porque eres tú"]
# ==============================

PAGINA = """<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Un regalo para ti</title>
<link href="https://fonts.googleapis.com/css2?family=Dancing+Script:wght@700&display=swap" rel="stylesheet">
<style>
  body { margin:0; min-height:100vh; overflow-x:hidden; text-align:center; color:#fff;
         font-family:Georgia, serif; background:linear-gradient(160deg, #2a0a2e, #7a1747 55%, #e0567a) fixed; }
  h1, h2 { font-family:'Dancing Script', cursive; color:#ffe0e9; text-shadow:0 0 20px #ff6f9c; }
  h1 { font-size:clamp(2.6rem, 9vw, 4.5rem); margin:30px 10px; }
  section { display:none; padding:20px; max-width:640px; margin:auto; animation:aparecer 1s; }
  section.ver { display:block; }
  button { font:inherit; cursor:pointer; border:0; border-radius:30px; padding:12px 26px; margin:10px;
           background:#fff; color:#a3174f; box-shadow:0 6px 18px #0004; }
  #sobre { position:relative; width:280px; height:180px; margin:40px auto; padding:0; border-radius:10px;
           background:#f7c9d6; animation:flotar 2s ease-in-out infinite alternate; }
  #sobre::before { content:""; position:absolute; inset:0 0 auto; height:100px; background:#f2a9bf;
                   clip-path:polygon(0 0, 100% 0, 50% 100%); }
  #sobre span { position:absolute; left:50%; top:62px; transform:translateX(-50%); font-size:3.5rem; }
  #carta { background:#fff8f0; color:#5a1a33; border-radius:14px; padding:24px; white-space:pre-line;
           line-height:1.8; min-height:190px; font:700 1.5rem 'Dancing Script', cursive; box-shadow:0 10px 30px #0005; }
  .razones { display:grid; grid-template-columns:repeat(auto-fit, minmax(150px, 1fr)); gap:12px; }
  .razones button { margin:0; min-height:110px; border-radius:16px; font-size:1.1rem; transition:transform .5s; }
  .razones button.vista { background:#ff5c8a; color:#fff; transform:rotateY(360deg); }
  #latido { font-size:7rem; background:none; box-shadow:none; user-select:none; touch-action:none; }
  progress { width:80%; height:16px; accent-color:#ff5c8a; }
  #no { position:relative; transition:left .2s, top .2s; }
  .corazon { position:fixed; pointer-events:none; z-index:9; }
  @keyframes flotar { to { transform:translateY(-14px) rotate(2deg); } }
  @keyframes aparecer { from { opacity:0; transform:translateY(30px); } }
</style>
</head>
<body>
<h1 id="titulo"></h1>

<section class="ver">
  <p>Tienes una carta. Tócala para abrirla.</p>
  <button id="sobre" aria-label="Abrir carta"><span>💗</span></button>
</section>

<section>
  <div id="carta"></div>
  <button class="seguir">Ver mis razones</button>
</section>

<section>
  <h2>Razones por las que te quiero</h2>
  <p>Toca cada tarjeta.</p>
  <div class="razones"></div>
  <button class="seguir" hidden>Siguiente sorpresa</button>
</section>

<section>
  <h2>Llena mi corazón</h2>
  <p>Mantén presionado el corazón.</p>
  <button id="latido" aria-label="Corazón">❤️</button><br>
  <progress max="100" value="0"></progress>
</section>

<section>
  <h2>¿Quieres seguir a mi lado?</h2>
  <button id="si">Sí 💖</button> <button id="no">No</button>
</section>

<section>
  <h2>Sabía que dirías que sí</h2>
  <p style="font-size:5rem">💐🧸💍</p>
  <p id="firma"></p>
</section>

<script>
const D = __DATOS__;
const $ = s => document.querySelector(s);
const partes = document.querySelectorAll("section");
let actual = 0;
const avanzar = () => {
  partes[actual].classList.remove("ver");
  partes[++actual].classList.add("ver");
  scrollTo(0, 0);
};
$("#titulo").textContent = "Para " + D.para;
$("#firma").textContent = "Con todo mi amor, " + D.de;

function corazon(x, y, subir = 120) {
  const c = document.createElement("span");
  c.className = "corazon";
  c.textContent = ["❤️", "💕", "💖", "🌹", "✨"][Math.floor(Math.random() * 5)];
  Object.assign(c.style, { left: x + "px", top: y + "px", fontSize: 14 + Math.random() * 24 + "px" });
  document.body.appendChild(c);
  c.animate([{ opacity: 1 }, { opacity: 0,
      transform: `translate(${Math.random() * 100 - 50}px, ${-subir}px)` }],
    { duration: 1800, fill: "forwards" }).onfinish = () => c.remove();
}
addEventListener("pointerdown", e => corazon(e.clientX, e.clientY));
setInterval(() => corazon(Math.random() * innerWidth, innerHeight - 30, innerHeight * .8), 500);

$("#sobre").onclick = () => {
  avanzar();
  const letras = [...D.carta];
  let i = 0;
  const escribir = setInterval(() => {
    $("#carta").textContent += letras[i++];
    if (i >= letras.length) clearInterval(escribir);
  }, 45);
};
document.querySelectorAll(".seguir").forEach(b => b.onclick = avanzar);

D.razones.forEach(texto => {
  const b = document.createElement("button");
  b.textContent = "💌";
  b.onclick = () => {
    b.textContent = texto;
    b.classList.add("vista");
    if (document.querySelectorAll(".vista").length === D.razones.length)
      document.querySelectorAll(".seguir")[1].hidden = false;
  };
  $(".razones").appendChild(b);
});

let carga = 0, reloj;
const soltar = () => clearInterval(reloj);
$("#latido").onpointerdown = () => {
  soltar();
  reloj = setInterval(() => {
    carga += 2;
    $("progress").value = carga;
    $("#latido").style.transform = `scale(${1 + carga / 150})`;
    corazon(innerWidth / 2 + Math.random() * 100 - 50, innerHeight / 2);
    if (carga >= 100) { soltar(); avanzar(); }
  }, 60);
};
addEventListener("pointerup", soltar);
addEventListener("pointercancel", soltar);
$("#latido").oncontextmenu = e => e.preventDefault();

let huidas = 0;
const huir = () => {
  const no = $("#no");
  no.style.left = Math.random() * 160 - 80 + "px";
  no.style.top = Math.random() * 160 - 40 + "px";
  $("#si").style.transform = `scale(${1 + Math.min(++huidas, 8) * .1})`;
};
$("#no").onpointerenter = huir;
$("#no").onclick = huir;
$("#si").onclick = () => {
  avanzar();
  for (let k = 0; k < 90; k++)
    setTimeout(() => corazon(Math.random() * innerWidth, innerHeight * Math.random(), 250), k * 30);
};
</script>
<button id="musica" style="position:fixed; top:8px; right:8px; z-index:10" hidden>🔊</button>
<audio id="cancion" loop></audio>
<script>
// Música: solo suena tu cancion.mp3, si existe
const audio = $("#cancion"), boton = $("#musica");
function iniciarMusica() {
  if (!D.cancion) return;  // sin cancion.mp3 no suena nada
  boton.hidden = false;
  audio.src = D.cancion;
  audio.play();
}
$("#sobre").addEventListener("click", iniciarMusica, { once: true });
let sonando = true;
boton.onclick = () => {
  sonando = !sonando;
  boton.textContent = sonando ? "🔊" : "🔇";
  sonando ? audio.play() : audio.pause();
};
</script>
<a id="nuestra" target="_blank" rel="noopener"
   href="https://open.spotify.com/search/Voy%20a%20amarte%20Junior%20H"
   style="position:fixed; bottom:12px; right:12px; z-index:10; background:#fff; color:#a3174f;
          padding:12px 20px; border-radius:30px; text-decoration:none">Nuestra canción 🎵</a>
<script>
// Silencia la melodía de fondo para que no se mezcle con la canción
$("#nuestra").onclick = () => { if (!boton.hidden && sonando) boton.click(); };
</script>
</body>
</html>"""

# Pon un archivo llamado cancion.mp3 junto a amor.py para usar tu canción
mp3 = Path(__file__).with_name("cancion.mp3")
cancion = "data:audio/mpeg;base64," + base64.b64encode(mp3.read_bytes()).decode() if mp3.exists() else ""

datos = json.dumps({"cancion": cancion, "para": PARA, "de": DE, "carta": CARTA, "razones": RAZONES}, ensure_ascii=False)
archivo = Path(__file__).with_name("amor.html")
archivo.write_text(PAGINA.replace("__DATOS__", datos.replace("</", "<\\/")), encoding="utf-8")
webbrowser.open(archivo.resolve().as_uri())
print("Regalo creado:", archivo)