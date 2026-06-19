<template>
  <div class="services-view-container">
    
    <div class="services-page">
      <section class="about" id="about">
        <div class="container">
          <h2 class="heading"><span>Nuestros</span> Servicios...</h2>

          <div class="row fade-in">
            <div class="content">
              <p>Hoy nos encargamos de la identificación gráfica de vehículos de sanidad y seguridad de todo el país. Desde patrulleros hasta ambulancias, trabajamos con provincias como Córdoba, Salta, Jujuy, Santa Fe, Buenos Aires, Mendoza y más, incluyendo fuerzas como Policía Federal y Gendarmería Nacional.</p>
              <p>Una licitación para 700 vehículos de la Provincia de Córdoba marcó un antes y un después en nuestra historia. Con una estructura mínima, asumimos el desafío, y eso nos motivó a ir por más.</p>
              <p>En 2003 participamos en proyectos clave como los del Ministerio de Salud de la Nación. Desde entonces, nuestros trabajos parten de San Francisco y recorren todo el país y Latinoamérica.</p>
              <p><em>“Gracias a nuestra experiencia, optimizamos el tiempo de trabajo: contamos con una línea de montaje especial y un promedio de ploteado de 20 minutos por unidad, logrando hasta 36 vehículos diarios.”</em></p>
            </div>
            
            <div class="image image-right">
              <img src="/imagenes/ploteado.vehicular.jpg" alt="Producto Destacado" />
            </div>
          </div>
        </div>
      </section>
    </div>

    <footer class="footer">
      <div class="footer-row">
        <div class="footer-col">
          <h3>Beta Gráfica</h3>
          <p class="footer-highlight">Industria Gráfica Integral</p>
          <p>Calidad premium y precisión milimétrica en cada impresión desde 1997.</p>
        </div>
        <div class="footer-col">
          <h3>Redes sociales</h3>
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

<style scoped>
/* 🎯 NUEVA CLASE: Aplica el fondo de forma exclusiva a este componente sin tocar el body global */
.services-view-container {
  display: flex;
  flex-direction: column;
  min-height: 100vh;
  background-image: url('/imagenes/fondoservicios.jpg'); /* Tu imagen de fondo */
  background-size: cover;
  background-position: center;
  background-attachment: fixed;
  background-color: #0d0d0d; /* Respaldo por si tarda en cargar */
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
  color: var(--bg-primary);
  background-color: var(--accent);
  border-color: var(--accent);
  transform: translate3d(0, -4px, 0);
  box-shadow: 0 10px 20px var(--accent-glow);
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

.services-page {
  padding-top: 30px;
}

.container {
  max-width: 1200px;
  margin: 0 auto;
  padding: 0 20px;
  box-sizing: border-box;
}

/* Caja de contenido optimizada para resaltar sobre el fondo oscuro */
.about {
  background-color: rgba(30, 30, 30, 0.75); /* Oscuro con transparencia */
  backdrop-filter: blur(8px);               /* Efecto esmerilado elegante */
  box-shadow: 0 10px 30px rgba(0, 0, 0, 0.5);
  margin: 40px 0;
  padding: 50px 24px;
  text-align: left;
  border-radius: 16px;
  border: 1px solid rgba(255, 255, 255, 0.06);
}

.heading {
  color: #ffffff; /* Letras blancas para excelente contraste */
  font-size: 36px;
  margin-bottom: 25px;
}

.heading span {
  color: #007d44; /* Tu verde institucional */
}

.row {
  display: flex;
  justify-content: space-between;
  align-items: flex-start;
  flex-wrap: wrap;
  margin-bottom: 40px;
}

.fade-in {
  animation: fadeIn ease 1.2s forwards;
}

@keyframes fadeIn {
  0% { opacity: 0; transform: translateY(10px); }
  100% { opacity: 1; transform: translateY(0); }
}

.image-right {
  flex: 1 1 300px;
  max-width: 400px;
  margin-left: 40px;
  margin-top: 30px;
}

.image-right img {
  width: 100%;
  border-radius: 10px;
  box-shadow: 0 4px 8px rgba(0, 0, 0, 0.1);
}

.image, .image-right {
  flex: 1;
}

.image img, .image-right img {
  width: 300px;
  border-radius: 12px;
  box-shadow: 0 8px 24px rgba(0, 0, 0, 0.3);
}

.content {
  flex: 2 1 600px;
  width: 100%;
  max-width: 800px;
  font-size: 19px;
  color: #e0e0e0; /* Texto claro legible */
}

p {
  margin-bottom: 15px;
  line-height: 1.6;
}

.video {
  text-align: center;
  padding: 90px 20px;
}

.video video {
  max-width: 100%;
  border-radius: 12px;
  box-shadow: 0 8px 24px rgba(0, 0, 0, 0.2);
}

h3 {
  color: #007d44;
}

.btn {
  display: inline-block;
  padding: 10px 20px;
  background-color: #007d44;
  color: #fff;
  text-decoration: none;
  border-radius: 5px;
  transition: background-color 0.3s ease-in-out;
}

.btn:hover {
  background-color: #005c2e;
}

footer {
  padding: 10px;
  text-align: center;
  color: #fff;
  position: relative;
  width: 100%;
  background-color: #373737;
  height: 1cm;
  z-index: 3;
}

.social-icons {
  display: flex;
  justify-content: center;
  margin-bottom: 20px;
}

.social-icons a {
  margin: 0 10px;
}

.social-icons img {
  width: 25px;
  height: auto;
}

.product-list {
  columns: 2;
  column-gap: 40px;
  list-style: none;
  padding-left: 0;
}

.product-list li {
  margin-bottom: 10px;
}

@media only screen and (max-width: 768px) {
  .row {
    flex-direction: column;
  }
  .image-right {
    margin-left: 0;
    max-width: 100%;
  }
  .image {
    margin-top: 20px;
    text-align: center;
  }
  .image img {
    max-width: 100%;
    width: auto;
  }
}
</style>