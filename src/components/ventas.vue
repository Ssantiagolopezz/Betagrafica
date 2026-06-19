<template>
  <Header />

  <div class="ventas-container" :class="{ 'cart-is-open': isCartOpen && !isAdmin }">

    <div v-if="loading" class="loading-state">
      <div class="spinner"></div>
      <p>Cargando panel...</p>
    </div>

    <div v-else-if="isAdmin" class="admin-panel">

      <div class="panel-header">
        <h2>Panel de Administración</h2>
        <p class="subtitle">Monitoreo global de pedidos, clientes y catálogo</p>
      </div>

      <section class="admin-section">
        <h3>Pedidos Recientes</h3>
        <div class="table-container">
          <table class="pro-table">
            <thead>
              <tr>
                <th>Cliente</th>
                <th>Producto</th>
                <th>Estado / Prioridad</th>
              </tr>
            </thead>
            <tbody>
              <tr v-for="p in pedidos" :key="p.id">
                <td class="font-medium">{{ p.nombre }}</td>
                <td>{{ p.pedido }}</td>
                <td>
                  <span class="status-badge" :class="getBadgeClass(p.estado)">
                    {{ p.estado || 'Pendiente' }}
                  </span>
                </td>
              </tr>
              <tr v-if="pedidos.length === 0">
                <td colspan="3" class="text-center muted">No hay pedidos registrados.</td>
              </tr>
            </tbody>
          </table>
        </div>
      </section>

      <div class="admin-grid-two-cols">
        <section class="admin-section">
          <h3>Clientes Registrados</h3>
          <div class="customers-grid">
            <div v-for="c in clientes" :key="c.id" class="customer-card">
              <div class="customer-avatar">
                {{ (c.nombre || '?').charAt(0).toUpperCase() }}
              </div>
              <div class="customer-info">
                <h4>{{ c.nombre }}</h4>
                <p>{{ c.email }}</p>
              </div>
            </div>
            <p v-if="clientes.length === 0" class="muted">No hay clientes aún.</p>
          </div>
        </section>

        <section class="admin-section">
          <h3>Inventario y Precios</h3>
          <div class="admin-products-list">
            <div v-for="p in productos" :key="p.id" class="admin-product-row">
              <input v-model="p.nombre" type="text" class="pro-input inline" />
              <div class="price-input-wrapper">
                <span>$</span>
                <input v-model.number="p.precio" type="number" class="pro-input inline price" />
              </div>
              <button @click="updateProduct(p)" class="btn btn-sm btn-save">Guardar</button>
            </div>
          </div>
        </section>
      </div>
    </div>

    <div v-else class="shop-panel">

      <div class="panel-header shop-layout-header">
        <div>
          <h2>Catálogo de Productos</h2>
          <p class="subtitle">Selecciona los artículos para generar tu orden de inmediato</p>
        </div>
        
        <div class="cart-status-indicator" @click="isCartOpen = !isCartOpen" :class="{ 'has-items': cart.length > 0 }">
          <span class="cart-icon">🛒</span>
          <span class="cart-badge-count" v-if="cart.length > 0">{{ cart.length }}</span>
        </div>
      </div>

      <div class="products-grid">
        <div v-for="p in productos" :key="p.id" class="product-card">
          
          <div class="product-image-wrapper">
            <img 
              :src="p.imagen" 
              :alt="p.nombre" 
              class="product-image"
              loading="lazy"
            />
            <div class="product-tag-overlay" v-if="p.precio > 50000">Premium</div>
          </div>

          <div class="product-body">
            <div class="product-info">
              <h3>{{ p.nombre }}</h3>
              <p class="product-description">{{ p.descripcion || 'Dispositivo de alta calidad con garantía oficial.' }}</p>
              <p class="price">${{ p.precio.toLocaleString() }}</p>
            </div>

            <div class="product-actions">
              <div class="quantity-selector">
                <button @click="decrease(p)" class="qty-btn" aria-label="Disminuir">-</button>
                <span class="qty-number">{{ p.qty || 1 }}</span>
                <button @click="increase(p)" class="qty-btn" aria-label="Aumentar">+</button>
              </div>

              <div class="action-buttons-group">
                <button @click="addToCart(p)" class="btn btn-secondary btn-add" title="Añadir al Carrito">
                  <span>Añadir 🛒</span>
                </button>
                <button @click="buyNow(p)" class="btn primary btn-buy-now">
                  Comprar Ya
                </button>
              </div>
            </div>
          </div>

        </div>
      </div>

      <transition name="slide-panel">
        <div v-if="isCartOpen" id="main-shop-cart" class="side-cart-panel">
          <div class="cart-header-wrapper">
            <div class="cart-title">🛒 Mi Carrito ({{ cart.length }})</div>
            <div class="cart-header-actions">
              <button @click="clearCart" class="btn-clear-cart" v-if="cart.length > 0">Vaciar Todo</button>
              <button @click="isCartOpen = false" class="btn-close-cart" title="Cerrar">✕</button>
            </div>
          </div>

          <div v-if="cart.length === 0" class="cart-empty-state">
            <p>Tu carrito está vacío</p>
          </div>

          <template v-else>
            <div class="cart-items-list">
              <div v-for="c in cart" :key="c.id" class="cart-item-row-advanced">
                <div class="cart-item-details">
                  <span class="cart-item-name">{{ c.nombre }}</span>
                  <div class="cart-item-meta">
                    <span class="cart-item-qty">Cant: <strong>{{ c.qty }}</strong></span>
                    <span class="cart-item-price">${{ (c.precio * c.qty).toLocaleString() }}</span>
                  </div>
                </div>
                
                <div class="cart-item-actions">
                  <button @click="removeOneFromCart(c.id)" class="btn-action-cart min" title="Eliminar 1 unidad">-1</button>
                  <button @click="removeFromCartCompletely(c.id)" class="btn-action-cart del" title="Eliminar producto completo">🗑️</button>
                </div>
              </div>
            </div>

            <div class="cart-footer">
              <div class="total-row">
                <span>Total Estimado:</span>
                <span class="total-amount">${{ total.toLocaleString() }}</span>
              </div>
              <button @click="executeCheckout" class="btn primary btn-block btn-checkout-execute">
                Confirmar Orden de Compra
              </button>
            </div>
          </template>
        </div>
      </transition>

    </div>
  </div>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import Header from '@/components/Header.vue'

