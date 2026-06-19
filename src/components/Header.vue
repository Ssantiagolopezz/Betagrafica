<template>
  <header :class="['header', { scrolled: isScrolled }]">
    <div class="container header-flex">
      <RouterLink to="/" class="logo" aria-label="Ir a inicio">
        <img src="/imagenes/betalogo.png" alt="Logo Beta Gráfica" class="logo-img" />
        Beta <span>Gráfica</span>
      </RouterLink>
      <nav class="nav-menu">
        <ul :class="{ 'open': isMenuOpen }">
          <li><RouterLink to="/">Inicio</RouterLink></li>
          <li><RouterLink to="/beta">Beta Gráfica</RouterLink></li>
          <li><RouterLink to="/vinyl">Vinyl</RouterLink></li>
          <li><RouterLink to="/plotear">PloteAR</RouterLink></li>
          <li><RouterLink to="/equipo">Equipo</RouterLink></li>
          <li><RouterLink to="/fotos">Trabajos</RouterLink></li>
          <li><RouterLink to="/clientes">Inicio Sesión</RouterLink></li>
          <li><RouterLink to="/ventas">Productos</RouterLink></li>
        </ul>
        <button class="mobile-toggle" :class="{ 'active': isMenuOpen }" @click="toggleMenu" aria-label="Toggle menu">
          <span></span>
          <span></span>
          <span></span>
        </button>
      </nav>
    </div>
  </header>
</template>

<script setup lang="ts">
import { ref, onMounted, onBeforeUnmount } from 'vue'

const isScrolled = ref(false)
const isMenuOpen = ref(false)

const handleScroll = () => {
  isScrolled.value = window.scrollY > 60
}

function toggleMenu() {
  isMenuOpen.value = !isMenuOpen.value
}

onMounted(() => {
  window.addEventListener('scroll', handleScroll)
})

onBeforeUnmount(() => {
  window.removeEventListener('scroll', handleScroll)
})
</script>

<style scoped>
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
    
    /* TRUCO ANTI-DUPLICADO: Fuerza al navegador a renderizar 
       la navbar en su propia capa independiente */
    transform: translateZ(0);
    backface-visibility: hidden;
    
    transition: padding 0.4s var(--transition-smooth), background-color 0.4s var(--transition-smooth), backdrop-filter 0.4s var(--transition-smooth);
}

.header.scrolled {
    padding: 14px 0;
    background-color: rgba(9, 9, 11, 0.85); /* Un poco más sólido al bajar */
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
    gap: 12px; /* Distancia óptima entre imagen y texto */
    font-size: 22px;
    font-weight: 900;
    letter-spacing: 2.5px;
    text-transform: uppercase;
    color: #ffffff; /* Aseguramos blanco puro */
  text-decoration: none; /* evita subrayado por ser un enlace */
}

/* Control estricto del tamaño para integrarse con la tipografía */
.logo-img {
    height: 30px; /* Ajuste milimétrico a la escala de la barra */
    width: auto;  /* Evita que se estire o pierda proporciones */
    object-fit: contain;
    display: block;
}

.logo span {
    font-weight: 300;
    color: #e4e4e7; /* Gris claro de identificación rápida */
}

/* Asegura que el enlace del logo no muestre subrayado en ningún estado */
.logo:link,
.logo:visited,
.logo:hover,
.logo:active,
.logo:focus {
  text-decoration: none;
  color: inherit;
}

.logo::after { display: none; }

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
    font-weight: 700; /* Legibilidad en entornos oscuros */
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

/* Evitamos parpadeos de la línea inferior */
.nav-menu a:hover::after {
    transform: scaleX(1);
    transform-origin: left;
}

/* BOTÓN MENÚ MÓVIL (Hamburguesa minimalista) */
.mobile-toggle {
  display: none;
  background: transparent;
  border: 0;
  cursor: pointer;
  position: relative;
  z-index: 110;
  width: 24px;
  height: 18px;
  padding: 0;
}

.mobile-toggle span {
  display: block;
  width: 100%;
  height: 1.5px;
  background: var(--text-main);
  position: absolute;
  transition: transform 0.3s var(--transition-smooth), opacity 0.3s var(--transition-smooth), top 0.3s var(--transition-smooth);
}

.mobile-toggle span:nth-child(1) { top: 0px; }
.mobile-toggle span:nth-child(2) { top: 8px; }
.mobile-toggle span:nth-child(3) { top: 16px; }

/* Animación a cruz al abrir el menú */
.mobile-toggle.active span:nth-child(1) { top: 8px; transform: rotate(45deg); }
.mobile-toggle.active span:nth-child(2) { opacity: 0; }
.mobile-toggle.active span:nth-child(3) { top: 8px; transform: rotate(-45deg); }

/* RESPONSIVE (MEDIA QUERY PREPARADA PARA MÓVILES) */
@media (max-width: 992px) {
  .header {
    padding: 20px 0;
  }
  
  .header.scrolled {
    padding: 14px 0;
  }

  .mobile-toggle {
    display: block;
  }

  .nav-menu ul {
    display: flex;
    position: fixed;
    top: 0;
    right: 0;
    width: 280px;
    height: 100vh;
    background: rgba(20, 20, 23, 0.98); /* var(--bg-surface) con opacidad */
    backdrop-filter: blur(20px);
    border-left: 1px solid rgba(255, 255, 255, 0.04);
    padding: 100px 40px;
    flex-direction: column;
    gap: 30px;
    transform: translateX(100%);
    transition: transform 0.4s var(--transition-smooth);
    z-index: 105;
  }

  .nav-menu ul.open {
    transform: translateX(0);
  }
}
</style>

```