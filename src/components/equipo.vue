<template>
  <section class="pantalla bloque-equipo" id="equipo">
    <div class="canvas-vectorial" aria-hidden="true">
      <div class="vector-node mesh-glow-equipo"></div>
      <div class="vector-node mesh-ring-equipo"></div>
    </div>

    <div class="container content-wrapper">
      <h2 class="section-tag">Detrás de la Marca</h2>
      <h3 class="texto-grande">¡Nuestro Equipo!</h3>

      <div class="team-grid">
        <div
          v-for="(miembro, index) in equipo"
          :key="miembro.nombre"
          class="team-card fade-in visible"
          :class="`item-${index}`"
        >
          <div class="image-wrapper">
            <div class="card-overlay"></div>
            <picture>
              <source
                type="image/avif"
                :srcset="`${'/imagenes/' + miembro.imagenName}-400.avif 400w, ${'/imagenes/' + miembro.imagenName}-800.avif 800w, ${'/imagenes/' + miembro.imagenName}-1200.avif 1200w`"
                sizes="(max-width: 640px) 100vw, (max-width: 1024px) 50vw, 33vw"
              />
              <source
                type="image/webp"
                :srcset="`${'/imagenes/' + miembro.imagenName}-400.webp 400w, ${'/imagenes/' + miembro.imagenName}-800.webp 800w, ${'/imagenes/' + miembro.imagenName}-1200.webp 1200w`"
                sizes="(max-width: 640px) 100vw, (max-width: 1024px) 50vw, 33vw"
              />
              <img :src="miembro.imagen" :alt="miembro.nombre" loading="lazy" decoding="async" fetchpriority="low" />
            </picture>
            
            <div class="role-reveal">
              <p class="role-desc">{{ miembro.rol }}</p>
            </div>
          </div>

          <div class="card-info">
            <h2>{{ miembro.nombre }}</h2>
            
            <h4 v-if="miembro.esSuCumple" class="birthday-tag">
              🎉 ¡Hoy es su cumpleaños! 🎉
            </h4>
            
            <div class="meta-info">
              <span>{{ miembro.edad }} años</span>
              <span class="separator">•</span>
              <span>{{ miembro.localidad }}</span>
            </div>
          </div>
        </div>
      </div>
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
        <h3>Redes Sociales</h3>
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

<script setup>
import { computed } from 'vue'
import pipi from '/imagenes/pipi.jpeg'
import pao from '/imagenes/pao.jpg'
import german from '/imagenes/german.jpg'
import caro from '/imagenes/caro.jpg'
import nahuel from '/imagenes/nahuel.jpg'
import guille from '/imagenes/guille.jpeg'

// Funciones internas de procesamiento de fechas
function esCumpleañosHoy(fechaNacimiento) {
  const hoy = new Date()
  const [anio, mes, dia] = fechaNacimiento.split('-').map(Number)
  return hoy.getDate() === dia && (hoy.getMonth() + 1) === mes
}

function calcularEdad(fechaNacimiento) {
  const hoy = new Date()
  const [anio, mes, dia] = fechaNacimiento.split('-').map(Number)
  const cumpleEsteAño = new Date(hoy.getFullYear(), mes - 1, dia)

  let edad = hoy.getFullYear() - anio
  if (hoy < cumpleEsteAño) edad--
  return edad
}

// Origen de datos estático
const datosEquipo = [
  {
    nombre: 'Fernando Magnano',
    nacimiento: '1978-07-26',
    localidad: 'San Francisco, Cba',
    rol: 'CEO & Fundador. Liderazgo estratégico y desarrollo de marcas corporativas.',
    imagen: pipi,
    imagenName: 'pipi'
  },
  {
    nombre: 'Paola Brekes',
    nacimiento: '1978-04-28',
    localidad: 'San Francisco, Cba',
    rol: 'Diseñadora gráfica, encargada de corte, producción y control de calidad final.',
    imagen: pao,
    imagenName: 'pao'
  },
  {
    nombre: 'German Bitschin',
    nacimiento: '1976-07-20',
    localidad: 'San Francisco, Cba',
    rol: 'Representante en Córdoba; Especialista en ploteo vehicular de alta complejidad, cartelería y rotulaciones.',
    imagen: german,
    imagenName: 'german'
  },
  {
    nombre: 'Carolina Pacheco',
    nacimiento: '1992-06-16',
    localidad: 'San Francisco, Cba',
    rol: 'Atención exclusiva al público, relevamiento técnico de datos y coordinación de producción.',
    imagen: caro,
    imagenName: 'caro'
  },
  {
    nombre: 'Nahuel Schneider',
    nacimiento: '1997-11-27',
    localidad: 'Córdoba',
    rol: 'Asistente técnico permanente en Córdoba, encargado de montajes y rotulaciones arquitectónicas.',
    imagen: nahuel,
    imagenName: 'nahuel'
  },
  {
    nombre: 'Guillermo Galvano',
    nacimiento: '1981-09-08',
    localidad: 'San Francisco, Cba',
    rol: 'Especialista senior en ploteo vehicular, estructuras de cartelería e instalaciones industriales.',
    imagen: guille,
    imagenName: 'guille'
  }
]

