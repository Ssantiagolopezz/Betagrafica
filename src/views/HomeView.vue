<template>
  <div>
    <header :class="['header', { 'scrolled': isScrolled }]">
      <div class="container header-flex">
        <div class="logo">
          <img src="/imagenes/betalogo.png" alt="Logo Beta Gráfica" class="logo-img" />
          Beta <span>Gráfica</span>
        </div>
        <nav class="nav-menu">
          <ul>
            <li><RouterLink to="/">Inicio</RouterLink></li>
            <li><RouterLink to="/beta">Beta Gráfica</RouterLink></li>
            <li><RouterLink to="/vinyl">Vinyl</RouterLink></li>
            <li><RouterLink to="/plotear">PloteAR</RouterLink></li>
            <li><RouterLink to="/equipo">Equipo</RouterLink></li>
            <li><RouterLink to="/fotos">Trabajos</RouterLink></li>
            <li><RouterLink to="/clientes">Inicio Sesión</RouterLink></li>
            <li><RouterLink to="/ventas">Productos</RouterLink></li>
          </ul>
        </nav>
      </div>
    </header>

    <section id="inicio" class="pantalla hero fade-in">
      <video autoplay muted loop playsinline class="video-fondo">
        <source src="/imagenes/videobeta.mp4" type="video/mp4" />
      </video>
      <div class="hero-overlay"></div>
      <div class="hero-content">
        <picture>
          <source type="image/avif" :srcset="makeSrcsetName('betalogo','avif', [400,800])" sizes="120px" />
          <source type="image/webp" :srcset="makeSrcsetName('betalogo','webp', [400,800])" sizes="120px" />
          <img src="/imagenes/betalogo.png" alt="Logo Beta" class="hero-logo" loading="lazy" decoding="async" fetchpriority="low" />
        </picture>
        <h1 class="betainicio">INDUSTRIA GRAFICA</h1>
        <h3 class="hero-sub">Soluciones gráficas integrales para tu negocio</h3>
      </div>
    </section>
    
    <section id="sobre-nosotros" class="pantalla bloque-nosotros fade-in">
      <picture>
        <source type="image/avif" :srcset="makeSrcsetName('fondonosotros','avif')" sizes="100vw" />
        <source type="image/webp" :srcset="makeSrcsetName('fondonosotros','webp')" sizes="100vw" />
        <img src="/imagenes/fondonosotros.jpeg" alt="Fondo Nosotros" class="video-fondo" loading="lazy" decoding="async" fetchpriority="low" />
      </picture>
      <div class="hero-overlay-dark"></div>
      <div class="contenido">
        <h2>Sobre Nosotros</h2>
        <p class="texto-grande">Calidad premium y precisión milimétrica en cada impresión</p>
        <RouterLink to="/sobre-nosotros">
          <button class="btn-outline">Sobre Nosotros</button>
        </RouterLink>
      </div>
    </section>
    
    <section id="servicios" class="pantalla bloque-servicios fade-in">
      <picture>
        <source type="image/avif" :srcset="makeSrcsetName('fondoploteados','avif')" sizes="100vw" />
        <source type="image/webp" :srcset="makeSrcsetName('fondoploteados','webp')" sizes="100vw" />
        <img src="/imagenes/fondoploteados.jpeg" alt="Fondo Ploteados" class="video-fondo" loading="lazy" decoding="async" fetchpriority="low" />
      </picture>
      <div class="imagen-overlay"></div>
      <div class="contenido">
        <h2>Servicios</h2>
        <p class="texto-grande">Soluciones de ploteado, corte y montaje</p>
        <RouterLink to="/servicios">
          <button class="btn-outline">VER SERVICIOS</button>
        </RouterLink>
      </div>
    </section>

    <section id="contacto" class="pantalla bloque-imagen fade-in">
      <div class="imagen-overlay"></div>
      <div class="contenido">
        <div class="textocontacto">
          <h2>Galería de fotos</h2>
        </div>
        <p class="texto-grande">Un poco más de nuestro trabajo</p>
        <RouterLink to="/fotos">
          <button class="btn-outline">Ver Fotos</button>
        </RouterLink>
      </div>
    </section>

    <section id="Pisos" class="pantalla bloque-pisos fade-in">
      <div class="background-slider">
        <div class="slide">
          <picture>
            <source type="image/avif" :srcset="makeSrcsetName('pisos','avif')" sizes="100vw" />
            <source type="image/webp" :srcset="makeSrcsetName('pisos','webp')" sizes="100vw" />
            <img :src="makeImageSrc('pisos.jpeg')" alt="Pisos" style="width:100%;height:100%;object-fit:cover;display:block;" loading="lazy" decoding="async" fetchpriority="low" />
          </picture>
        </div>
        <div class="slide">
          <picture>
            <source type="image/avif" :srcset="makeSrcsetName('pisos 2','avif')" sizes="100vw" />
            <source type="image/webp" :srcset="makeSrcsetName('pisos 2','webp')" sizes="100vw" />
            <img :src="makeImageSrc('pisos 2.jpeg')" alt="Pisos" style="width:100%;height:100%;object-fit:cover;display:block;" loading="lazy" decoding="async" fetchpriority="low" />
          </picture>
        </div>
        <div class="slide">
          <picture>
            <source type="image/avif" :srcset="makeSrcsetName('pisos (9)','avif')" sizes="100vw" />
            <source type="image/webp" :srcset="makeSrcsetName('pisos (9)','webp')" sizes="100vw" />
            <img :src="makeImageSrc('pisos (9).jpeg')" alt="Pisos" style="width:100%;height:100%;object-fit:cover;display:block;" loading="lazy" decoding="async" fetchpriority="low" />
          </picture>
        </div>
        <div class="slide">
          <picture>
            <source type="image/avif" :srcset="makeSrcsetName('pisos (7)','avif')" sizes="100vw" />
            <source type="image/webp" :srcset="makeSrcsetName('pisos (7)','webp')" sizes="100vw" />
            <img :src="makeImageSrc('pisos (7).jpeg')" alt="Pisos" style="width:100%;height:100%;object-fit:cover;display:block;" loading="lazy" decoding="async" fetchpriority="low" />
          </picture>
        </div>
      </div>
      <div class="imagen-overlay"></div> 
      <div class="contenido">
        <h2>Pisos</h2>
        <p class="texto-grande">SOLUCIONES DURADERAS</p>
        <RouterLink to="/fotos">
          <button class="btn-outline">VER PRODUCTOS</button>
        </RouterLink>
      </div>
    </section>

    <footer>
      <div class="footer">
        <div class="footer-row">
          <div class="footer-col">
            <h3>DIRECCIÓN</h3>
            <p class="footer-highlight">Casa Central</p>
            <p><a href="https://maps.google.com" target="_blank">Venier 2305 - Parque Industrial</a></p>
            <p class="footer-highlight mt-15">Planta Industrial</p>
            <p>San Francisco<br>Córdoba, Argentina</p>
          </div> 
          
          <div class="footer-col">
            <h3>TELÉFONOS</h3>
            <p class="phone-number">+54 9 3564 65-2137</p>
            <h3 class="mt-25">EMAIL</h3>
            <p><a href="mailto:betagrafica60@gmail.com" class="email-link">betagrafica60@gmail.com</a></p>
          </div> 
          
          <div class="footer-col">
            <h3>DESTACADOS</h3>
            <ul class="footer-links">
              <li><a href="#inicio">Inicio</a></li>
              <li><a href="#sobre-nosotros">Sobre Nosotros</a></li>
              <li><a href="#servicios">Servicios</a></li>
              <li><a href="#contacto">Fotos</a></li>
            </ul>
          </div> 
          
          <div class="footer-col">
            <h3>SOCIALES</h3>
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
      </div>
    </footer>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted, onBeforeUnmount } from 'vue'