const router = useRouter()
const API = 'http://localhost:5000/api'

const user = ref({})
const productos = ref([])
const pedidos = ref([])
const clientes = ref([])
const cart = ref([])
const loading = ref(true)

// Control de visibilidad del carrito de compras
const isCartOpen = ref(false)

const isAdmin = computed(() => {
  return (user.value?.role || '').trim().toLowerCase() === 'admin'
})

const total = computed(() =>
  cart.value.reduce((t, i) => t + i.precio * i.qty, 0)
)

const imagenesBackup = [
  'https://images.unsplash.com/photo-1505740420928-5e560c06d30e?w=500&q=80',
  'https://images.unsplash.com/photo-1523275335684-37898b6baf30?w=500&q=80',
  'https://images.unsplash.com/photo-1583394838336-acd977736f90?w=500&q=80',
  'https://images.unsplash.com/photo-1542751371-adc38448a05e?w=500&q=80'
]

const getBadgeClass = (estado) => {
  if (!estado) return 'state-pendiente'
  const normalized = estado.trim().toLowerCase()
  if (['completado', 'entregado', 'baja', 'archivado'].includes(normalized)) return 'state-low'
  if (['pendiente', 'en proceso', 'media'].includes(normalized)) return 'state-medium'
  if (['urgente', 'alta', 'cancelado', 'error'].includes(normalized)) return 'state-high'
  return 'state-pendiente'
}

