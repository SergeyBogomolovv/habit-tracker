<script setup>
import HabitItem from './HabitItem.vue'

defineProps({ habits: Array })
const emit = defineEmits(['update', 'delete', 'counter'])
</script>

<template>
  <div class="habit-list">
    <!-- Лаб 4 з.4 (==5), з.3 (>3), пустое состояние -->
    <div v-if="habits.length === 0" class="empty">
      <h3>Пока пусто</h3>
      <p>Добавьте первую привычку, чтобы начать отслеживать прогресс.</p>
    </div>

    <template v-else>
      <div v-if="habits.length === 5" class="banner banner-five">
        Отлично! Ровно 5 привычек — сбалансированный набор.
      </div>
      <div v-else-if="habits.length > 3" class="banner banner-many">
        Совет: не перегружайте себя — сосредоточьтесь на ключевых привычках.
      </div>

      <TransitionGroup name="list" tag="div" class="items">
        <HabitItem
          v-for="habit in habits"
          :key="habit.id"
          :habit="habit"
          @update="(id, payload) => emit('update', id, payload)"
          @delete="(id) => emit('delete', id)"
          @counter="(id, op) => emit('counter', id, op)"
        />
      </TransitionGroup>
    </template>
  </div>
</template>

<style scoped>
.habit-list { display: flex; flex-direction: column; gap: .75rem; }
.items { display: flex; flex-direction: column; gap: .75rem; }

.empty {
  text-align: center;
  padding: 3rem 1.5rem;
  background: var(--surface);
  border-radius: var(--radius-lg);
  box-shadow: var(--shadow);
}
.empty h3 { margin: 0 0 .35rem; }
.empty p { color: var(--text-muted); margin: 0; }

.banner {
  padding: .85rem 1.1rem;
  border-radius: var(--radius);
  font-size: .9rem;
  font-weight: 500;
}
.banner-five { background: var(--success-soft); color: #065f46; }
.banner-many { background: var(--warning-soft); color: #92400e; }

/* Анимация добавления/удаления привычек */
.list-enter-active, .list-leave-active { transition: all .35s ease; }
.list-enter-from { opacity: 0; transform: translateY(-12px) scale(.97); }
.list-leave-to   { opacity: 0; transform: translateX(40px) scale(.97); }
.list-leave-active { position: absolute; width: 100%; }
</style>
