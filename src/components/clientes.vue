<template>
  <div class="auth-container">

    <div v-if="isRegistering && !isLoggedIn" class="auth-card">
      <div class="auth-header">
        <h2>Crear cuenta</h2>
        <p class="subtitle">Comienza a gestionar tus ventas hoy mismo</p>
      </div>

      <form @submit.prevent="handleRegister" class="auth-form">
        <div class="input-group">
          <input v-model="regNombre" type="text" placeholder="Nombre completo" required />
        </div>
        
        <div class="input-group">
          <input v-model="regEmail" type="email" placeholder="Correo electrónico" required />
        </div>
        
        <div class="input-group password-wrapper">
          <input 
            v-model="regPassword" 
            :type="showRegPassword ? 'text' : 'password'" 
            placeholder="Contraseña" 
            required 
          />
          <span class="eye-icon" @click="showRegPassword = !showRegPassword">
            {{ showRegPassword ? '🙈' : '👁️' }}
          </span>
        </div>

        <button type="submit" class="btn primary">Registrarse</button>

        <transition name="fade">
          <p v-if="errorMessage" class="error-message">
            <span class="error-icon">⚠️</span> {{ errorMessage }}
          </p>
        </transition>
      </form>

      <p class="switch" @click="resetErrorAndSwitch(false)">
        ¿Ya tienes cuenta? <span class="highlight">Inicia sesión</span>
      </p>
    </div>

    <div v-else-if="!isLoggedIn" class="auth-card">
      <div class="auth-header">
        <h2>¡Bienvenido!</h2>
        <p class="subtitle">Ingresa tus credenciales para acceder</p>
      </div>

      <form @submit.prevent="handleLogin" class="auth-form">
        <div class="input-group">
          <input v-model="email" type="email" placeholder="Correo electrónico" required />
        </div>
        
        <div class="input-group password-wrapper">
          <input 
            v-model="password" 
            :type="showPassword ? 'text' : 'password'" 
            placeholder="Contraseña" 
            required 
          />
          <span class="eye-icon" @click="showPassword = !showPassword">
            {{ showPassword ? '🙈' : '👁️' }}
          </span>
        </div>

        <button type="submit" class="btn primary">Iniciar Sesión</button>

        <transition name="fade">
          <p v-if="errorMessage" class="error-message">
            <span class="error-icon">⚠️</span> {{ errorMessage }}
          </p>
        </transition>
      </form>

      <p class="switch" @click="resetErrorAndSwitch(true)">
        ¿No tienes cuenta? <span class="highlight">Regístrate aquí</span>
      </p>
    </div>

    <div v-else class="auth-card session-active-card">
      <div class="session-status-badge">
        <span class="status-dot"></span>
        Sesión Iniciada Exitosamente
      </div>

      <div class="user-profile-section">
        <div class="user-avatar">
          {{ (usuario.nombre || 'U').charAt(0).toUpperCase() }}
        </div>
        <h3>{{ usuario.nombre }}</h3>
        <p class="user-email">{{ usuario.email }}</p>
        <span class="role-tag" v-if="usuario.role">{{ usuario.role }}</span>
      </div>

      <div class="session-actions">
        <button @click="goToDashboard" class="btn primary btn-block">
          Ir al Panel de Ventas
        </button>
        
        <button @click="handleLogout" class="btn btn-logout btn-block">
          Cerrar Sesión
        </button>
      </div>
    </div>

  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useRouter } from 'vue-router'

const router = useRouter()
const API = 'http://localhost:5000/api'

const isRegistering = ref(false)
const isLoggedIn = ref(false)

// Estados de visibilidad para las contraseñas
const showPassword = ref(false)
const showRegPassword = ref(false)

const email = ref('')
const password = ref('')

const regNombre = ref('')
const regEmail = ref('')
const regPassword = ref('')

const errorMessage = ref('')
const usuario = ref({})

onMounted(() => {
  const sesion = localStorage.getItem('sesion_usuario')
  const token = localStorage.getItem('token')
  
  if (sesion && token) {
    try {
      usuario.value = JSON.parse(sesion)
      isLoggedIn.value = true
    } catch (e) {
      handleLogout()
    }
  }
})

const resetErrorAndSwitch = (targetState) => {
  errorMessage.value = ''
  isRegistering.value = targetState
  // Reseteamos el ojo para que vuelva a estar oculto al cambiar de pantalla
  showPassword.value = false
  showRegPassword.value = false
}

