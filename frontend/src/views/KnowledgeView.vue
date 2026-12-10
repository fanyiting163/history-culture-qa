<template>
  <section class="knowledge-page">
    <h1 class="app-text-key-data knowledge-page__title">知识库</h1>
    <p class="knowledge-page__lead">
      上传、切分和入库走 `/api/documents`。接口已留在后端，这一步还不能写入向量库。
    </p>
    <el-upload drag disabled action="#">
      <div class="knowledge-page__upload-text">文档上传将在向量问答阶段打开</div>
    </el-upload>
  </section>
</template>

<style scoped>
.knowledge-page {
  max-width: 720px;
}

.knowledge-page__title {
  margin: 0 0 8px;
}

.knowledge-page__lead {
  margin: 0 0 16px;
  color: var(--el-text-color-secondary);
}

.knowledge-page__upload-text {
  color: var(--el-text-color-secondary);
}
</style>