// Propiedad computada reactiva (Usando funciones tradicionales para evitar fallos de compilación)
const equipo = computed(function() {
  return datosEquipo.map(function(miembro) {
    return {
      nombre: miembro.nombre,
      nacimiento: miembro.nacimiento,
      localidad: miembro.localidad,
      rol: miembro.rol,
      // Use public path derived from imagenName so picture sources and fallback match
      imagen: `/imagenes/${miembro.imagenName}${pathExt(miembro.imagen)}`,
      imagenName: miembro.imagenName,
      edad: calcularEdad(miembro.nacimiento),
      esSuCumple: esCumpleañosHoy(miembro.nacimiento)
    }
  })
})

// Helper to preserve original extension from imported image path
function pathExt(importValue) {
  try {
    const s = String(importValue)
    const m = s.match(/\.(jpe?g|png|gif|webp|jpeg)$/i)
    return m ? `.${m[1]}` : '.jpg'
  } catch (e) {
    return '.jpg'
  }
}
</script>

<style scoped>
/* COHESIÓN ESTÉTICA DARK PREMIUM */
.bloque-equipo {
  --canvas-dark: #09090b;
  --accent-gray: #94a3b8; 
  --accent-glow-gray: rgba(148, 163, 184, 0.15);
  
  position: relative;
  background-color: var(--canvas-dark);
  padding: clamp(80px, 10vw, 160px) 0 40px 0;
  display: flex;
  align-items: center;
  justify-content: center;
  overflow: hidden;
}