const handleRegister = async () => {
  try {
    errorMessage.value = ''
    const res = await fetch(`${API}/register`, {
      method: 'POST',
      headers: {'Content-Type':'application/json'},
      body: JSON.stringify({
        nombre: regNombre.value,
        email: regEmail.value,
        password: regPassword.value
      })
    })
    
    if (res.ok) {
      isRegistering.value = false
      email.value = regEmail.value
      errorMessage.value = ''
    } else {
      const data = await res.json()
      errorMessage.value = data.error || "Error al registrarse"
    }
  } catch (e) {
    errorMessage.value = "Error de conexión con el servidor"
  }
}

const handleLogin = async () => {
  try {
    errorMessage.value = '' 
    const res = await fetch(`${API}/login`, {
      method:'POST',
      headers:{'Content-Type':'application/json'},
      body: JSON.stringify({
        email: email.value,
        password: password.value
      })
    })

    const data = await res.json()

    if (!res.ok) {
      errorMessage.value = data.error || "Credenciales inválidas"
      return
    }

    localStorage.setItem('token', data.token)
    localStorage.setItem('sesion_usuario', JSON.stringify(data.user))

    usuario.value = data.user
    isLoggedIn.value = true

  } catch (e) {
    errorMessage.value = "Error de conexión con el servidor"
  }
}

const goToDashboard = () => {
  router.push('/ventas')
}

const handleLogout = () => {
  localStorage.removeItem('token')
  localStorage.removeItem('sesion_usuario')
  
  usuario.value = {}
  isLoggedIn.value = false
  email.value = ''
  password.value = ''
  regNombre.value = ''
  regEmail.value = ''
  regPassword.value = ''
  errorMessage.value = ''
  showPassword.value = false
  showRegPassword.value = false
}
</script>

<style scoped>
/* ==========================================================================
   VARIABLES & BASE
   ========================================================================== */
.auth-container {
  --primary-color: #1e3a8a;       
  --primary-hover: #1d4ed8;       
  --bg-gradient-start: #0b0f19;
  --bg-gradient-end: #020408;
  --card-bg: rgba(23, 32, 53, 0.45);
  --card-border: rgba(255, 255, 255, 0.08);
  --text-muted: #64748b;
  --error-bg: rgba(239, 68, 68, 0.08);
  --error-text: #f87171;

  min-height: 100vh;
  display: flex;
  align-items: center;
  justify-content: center;
  background: radial-gradient(circle at top, var(--bg-gradient-start), var(--bg-gradient-end));
  padding: 24px;
  font-family: 'Inter', system-ui, sans-serif;
  box-sizing: border-box;
}

.auth-container *, .auth-container *::before, .auth-container *::after {
  box-sizing: border-box;
}

/* ==========================================================================
   CARDS (GLASSMORPHISM)
   ========================================================================== */
.auth-card {
  width: 100%;
  max-width: 440px;
  background: var(--card-bg);
  backdrop-filter: blur(20px);
  -webkit-backdrop-filter: blur(20px);
  border: 1px solid var(--card-border);
  border-radius: 20px;
  padding: 40px;
  box-shadow: 
    0 4px 6px -1px rgba(0, 0, 0, 0.1),
    0 24px 50px -12px rgba(0, 0, 0, 0.5);
  color: #f8fafc;
  animation: scaleIn 0.35s cubic-bezier(0.16, 1, 0.3, 1);
}

/* ==========================================================================
   TYPOGRAPHY
   ========================================================================== */
.auth-header {
  margin-bottom: 32px;
}

