# 全网热点监控系统

基于 FastAPI + PostgreSQL 的全网热点监控系统，支持微博、抖音、知乎、百度等多个平台的热点数据抓取和API服务。

## 功能特性

- 🕷️ 支持11个主流平台热点抓取
- ⏰ 自动定时抓取（可配置间隔）
- 📊 RESTful API接口
- 💾 PostgreSQL数据存储
- 📝 完整的API文档（Swagger）

## 技术栈

- **Web框架**: FastAPI
- **数据库**: PostgreSQL
- **ORM**: SQLAlchemy
- **定时任务**: APScheduler
- **数据验证**: Pydantic

## 快速开始

### 1. 安装依赖

```bash
pip install -r requirements.txt
```

### 2. 配置数据库

复制环境变量示例文件：

```bash
cp .env.example .env
```

编辑 `.env` 文件，配置数据库连接：

```env
DATABASE_URL=postgresql://username:password@localhost:5432/hot_monitor
```

### 3. 初始化数据库

```bash
python init_db.py
```

### 4. 启动服务

```bash
python app/main.py
```

或使用 uvicorn：

```bash
uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
```

服务启动后：
- API文档: http://localhost:8000/docs
- 健康检查: http://localhost:8000/health

## API接口

### 获取支持的平台列表

```http
GET /api/v1/hot/platforms
```

### 获取指定平台最新热点

```http
GET /api/v1/hot/{platform}?limit=50
```

参数：
- `platform`: 平台名称（weibo, zhihu, douyin等）
- `limit`: 返回数量（1-100，默认50）

### 获取指定平台历史热点

```http
GET /api/v1/hot/{platform}/history?hours=24&limit=100
```

参数：
- `platform`: 平台名称
- `hours`: 查询最近N小时（1-168，默认24）
- `limit`: 返回数量（1-500，默认100）

### 获取所有平台最新热点

```http
GET /api/v1/hot/all/latest
```

## 支持的平台

- 微博 (weibo)
- 知乎 (zhihu)
- 抖音 (douyin)
- 百度 (baidu)
- 豆瓣 (douban)
- 虎扑 (hupu)
- 凤凰网 (ifeng)
- 快手 (kuaishou)
- 澎湃新闻 (thepaper)
- 百度贴吧 (tieba)
- 今日头条 (toutiao)
- Reddit (reddit)

## 配置说明

在 `config.py` 或 `.env` 文件中可配置：

```python
# 数据库配置
DATABASE_URL=postgresql://user:pass@localhost:5432/dbname

# API配置
API_HOST=0.0.0.0
API_PORT=8000

# 爬虫调度配置
CRAWLER_INTERVAL_MINUTES=60  # 抓取间隔（分钟）
```

## 项目结构

```
backend/
├── spider/              # 爬虫模块
├── app/
│   ├── main.py         # FastAPI应用入口
│   ├── database.py     # 数据库连接
│   ├── models.py       # 数据库模型
│   ├── schemas.py      # Pydantic模型
│   ├── crud.py         # 数据库操作
│   ├── api/
│   │   └── v1/
│   │       └── hot.py  # 热点API
│   └── tasks/
│       ├── crawlers.py # 爬虫封装
│       └── scheduler.py # 定时任务
├── config.py           # 配置文件
├── init_db.py          # 数据库初始化
├── .env.example        # 环境变量示例
└── requirements.txt    # 依赖列表
```

## 开发说明

### 添加新平台

1. 在 `spider/` 目录下创建新平台的爬虫模块
2. 在 `config.py` 的 `SUPPORTED_PLATFORMS` 中添加平台名称
3. 在 `app/tasks/crawlers.py` 的 `PLATFORM_MODULES` 中添加映射

### 数据库管理

删除所有表：

```bash
python init_db.py drop
```

## 注意事项

- 部分平台（如微博）需要配置有效的Cookie
- 建议根据平台反爬策略调整抓取频率
- 生产环境建议使用进程管理工具（如supervisor、systemd）