onMounted(async () => {
  try {
    const sesion = localStorage.getItem('sesion_usuario')
    if (!sesion) { router.push('/clientes'); return }
    user.value = JSON.parse(sesion)
    if (!user.value?.id) { router.push('/clientes'); return }

    await loadProducts()
    if (isAdmin.value) await loadAdmin()
  } catch (err) {
    console.error("INIT ERROR:", err)
  } finally {
    loading.value = false
  }
})

const loadProducts = async () => {
  try {
    const res = await fetch(`${API}/productos`)
    if (!res.ok) throw new Error("Error en API")
    const data = await res.json()
    
    if (data && data.length > 0) {
      productos.value = data.map((prod, index) => ({
        ...prod,
        qty: 1,
        imagen: prod.imagen || imagenesBackup[index % imagenesBackup.length],
        descripcion: prod.descripcion || 'Dispositivo de alta calidad con garantía oficial.'
      }))
    } else {
      useMockData()
    }
  } catch (e) {
    console.warn("API de productos no disponible. Cargando catálogo de respaldo.")
    useMockData()
  }
}

const useMockData = () => {
  productos.value = [
    { id: 1, nombre: 'Gas Pimienta', precio: 89000, qty: 1, imagen: imagenesBackup[0], descripcion: 'Cancelación de ruido activa y batería de 40 horas.' },
    { id: 2, nombre: 'Smartwatch Series S', precio: 125000, qty: 1, imagen: imagenesBackup[1], descripcion: 'Monitoreo de salud avanzado y pantalla AMOLED.' },
    { id: 3, nombre: 'Teclado Mecánico RGB', precio: 45000, qty: 1, imagen: imagenesBackup[2], descripcion: 'Switches y respuesta táctil ultra-rápida para gaming.' },
    { id: 4, nombre: 'Control Gamer Omnis', precio: 62000, qty: 1, imagen: imagenesBackup[3], descripcion: 'Gatillos adaptativos y compatibilidad multiplataforma.' }
  ]
}

const loadAdmin = async () => {
  try {
    const [p, c] = await Promise.all([
      fetch(`${API}/todos-pedidos`).then(r => r.ok ? r.json() : []),
      fetch(`${API}/clientes`).then(r => r.ok ? r.json() : [])
    ])
    pedidos.value = p || []
    clientes.value = c || []
  } catch (e) {
    console.error(e)
  }
}

const increase = (p) => p.qty = (p.qty || 1) + 1
const decrease = (p) => p.qty = Math.max(1, (p.qty || 1) - 1)

// CORRECCIÓN: Ahora añade reactivamente al carrito sin forzar su apertura automática
const addToCart = (p) => {
  const item = cart.value.find(i => i.id === p.id)
  if (item) {
    item.qty += (p.qty || 1)
  } else {
    cart.value.push({ ...p, qty: p.qty || 1 })
  }
  p.qty = 1
}

// NUEVA FUNCIÓN: Restar 1 unidad individualmente
const removeOneFromCart = (productId) => {
  const item = cart.value.find(i => i.id === productId)
  if (item) {
    if (item.qty > 1) {
      item.qty -= 1
    } else {
      removeFromCartCompletely(productId)
    }
  }
}

// NUEVA FUNCIÓN: Eliminar todas las unidades del producto completo
const removeFromCartCompletely = (productId) => {
  cart.value = cart.value.filter(i => i.id !== productId)
}

const buyNow = async (p) => {
  const itemInCart = cart.value.find(i => i.id === p.id)
  if (!itemInCart) {
    cart.value.push({ ...p, qty: p.qty || 1 })
  }
  await checkoutProcess()
}

const clearCart = () => { cart.value = [] }

const executeCheckout = async () => {
  await checkoutProcess()
  isCartOpen.value = false
}

