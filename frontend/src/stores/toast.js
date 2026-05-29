import { defineStore } from 'pinia'

let nextId = 0

export const useToastStore = defineStore('toast', {
  state: () => ({ items: [] }),
  actions: {
    push(message, type = 'info') {
      const toast = { id: ++nextId, message, type }
      this.items.push(toast)
      setTimeout(() => this.dismiss(toast.id), 3500)
    },
    success(message) { this.push(message, 'success') },
    error(message) { this.push(message, 'error') },
    dismiss(id) {
      this.items = this.items.filter((t) => t.id !== id)
    },
  },
})
