<template>
  <main class="main-container">
    <div class="diamond-grid-background" aria-hidden="true"></div>

    <section class="galeria">
      <br><br><br>
      <h2 class="titulo">Nuestros Trabajos</h2>

      <div class="tabs-categorias">
        <button 
          :class="['tab-link', { 'activo': categoria === 'vehiculos' }]" 
          @click="categoria = 'vehiculos'"
        >
          TRABAJOS REALIZADOS
        </button>
        <span class="divisor">|</span>
        <button 
          :class="['tab-link', { 'activo': categoria === 'equipacion' }]" 
          @click="categoria = 'equipacion'"
        >
          STOCK PERMANENTE/EQUIPAMIENTO MOVIL
        </button>
      </div>

      <Transition name="fade-slide" mode="out-in">
        <div class="grid" :key="categoria">
          <div
            v-for="(img, index) in imagenesFiltradas"
            :key="index"
            class="item"
            @click="abrir(img)"
          >
            <div class="image-wrapper">
              <picture>
                <source :srcset="makeSrcset(img, 'avif')" type="image/avif" sizes="(max-width: 640px) 100vw, 33vw" />
                <source :srcset="makeSrcset(img, 'webp')" type="image/webp" sizes="(max-width: 640px) 100vw, 33vw" />
                <img :src="img" alt="Trabajo Beta" loading="lazy" decoding="async" fetchpriority="low" />
              </picture>
            </div>
          </div>
        </div>
      </Transition>

      <Transition name="fade">
        <div v-if="imagenActiva" class="modal" @click.self="cerrar">
          <span class="cerrar" @click="cerrar">×</span>
          <img :src="imagenActiva" alt="Imagen ampliada" class="modal-img" />
        </div>
      </Transition>
    </section>
  </main>

  <footer class="footer">
      <div class="footer-row">
        <div class="footer-col">
          <h3>Beta Gráfica</h3>
          <p class="footer-highlight">Industria Gráfica Integral</p>
          <p>Calidad premium y precisión milimétrica en cada impresión desde 1997.</p>
        </div>
        <div class="footer-col">
          <h3 class="soc">Redes sociales</h3>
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
</template>

<script setup lang="ts">
defineOptions({ name: 'FotosView' })

import { ref, computed } from 'vue'

type Categoria = 'vehiculos' | 'equipacion'

const categoria = ref<Categoria>('vehiculos')

const galeriaFotos = {
  vehiculos: [
    '/imagenes/galeria 1.jpeg', '/imagenes/galeria 2.jpeg', '/imagenes/galeria 3.jpeg',
    '/imagenes/galeria 4.jpeg', '/imagenes/galeria 5.jpeg', '/imagenes/galeria 6.jpeg',
    '/imagenes/galeria 7.jpeg', '/imagenes/galeria 8.jpeg', '/imagenes/galeria 9.jpeg',
    '/imagenes/galeria 10.jpeg', '/imagenes/galeria 11.jpeg', '/imagenes/galeria 12.jpeg',
    '/imagenes/galeria 14.jpeg', '/imagenes/galeria 15.jpeg', '/imagenes/galeria 16 (1).jpeg',
    '/imagenes/galeria 17.jpeg', '/imagenes/galeria 18.jpeg', '/imagenes/pisos (2).jpeg',
  ],
  equipacion: [
    '/imagenes/galeria equipacopn.jpeg', '/imagenes/galeria equip2.jpeg',
    '/imagenes/galeria equipo 3.jpeg', '/imagenes/galeria equip 4.jpeg',
    '/imagenes/galeria 13.jpeg', '/imagenes/pisos (3).jpeg',
     '/imagenes/pisos (6).jpeg', '/imagenes/pisos (5).jpeg',
      '/imagenes/pisos (8).jpeg', '/imagenes/pisos (10).jpeg', 
      '/imagenes/pisos (11).jpeg',
  ]
}

const imagenesFiltradas = computed(() => {
  return galeriaFotos[categoria.value]
})

const imagenActiva = ref<string | null>(null)
function abrir(img: string) { imagenActiva.value = img }
function cerrar() { imagenActiva.value = null }

