<template>
  <div class="componente-nosotros-container">
    <section class="pantalla bloque-nosotros" id="about">
      <div class="canvas-ondas" aria-hidden="true">
        <div class="onda-grupo onda-superior"></div>
        <div class="onda-grupo onda-inferior"></div>
        <div class="luz-cinetica luz-primaria"></div>
        <div class="luz-cinetica luz-secundaria"></div>
        <div class="reflejo-ambiente"></div>
      </div>

      <div class="container content-wrapper">
        <div class="row fade-in-section">
          <div class="content">
            <h2>Sobre Nosotros</h2>
            <h3 class="texto-grande">¡Esto es Beta Gráfica!</h3>
            <p>Beta es una empresa que se inicia en el año <strong>1997</strong>, en la ciudad de San Francisco, Córdoba (Argentina), en una pequeña oficina con solo un plotter de corte Roland DGA y dos computadoras.</p>
            <p>Con el pasar de los años y ante la demanda, Beta fue creciendo y se fueron incorporando nuevos clientes de diferentes magnitudes. Así logró consolidarse firmemente en el mercado, dedicándose a la creación de piezas gráficas de alta complejidad y brindando servicios integrales de pre-impresión, impresión, troquelado, hot stamping y acabados especiales a los cuales debemos nuestro éxito actual.</p>
            <p>En el año <strong>2009</strong>, Fernando Pablo Magnano, fundador y propietario de Beta Industria Gráfica, montó su planta industrial que hoy cuenta con más de <strong>600 m²</strong>, incluyendo un área especializada de ploteo y rotulación vehicular con puestos de trabajo totalmente equipados.</p>
          </div>
          <div class="image-box">
            <div class="imagen-overlay"></div>
            <picture>
              <source
                type="image/avif"
                srcset="/imagenes/ploteado-400.avif 400w, /imagenes/ploteado-800.avif 800w, /imagenes/ploteado-1200.avif 1200w"
                sizes="(max-width: 640px) 100vw, (max-width: 1024px) 50vw, 40vw"
              />
              <source
                type="image/webp"
                srcset="/imagenes/ploteado-400.webp 400w, /imagenes/ploteado-800.webp 800w, /imagenes/ploteado-1200.webp 1200w"
                sizes="(max-width: 640px) 100vw, (max-width: 1024px) 50vw, 40vw"
              />
              <img src="/imagenes/ploteado.png" alt="Ploteo vehicular en planta" loading="lazy" decoding="async" fetchpriority="low" />
            </picture>
          </div>
        </div>

        <div class="row reverse fade-in-section">
          <div class="image-box">
            <div class="imagen-overlay"></div>
            <picture>
              <source
                type="image/avif"
                srcset="/imagenes/equipoV-400.avif 400w, /imagenes/equipoV-800.avif 800w, /imagenes/equipoV-1200.avif 1200w"
                sizes="(max-width: 640px) 100vw, (max-width: 1024px) 50vw, 40vw"
              />
              <source
                type="image/webp"
                srcset="/imagenes/equipoV-400.webp 400w, /imagenes/equipoV-800.webp 800w, /imagenes/equipoV-1200.webp 1200w"
                sizes="(max-width: 640px) 100vw, (max-width: 1024px) 50vw, 40vw"
              />
              <img src="/imagenes/equipoV.jpg" alt="Equipamiento Roland DGA de última generación" loading="lazy" decoding="async" fetchpriority="low" />
            </picture>
          </div>
          <div class="content">
            <h2>Tecnología de Vanguardia</h2>
            <h3 class="texto-grande">Alianza basada en confianza y servicio</h3>
            <p>Elegimos a <strong>Roland DGA</strong> para nuestros equipos de producción por razones clave: la calidad indiscutible, la confiabilidad de la marca, su interfaz intuitiva, un mantenimiento sencillo realizable en planta y el excelente soporte postventa brindado por Plotterservice S.R.L.</p>
            <p>En términos de rendimiento operativo, Beta procesa un promedio de <strong>1.400 rotulaciones de vehículos al año</strong>. Nuestro ritmo de trabajo alcanza las 3 unidades por hora en diseños estandarizados y, en proyectos de alta complejidad o cobertura total (full wrap), completamos hasta 4 vehículos por jornada con precisión milimétrica.</p>
          </div>
        </div>

        <section class="video-showcase fade-in-section">
          <div class="video-header">
            <h2>Producción en tiempo real</h2>
            <h3 class="texto-grande-mini">Descubre Nuestro Trabajo</h3>
          </div>
          <div class="video-wrapper">
                <video controls loop muted poster="/imagenes/betalogo.png" preload="metadata" playsinline ref="videoRef">
                  <!-- source is lazy-loaded via IntersectionObserver to avoid heavy network transfer on initial load -->
                  <source data-src="/imagenes/videobeta.mp4" type="video/mp4" />
                  Tu navegador no soporta elementos de video.
                </video>
          </div>
        </section>
      </div>
    </section>

    <footer class="footer">
      <div class="footer-row">
        <div class="footer-col">
          <h3>Beta Gráfica</h3>
          <p class="footer-highlight">Industria Gráfica Integral</p>
          <p>Calidad premium y precisión milimétrica en cada impresión desde 1997.</p>
        </div>
        <div class="footer-col">
          <h3> Redes Sociales</h3>
          <div class="social-icons">
            <a href="https://www.facebook.com/share/1BDXuPqTHn/" target="_blank" aria-label="Facebook">
              <svg viewBox="0 0 24 24" class="svg-icon">
                <path d="M22 12c0-5.52-4.48-10-10-10S2 6.48 2 12c0 4.84 3.44 8.87 8 9.8V15H8v-3h2V9.5C10 7.57 11.57 6 13.5 6H16v3h-2c-.55 0-1 .45-1 1v2h3v3h-3v6.95c4.56-.93 8-4.96 8-9.8z"/>
              </svg>
            </a>
            <a href="https://www.instagram.com/beta_grafica/?next=%2F" target="_blank" aria-label="Instagram">
              <svg viewBox="0 0 24 24" class="svg-icon">
                <path d="M12 2.163c3.204 0 3.584.012 4.85.07 3.252.148 4.771 1.691 4.919 4.919.058 1.265.069 1.645.069 4.849 0 3.205-.012 3.584-.069 4.849-.149 3.225-1.664 4.771-4.919 4.919-1.266.058-1.644.07-4.85.07-3.204 0-3.584-.012-4.849-.07-3.26-.149-4.771-1.699-4.919-4.92-.058-1.265-.07-1.644-.07-4.849 0-3.204.013-3.583.07-4.849.149-3.227 1.664-4.771 4.919-4.919 1.266-.057 1.645-.069 4.849-.069zM12 0C8.741 0 8.333.014 7.053.072 2.695.272.273 2.69.073 7.051.014 8.333 0 8.741 0 12c0 3.259.014 3.668.072 4.948.2 4.358 2.618 6.78 6.98 6.98 1.281.058 1.689.072 4.948.072 3.259 0 3.668-.014 4.948-.072 4.354-.2 6.782-2.618 6.979-6.98.059-1.28.073-1.689.073-4.948 0-3.259-.014-3.667-.072-4.947-.196-4.354-2.617-6.78-6.979-6.98C15.668.014 15.259 0 12 0zm0 5.838a6.162 6.162 0 100 12.324 6.162 6.162 0 000-12.324zM12 16a4 4 0 110-8 4 4 0 010 8zm6.406-11.845a1.44 1.44 0 100 2.881 1.44 1.44 0 000-2.881z"/>
              </svg>
            </a>
            <a href="https://www.tiktok.com/@beta.grafica?_t=ZM-909zpyOoHTI&_r=1" target="_blank" aria-label="TikTok">
              <svg viewBox="0 0 24 24" class="svg-icon">
                <path d="M12.525.02c1.31-.02 2.61-.01 3.91-.02.08 1.53.63 3.02 1.59 4.23.94 1.15 2.25 1.93 3.69 2.23v3.74c-1.5-.04-2.99-.48-4.26-1.3-.77-.5-1.44-1.13-1.97-1.87v6.97c-.03 2.1-.81 4.14-2.18 5.62-1.54 1.74-3.8 2.76-6.13 2.8-2.13.06-4.24-.65-5.85-2.01C-.04 18.91-.45 16.2.29 13.91c.64-2.1 2.38-3.77 4.54-4.33.6-.17 1.23-.24 1.85-.24V13c-.92-.01-1.85.28-2.55.88-.73.61-1.14 1.54-1.1 2.48.05 1.05.62 2.03 1.51 2.58.91.58 2.06.66 3.03.22.95-.41 1.65-1.28 1.88-2.29.07-.36.1-.73.09-1.1V0l.01.02z"/>
              </svg>
            </a>
          </div>
        </div>
      </div>
    </footer>
  </div>