const isScrolled = ref(false)
let observer: IntersectionObserver

const handleScroll = () => {
    isScrolled.value = window.scrollY > 50
}

onMounted(() => {
    window.addEventListener('scroll', handleScroll, { passive: true })

    observer = new IntersectionObserver(
        entries => {
            entries.forEach(entry => {
                if (entry.isIntersecting) {
                    entry.target.classList.add('visible')
                }
            })
        },
        { threshold: 0.15, rootMargin: "0px 0px -40px 0px" }
    )

    document.querySelectorAll('.fade-in').forEach(el => observer.observe(el))
})

onBeforeUnmount(() => {
    window.removeEventListener('scroll', handleScroll)
    if (observer) observer.disconnect()
})

function makeSrcsetName(base: string, fmt: string, sizes: number[] = [400,800,1200]) {
  const enc = encodeURIComponent(base)
  return sizes.map(function(s){ return '/' + 'imagenes' + '/' + enc + '-' + s + '.' + fmt + ' ' + s + 'w' }).join(', ')
}

function makeImageSrc(fileName: string) {
  return '/' + 'imagenes' + '/' + encodeURIComponent(fileName)
}
</script>

<style>
/* ARQUITECTURA DE DISEÑO - ARQUETIPO DARK PREMIUM */
:root {
    --bg-primary: #09090b;
    --bg-surface: #141417;
    --accent: #ffffff;
    --accent-glow: rgba(255, 255, 255, 0.15);
    --text-main: #f4f4f5;
    --text-muted: #a1a1aa;
    --font-sans: 'Inter', system-ui, -apple-system, sans-serif;
    --transition-smooth: cubic-bezier(0.25, 1, 0.5, 1);
}