const checkoutProcess = async () => {
  if (cart.value.length === 0) return
  try {
    const requests = cart.value.map(i => {
      const date = new Date()
      date.setDate(date.getDate() + 3)
      return fetch(`${API}/pedido`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          user_id: user.value.id,
          pedido: i.nombre,
          unidades: i.qty,
          fecha_entrega: date.toISOString().split('T')[0]
        })
      })
    })
    
    await Promise.all(requests)
    cart.value = []
    alert("¡Orden procesada con éxito!")
    if (isAdmin.value) await loadAdmin()
  } catch (e) {
    console.error("CHECKOUT ERROR:", e)
  }
}

const updateProduct = async (p) => {
  try {
    await fetch(`${API}/producto/${p.id}`, {
      method: 'PUT',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(p)
    })
  } catch (e) {
    console.error(e)
  }
}
</script>

<style scoped>
/* ==========================================================================
   VARIABLES & DESIGN SYSTEM
   ========================================================================== */
.ventas-container {
  --primary-color: #1e3a8a;       
  --primary-hover: #1d4ed8;       
  --bg-gradient-start: #0b0f19;   
  --bg-gradient-end: #020408;     
  --card-bg: rgba(23, 32, 53, 0.45); 
  --card-border: rgba(255, 255, 255, 0.07);
  --text-muted: #64748b;          
  --surface-dark: #090d16;

  min-height: 100vh;
  background: radial-gradient(circle at top, var(--bg-gradient-start), var(--bg-gradient-end));
  padding: 120px 40px 40px;
  color: #f8fafc;
  font-family: 'Inter', system-ui, sans-serif;
  box-sizing: border-box;
  transition: padding-right 0.3s cubic-bezier(0.16, 1, 0.3, 1);
}

/* Transición suave para acoplar las tarjetas cuando el panel lateral está abierto */
.ventas-container.cart-is-open {
  padding-right: 440px;
}

.ventas-container *, .ventas-container *::before, .ventas-container *::after {
  box-sizing: border-box;
}

/* ==========================================================================
   HEADERS STYLE & INTERACTION INDICATORS
   ========================================================================== */
.panel-header { margin-bottom: 32px; }
.shop-layout-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
}

h2 {
  font-size: 28px;
  font-weight: 800;
  margin: 0;
  letter-spacing: -0.5px;
  background: linear-gradient(to right, #ffffff, #94a3b8);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
}

h3 {
  font-size: 16px;
  font-weight: 600;
  color: #f1f5f9;
  text-transform: uppercase;
  margin: 0 0 16px 0;
}

.subtitle { font-size: 14px; color: var(--text-muted); margin: 6px 0 0 0; }

.cart-status-indicator {
  position: relative;
  background: rgba(255, 255, 255, 0.05);
  border: 1px solid var(--card-border);
  padding: 12px 16px;
  border-radius: 12px;
  cursor: pointer;
  transition: all 0.2s;
}
.cart-status-indicator:hover { background: rgba(255, 255, 255, 0.1); }

.cart-status-indicator.has-items {
  border-color: #3b82f6;
  background: rgba(59, 130, 246, 0.1);
  box-shadow: 0 0 15px rgba(59, 130, 246, 0.2);
  animation: pulse-border 2s infinite;
}

@keyframes pulse-border {
  0% { box-shadow: 0 0 0 0 rgba(59, 130, 246, 0.4); }
  70% { box-shadow: 0 0 0 10px rgba(59, 130, 246, 0); }
  100% { box-shadow: 0 0 0 0 rgba(59, 130, 246, 0); }
}

.cart-badge-count {
  position: absolute;
  top: -6px;
  right: -6px;
  background: #3b82f6;
  color: white;
  font-size: 11px;
  font-weight: 700;
  border-radius: 50%;
  width: 20px;
  height: 20px;
  display: flex;
  align-items: center;
  justify-content: center;
}

/* ==========================================================================
   TARJETAS DE PRODUCTO AVANZADAS (PRODUCT CARDS)
   ========================================================================== */
.products-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(300px, 1fr));
  gap: 28px;
}

