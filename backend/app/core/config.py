from pathlib import Path
from pydantic_settings import BaseSettings, SettingsConfigDict

ROOT_DIR = Path(__file__).resolve().parents[3]
ROOT_ENV = ROOT_DIR / ".env"


class Settings(BaseSettings):
    app_name: str = "历史文化智能问答系统"
    cors_origins: list[str] = ["http://localhost:5173", "http://127.0.0.1:5173"]
    database_url: str = "postgresql+psycopg://hcqa:hcqa@localhost:5432/hcqa"
    jwt_secret: str
    jwt_expire_minutes: int = 10080

    # 1. 新增：LLM 与 Embedding 配置映射
    llm_base_url: str = "https://api.deepseek.com/v1"
    llm_api_key: str = ""
    llm_model: str = "deepseek-chat"
    llm_temperature: float = 0.2

    embedding_provider: str = "api"  # "api" 或 "local"
    embedding_base_url: str = "https://api.siliconflow.cn/v1"
    embedding_api_key: str = ""
    embedding_model: str = "BAAI/bge-m3"

    # 2. 新增：索引相对路径与检索超参
    chroma_dir: str = "data/chroma"
    bm25_index_path: str = "data/indexes/bm25.pkl"
    retrieval_top_k: int = 5
    retrieval_candidate_k: int = 20
    rrf_k: int = 60
    rrf_dense_weight: float = 1.0
    rrf_bm25_weight: float = 1.0

    model_config = SettingsConfigDict(env_file=ROOT_ENV, env_file_encoding="utf-8", extra="ignore")

    # 3. 新增：永远解析到仓库根目录的绝对 Path 属性
    def _resolve_root_path(self, raw: str) -> Path:
        p = Path(raw)
        return p if p.is_absolute() else ROOT_DIR / p

    @property
    def chroma_dir_path(self) -> Path:
        return self._resolve_root_path(self.chroma_dir)

    @property
    def bm25_index_file(self) -> Path:
        return self._resolve_root_path(self.bm25_index_path)


settings = Settings()