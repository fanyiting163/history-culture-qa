<script setup lang="ts">
type FeatureItem = {
  key: 'search' | 'relation' | 'reasoning'
  title: string
  description: string
}

const features: FeatureItem[] = [
  { key: 'search', title: '智能检索', description: '快速定位篇目与注释' },
  { key: 'relation', title: '知识关联', description: '建立人物作品关系网络' },
  { key: 'reasoning', title: '问答推理', description: '生成可溯源回答' },
]
</script>

<template>
  <section class="login-hero">
    <h1 class="login-hero__title">唐诗智能问答系统</h1>
    <p class="login-hero__lead">RAG检索 + 知识图谱 + 历史文化问答</p>
    <ul class="login-hero__features">
      <li v-for="item in features" :key="item.key" class="login-hero__feature">
        <svg class="login-hero__icon" viewBox="0 0 24 24" aria-hidden="true">
          <template v-if="item.key === 'search'">
            <rect x="4" y="4" width="16" height="16" rx="3" />
            <path d="M9 9l3 3-3 3M13 15h3" />
          </template>
          <template v-else-if="item.key === 'relation'">
            <circle cx="12" cy="12" r="8" />
            <path d="M12 7v5l3 2" />
          </template>
          <template v-else>
            <path d="M20 12v6a2 2 0 0 1-2 2H6a2 2 0 0 1-2-2V6a2 2 0 0 1 2-2h8" />
            <path d="M9 11l3 3 8-8" />
          </template>
        </svg>
        <div>
          <p class="login-hero__feature-title">{{ item.title }}</p>
          <p class="login-hero__feature-desc">{{ item.description }}</p>
        </div>
      </li>
    </ul>
  </section>
</template>

<style scoped>
.login-hero {
  color: var(--el-color-white);
}

.login-hero__title {
  margin: 0 0 16px;
  font-size: calc(var(--app-font-size-key-data) * 2.2);
  font-weight: var(--app-font-weight-bold);
  line-height: var(--app-line-height-compact);
  letter-spacing: 3px;
  color: var(--el-color-white);
}

.login-hero__lead {
  margin: 0 0 48px;
  font-size: calc(var(--el-font-size-large) * 1.45);
  color: var(--el-color-white);
}

.login-hero__features {
  display: flex;
  flex-wrap: wrap;
  gap: 16px;
  margin: 0;
  padding: 0;
  list-style: none;
}

.login-hero__feature {
  display: flex;
  align-items: flex-start;
  gap: 12px;
  min-width: 168px;
  padding: 18px 20px;
  border: 1px solid color-mix(in srgb, var(--el-color-white) 18%, transparent);
  border-radius: 8px;
  background: color-mix(in srgb, var(--el-color-white) 8%, transparent);
  backdrop-filter: blur(6px);
}

.login-hero__icon {
  flex: none;
  width: 22px;
  height: 22px;
  fill: none;
  stroke: currentColor;
  stroke-width: 1.6;
  stroke-linecap: round;
  stroke-linejoin: round;
}

.login-hero__feature-title {
  margin: 0 0 8px;
  font-size: var(--el-font-size-large);
  font-weight: var(--app-font-weight-bold);
  line-height: var(--app-line-height-compact);
}

.login-hero__feature-desc {
  margin: 0;
  font-size: var(--el-font-size-medium);
  color: color-mix(in srgb, var(--el-color-white) 75%, transparent);
}
</style>