.product-card {
  background: var(--card-bg);
  backdrop-filter: blur(16px);
  -webkit-backdrop-filter: blur(16px);
  border: 1px solid var(--card-border);
  border-radius: 20px;
  overflow: hidden;
  display: flex;
  flex-direction: column;
  box-shadow: 0 20px 40px rgba(0, 0, 0, 0.3);
  transition: transform 0.25s ease, border-color 0.25s ease;
}
.product-card:hover {
  transform: translateY(-4px);
  border-color: rgba(255, 255, 255, 0.15);
}

.product-image-wrapper {
  position: relative;
  width: 100%;
  height: 200px;
  background: #090d16;
  overflow: hidden;
}

.product-image {
  width: 100%;
  height: 100%;
  object-fit: cover;
  transition: transform 0.4s ease;
}
.product-card:hover .product-image {
  transform: scale(1.05);
}

.product-tag-overlay {
  position: absolute;
  top: 12px;
  left: 12px;
  background: rgba(15, 23, 42, 0.85);
  border: 1px solid rgba(255, 255, 255, 0.15);
  padding: 4px 10px;
  border-radius: 6px;
  font-size: 11px;
  font-weight: 700;
  text-transform: uppercase;
  letter-spacing: 0.5px;
}

.product-body {
  padding: 24px;
  display: flex;
  flex-direction: column;
  flex-grow: 1;
  justify-content: space-between;
}

.product-info h3 {
  font-size: 18px;
  font-weight: 700;
  color: #ffffff;
  margin: 0 0 8px 0;
  line-height: 1.3;
}

.product-description {
  font-size: 13px;
  color: var(--text-muted);
  line-height: 1.5;
  margin: 0 0 16px 0;
  display: -webkit-box;
  -webkit-line-clamp: 2;
  -webkit-box-orient: vertical;
  overflow: hidden;
}

.product-card .price {
  font-size: 24px;
  font-weight: 800;
  color: #ffffff;
  margin: 0 0 20px 0;
  letter-spacing: -0.5px;
}

.product-actions {
  display: flex;
  flex-direction: column;
  gap: 12px;
}

.quantity-selector {
  display: flex;
  align-items: center;
  justify-content: space-between;
  background: rgba(15, 23, 42, 0.6);
  border-radius: 10px;
  padding: 6px;
  border: 1px solid rgba(255, 255, 255, 0.05);
}

