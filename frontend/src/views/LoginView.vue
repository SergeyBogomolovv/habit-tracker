<script setup>
import { onMounted, ref } from 'vue'
import { useRouter } from 'vue-router'
import { useAuthStore } from '../stores/auth'
import { useToastStore } from '../stores/toast'

const auth = useAuthStore()
const toast = useToastStore()
const router = useRouter()
const loading = ref(false)

const GOOGLE_CLIENT_ID = import.meta.env.VITE_GOOGLE_CLIENT_ID || ''

onMounted(() => {
  if (window.google && GOOGLE_CLIENT_ID) {
    window.google.accounts.id.initialize({
      client_id: GOOGLE_CLIENT_ID,
      callback: handleCredential,
    })
    window.google.accounts.id.renderButton(
      document.getElementById('google-btn'),
      { theme: 'filled_black', size: 'large', shape: 'pill', text: 'signin_with', width: 280 }
    )
  }
})

async function handleCredential(response) {
  loading.value = true
  try {
    await auth.loginWithGoogle(response.credential)
    router.push('/')
  } catch (e) {
    console.error('Login failed', e)
    toast.error('Не удалось войти. Проверьте настройку Google OAuth.')
  } finally {
    loading.value = false
  }
}

const features = [
  'Отмечайте прогресс каждый день',
  'Ставьте дневную цель для привычки',
  'Следите за статусом: выполнено / в процессе',
]
</script>

<template>
  <div class="login-page">
    <div class="login-card">
      <div class="brand">
        <div class="brand-logo">✓</div>
        <h1>Трекер привычек</h1>
        <p class="subtitle">Маленькие шаги каждый день — большие перемены.</p>
      </div>

      <ul class="features">
        <li v-for="f in features" :key="f">
          <span class="f-check">✓</span>{{ f }}
        </li>
      </ul>

      <div class="signin">
        <div id="google-btn" :class="{ disabled: loading }"></div>
        <p v-if="loading" class="hint">Входим…</p>
        <p v-if="!GOOGLE_CLIENT_ID" class="warn">
          Задайте <code>VITE_GOOGLE_CLIENT_ID</code> в <code>frontend/.env</code>
        </p>
      </div>
    </div>
  </div>
</template>

<style scoped>
.login-page {
  display: flex;
  justify-content: center;
  align-items: center;
  min-height: 100vh;
  padding: 1.5rem;
}
.login-card {
  width: 100%;
  max-width: 420px;
  background: var(--surface);
  padding: 2.5rem 2.25rem;
  border-radius: var(--radius-lg);
  box-shadow: var(--shadow-lg);
  text-align: center;
}
.brand-logo {
  width: 64px; height: 64px;
  margin: 0 auto 1rem;
  display: grid; place-items: center;
  border-radius: 18px;
  font-size: 2rem; font-weight: 800; color: #fff;
  background: linear-gradient(135deg, var(--primary), var(--primary-dark));
  box-shadow: 0 10px 24px rgba(99, 102, 241, .45);
}
h1 { font-size: 1.7rem; }
.subtitle { color: var(--text-muted); margin: .5rem 0 0; font-size: .95rem; }

.features {
  list-style: none;
  padding: 0;
  margin: 1.75rem 0;
  text-align: left;
  display: flex;
  flex-direction: column;
  gap: .65rem;
}
.features li {
  display: flex;
  align-items: center;
  gap: .7rem;
  padding: .65rem .85rem;
  background: var(--surface-2);
  border-radius: var(--radius-sm);
  color: var(--text);
  font-size: .92rem;
}
.f-check {
  display: grid; place-items: center;
  width: 20px; height: 20px; flex-shrink: 0;
  border-radius: 50%;
  background: var(--primary-soft); color: var(--primary-dark);
  font-size: .7rem; font-weight: 700;
}

.signin { display: flex; flex-direction: column; align-items: center; gap: .5rem; }
#google-btn { display: flex; justify-content: center; }
#google-btn.disabled { opacity: .5; pointer-events: none; }
.hint { color: var(--text-muted); font-size: .85rem; margin: 0; }
.warn { color: var(--danger); font-size: .8rem; margin: .5rem 0 0; }
code {
  background: var(--danger-soft);
  padding: 1px 6px; border-radius: 4px;
  font-size: .8rem;
}
</style>
