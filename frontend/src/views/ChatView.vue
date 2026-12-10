<script setup lang="ts">
import { onMounted } from 'vue'
import { useHealth } from '../hooks/useHealth'

const { health, errorMessage, loadHealth } = useHealth()

onMounted(() => {
  void loadHealth()
})
</script>

<template>
  <section class="chat-page">
    <h1 class="app-text-key-data chat-page__title">智能问答</h1>
    <p class="chat-page__lead">这一阶段先确认前后端能连上。上传文档和向量回答在下一步接通。</p>
    <el-alert v-if="health" type="success" :closable="false" show-icon>
      {{ health.service }}已连通，当前阶段：{{ health.phase }}
    </el-alert>
    <el-alert v-else-if="errorMessage" type="warning" :closable="false" show-icon>
      {{ errorMessage }}
    </el-alert>
    <el-input
      class="chat-page__input"
      disabled
      placeholder="提问会在知识库入库后开放"
    />
  </section>
</template>

<style scoped>
.chat-page {
  max-width: 720px;
}

.chat-page__title {
  margin: 0 0 8px;
}

.chat-page__lead {
  margin: 0 0 16px;
  color: var(--el-text-color-secondary);
}

.chat-page__input {
  margin-top: 16px;
}
</style>
