import { storeToRefs } from 'pinia'
import type { AuthCredentialCo, UserCo } from '../application/co/authCo'
import { authService } from '../application/services/AuthService'
import { isUnauthorizedError } from '../application/services/resolveAuthErrorMessage'
import { useAuthStore } from '../stores/auth'

export function useAuth() {
  const store = useAuthStore()
  const { loggedIn, user } = storeToRefs(store)

  function logoutUser(): void {
    store.setToken(null)
  }

  async function loadCurrentUser(): Promise<UserCo | null> {
    if (!store.token) {
      store.setCurrentUser(null)
      return null
    }
    try {
      const profile = await authService.queryCurrentUser()
      store.setCurrentUser(profile)
      return profile
    } catch (error: unknown) {
      if (isUnauthorizedError(error)) {
        store.setToken(null)
      }
      return null
    }
  }

  async function submitLogin(payload: AuthCredentialCo, remember = true): Promise<void> {
    const result = await authService.loginUser(payload)
    store.setToken(result.accessToken, remember)
    await loadCurrentUser()
  }

  async function submitRegister(payload: AuthCredentialCo, remember = true): Promise<void> {
    const result = await authService.registerUser(payload)
    store.setToken(result.accessToken, remember)
    await loadCurrentUser()
  }

  return { loggedIn, user, logoutUser, loadCurrentUser, submitLogin, submitRegister }
}