/* RESET */
html, body {
    margin: 0;
    padding: 0;
    background-color: var(--bg-primary);
    color: var(--text-main);
    scroll-behavior: smooth;
    font-family: var(--font-sans);
    -webkit-font-smoothing: antialiased;
    overflow-x: hidden;
}

/* SISTEMA DE CONTENEDORES */
.container {
    width: 100%;
    max-width: 1250px;
    margin: 0 auto;
    padding: 0 30px;
    box-sizing: border-box;
}

/* NAVBAR (GLASSMORPHISM EFFECT) */
.header {
    position: fixed;
    top: 0;
    left: 0;
    width: 100%;
    z-index: 100;
    padding: 24px 0;
    background-color: rgba(9, 9, 11, 0.35); 
    backdrop-filter: blur(4px);
    border-bottom: 1px solid rgba(255, 255, 255, 0.02);
    
    transform: translateZ(0);
    backface-visibility: hidden;
    
    transition: padding 0.4s var(--transition-smooth), background-color 0.4s var(--transition-smooth), backdrop-filter 0.4s var(--transition-smooth);
}

.header.scrolled {
    padding: 14px 0;
    background-color: rgba(9, 9, 11, 0.85);
    backdrop-filter: blur(16px);
    border-bottom: 1px solid rgba(255, 255, 255, 0.08);
}

.header-flex {
    display: flex;
    justify-content: space-between;
    align-items: center;
}

.logo {
    display: flex;
    align-items: center;
    gap: 12px; /* Distancia perfecta entre la imagen y el texto */
    font-size: 22px;
    font-weight: 900;
    letter-spacing: 2.5px;
    text-transform: uppercase;
    color: #ffffff;
}

/* Control milimétrico del tamaño del logo en la navbar */
.logo-img {
    height: 30px; /* Ajustado perfectamente a la escala del texto */
    width: auto;  /* Mantiene la proporción original para evitar deformación */
    object-fit: contain;
    display: block;
}

.logo span {
    font-weight: 300;
    color: #e4e4e7;
}

.nav-menu ul {
    display: flex;
    gap: 35px;
    list-style: none;
    margin: 0;
    padding: 0;
}

.nav-menu a {
    color: #d4d4d8; 
    text-decoration: none;
    font-size: 12.5px;
    font-weight: 700;
    letter-spacing: 2px;
    text-transform: uppercase;
    transition: color 0.3s var(--transition-smooth);
    position: relative;
    padding: 6px 0;
}