// Build srcset strings assuming optimized files exist in public/imagenes
function makeSrcset(imgPath: string, fmt: 'avif' | 'webp') {
  // imgPath e.g. '/imagenes/galeria 1.jpeg' -> base 'galeria 1'
  try {
    const base = imgPath.replace(/^\/imagenes\//, '').replace(/\.[^/.]+$/, '')
    const enc = encodeURIComponent(base)
    return [400,800,1200].map(function(s){ return '/' + 'imagenes' + '/' + enc + '-' + s + '.' + fmt + ' ' + s + 'w' }).join(', ')
  } catch (e) {
    return imgPath
  }
}
</script>

<style scoped>
.soc{
  margin-left: 235px;
}
.social-icons {
  display: flex;
  gap: 14px;
  margin-left: 220px;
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

/* 📌 CONTENEDOR GENERAL */
.main-container {
  background-color: #000000;
  min-height: 100vh;
  width: 100%;
  padding-top: 40px;
  overflow-x: hidden;
  position: relative;
}

/* 💠 EFECTO GRILLA DE DIAMANTES - MODIFICADO PARA MÁS BRILLO */
.diamond-grid-background {
  position: fixed;
  top: 0;
  left: 0;
  background-image: url('@/../public/imagenes/tr.jpg');
  background-size: cover;
  background-position: center;
  background-attachment: fixed;
  background-repeat: no-repeat;
  
  /* Esto asegura que ocupe toda la pantalla aunque el contenido sea corto */
  min-height: 100vh;
  width: 100%;
  
  /* Opcional: añade un filtro oscuro para que se lea mejor el texto */
  background-color: rgba(0, 0, 0, 0.6);
  background-blend-mode: darken;
}
.galeria { 
  max-width: 1200px; 
  margin: 0 auto; 
  padding: 40px 20px; 
  position: relative;
  z-index: 1; /* Asegura que el contenido quede por encima del fondo */
}

/* 🖋️ TEXTOS Y TITULOS */
.titulo { 
  font-size: 38px; 
  font-weight: 800;
  margin-bottom: 40px; 
  text-align: center; 
  color: #ffffff; 
  letter-spacing: -0.5px;
  background: linear-gradient(135deg, #ffffff 30%, #a3a3a3 100%);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
}

/* 🕹️ CONTROLES Y TABS */
.tabs-categorias {
  display: flex;
  justify-content: center;
  align-items: center;
  gap: 20px;
  margin-bottom: 45px;
}

.tab-link {
  background: none;
  border: none;
  font-size: 16px;
  font-weight: 700;
  color: #737373; /* Gris medio */
  cursor: pointer;
  transition: all 0.3s cubic-bezier(0.16, 1, 0.3, 1);
  letter-spacing: 1px;
  padding: 8px 16px;
  border-radius: 6px;
}

.tab-link:hover {
  color: #e5e5e5;
  background-color: rgba(255, 255, 255, 0.03);
}

.tab-link.activo {
  color: #ffffff;
  background-color: rgba(255, 255, 255, 0.08);
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.4), inset 0 1px 0 rgba(255, 255, 255, 0.1);
}

.divisor {
  color: rgba(255, 255, 255, 0.15);
  font-weight: 300;
}

/* 🖼️ GRID DE ELEMENTOS Y MARCOS DE FOTOS */
.grid { 
  display: grid; 
  grid-template-columns: repeat(3, 1fr); 
  gap: 30px; 
}

.item { 
  cursor: pointer; 
  overflow: hidden; 
  border-radius: 14px; 
  background-color: #111111; /* Marco oscuro */
  border: 1px solid rgba(255, 255, 255, 0.05);
  box-shadow: 0 10px 25px rgba(0, 0, 0, 0.6);
  transition: all 0.35s cubic-bezier(0.16, 1, 0.3, 1);
}

.image-wrapper {
  overflow: hidden;
  width: 100%;
  height: 100%;
}

.item img { 
  width: 100%; 
  aspect-ratio: 1 / 1; 
  object-fit: cover; 
  display: block; 
  transition: transform 0.5s cubic-bezier(0.16, 1, 0.3, 1);
}

/* Efectos flotantes interactivos de alta calidad */
.item:hover {
  transform: translateY(-6px);
  border-color: rgba(255, 255, 255, 0.15);
  box-shadow: 0 20px 35px rgba(0, 0, 0, 0.8);
}

.item:hover img {
  transform: scale(1.05);
}

/* ANIMACIONES DE TRANSICIÓN */
.fade-slide-enter-active, .fade-slide-leave-active { transition: all 0.4s cubic-bezier(0.16, 1, 0.3, 1); }
.fade-slide-enter-from { opacity: 0; transform: translateY(15px); }
.fade-slide-leave-to { opacity: 0; transform: translateY(-15px); }

/* VISUALIZADOR MODAL */
.modal { 
  position: fixed; 
  inset: 0; 
  background: rgba(0, 0, 0, 0.95); 
  backdrop-filter: blur(8px);
  display: flex; 
  justify-content: center; 
  align-items: center; 
  z-index: 2000; 
}

.modal-img { 
  max-width: 90%; 
  max-height: 85vh; 
  border-radius: 12px; 
  border: 1px solid rgba(255, 255, 255, 0.1);
  box-shadow: 0 25px 60px rgba(0, 0, 0, 1);
}

.cerrar { 
  position: absolute; 
  top: 30px; 
  right: 40px; 
  font-size: 50px; 
  color: #737373; 
  cursor: pointer; 
  transition: color 0.2s;
}
.cerrar:hover { color: #ffffff; }

/* RECTÁNGULO DE PIE DE PÁGINA */
footer { 
  background-color: #050505; 
  border-top: 1px solid rgba(255, 255, 255, 0.03);
  height: 1cm; 
  width: 100%; 
  position: relative;
  z-index: 2;
}

/* ===== RESPONSIVE OPTIMIZADO ===== */
@media only screen and (max-width: 768px) {
  .tabs-categorias {
    flex-direction: column;
    gap: 8px;
    background-color: rgba(255, 255, 255, 0.02);
    padding: 12px;
    border-radius: 10px;
    border: 1px solid rgba(255, 255, 255, 0.04);
  }
  .divisor { display: none; }
  .tab-link { font-size: 14px; text-align: center; width: 100%; }

  .grid {
    grid-template-columns: repeat(2, 1fr);
    gap: 15px;
  }
  
  .titulo { font-size: 28px; }
}
</style>