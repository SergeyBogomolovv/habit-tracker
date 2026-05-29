<script setup>
import { ref } from 'vue'

const emit = defineEmits(['add'])
const title = ref('')

// Лаб 2 — добавление по Enter с очисткой поля
function submit() {
  const trimmed = title.value.trim()
  if (!trimmed) return
  emit('add', trimmed)
  title.value = ''
}
</script>

<template>
  <div class="habit-form">
    <span class="plus">＋</span>
    <input
      v-model="title"
      placeholder="Новая привычка… нажмите Enter"
      @keyup.enter="submit"
    />
    <button class="add-btn" :disabled="!title.trim()" @click="submit">
      Добавить
    </button>
  </div>
</template>

<style scoped>
.habit-form {
  display: flex;
  align-items: center;
  gap: .5rem;
  background: var(--surface);
  border-radius: var(--radius);
  padding: .4rem .4rem .4rem 1rem;
  box-shadow: var(--shadow);
  border: 2px solid transparent;
  transition: border-color .2s, box-shadow .2s;
}
.habit-form:focus-within {
  border-color: var(--primary);
  box-shadow: 0 0 0 4px var(--primary-soft), var(--shadow);
}
.plus { color: var(--text-faint); font-size: 1.3rem; line-height: 1; }
input {
  flex: 1;
  border: none;
  outline: none;
  padding: .65rem .25rem;
  background: transparent;
  color: var(--text);
}
input::placeholder { color: var(--text-faint); }
.add-btn {
  background: var(--primary);
  color: #fff;
  font-weight: 600;
  padding: .6rem 1.1rem;
  border-radius: var(--radius-sm);
  white-space: nowrap;
}
.add-btn:hover:not(:disabled) { background: var(--primary-dark); }
</style>