/* CANVAS VECTORIAL INTERNO */
.canvas-vectorial {
  position: absolute;
  inset: 0;
  width: 100%;
  height: 100%;
  z-index: 0;
  pointer-events: none;
  background: radial-gradient(circle at 50% 50%, #111115 0%, var(--canvas-dark) 100%);
}

.vector-node {
  position: absolute;
  border-radius: 50%;
  box-sizing: border-box;
  transform: translate3d(0, 0, 0);
  /* Removed heavy blend modes and limited will-change to transform only */
  will-change: transform;
}

.mesh-glow-equipo {
  /* Reduced size and blur to lower paint cost */
  width: 36vw;
  height: 36vw;
  bottom: -6vw;
  left: -6vw;
  background: radial-gradient(circle at center, rgba(255, 255, 255, 0.02) 0%, transparent 65%);
  filter: blur(18px);
}

.mesh-ring-equipo {
  /* Reduce ring thickness and size to avoid large repaints */
  width: 40vw;
  height: 40vw;
  top: -12vw;
  right: -8vw;
  border: 3vw solid transparent;
  border-left: 3vw solid rgba(255, 255, 255, 0.035);
  transform: rotate(-30deg);
}

/* CONTENEDORES GENERALES */
.content-wrapper {
  position: relative;
  z-index: 1;
  width: 100%;
}

.section-tag {
  font-size: 11px;
  font-weight: 700;
  letter-spacing: 6px;
  text-transform: uppercase;
  color: var(--text-muted, #a1a1aa);
  margin-bottom: 16px;
  text-align: center;
}

.texto-grande {
  font-size: clamp(32px, 4vw, 54px);
  font-weight: 800;
  line-height: 1.1;
  letter-spacing: -0.03em;
  margin: 0 0 60px 0;
  text-align: center;
  background: linear-gradient(to bottom, #ffffff 60%, #a1a1aa 100%);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
}

/* GRID DE TARJETAS SIMÉTRICO */
.team-grid {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 30px;
  max-width: 1250px;
  margin: 0 auto;
  padding: 0 30px;
}

/* ESTRUCTURA DE TARJETAS */
.team-card {
  position: relative;
  background: rgba(20, 20, 23, 0.4);
  /* Lighter backdrop blur and smaller shadows for performance */
  backdrop-filter: blur(6px);
  -webkit-backdrop-filter: blur(6px);
  border: 1px solid rgba(255, 255, 255, 0.03);
  border-radius: 8px;
  overflow: hidden;
  box-shadow: 0 8px 20px rgba(0, 0, 0, 0.35);
  transition: transform 0.4s cubic-bezier(0.25, 1, 0.5, 1), border-color 0.4s cubic-bezier(0.25, 1, 0.5, 1), box-shadow 0.4s cubic-bezier(0.25, 1, 0.5, 1);
  transform: translateZ(0);
  backface-visibility: hidden;
}

.team-card:hover {
  transform: translate3d(0, -6px, 0);
  border-color: rgba(255, 255, 255, 0.09);
  /* remove expensive light glow and reduce shadow */
  box-shadow: 0 12px 28px rgba(0, 0, 0, 0.45);
}

.image-wrapper {
  position: relative;
  width: 100%;
  aspect-ratio: 4 / 4.5;
  overflow: hidden;
}

.image-wrapper img {
  width: 100%;
  height: 100%;
  object-fit: cover;
  transition: transform 0.8s cubic-bezier(0.25, 1, 0.5, 1);
}

.team-card:hover .image-wrapper img {
  transform: scale(1.05);
}

.card-overlay {
  position: absolute;
  inset: 0;
  background: linear-gradient(to bottom, transparent 40%, rgba(9, 9, 11, 0.85) 100%);
  z-index: 1;
  pointer-events: none;
}

/* DESPLIEGUE DEL ROL (HOVER) */
.role-reveal {
  position: absolute;
  inset: 0;
  background: rgba(9, 9, 11, 0.9);
  /* Reduced blur for reveal overlay */
  backdrop-filter: blur(3px);
  -webkit-backdrop-filter: blur(3px);
  display: flex;
  align-items: center;
  justify-content: center;
  padding: 30px;
  opacity: 0;
  z-index: 2;
  transition: opacity 0.4s cubic-bezier(0.25, 1, 0.5, 1);
}

.team-card:hover .role-reveal {
  opacity: 1;
}

.role-desc {
  color: #e4e4e7;
  font-size: 14px;
  line-height: 1.6;
  text-align: center;
  margin: 0;
  transform: translateY(15px);
  transition: transform 0.4s cubic-bezier(0.25, 1, 0.5, 1);
}

.team-card:hover .role-desc {
  transform: translateY(0);
}

/* DETALLES INFORMATIVOS */
.card-info {
  padding: 24px;
  text-align: center;
  background: rgba(15, 15, 18, 0.6);
  border-top: 1px solid rgba(255, 255, 255, 0.02);
}

.card-info h2 {
  font-size: 19px;
  font-weight: 700;
  letter-spacing: -0.02em;
  color: #ffffff;
  margin: 0 0 8px 0;
}

.meta-info {
  display: flex;
  justify-content: center;
  align-items: center;
  gap: 8px;
  font-size: 13px;
  color: #a1a1aa;
}

.separator {
  color: rgba(255, 255, 255, 0.15);
}

.birthday-tag {
  display: inline-block;
  font-size: 12px;
  font-weight: 600;
  background: rgba(255, 235, 59, 0.1);
  color: #ffeb3b;
  padding: 4px 12px;
  border-radius: 20px;
  margin-bottom: 10px;
  border: 1px solid rgba(255, 235, 59, 0.2);
}

/* REDES SOCIALES INTERNAS DE LA TARJETA */
.card-socials {
  display: flex;
  justify-content: center;
  gap: 12px;
  margin-top: 20px;
  padding-top: 16px;
  border-top: 1px solid rgba(255, 255, 255, 0.04);
}

.card-socials a {
  display: flex;
  align-items: center;
  justify-content: center;
  width: 36px;
  height: 36px;
  border-radius: 50%;
  background-color: rgba(255, 255, 255, 0.01);
  border: 1px solid rgba(255, 255, 255, 0.05);
  color: #71717a;
  transition: all 0.3s cubic-bezier(0.25, 1, 0.5, 1);
}

.card-socials a:hover {
  color: #09090b;
  background-color: var(--accent-gray);
  border-color: var(--accent-gray);
  transform: translate3d(0, -3px, 0);
  box-shadow: 0 8px 16px rgba(148, 163, 184, 0.25);
}

/* FOOTER */
.footer {
  position: relative;
  z-index: 2;
  background-color: #141417;
  padding: clamp(60px, 8vw, 100px) 0;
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
  color: #ffffff;
  margin-top: 0;
  margin-bottom: 25px;
  text-transform: uppercase;
}

.footer p {
  font-size: 14px;
  line-height: 1.65;
  color: #a1a1aa;
  margin: 0 0 12px 0;
}

.footer-highlight {
  color: #ffffff !important;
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
  width: 42px;
  height: 42px;
  border-radius: 50%;
  background-color: rgba(255, 255, 255, 0.01);
  border: 1px solid rgba(255, 255, 255, 0.06);
  color: #a1a1aa;
  transition: all 0.4s cubic-bezier(0.25, 1, 0.5, 1);
}

.social-icons a:hover {
  color: #09090b;
  background-color: #94a3b8;
  border-color: #94a3b8;
  transform: translate3d(0, -4px, 0);
  box-shadow: 0 10px 20px rgba(148, 163, 184, 0.4);
}

.svg-icon {
  width: 16px;
  height: 16px;
  fill: currentColor;
  transition: fill 0.4s cubic-bezier(0.25, 1, 0.5, 1);
}

/* RESPONSIVE FLUIDO INTEGRADO */
@media (max-width: 1024px) {
  .team-grid {
    grid-template-columns: repeat(2, 1fr);
    gap: 24px;
  }
}

@media (max-width: 640px) {
  .team-grid {
    grid-template-columns: 1fr;
    gap: 20px;
    padding: 0 20px;
  }
  .image-wrapper {
    aspect-ratio: 4 / 4.2;
  }
  .footer-row {
    gap: 40px;
  }
}
</style>

```