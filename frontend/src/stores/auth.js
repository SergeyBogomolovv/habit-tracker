import { defineStore } from 'pinia'
import client from '../api/client'

export const useAuthStore = defineStore('auth', {
  state: () => ({
    user: null,
  }),
  getters: {
    isLoggedIn: (state) => !!state.user,
  },
  actions: {
    async fetchUser() {
      try {
        const { data } = await client.get('/auth/user/')
        this.user = data
      } catch {
        this.user = null
      }
    },
    async loginWithGoogle(idToken) {
      await client.get('/csrf/')
      // dj-rest-auth требует access_token (или code); id_token — дополнительное поле.
      // Для Google Identity Services credential — это ID token (JWT).
      // Передаём его в оба поля: dj-rest-auth пропустит access_token в сериализатор,
      // а allauth 65.x увидит id_token в response и декодирует JWT без запроса к userinfo.
      await client.post('/auth/google/', { access_token: idToken, id_token: idToken })
      await this.fetchUser()
    },
    async logout() {
      await client.post('/auth/logout/')
      this.user = null
    },
  },
})
