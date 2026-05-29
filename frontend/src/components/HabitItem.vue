<script setup>
import { ref, computed } from 'vue'
import HabitCounter from './HabitCounter.vue'

const props = defineProps({ habit: Object })
const emit = defineEmits(['update', 'delete', 'counter'])

const editing = ref(false)
const editTitle = ref('')
const editTarget = ref(1)

// Лаб 4 з.1 — needTrim: нижний регистр + trim
function needTrim(title) {
  return title?.trim().toLowerCase() ?? ''
}

// Лаб 4.2 з.2 — метод, формирующий (дополняющий) строку прогресса
function progressLabel(count, target) {
  return `Выполнено сегодня: ${count} из ${target} ${pluralize(target, 'раза', 'раз', 'раз')}`
}
function pluralize(n, one, few, many) {
  const mod10 = n % 10, mod100 = n % 100
  if (mod100 >= 11 && mod100 <= 19) return many
  if (mod10 === 1) return one
  if (mod10 >= 2 && mod10 <= 4) return few
  return many
}

// Лаб 4.2 з.3 — чтение значений из объекта/лога
const count = computed(() => props.habit.today_log?.count ?? 0)
const target = computed(() => props.habit.target ?? 1)
// Лаб 4.2 з.1 — :class по статусу дня
const statusClass = computed(() => props.habit.today_log?.status ?? 'missed')
const statusText = computed(
  () => ({ done: 'Выполнено', 'in-progress': 'В процессе', missed: 'Не начато' }[statusClass.value])
)
const percent = computed(() =>
  Math.min(100, Math.round((count.value / Math.max(1, target.value)) * 100))
)

function startEdit() {
  editTitle.value = props.habit.title
  editTarget.value = props.habit.target
  editing.value = true
}
function applyEdit() {
  const t = editTitle.value.trim()
  const goal = Math.max(1, Number(editTarget.value) || 1)
  if (t) emit('update', props.habit.id, { title: t, target: goal })
  editing.value = false
}
function cancelEdit() {
  editing.value = false
}
</script>

<template>
  <div class="habit-item" :class="statusClass">
    <span class="status-bar" :class="statusClass"></span>

    <div class="body">
      <!-- Режим редактирования (Лаб 2: инлайн-редактирование) -->
      <template v-if="editing">
        <div class="edit-row">
          <input
            v-model="editTitle"
            class="edit-input"
            placeholder="Название"
            @keyup.enter="applyEdit"
            @keyup.escape="cancelEdit"
          />
          <label class="goal-edit">
            цель
            <input v-model.number="editTarget" type="number" min="1" class="goal-input" />
          </label>
        </div>
        <div class="edit-actions">
          <button class="btn btn-primary" @click="applyEdit">Сохранить</button>
          <button class="btn btn-soft" @click="cancelEdit">Отмена</button>
        </div>
      </template>

      <!-- Обычный режим -->
      <template v-else>
        <div class="head">
          <div class="title-wrap">
            <span class="title">{{ needTrim(habit.title) }}</span>
            <span class="badge" :class="statusClass">{{ statusText }}</span>
          </div>
          <div class="actions">
            <button class="text-btn" @click="startEdit">Изменить</button>
            <button class="text-btn danger" @click="emit('delete', habit.id)">Удалить</button>
          </div>
        </div>

        <div class="meta">
          цель: {{ target }}/день · создана {{ habit.created_at?.slice(0, 10) }}
        </div>

        <!-- прогресс-бар -->
        <div class="bar"><span :class="statusClass" :style="{ width: percent + '%' }"></span></div>

        <!-- Лаб 4.2 з.2 — строка прогресса -->
        <div class="progress-label">{{ progressLabel(count, target) }}</div>

        <!-- Лаб 3 — счётчик -->
        <HabitCounter :count="count" @action="(op) => emit('counter', habit.id, op)" />
      </template>
    </div>
  </div>
</template>

<style scoped>
.habit-item {
  position: relative;
  display: flex;
  background: var(--surface);
  border-radius: var(--radius);
  box-shadow: var(--shadow-sm);
  overflow: hidden;
  transition: box-shadow .2s, transform .2s;
}
.habit-item:hover { box-shadow: var(--shadow); transform: translateY(-1px); }

.status-bar { width: 5px; flex-shrink: 0; background: var(--text-faint); }
.status-bar.done { background: var(--success); }
.status-bar.in-progress { background: var(--warning); }
.status-bar.missed { background: var(--border); }

.body { flex: 1; padding: 1rem 1.2rem; display: flex; flex-direction: column; gap: .55rem; }

.head { display: flex; justify-content: space-between; align-items: flex-start; gap: .5rem; }
.title-wrap { display: flex; align-items: center; gap: .6rem; flex-wrap: wrap; }
.title { font-size: 1.08rem; font-weight: 700; }

.badge {
  font-size: .72rem; font-weight: 600;
  padding: .15rem .55rem; border-radius: 999px;
  color: var(--text-muted); background: var(--surface-2);
}
.badge.done { color: #065f46; background: var(--success-soft); }
.badge.in-progress { color: #92400e; background: var(--warning-soft); }
.badge.missed { color: var(--text-muted); background: var(--surface-2); }

.actions { display: flex; gap: .25rem; flex-shrink: 0; }
.text-btn {
  padding: .3rem .6rem; border-radius: 7px;
  background: transparent; color: var(--text-muted);
  font-size: .82rem; font-weight: 500;
}
.text-btn:hover { background: var(--primary-soft); color: var(--primary-dark); }
.text-btn.danger:hover { background: var(--danger-soft); color: var(--danger); }

.meta { font-size: .78rem; color: var(--text-faint); }

.bar { height: 7px; border-radius: 999px; background: var(--surface-2); overflow: hidden; }
.bar span { display: block; height: 100%; border-radius: 999px; background: var(--text-faint); transition: width .35s ease; }
.bar span.done { background: var(--success); }
.bar span.in-progress { background: var(--warning); }

.progress-label { font-size: .82rem; color: var(--text-muted); }

/* edit mode */
.edit-row { display: flex; gap: .5rem; flex-wrap: wrap; }
.edit-input {
  flex: 1; min-width: 160px;
  padding: .55rem .7rem;
  border: 2px solid var(--primary);
  border-radius: var(--radius-sm); outline: none;
}
.goal-edit { display: flex; align-items: center; gap: .4rem; font-size: .82rem; color: var(--text-muted); }
.goal-input {
  width: 64px; padding: .55rem .5rem;
  border: 2px solid var(--border); border-radius: var(--radius-sm); outline: none;
}
.goal-input:focus { border-color: var(--primary); }
.edit-actions { display: flex; gap: .5rem; }
.btn { padding: .5rem 1rem; border-radius: var(--radius-sm); font-weight: 600; font-size: .88rem; }
.btn-primary { background: var(--primary); color: #fff; }
.btn-primary:hover { background: var(--primary-dark); }
.btn-soft { background: var(--surface-2); color: var(--text-muted); }
.btn-soft:hover { background: var(--border); }
</style>
