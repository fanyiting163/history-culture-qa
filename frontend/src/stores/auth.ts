import axios from 'axios'
import { computed, ref } from 'vue'
import { defineStore } from 'pinia'
import { fetchMe, type UserProfile } from '../api/auth'
import { readToken, writeToken } from '../api/http'

export const useAuthStore = defineStore('auth', () => {
  const token = ref<string | null>(readToken())
  const user = ref<UserProfile | null>(null)
  const loggedIn = computed(() => token.value !== null)

  function setToken(value: string | null, remember = true) {
    token.value = value
    writeToken(value, remember)
    if (!value) {
      user.value = null
    }
  }

  async function loadMe(): Promise<UserProfile | null> {
    if (!token.value) {
      user.value = null
      return null
    }
    try {
      const profile = await fetchMe()
      user.value = profile
      return profile
    } catch (error: unknown) {
      if (axios.isAxiosError(error) && error.response?.status === 401) {
        setToken(null)
      }
      return null
    }
  }

  return { token, user, loggedIn, setToken, loadMe }
})
