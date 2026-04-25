"""
配置文件
"""

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """应用配置"""

    model_config = SettingsConfigDict(
        env_file=".env", case_sensitive=True, extra="ignore"
    )

    # 数据库配置
    DATABASE_URL: str = (
        "postgresql+psycopg://postgres:postgres@localhost:5432/hot_monitor"
    )

    # API配置
    API_HOST: str = "0.0.0.0"
    API_PORT: int = 8000
    API_RELOAD: bool = True
    API_TITLE: str = "全网热点监控系统"
    API_VERSION: str = "1.0.0"
    API_ACCESS_PARAM: str = ""
    API_ACCESS_KEY: str = ""
    # 爬虫调度配置
    CRAWLER_INTERVAL_MINUTES: int = 60

    # 支持的平台列表
    SUPPORTED_PLATFORMS: list = [
        "weibo",
        "zhihu",
        "douyin",
        "baidu",
        "douban",
        "hupu",
        "ifeng",
        "kuaishou",
        "thepaper",
        "tieba",
        "toutiao",
        "reddit",
    ]


settings = Settings()