.nav-menu a::after {
    content: '';
    position: absolute;
    bottom: 0;
    left: 0;
    width: 100%;
    height: 1.5px;
    background-color: var(--accent);
    transform: scaleX(0);
    transform-origin: right;
    transition: transform 0.4s var(--transition-smooth);
}

.nav-menu a:hover {
    color: #ffffff;
}

.nav-menu a:hover::after {
    transform: scaleX(1);
    transform-origin: left;
}

/* ANIMACIONES DE ENTRADA (INTERSECTION OBSERVER) */
.pantalla {
    min-height: 100vh;
    box-sizing: border-box;
    display: flex;
    justify-content: center;
    align-items: center;
    position: relative;
    overflow: hidden;
}

.fade-in {
    opacity: 0;
    transform: translateY(40px);
    transition: opacity 1.2s var(--transition-smooth), transform 1.2s var(--transition-smooth);
    will-change: opacity, transform;
}

.fade-in.visible {
    opacity: 1;
    transform: translateY(0);
}

/* CAPAS DE IMAGEN Y VIDEO DE FONDO */
.video-fondo {
    position: absolute;
    inset: 0;
    width: 100%;
    height: 100%;
    object-fit: cover;
    z-index: -3;
}

.hero-overlay {
    position: absolute;
    inset: 0;
    background: linear-gradient(to bottom, rgba(9, 9, 11, 0.3) 0%, rgba(9, 9, 11, 0.9) 100%);
    z-index: -2;
}

.hero-overlay-dark {
    position: absolute;
    inset: 0;
    background: radial-gradient(circle, rgba(9, 9, 11, 0.6) 0%, rgba(9, 9, 11, 0.95) 100%);
    z-index: -2;
}

.imagen-overlay {
    position: absolute;
    inset: 0;
    background: linear-gradient(135deg, rgba(9, 9, 11, 0.92) 0%, rgba(20, 20, 23, 0.8) 100%);
    z-index: 1;
}

/* CONTENIDOS INTERNOS DEL HERO */
.hero-content {
    max-width: 850px;
    padding: 0 20px;
    z-index: 1;
    text-align: center;
}

.hero-logo {
    width: 250px;
    height: auto;
    margin: 0 auto 35px auto;
    display: block;
    filter: drop-shadow(0 15px 25px rgba(0, 0, 0, 0.6));
}

.betainicio {
    font-size: clamp(42px, 7.5vw, 84px);
    font-weight: 800;
    margin: 0 auto;
    letter-spacing: -2px;
    line-height: 1.05;
    background: linear-gradient(to bottom, #ffffff 50%, #ffffff 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}

.hero-sub {
    font-size: clamp(13px, 1.8vw, 16px);
    margin-top: 30px;
    letter-spacing: 5px;
    text-transform: uppercase;
    color: var(--text-muted);
}

/* SECCIONES COMPLEMENTARIAS */
.bloque-imagen {
    background-image: url('/imagenes/fondocontacto.jpeg');
    background-size: cover;
    background-position: center;
    background-attachment: fixed;
}

.bloque-nosotros {
    position: relative;
    background: #000;
}

.bloque-servicios {
  position: relative;
  background: #000;
}

.bloque-pisos {
    height: 650px;
    min-height: 65vh;
}

#Pisos .contenido {
    transform: translateX(-8.5%);
    transition: transform 0.45s var(--transition-smooth);
}

@media (max-width: 768px) {
    #Pisos .contenido {
        transform: translateX(0);
        padding: 0 20px;
    }
}

.background-slider {
    position: absolute;
    inset: 0;
    z-index: 0;
}

.slide {
    position: absolute;
    inset: 0;
    background-size: cover;
    background-position: center;
    opacity: 0;
    transform: scale(1.1);
    animation: slideAnimation 24s var(--transition-smooth) infinite;
    will-change: opacity, transform;
}

.slide:nth-child(1) { animation-delay: 0s; }
.slide:nth-child(2) { animation-delay: 6s; }
.slide:nth-child(3) { animation-delay: 12s; }
.slide:nth-child(4) { animation-delay: 18s; }

