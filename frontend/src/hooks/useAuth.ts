import { storeToRefs } from 'pinia'
import { loginUser, registerUser, type AuthPayload } from '../api/auth'
import { useAuthStore } from '../stores/auth'

export function useAuth() {
  const store = useAuthStore()
  const { loggedIn, user } = storeToRefs(store)

  function logoutUser(): void {
    store.setToken(null)
  }

  function loadCurrentUser() {
    return store.loadMe()
  }

  async function submitLogin(payload: AuthPayload, remember = true): Promise<void> {
    const result = await loginUser(payload)
    store.setToken(result.access_token, remember)
    await store.loadMe()
  }

  async function submitRegister(payload: AuthPayload, remember = true): Promise<void> {
    const result = await registerUser(payload)
    store.setToken(result.access_token, remember)
    await store.loadMe()
  }

  return { loggedIn, user, logoutUser, loadCurrentUser, submitLogin, submitRegister }
}
