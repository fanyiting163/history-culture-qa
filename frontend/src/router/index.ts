import { createRouter, createWebHistory } from 'vue-router'
import { TOKEN_STORAGE_KEY } from '../api/http'
import ChatView from '../views/ChatView.vue'
import KnowledgeView from '../views/KnowledgeView.vue'
import GraphView from '../views/GraphView.vue'
import AdminView from '../views/AdminView.vue'
import LoginView from '../views/LoginView.vue'

const router = createRouter({
  history: createWebHistory(),
  routes: [
    { path: '/', redirect: '/login' },
    { path: '/login', component: LoginView },
    { path: '/chat', component: ChatView },
    { path: '/knowledge', component: KnowledgeView },
    { path: '/graph', component: GraphView },
    { path: '/admin', component: AdminView },
  ],
})

router.beforeEach((to) => {
  const hasToken = Boolean(localStorage.getItem(TOKEN_STORAGE_KEY))
  if (!hasToken && to.path !== '/login') {
    return '/login'
  }
  if (hasToken && to.path === '/login') {
    return '/chat'
  }
  return true
})

export default router
