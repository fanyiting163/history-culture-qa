import { computed, ref } from 'vue'
import { resolveAuthErrorMessage } from '../application/services/resolveAuthErrorMessage'
import { useAuth } from './useAuth'

export function useLoginForm() {
  const { submitLogin, submitRegister } = useAuth()
  const authMode = ref<'login' | 'register'>('login')
  const username = ref('')
  const password = ref('')
  const rememberLogin = ref(true)
  const loading = ref(false)
  const errorMessage = ref('')
  const isLoginMode = computed(() => authMode.value === 'login')
  const formTitle = computed(() => (isLoginMode.value ? '欢迎登录' : '欢迎注册'))
  const submitLabel = computed(() => (isLoginMode.value ? '登 录' : '注 册'))

  function clearLoginForm(): void {
    username.value = ''
    password.value = ''
    errorMessage.value = ''
  }

  function switchToRegister(): void {
    authMode.value = 'register'
    clearLoginForm()
  }

  function switchToLogin(): void {
    authMode.value = 'login'
    clearLoginForm()
  }

  async function submitAuthForm(): Promise<boolean> {
    const trimmedUsername = username.value.trim()
    if (!trimmedUsername || !password.value) {
      errorMessage.value = '请填写账号和密码'
      return false
    }

    loading.value = true
    errorMessage.value = ''
    try {
      const payload = { username: trimmedUsername, password: password.value }
      if (isLoginMode.value) {
        await submitLogin(payload, rememberLogin.value)
      } else {
        await submitRegister(payload, rememberLogin.value)
      }
      return true
    } catch (error: unknown) {
      errorMessage.value = resolveAuthErrorMessage(error)
      return false
    } finally {
      loading.value = false
    }
  }

  return {
    username,
    password,
    rememberLogin,
    loading,
    errorMessage,
    isLoginMode,
    formTitle,
    submitLabel,
    switchToRegister,
    switchToLogin,
    submitAuthForm,
  }
}
