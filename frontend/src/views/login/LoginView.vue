<script setup lang="ts">
import { useRouter } from 'vue-router'
import { useLoginForm } from '../../hooks/useLoginForm'
import LoginForm from './components/LoginForm.vue'
import LoginHero from './components/LoginHero.vue'

type GraphNodeLabel = {
  text: string
  left: string
  top: string
  muted?: boolean
}

const router = useRouter()
const {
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
} = useLoginForm()

const graphNodeLabels: GraphNodeLabel[] = [
  { text: '诗人', left: '18.4%', top: '24.3%' },
  { text: '作品', left: '6.3%', top: '58.5%' },
  { text: '意象', left: '19.5%', top: '63.2%' },
  { text: '典故', left: '38.1%', top: '77.3%' },
  { text: '朝代', left: '20.2%', top: '85%', muted: true },
]

async function handleSubmitAuthForm(): Promise<void> {
  const submitted = await submitAuthForm()
  if (submitted) {
    await router.push('/chat')
  }
}
</script>

<template>
  <main class="login-page">
    <div class="login-page__stage" aria-hidden="true">
      <span
        v-for="label in graphNodeLabels"
        :key="label.text"
        class="login-page__node-label"
        :class="{ 'login-page__node-label--muted': label.muted }"
        :style="{ left: label.left, top: label.top }"
      >
        {{ label.text }}
      </span>
    </div>
    <div class="login-page__content">
      <login-hero class="login-page__hero" />
      <login-form
        v-model:username="username"
        v-model:password="password"
        v-model:remember-login="rememberLogin"
        :form-title="formTitle"
        :submit-label="submitLabel"
        :loading="loading"
        :error-message="errorMessage"
        :is-login-mode="isLoginMode"
        @submit="handleSubmitAuthForm"
        @switch-to-register="switchToRegister"
        @switch-to-login="switchToLogin"
      />
    </div>
  </main>
</template>

<style scoped>
.login-page {
  position: relative;
  min-height: 100vh;
  overflow: hidden;
  isolation: isolate;
  background: var(--el-color-black);
}

/* 背景层铺满视口，节点文字按图片比例定位，所以使用绝对定位覆盖，不参与文档流 */
.login-page__stage {
  position: absolute;
  top: 50%;
  left: 50%;
  z-index: -1;
  width: max(100vw, calc(100vh * 16 / 9));
  height: max(100vh, calc(100vw * 9 / 16));
  transform: translate(-50%, -50%);
  background: url('../../assets/LoginView/login-bg.jpg') center / 100% 100% no-repeat;
}

.login-page__node-label {
  position: absolute;
  transform: translate(-50%, -50%);
  font-size: var(--el-font-size-medium);
  font-weight: var(--app-font-weight-bold);
  color: var(--el-color-white);
  text-shadow: 0 0 8px color-mix(in srgb, var(--el-color-success) 80%, transparent);
  white-space: nowrap;
}

.login-page__node-label--muted {
  font-weight: var(--app-font-weight-regular);
  color: color-mix(in srgb, var(--el-color-white) 70%, transparent);
  text-shadow: none;
}

.login-page__content {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 48px;
  min-height: 100vh;
  padding: 0 13vw 0 9vw;
  box-sizing: border-box;

  @media (max-width: 991px) {
    flex-direction: column;
    justify-content: center;
    padding: 48px 24px;
  }
}

.login-page__hero {
  margin-top: -4vh;

  @media (max-width: 991px) {
    margin-top: 0;
  }
}
</style>
