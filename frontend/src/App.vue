<script setup lang="ts">
import { computed, onMounted } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { useAuth } from './hooks/useAuth'

const route = useRoute()
const router = useRouter()
const { loggedIn, user, logoutUser, loadCurrentUser } = useAuth()
const isLogin = computed(() => route.path === '/login')
const displayName = computed(() => user.value?.username || '已登录')
const avatarText = computed(() => user.value?.username?.slice(0, 1).toUpperCase() || 'U')

const menus = [
  { path: '/chat', label: '智能问答' },
  { path: '/knowledge', label: '知识库' },
  { path: '/graph', label: '图谱' },
  { path: '/admin', label: '管理' },
]

function handleLogout() {
  logoutUser()
  void router.push('/login')
}

onMounted(() => {
  if (loggedIn.value && !user.value) {
    void loadCurrentUser()
  }
})
</script>

<template>
  <router-view v-if="isLogin" />
  <el-container v-else class="app-shell">
    <el-aside width="200px" class="app-shell__aside">
      <div class="app-shell__brand">历史文化问答</div>
      <el-menu :default-active="route.path" router>
        <el-menu-item v-for="item in menus" :key="item.path" :index="item.path">
          {{ item.label }}
        </el-menu-item>
      </el-menu>
    </el-aside>
    <el-container>
      <el-header class="app-shell__header">
        <el-avatar
          v-if="loggedIn"
          :size="28"
          class="app-shell__avatar"
          :title="displayName"
        >
          {{ avatarText }}
        </el-avatar>
        <span v-else>未登录</span>
        <el-button text @click="handleLogout">退出登录</el-button>
      </el-header>
      <el-main>
        <router-view />
      </el-main>
    </el-container>
  </el-container>
</template>

<style scoped>
.app-shell {
  min-height: 100vh;
  background: var(--el-bg-color);
}

.app-shell__aside {
  border-right: 1px solid var(--el-border-color);
}

.app-shell__brand {
  height: 56px;
  display: flex;
  align-items: center;
  padding: 0 20px;
  font-size: var(--app-font-size-subtitle);
  font-weight: var(--app-font-weight-bold);
}

.app-shell__header {
  display: flex;
  align-items: center;
  justify-content: flex-end;
  gap: 8px;
  border-bottom: 1px solid var(--el-border-color);
}

.app-shell__avatar {
  background: var(--el-color-primary);
  color: var(--el-color-white);
}
</style>