</template>

<script setup>
import { ref, onMounted, onBeforeUnmount } from 'vue'

const videoRef = ref(null)

onMounted(() => {
  const el = videoRef.value
  if (!el) return

  const io = new IntersectionObserver((entries, observer) => {
    entries.forEach(entry => {
      if (entry.isIntersecting) {
        const source = el.querySelector('source[data-src]')
        if (source && !source.src) {
          source.src = source.dataset.src
          el.load()
          // keep video paused; user can press play
        }
        observer.disconnect()
      }
    })
  }, { rootMargin: '200px' })

  io.observe(el)

  onBeforeUnmount(() => {
    io.disconnect()
  })
})
</script>

<style scoped>
/* PLATAFORMA ARQUITECTÓNICA - HIGH CONTRAST DARK */
.bloque-nosotros {
  --canvas-dark: #020203; 
  --bg-surface: #0a0b0e;
  --accent-gray: #94a3b8; /* Tono gris equilibrado para la iluminación */
  --accent-glow-gray: rgba(148, 163, 184, 0.4); /* Resplandor gris adaptado */
  
  --vector-line-off: rgba(255, 255, 255, 0.18); 
  
  --text-main: #f4f4f5;
  --text-muted: #cbd5e1;
  --font-sans: 'Inter', system-ui, -apple-system, sans-serif;
  --transition-smooth: cubic-bezier(0.16, 1, 0.3, 1);

  position: relative;
  background-color: var(--canvas-dark);
  font-family: var(--font-sans);
  color: var(--text-main);
  padding: clamp(100px, 10vw, 170px) 0 40px 0;
  overflow: hidden;
  width: 100%;
}

