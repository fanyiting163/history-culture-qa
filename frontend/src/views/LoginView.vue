<script setup lang="ts">
import axios from 'axios'
import { ref } from 'vue'
import { useRouter } from 'vue-router'
import { useAuth } from '../hooks/useAuth'

const router = useRouter()
const { submitLogin, submitRegister } = useAuth()

const username = ref('')
const password = ref('')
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

async function handleAuth(mode: 'login' | 'register') {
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
      await submitLogin(payload)
    } else {
      await submitRegister(payload)
    }
    await router.push('/chat')
  } catch (error: unknown) {
    errorMessage.value = extractErrorMessage(error)
  } finally {
    loading.value = false
  }
}

function handleLogin() {
  void handleAuth('login')
}

function handleRegister() {
  void handleAuth('register')
}

function navigateBack() {
  void router.push('/chat')
}
</script>

<template>
  <main class="login-page">
    <el-card class="login-card">
      <h1 class="login-card__title">账号登录</h1>
      <p class="login-card__lead">使用账号登录或注册新用户，注册密码至少 8 位。</p>
      <el-form label-position="top" @submit.prevent="handleLogin">
        <el-form-item label="账号">
          <el-input v-model="username" autocomplete="username" :disabled="loading" />
        </el-form-item>
        <el-form-item label="密码">
          <el-input
            v-model="password"
            type="password"
            show-password
            autocomplete="current-password"
            :disabled="loading"
          />
        </el-form-item>
        <div class="login-card__actions">
          <el-button type="primary" native-type="submit" :loading="loading">登录</el-button>
          <el-button :loading="loading" @click="handleRegister">注册</el-button>
          <el-button :disabled="loading" @click="navigateBack">返回</el-button>
        </div>
      </el-form>
      <p v-if="errorMessage" class="login-card__error">{{ errorMessage }}</p>
    </el-card>
  </main>
</template>

<style scoped>
.login-page {
  min-height: 100vh;
  display: grid;
  place-items: center;
  background: var(--el-bg-color-page);
}

.login-card {
  width: 380px;
}

.login-card__title {
  margin: 0 0 8px;
  font-size: var(--app-font-size-key-data);
  font-weight: var(--app-font-weight-bold);
  color: var(--el-text-color-primary);
}

.login-card__lead {
  margin: 0 0 16px;
  color: var(--el-text-color-secondary);
}

.login-card__actions {
  display: flex;
  gap: 8px;
}

.login-card__error {
  margin: 16px 0 0;
  color: var(--el-color-danger);
}
</style>
