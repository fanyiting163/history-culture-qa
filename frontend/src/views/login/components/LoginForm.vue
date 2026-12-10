<script setup lang="ts">
type Props = {
  formTitle: string
  submitLabel: string
  username: string
  password: string
  rememberLogin: boolean
  loading: boolean
  errorMessage: string
  isLoginMode: boolean
}

defineProps<Props>()

const emit = defineEmits<{
  'update:username': [value: string]
  'update:password': [value: string]
  'update:rememberLogin': [value: boolean]
  submit: []
  switchToRegister: []
  switchToLogin: []
}>()

function updateUsername(value: string): void {
  emit('update:username', value)
}

function updatePassword(value: string): void {
  emit('update:password', value)
}

function updateRememberLogin(value: string | number | boolean): void {
  emit('update:rememberLogin', value === true)
}

function emitSubmit(): void {
  emit('submit')
}

function emitSwitchToRegister(): void {
  emit('switchToRegister')
}

function emitSwitchToLogin(): void {
  emit('switchToLogin')
}
</script>

<template>
  <section class="login-form">
    <h2 class="login-form__title">{{ formTitle }}</h2>
    <el-form class="login-form__body" @submit.prevent="emitSubmit">
      <el-form-item>
        <el-input
          :model-value="username"
          placeholder="账号"
          autocomplete="username"
          :disabled="loading"
          @update:model-value="updateUsername"
        />
      </el-form-item>
      <el-form-item>
        <el-input
          :model-value="password"
          type="password"
          placeholder="密码"
          show-password
          autocomplete="current-password"
          :disabled="loading"
          @update:model-value="updatePassword"
        />
      </el-form-item>
      <el-checkbox
        :model-value="rememberLogin"
        class="login-form__remember"
        :disabled="loading"
        @update:model-value="updateRememberLogin"
      >
        记住登录状态
      </el-checkbox>
      <el-button class="login-form__submit" native-type="submit" :loading="loading">
        {{ submitLabel }}
      </el-button>
      <p v-if="errorMessage" class="login-form__error">{{ errorMessage }}</p>
      <div class="login-form__links">
        <el-button v-if="isLoginMode" link :disabled="loading" @click="emitSwitchToRegister">
          注册新账号
        </el-button>
        <el-button v-else link :disabled="loading" @click="emitSwitchToLogin">返回登录</el-button>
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