@keyframes slideAnimation {
    0% { opacity: 0; transform: scale(1.1); }
    6% { opacity: 1; }
    25% { opacity: 1; transform: scale(1.02); }
    31% { opacity: 0; transform: scale(0.98); }
    100% { opacity: 0; }
}

/* TIPOGRAFÍAS DE BLOQUES */
.contenido {
    position: relative;
    max-width: 800px;
    padding: 0 30px;
    z-index: 2;
}

h2 {
    font-size: 12px;
    font-weight: 700;
    letter-spacing: 6px;
    text-transform: uppercase;
    color: var(--text-muted);
    margin-bottom: 20px;
}

.texto-grande {
    font-size: clamp(30px, 4.5vw, 54px);
    font-weight: 800;
    line-height: 1.15;
    letter-spacing: -1px;
    margin: 0 0 40px 0;
}

/* BOTONES ARQUITECTÓNICOS */
button.btn-outline {
    background: transparent;
    color: var(--text-main);
    padding: 18px 48px;
    font-size: 12.5px;
    font-weight: 700;
    letter-spacing: 2.5px;
    text-transform: uppercase;
    border: 1px solid rgba(255, 255, 255, 0.2);
    cursor: pointer;
    position: relative;
    overflow: hidden;
    transition: color 0.4s var(--transition-smooth), border-color 0.4s var(--transition-smooth);
}

button.btn-outline::before {
    content: '';
    position: absolute;
    top: 0;
    left: 0;
    width: 100%;
    height: 100%;
    background-color: var(--accent);
    transform: translateY(100%);
    transition: transform 0.4s var(--transition-smooth);
    z-index: -1;
}

button.btn-outline:hover {
    color: var(--bg-primary);
    border-color: var(--accent);
}

button.btn-outline:hover::before {
    transform: translateY(0);
}

/* FOOTER */
.footer {
    background-color: var(--bg-surface);
    padding: 100px 30px;
    border-top: 1px solid rgba(255, 255, 255, 0.04);
}

.footer-row {
    display: flex;
    flex-wrap: wrap;
    gap: 60px;
    max-width: 1250px;
    margin: 0 auto;
}

.footer-col {
    flex: 1 1 240px;
}

.footer h3 {
    font-size: 11.5px;
    font-weight: 700;
    letter-spacing: 3px;
    color: var(--text-main);
    margin-top: 0;
    margin-bottom: 30px;
}

.footer p {
    font-size: 14px;
    line-height: 1.65;
    color: var(--text-muted);
    margin: 0 0 12px 0;
}

.footer-highlight {
    color: var(--text-main) !important;
    font-weight: 600;
}

.footer a {
    color: var(--text-muted);
    text-decoration: none;
    transition: color 0.3s ease;
}

.footer a:hover {
    color: var(--accent);
}

.footer-links {
    list-style: none;
    padding: 0;
    margin: 0;
}

.footer-links li {
    margin-bottom: 14px;
}

/* ÍCONOS DE REDES SOCIALES */
.social-icons {
    display: flex;
    gap: 16px;
}

.social-icons a {
    display: flex;
    align-items: center;
    justify-content: center;
    width: 44px;
    height: 44px;
    border-radius: 50%;
    background-color: rgba(255, 255, 255, 0.02);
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
    color: var(--bg-primary);
    background-color: var(--accent);
    border-color: var(--accent);
    transform: translateY(-5px);
    box-shadow: 0 10px 20px var(--accent-glow);
}

/* CLASES AUXILIARES */
.mt-15 { margin-top: 15px; }
.mt-25 { margin-top: 25px; }

/* MEDIA QUERIES (RESPONSIVE) */
@media (max-width: 992px) {
    .header {
        padding: 20px 0;
    }
    .nav-menu {
        display: none;
    }
    .footer-row {
        gap: 40px;
    }
    .pantalla {
        padding: 100px 0;
    }
}
</style>

```