.qty-btn {
  background: rgba(255, 255, 255, 0.03); 
  border: 1px solid rgba(255, 255, 255, 0.05); 
  color: white; 
  width: 32px; 
  height: 32px;
  cursor: pointer; 
  font-size: 14px; 
  border-radius: 8px; 
  transition: all 0.2s;
}
.qty-btn:hover { background: rgba(255, 255, 255, 0.1); }
.qty-number { font-weight: 700; font-size: 14px; color: #f1f5f9; }

.action-buttons-group {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 10px;
}

/* ==========================================================================
   CARRITO VERTICAL ACOPLADO A LA PÁGINA (SIDEBAR PANEL)
   ========================================================================== */
.side-cart-panel {
  position: fixed;
  top: 0;
  right: 0;
  width: 400px;
  height: 100vh;
  background: rgba(11, 15, 25, 0.96);
  backdrop-filter: blur(32px);
  -webkit-backdrop-filter: blur(32px);
  border-left: 1px solid rgba(255, 255, 255, 0.12);
  padding: 110px 24px 40px; /* Padding top sincronizado con el header general */
  box-shadow: -20px 0 50px rgba(0, 0, 0, 0.6);
  z-index: 90;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
}

.cart-header-wrapper {
  display: flex;
  justify-content: space-between;
  align-items: center;
  border-bottom: 1px solid rgba(255, 255, 255, 0.08);
  padding-bottom: 16px;
}
.cart-title { font-weight: 800; font-size: 14px; text-transform: uppercase; letter-spacing: 0.5px; }

.cart-header-actions {
  display: flex;
  align-items: center;
  gap: 14px;
}

.btn-clear-cart { background: none; border: none; color: var(--text-muted); font-size: 12px; cursor: pointer; }
.btn-clear-cart:hover { color: #f87171; }

.btn-close-cart {
  background: rgba(255, 255, 255, 0.05);
  border: 1px solid rgba(255, 255, 255, 0.1);
  color: #f1f5f9;
  border-radius: 50%;
  width: 28px;
  height: 28px;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 11px;
  cursor: pointer;
  transition: all 0.2s;
}
.btn-close-cart:hover {
  background: rgba(239, 68, 68, 0.2);
  border-color: rgba(239, 68, 68, 0.4);
  color: #ef4444;
}

.cart-empty-state {
  flex-grow: 1;
  display: flex;
  align-items: center;
  justify-content: center;
  color: var(--text-muted);
  font-size: 14px;
}

.cart-items-list {
  flex-grow: 1;
  overflow-y: auto;
  margin: 20px 0;
  display: flex;
  flex-direction: column;
  gap: 14px;
  padding-right: 4px;
}

/* Estructura avanzada de cada fila en el carrito */
.cart-item-row-advanced {
  display: flex;
  justify-content: space-between;
  align-items: center;
  background: rgba(255, 255, 255, 0.02);
  padding: 12px;
  border-radius: 12px;
  border: 1px solid rgba(255, 255, 255, 0.04);
}

.cart-item-details {
  display: flex;
  flex-direction: column;
  gap: 4px;
  flex: 1;
}

.cart-item-name { color: #e2e8f0; font-weight: 600; font-size: 13px; }
.cart-item-meta { display: flex; gap: 12px; font-size: 12px; }
.cart-item-qty { color: var(--text-muted); }
.cart-item-qty strong { color: #3b82f6; }
.cart-item-price { color: #cbd5e1; font-weight: 500; }

/* Botonera de remoción individual */
.cart-item-actions {
  display: flex;
  gap: 6px;
}

.btn-action-cart {
  background: rgba(255, 255, 255, 0.04);
  border: 1px solid rgba(255, 255, 255, 0.08);
  color: #cbd5e1;
  padding: 6px 10px;
  border-radius: 6px;
  font-size: 11px;
  cursor: pointer;
  font-weight: 600;
  transition: all 0.2s;
}

.btn-action-cart.min:hover {
  background: rgba(234, 179, 8, 0.15);
  border-color: rgba(234, 179, 8, 0.3);
  color: #eab308;
}

.btn-action-cart.del:hover {
  background: rgba(239, 68, 68, 0.15);
  border-color: rgba(239, 68, 68, 0.3);
}

.cart-footer { 
  border-top: 1px solid rgba(255, 255, 255, 0.08); 
  padding-top: 20px; 
  background: transparent;
}
.total-row { display: flex; justify-content: space-between; align-items: center; margin-bottom: 20px; font-size: 13px; color: var(--text-muted); }
.total-amount { font-size: 26px; font-weight: 800; color: #ffffff; letter-spacing: -0.5px; }

/* ==========================================================================
   GLOBAL BUTTONS REMIX
   ========================================================================== */
.btn {
  padding: 12px 18px; border: none; border-radius: 10px; font-weight: 600; font-size: 14px;
  cursor: pointer; transition: all 0.2s cubic-bezier(0.4, 0, 0.2, 1); display: inline-flex; align-items: center; justify-content: center;
}
.btn-block { width: 100%; }
.btn-sm { padding: 8px 14px; font-size: 12px; border-radius: 6px; }

.primary { background: var(--primary-color); color: #ffffff; }
.primary:hover { background: var(--primary-hover); }

.btn-secondary {
  background: rgba(255, 255, 255, 0.05);
  color: #f1f5f9;
  border: 1px solid rgba(255, 255, 255, 0.08);
}
.btn-secondary:hover { background: rgba(255, 255, 255, 0.12); border-color: rgba(255, 255, 255, 0.2); }

.btn-save { background: rgba(255, 255, 255, 0.08); color: white; border: 1px solid rgba(255, 255, 255, 0.05); }

/* ==========================================================================
   ADMIN PANELS TABLES & UTILS
   ========================================================================== */
.admin-panel { display: flex; flex-direction: column; gap: 32px; }
.admin-section { background: var(--card-bg); border: 1px solid var(--card-border); border-radius: 16px; padding: 28px; }
.admin-grid-two-cols { display: grid; grid-template-columns: 1fr 1fr; gap: 24px; }
.table-container { overflow-x: auto; }
.pro-table { width: 100%; border-collapse: collapse; font-size: 14px; }
.pro-table th { padding: 14px 16px; color: var(--text-muted); font-size: 12px; border-bottom: 1px solid rgba(255, 255, 255, 0.08); text-transform: uppercase; }
.pro-table td { padding: 16px; border-bottom: 1px solid rgba(255, 255, 255, 0.04); color: #e2e8f0; }

.status-badge { display: inline-flex; padding: 4px 12px; border-radius: 6px; font-size: 12px; font-weight: 600; }
.status-badge.state-low { background: rgba(255, 255, 255, 0.08); color: #f8fafc; }
.status-badge.state-medium, .status-badge.state-pendiente { background: rgba(29, 78, 216, 0.15); color: #3b82f6; }
.status-badge.state-high { background: #f1f5f9; color: #0f172a; font-weight: 700; }

.customers-grid { display: flex; flex-direction: column; gap: 12px; }
.customer-card { display: flex; align-items: center; gap: 14px; background: rgba(15, 23, 42, 0.5); padding: 14px 18px; border-radius: 12px; }
.customer-avatar { width: 38px; height: 38px; border-radius: 10px; background: #ffffff; color: #020617; display: flex; align-items: center; justify-content: center; font-weight: 800; }
.customer-info h4 { margin: 0; font-size: 14px; color: #f1f5f9; }
.customer-info p { margin: 2px 0 0 0; font-size: 12px; color: var(--text-muted); }

.admin-products-list { display: flex; flex-direction: column; gap: 12px; }
.admin-product-row { display: flex; gap: 10px; align-items: center; }
.pro-input { background: rgba(15, 23, 42, 0.7); border: 1px solid rgba(255, 255, 255, 0.08); color: #fff; padding: 10px 14px; border-radius: 8px; outline: none; }
.pro-input.inline { flex: 1; width: 100%; }
.price-input-wrapper { position: relative; display: flex; align-items: center; flex: 0.5; }
.price-input-wrapper span { position: absolute; left: 12px; color: var(--text-muted); }
.price-input-wrapper .price { padding-left: 24px; }

.muted { color: var(--text-muted); }
.text-center { text-align: center; }
.font-medium { font-weight: 500; }

.loading-state { display: flex; flex-direction: column; align-items: center; justify-content: center; min-height: 50vh; gap: 16px; color: var(--text-muted); }
.spinner { width: 32px; height: 32px; border: 2px solid rgba(255, 255, 255, 0.05); border-top-color: #ffffff; border-radius: 50%; animation: spin 0.7s linear infinite; }
@keyframes spin { to { transform: rotate(360deg); } }

/* ==========================================================================
   RESPONSIVE & TRANSITIONS
   ========================================================================== */
@media (max-width: 900px) {
  .admin-grid-two-cols { grid-template-columns: 1fr; }
  .ventas-container, .ventas-container.cart-is-open { padding: 100px 16px 20px; }
  .side-cart-panel { width: 100%; z-index: 110; padding-top: 80px; }
}

/* Transición cinemática lateral para la pestaña */
.slide-panel-enter-active, .slide-panel-leave-active { 
  transition: transform 0.35s cubic-bezier(0.16, 1, 0.3, 1), opacity 0.3s linear; 
}
.slide-panel-enter-from, .slide-panel-leave-to { 
  transform: translateX(100%);
  opacity: 0;
}
</style>