/* --- CANVAS VECTORIAL CON CONTENEDOR SEGURO --- */
.canvas-ondas {
  position: absolute;
  top: 0;
  left: 0;
  width: 100%;
  height: 100%;
  z-index: 0;
  pointer-events: none;
  overflow: hidden;
}

.onda-grupo {
  position: absolute;
  width: 150vw;
  height: 75vh;
  left: -25vw;
  background: repeating-linear-gradient(
    0deg,
    transparent,
    transparent 5.5px,
    var(--vector-line-off) 6px,
    var(--vector-line-off) 7px
  );
  mix-blend-mode: screen;
  filter: drop-shadow(0 0 4px rgba(255, 255, 255, 0.4));
  transform: translate3d(0, 0, 0);
  will-change: transform, -webkit-mask-position, mask-position;
}

.onda-superior {
  top: -15vh;
  border-radius: 0 0 100% 85% / 0 0 50% 75%;
  
  -webkit-mask-image: 
    linear-gradient(to bottom, #000 40%, transparent 95%),
    linear-gradient(to bottom, transparent 15%, #000 48%, #000 52%, transparent 85%);
  mask-image: 
    linear-gradient(to bottom, #000 40%, transparent 95%),
    linear-gradient(to bottom, transparent 15%, #000 48%, #000 52%, transparent 85%);
    
  -webkit-mask-size: 100% 100%, 100% 400%;
  mask-size: 100% 100%, 100% 400%;
  
  animation: 
    derivaSuperior 26s ease-in-out infinite alternate,
    barridoLuzVertical 9s linear infinite;
}

.onda-inferior {
  bottom: -15vh;
  border-radius: 100% 65% 0 0 / 65% 45% 0 0;
  
  -webkit-mask-image: 
    linear-gradient(to top, #000 40%, transparent 95%),
    linear-gradient(to top, transparent 15%, #000 48%, #000 52%, transparent 85%);
  mask-image: 
    linear-gradient(to top, #000 40%, transparent 95%),
    linear-gradient(to top, transparent 15%, #000 48%, #000 52%, transparent 85%);
    
  -webkit-mask-size: 100% 100%, 100% 400%;
  mask-size: 100% 100%, 100% 400%;
  
  animation: 
    derivaInferior 30s ease-in-out infinite alternate,
    barridoLuzVerticalInverso 12s linear infinite;
}

.luz-cinetica {
  position: absolute;
  width: 80vw;
  height: 80vw;
  border-radius: 50%;
  mix-blend-mode: screen;
  filter: blur(60px);
  pointer-events: none;
  transform: translate3d(0, 0, 0);
  will-change: transform;
}

.luz-primaria {
  top: -20%;
  background: radial-gradient(circle at center, rgba(255, 255, 255, 0.4) 0%, rgba(255, 255, 255, 0.02) 50%, transparent 80%);
  animation: barridoHorizontal 15s ease-in-out infinite alternate;
}

.luz-secundaria {
  bottom: -20%;
  right: -10%;
  background: radial-gradient(circle at center, rgba(255, 255, 255, 0.6) 0%, rgba(255, 255, 255, 0.02) 50%, transparent 80%);
  animation: barridoHorizontalInverso 20s ease-in-out infinite alternate;
}

.reflejo-ambiente {
  position: absolute;
  inset: 0;
  background: radial-gradient(circle at 50% 50%, rgba(2, 2, 3, 0) 20%, var(--canvas-dark) 98%);
  z-index: 1;
}

/* --- KEYFRAMES --- */
@keyframes barridoLuzVertical {
  0% { -webkit-mask-position: 0% 0%, 0% 0%; mask-position: 0% 0%, 0% 0%; }
  100% { -webkit-mask-position: 0% 0%, 0% 400%; mask-position: 0% 0%, 0% 400%; }
}

@keyframes barridoLuzVerticalInverso {
  0% { -webkit-mask-position: 0% 0%, 0% 400%; mask-position: 0% 0%, 0% 400%; }
  100% { -webkit-mask-position: 0% 0%, 0% 0%; mask-position: 0% 0%, 0% 0%; }
}

@keyframes derivaSuperior {
  0% { transform: translate3d(0, 0, 0) rotate(-2deg); }
  100% { transform: translate3d(1.5vw, -1vh, 0) rotate(-4deg); }
}

@keyframes derivaInferior {
  0% { transform: translate3d(0, 0, 0) rotate(1deg); }
  100% { transform: translate3d(-1.5vw, 1vh, 0) rotate(3deg); }
}

@keyframes barridoHorizontal {
  0% { transform: translate3d(-20vw, 0, 0); }
  100% { transform: translate3d(40vw, 10vh, 0); }
}

@keyframes barridoHorizontalInverso {
  0% { transform: translate3d(20vw, 0, 0); }
  100% { transform: translate3d(-30vw, -10vh, 0); }
}

/* --- MAQUETACIÓN --- */
.content-wrapper {
  position: relative;
  z-index: 2;
  width: 100%;
  max-width: 1250px;
  margin: 0 auto;
  padding: 0 30px;
  box-sizing: border-box;
}

.container {
  width: 100%;
}

.row {
  display: flex;
  align-items: center;
  gap: clamp(40px, 6vw, 90px);
  margin-bottom: clamp(80px, 10vw, 140px);
}

.row.reverse {
  flex-direction: row-reverse;
}

.content {
  flex: 1.1;
}

/* --- TIPOGRAFÍAS --- */
h2 {
  font-size: 11px;
  font-weight: 700;
  letter-spacing: 6px;
  text-transform: uppercase;
  color: #94a3b8;
  margin-bottom: 18px;
}

.texto-grande {
  font-size: clamp(34px, 4vw, 54px);
  font-weight: 800;
  line-height: 1.12;
  letter-spacing: -0.03em;
  margin: 0 0 25px 0;
  background: linear-gradient(to bottom, #ffffff 50%, #94a3b8 100%);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
}

.texto-grande-mini {
  font-size: clamp(28px, 3.2vw, 40px);
  font-weight: 800;
  line-height: 1.2;
  letter-spacing: -0.02em;
  margin: 0 0 20px 0;
  background: linear-gradient(to bottom, #ffffff 70%, #94a3b8 100%);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
}

p {
  font-size: clamp(14.5px, 1.1vw, 16.5px);
  line-height: 1.85;
  color: var(--text-muted);
  margin-bottom: 22px;
  text-rendering: optimizeLegibility;
}

p strong {
  color: var(--text-main);
  font-weight: 600;
}

/* --- IMÁGENES --- */
.image-box {
  flex: 0.9;
  position: relative;
  border-radius: 8px;
  overflow: hidden;
  box-shadow: 0 30px 60px -15px rgba(0, 0, 0, 0.95);
  border: 1px solid rgba(255, 255, 255, 0.05);
  aspect-ratio: 4 / 3;
  background-color: #08090b;
}

.image-box img {
  width: 100%;
  height: 100%;
  object-fit: cover;
  display: block;
  transform: translateZ(0);
  transition: transform 1.2s var(--transition-smooth);
}

.image-box:hover img {
  transform: scale(1.035);
}

.imagen-overlay {
  position: absolute;
  inset: 0;
  background: linear-gradient(135deg, rgba(3, 3, 4, 0.15) 0%, rgba(10, 11, 14, 0.45) 100%);
  z-index: 1;
  pointer-events: none;
}

/* --- MULTIMEDIA --- */
.video-showcase {
  text-align: center;
  padding: 20px 0 40px 0;
}

.video-header {
  margin-bottom: 45px;
}

.video-wrapper {
  max-width: 850px;
  margin: 0 auto;
  border-radius: 12px;
  overflow: hidden;
  box-shadow: 0 35px 70px -20px rgba(0, 0, 0, 0.95);
  border: 1px solid rgba(255, 255, 255, 0.06);
  background-color: var(--bg-surface);
  aspect-ratio: 16 / 9;
}

.video-wrapper video {
  width: 100%;
  height: 100%;
  object-fit: cover;
  display: block;
}

/* --- FOOTER --- */
.footer {
  position: relative;
  z-index: 3;
  background-color: var(--bg-surface);
  padding: clamp(65px, 6vw, 95px) 0;
  border-top: 1px solid rgba(255, 255, 255, 0.04);
}

.footer-row {
  display: flex;
  flex-wrap: wrap;
  gap: 40px 60px;
  max-width: 1250px;
  margin: 0 auto;
  padding: 0 30px;
}

.footer-col {
  flex: 1 1 240px;
}

.footer h3 {
  font-size: 11px;
  font-weight: 700;
  letter-spacing: 3px;
  color: var(--text-main);
  margin-top: 0;
  margin-bottom: 22px;
  text-transform: uppercase;
}

.footer-highlight {
  color: var(--text-main) !important;
  font-weight: 600;
}

.social-icons {
  display: flex;
  gap: 14px;
}

.social-icons a {
  display: flex;
  align-items: center;
  justify-content: center;
  width: 44px;
  height: 44px;
  border-radius: 50%;
  background-color: rgb(0, 0, 0);
  border: 1px solid rgba(255, 255, 255, 0.06);
  color: var(--text-muted);
  transition: all 0.4s var(--transition-smooth);
}

.svg-icon {
  width: 16px;
  height: 16px;
  fill: currentColor; 
  transition: fill 0.4s var(--transition-smooth);
}

.social-icons a:hover {
  color: var(--bg-primary);           /* Cambia el color del ícono interno */
  background-color: var(--accent);     /* Cambia el fondo del círculo */
  border-color: var(--accent);         /* Cambia el borde del círculo */
  transform: translate3d(0, -4px, 0);  /* Desplazamiento hacia arriba (efecto flotar) */
  box-shadow: 0 10px 20px var(--accent-glow); /* Crea el destello/resplandor */
}

/* --- RESPONSIVE --- */
@media (max-width: 992px) {
  .row, .row.reverse {
    flex-direction: column;
    gap: 40px;
    margin-bottom: 75px;
  }
  
  .image-box {
    width: 100%;
    max-width: 600px;
  }

  .onda-grupo {
    background: repeating-linear-gradient(
      0deg,
      transparent,
      transparent 5.5px,
      rgb(255, 255, 255) 500px,
      rgb(255, 255, 255) 500px
    );
  }
}

@media (prefers-reduced-motion: reduce) {
  .onda-superior, .onda-inferior, .luz-primaria, .luz-secundaria {
    animation: none !important;
  }
}
</style>