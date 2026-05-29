<script setup>
const props = defineProps({ count: Number })
const emit = defineEmits(['action'])

// Лаб 3 — reset срабатывает по наведению мыши (@mouseover).
// Шлём запрос только если есть что сбрасывать, чтобы не спамить бэкенд.
function onResetHover() {
  if (props.count > 0) emit('action', 'reset')
}
</script>

<template>
  <div class="counter">
    <div class="value">
      <span class="num">{{ count }}</span>
      <span class="cap">сегодня</span>
    </div>
    <div class="btns">
      <button class="btn dec" @click="emit('action', 'decrement')" :disabled="count === 0">−1</button>
      <button class="btn inc" @click="emit('action', 'increment')">+1</button>
      <button class="btn reset" @mouseover="onResetHover" title="Наведите, чтобы сбросить">⟲ Reset</button>
    </div>
  </div>
</template>

<style scoped>
.counter {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 1rem;
  margin-top: .35rem;
  padding-top: .75rem;
  border-top: 1px solid var(--border);
  flex-wrap: wrap;
}
.value { display: flex; align-items: baseline; gap: .4rem; }
.num { font-size: 1.5rem; font-weight: 800; color: var(--text); line-height: 1; }
.cap { font-size: .78rem; color: var(--text-faint); }

.btns { display: flex; gap: .4rem; }
.btn {
  padding: .45rem .8rem;
  border-radius: var(--radius-sm);
  font-weight: 700;
  font-size: .88rem;
}
.dec { background: var(--danger-soft); color: var(--danger); }
.dec:hover:not(:disabled) { background: #fde2e2; }
.inc { background: var(--success-soft); color: var(--success); }
.inc:hover { background: #d6f5e7; }
.reset { background: var(--surface-2); color: var(--text-muted); }
.reset:hover { background: var(--primary-soft); color: var(--primary-dark); }
</style>
