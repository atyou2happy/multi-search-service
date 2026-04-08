# 多搜索服务

[English](README.md)

统一的搜索聚合服务，并行查询多个搜索引擎并合并结果。

## 功能

- 🔍 **多引擎搜索** — DuckDuckGo + Brave Search 并行查询
- ⚡ **Redis 缓存** — 缓存命中 <100ms 返回
- 🎯 **结果聚合** — 跨引擎去重 + 排序
- 📜 **搜索历史** — 记录搜索记录
- 🐳 **Docker Compose** — 一键启动

## 快速开始

```bash
# 1. 克隆
git clone https://github.com/atyou2happy/multi-search-service.git
cd multi-search-service

# 2. 配置
cp .env.example .env
# 编辑 .env，添加 BRAVE_API_KEY（免费申请：https://brave.com/search/api/）

# 3. 启动
docker compose up -d

# 4. 访问
# 前端：http://localhost:3000
# 后端 API 文档：http://localhost:8000/docs
```

## 配置

| 变量 | 说明 | 默认值 |
|------|------|--------|
| `REDIS_URL` | Redis 连接 | `redis://localhost:6379` |
| `BRAVE_API_KEY` | Brave Search API 密钥 | (必填) |
| `CACHE_TTL` | 缓存时间（秒） | `3600` |
| `MAX_RESULTS` | 最大结果数 | `50` |
| `SEARCH_TIMEOUT` | 搜索超时（秒） | `10` |

## 技术栈

- **后端**: FastAPI + uvicorn
- **缓存**: Redis 7
- **前端**: React + Vite
- **搜索**: duckduckgo-search + Brave Search API

## 许可证

MIT
