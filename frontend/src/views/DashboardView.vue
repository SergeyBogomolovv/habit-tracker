<script setup>
import { ref, computed, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import { useAuthStore } from '../stores/auth'
import { useToastStore } from '../stores/toast'
import client from '../api/client'
import HabitForm from '../components/HabitForm.vue'
import HabitList from '../components/HabitList.vue'

const auth = useAuthStore()
const toast = useToastStore()
const router = useRouter()
const habits = ref([])
const loading = ref(true)

// Лаб 4.2 з.3 — чтение значений из массива объектов: сводка прогресса за сегодня
const doneCount = computed(
  () => habits.value.filter((h) => h.today_log?.status === 'done').length
)
const total = computed(() => habits.value.length)
const progress = computed(() =>
  total.value ? Math.round((doneCount.value / total.value) * 100) : 0
)

const displayName = computed(() => {
  const u = auth.user
  return u?.first_name || u?.username || u?.email?.split('@')[0] || 'друг'
})
const initial = computed(() => displayName.value.charAt(0).toUpperCase())

async function loadHabits() {
  try {
    const { data } = await client.get('/habits/')
    habits.value = data
  } catch {
    toast.error('Не удалось загрузить привычки')
  } finally {
    loading.value = false
  }
}

async function addHabit(title) {
  try {
    await client.post('/habits/', { title })
    await loadHabits()
    toast.success('Привычка добавлена')
  } catch {
    toast.error('Не удалось добавить привычку')
  }
}

async function updateHabit(id, payload) {
  try {
    await client.patch(`/habits/${id}/`, payload)
    await loadHabits()
  } catch {
    toast.error('Не удалось сохранить изменения')
  }
}

async function deleteHabit(id) {
  try {
    await client.delete(`/habits/${id}/`)
    habits.value = habits.value.filter((h) => h.id !== id)
    toast.success('Привычка удалена')
  } catch {
    toast.error('Не удалось удалить привычку')
  }
}

async function counterAction(id, op) {
  try {
    const { data } = await client.post(`/habits/${id}/counter/${op}/`)
    const habit = habits.value.find((h) => h.id === id)
    if (habit) habit.today_log = data
  } catch {
    toast.error('Не удалось обновить счётчик')
  }
}

async function logout() {
  await auth.logout()
  router.push('/login')
}

onMounted(loadHabits)
</script>

<template>
  <div class="page">
    <header class="topbar">
      <div class="brand">
        <span class="brand-mark">✓</span>
        <span class="brand-name">Трекер привычек</span>
      </div>
      <div class="user">
        <div class="avatar">{{ initial }}</div>
        <span class="user-name">{{ displayName }}</span>
        <button class="btn-ghost" @click="logout">Выйти</button>
      </div>
    </header>

    <main class="container">
      <!-- Сводка за сегодня -->
      <section class="summary" v-if="!loading && total">
        <div class="summary-text">
          <h2>Привет, {{ displayName }}!</h2>
          <p>Сегодня выполнено <strong>{{ doneCount }}</strong> из <strong>{{ total }}</strong> привычек</p>
        </div>
        <div class="ring" :style="{ '--p': progress }">
          <span>{{ progress }}%</span>
        </div>
      </section>

      <HabitForm @add="addHabit" />

      <div v-if="loading" class="loading">
        <span class="spinner"></span> Загрузка…
      </div>
      <HabitList
        v-else
        :habits="habits"
        @update="updateHabit"
        @delete="deleteHabit"
        @counter="counterAction"
      />
    </main>
  </div>
</template>

<style scoped>
.page { min-height: 100vh; }

.topbar {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 1rem 1.5rem;
  max-width: 760px;
  margin: 0 auto;
}
.brand { display: flex; align-items: center; gap: .6rem; color: #fff; }
.brand-mark {
  display: grid; place-items: center;
  width: 32px; height: 32px; border-radius: 9px;
  background: rgba(255, 255, 255, .15);
  font-weight: 800; backdrop-filter: blur(4px);
}
.brand-name { font-weight: 700; letter-spacing: -.01em; }

.user { display: flex; align-items: center; gap: .6rem; color: #fff; }
.avatar {
  width: 34px; height: 34px; border-radius: 50%;
  display: grid; place-items: center;
  background: linear-gradient(135deg, var(--primary), var(--primary-dark));
  font-weight: 700; box-shadow: var(--shadow);
}
.user-name { font-size: .92rem; opacity: .92; }
.btn-ghost {
  background: rgba(255, 255, 255, .12);
  color: #fff;
  padding: .4rem .85rem;
  border-radius: 999px;
  font-size: .85rem;
}
.btn-ghost:hover { background: rgba(255, 255, 255, .22); }

.container {
  max-width: 760px;
  margin: 0 auto;
  padding: .5rem 1.5rem 3rem;
  display: flex;
  flex-direction: column;
  gap: 1rem;
}

.summary {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 1rem;
  background: var(--surface);
  border-radius: var(--radius-lg);
  padding: 1.4rem 1.6rem;
  box-shadow: var(--shadow);
}
.summary-text h2 { font-size: 1.25rem; }
.summary-text p { margin: .35rem 0 0; color: var(--text-muted); }

.ring {
  --p: 0;
  width: 76px; height: 76px;
  border-radius: 50%;
  display: grid; place-items: center;
  flex-shrink: 0;
  background: conic-gradient(var(--primary) calc(var(--p) * 1%), var(--surface-2) 0);
  transition: background .5s ease;
}
.ring::before {
  content: '';
  position: absolute;
  width: 58px; height: 58px;
  border-radius: 50%;
  background: var(--surface);
}
.ring span {
  position: relative;
  font-weight: 700;
  font-size: .95rem;
  color: var(--primary-dark);
}

.loading {
  display: flex; align-items: center; justify-content: center; gap: .6rem;
  color: #fff; opacity: .85; padding: 2.5rem;
}
.spinner {
  width: 18px; height: 18px; border-radius: 50%;
  border: 2px solid rgba(255, 255, 255, .35);
  border-top-color: #fff;
  animation: spin .7s linear infinite;
}
@keyframes spin { to { transform: rotate(360deg); } }

@media (max-width: 520px) {
  .user-name { display: none; }
  .summary { flex-direction: column; align-items: flex-start; }
}
</style>
