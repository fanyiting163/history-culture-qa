import { computed, ref } from 'vue'
import { defineStore } from 'pinia'
import type { UserCo } from '../application/co/authCo'
import { readToken, writeToken } from '../api/http'

export const useAuthStore = defineStore('auth', () => {
  const token = ref<string | null>(readToken())
  const user = ref<UserCo | null>(null)
  const loggedIn = computed(() => token.value !== null)

  function setToken(value: string | null, remember = true): void {
    token.value = value
    writeToken(value, remember)
    if (!value) {
      user.value = null
    }
  }

  function setCurrentUser(value: UserCo | null): void {
    user.value = value
  }

  return { token, user, loggedIn, setToken, setCurrentUser }
})
