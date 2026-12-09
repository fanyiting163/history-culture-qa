# web-DDD 规则说明（本仓库）

这些规则**只约束 `frontend/` 前端编码**，不约束 `backend/`、`scripts/`、语料处理或数据库。

- 全部 `.mdc` 已设 `alwaysApply: false`，并通过 `globs` 限定到 `frontend/**`。
- `document/` 下的 `.md` 是参考文档，不是全局 Cursor 规则；仅在做对应前端模块时按需查阅。
- Client 层 HTTP 优先用本项目 `frontend/src/api/http.ts`，不要引入源项目 `@hisi/fetch-request`。