h2 {
  margin: 0;
  font-size: 26px;
  font-weight: 800;
  letter-spacing: -0.5px;
  background: linear-gradient(to right, #ffffff, #94a3b8);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
}

.subtitle {
  margin: 8px 0 0 0;
  font-size: 14px;
  color: var(--text-muted);
}

/* ==========================================================================
   FORMS & INPUTS
   ========================================================================== */
.auth-form {
  display: flex;
  flex-direction: column;
  gap: 16px;
}

.input-group {
  position: relative;
  width: 100%;
}

input {
  width: 100%;
  padding: 14px 16px;
  border-radius: 10px;
  border: 1px solid rgba(255, 255, 255, 0.08);
  background: rgba(15, 23, 42, 0.6);
  color: #fff;
  outline: none;
  font-size: 14px;
  transition: all 0.2s ease;
}

input::placeholder {
  color: #475569;
}

input:focus {
  border-color: rgba(255, 255, 255, 0.25);
  background: rgba(15, 23, 42, 0.8);
}

/* Soporte para el campo password wrapper */
.password-wrapper {
  display: flex;
  align-items: center;
}

.password-wrapper input {
  padding-right: 48px; /* Evita que el texto de la clave se sobreponga al emoji */
}

.eye-icon {
  position: absolute;
  right: 16px;
  cursor: pointer;
  font-size: 16px;
  user-select: none;
  transition: transform 0.1s ease;
}

.eye-icon:active {
  transform: scale(0.9);
}

/* ==========================================================================
   BUTTONS
   ========================================================================== */
.btn {
  padding: 14px;
  border: none;
  border-radius: 10px;
  cursor: pointer;
  font-weight: 600;
  font-size: 14px;
  transition: all 0.2s cubic-bezier(0.4, 0, 0.2, 1);
  display: inline-flex;
  justify-content: center;
  align-items: center;
}
.btn-block { width: 100%; }

.primary {
  background: var(--primary-color);
  color: #ffffff;
}

.primary:hover {
  background: var(--primary-hover);
}

.btn-logout {
  background: rgba(255, 255, 255, 0.06);
  color: #e2e8f0;
  border: 1px solid rgba(255, 255, 255, 0.05);
}

.btn-logout:hover {
  background: rgba(239, 68, 68, 0.1);
  color: #f87171;
  border-color: rgba(239, 68, 68, 0.2);
}

/* ==========================================================================
   INTERFAZ: SESIÓN INICIADA
   ========================================================================== */
.session-active-card {
  text-align: center;
  display: flex;
  flex-direction: column;
  align-items: center;
}

.session-status-badge {
  display: inline-flex;
  align-items: center;
  gap: 8px;
  padding: 6px 14px;
  background: rgba(255, 255, 255, 0.08);
  border: 1px solid rgba(255, 255, 255, 0.15);
  border-radius: 30px;
  font-size: 12px;
  font-weight: 600;
  color: #f8fafc;
  letter-spacing: 0.3px;
  margin-bottom: 32px;
}

.status-dot {
  width: 8px;
  height: 8px;
  background-color: #f1f5f9; 
  border-radius: 50%;
  box-shadow: 0 0 8px #ffffff;
}

.user-profile-section {
  margin-bottom: 36px;
  width: 100%;
}

.user-avatar {
  width: 64px;
  height: 64px;
  border-radius: 14px;
  background: #ffffff;
  color: #020408;
  display: flex;
  align-items: center;
  justify-content: center;
  font-weight: 800;
  font-size: 24px;
  margin: 0 auto 16px;
}

.user-profile-section h3 {
  margin: 0;
  font-size: 20px;
  font-weight: 700;
  color: #fff;
}

.user-email {
  margin: 4px 0 0 0;
  font-size: 14px;
  color: var(--text-muted);
}

.role-tag {
  display: inline-block;
  margin-top: 10px;
  padding: 2px 8px;
  background: rgba(29, 72, 216, 0.15);
  border: 1px solid rgba(29, 72, 216, 0.3);
  color: #3b82f6;
  font-size: 11px;
  font-weight: 700;
  text-transform: uppercase;
  border-radius: 4px;
  letter-spacing: 0.5px;
}

.session-actions {
  width: 100%;
  display: flex;
  flex-direction: column;
  gap: 12px;
}

/* ==========================================================================
   FOOTER SWITCH LINK & ERRORS
   ========================================================================== */
.switch {
  margin-top: 24px;
  margin-bottom: 0;
  font-size: 14px;
  text-align: center;
  color: var(--text-muted);
  cursor: pointer;
  user-select: none;
}

.switch .highlight {
  color: #ffffff;
  font-weight: 600;
}

.switch:hover .highlight {
  text-decoration: underline;
}

.error-message {
  display: flex;
  align-items: center;
  gap: 8px;
  background: var(--error-bg);
  border: 1px solid rgba(239, 68, 68, 0.15);
  color: var(--error-text);
  padding: 12px 14px;
  border-radius: 8px;
  font-size: 13px;
  margin: 4px 0 0 0;
  text-align: left;
}

/* ==========================================================================
   ANIMATIONS
   ========================================================================== */
@keyframes scaleIn {
  from {
    opacity: 0;
    transform: scale(0.97) translateY(6px);
  }
  to {
    opacity: 1;
    transform: scale(1) translateY(0);
  }
}

.fade-enter-active, .fade-leave-active { transition: opacity 0.2s ease; }
.fade-enter-from, .fade-leave-to { opacity: 0; }
</style>