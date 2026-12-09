<script setup lang="ts">
import axios from 'axios'
import { ElMessage } from 'element-plus'
import { ref } from 'vue'
import { useRouter } from 'vue-router'
import { useAuth } from '../../hooks/useAuth'

const router = useRouter()
const { submitLogin, submitRegister } = useAuth()

const username = ref('')
const password = ref('')
const rememberLogin = ref(true)
const loading = ref(false)
const errorMessage = ref('')

function extractErrorMessage(error: unknown): string {
  if (axios.isAxiosError(error)) {
    const detail = error.response?.data?.detail
    if (typeof detail === 'string') {
      return detail
    }
    if (Array.isArray(detail) && detail.length > 0 && typeof detail[0]?.msg === 'string') {
      return detail[0].msg
    }
  }
  return '请求失败，请稍后重试'
}

async function handleAuth(mode: 'login' | 'register'): Promise<void> {
  const trimmedUsername = username.value.trim()
  if (!trimmedUsername || !password.value) {
    errorMessage.value = '请填写账号和密码'
    return
  }

  loading.value = true
  errorMessage.value = ''
  try {
    const payload = { username: trimmedUsername, password: password.value }
    if (mode === 'login') {
      await submitLogin(payload, rememberLogin.value)
    } else {
      await submitRegister(payload, rememberLogin.value)
    }
    await router.push('/chat')
  } catch (error: unknown) {
    errorMessage.value = extractErrorMessage(error)
  } finally {
    loading.value = false
  }
}

function handleLogin(): void {
  void handleAuth('login')
}

function handleRegister(): void {
  void handleAuth('register')
}

function showForgotPassword(): void {
  ElMessage.info('请联系管理员重置密码')
}
</script>

<template>
  <section class="login-form">
    <h2 class="login-form__title">欢迎登录</h2>
    <el-form class="login-form__body" @submit.prevent="handleLogin">
      <el-form-item>
        <el-input
          v-model="username"
          placeholder="账号"
          autocomplete="username"
          :disabled="loading"
        />
      </el-form-item>
      <el-form-item>
        <el-input
          v-model="password"
          type="password"
          placeholder="密码"
          show-password
          autocomplete="current-password"
          :disabled="loading"
        />
      </el-form-item>
      <el-checkbox v-model="rememberLogin" class="login-form__remember" :disabled="loading">
        记住登录状态
      </el-checkbox>
      <el-button class="login-form__submit" native-type="submit" :loading="loading">
        登 录
      </el-button>
      <p v-if="errorMessage" class="login-form__error">{{ errorMessage }}</p>
      <div class="login-form__links">
        <el-button link :disabled="loading" @click="showForgotPassword">忘记密码?</el-button>
        <el-button link :disabled="loading" @click="handleRegister">注册新账号</el-button>
      </div>
    </el-form>
  </section>
</template>

<style scoped>
.login-form {
  width: 100%;
  max-width: 440px;
  min-height: 520px;
  padding: 56px 48px 48px;
  box-sizing: border-box;
  border-radius: 10px;
  background: var(--el-color-white);
  box-shadow: var(--el-box-shadow-dark);
  color: var(--app-neutral-900);
}

.login-form__title {
  margin: 0 0 40px;
  font-size: var(--app-font-size-key-data);
  font-weight: var(--app-font-weight-bold);
  color: var(--app-neutral-900);
}

.login-form__body :deep(.el-form-item) {
  margin-bottom: 28px;
}

.login-form__body :deep(.el-input__wrapper) {
  min-height: 44px;
  padding: 0 4px;
  border-radius: 0;
  background: transparent;
  box-shadow: 0 1px 0 0 var(--app-neutral-300);
}

.login-form__body :deep(.el-input__wrapper.is-focus) {
  box-shadow: 0 1px 0 0 var(--app-primary);
}

.login-form__body :deep(.el-input__inner) {
  color: var(--app-neutral-900);
}

.login-form__body :deep(.el-input__inner::placeholder) {
  color: var(--app-neutral-500);
}

.login-form__remember {
  --el-checkbox-text-color: var(--app-neutral-700);
  --el-checkbox-bg-color: var(--el-color-white);
  --el-checkbox-input-border-color: var(--app-neutral-400);
  height: auto;
  margin-bottom: 40px;
  font-size: var(--el-font-size-base);
}

.login-form__submit {
  width: 100%;
  height: 48px;
  border: none;
  font-size: var(--el-font-size-medium);
  color: var(--el-color-white);
  background: linear-gradient(
    90deg,
    color-mix(in srgb, var(--app-primary) 40%, var(--el-color-black)),
    color-mix(in srgb, var(--app-primary) 22%, var(--el-color-black))
  );
}

.login-form__submit:hover,
.login-form__submit:focus-visible {
  color: var(--el-color-white);
  background: linear-gradient(
    90deg,
    color-mix(in srgb, var(--app-primary) 52%, var(--el-color-black)),
    color-mix(in srgb, var(--app-primary) 32%, var(--el-color-black))
  );
}

.login-form__error {
  margin: 12px 0 0;
  font-size: var(--el-font-size-extra-small);
  color: var(--el-color-danger);
}

.login-form__links {
  display: flex;
  justify-content: space-around;
  margin-top: 32px;
}

.login-form__links .el-button {
  font-size: var(--el-font-size-base);
  color: var(--app-neutral-700);
}

.login-form__links .el-button:hover {
  color: var(--app-primary);
}
</style>
