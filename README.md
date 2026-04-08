# Multi Search Service

[中文文档](README_CN.md)

A unified search aggregation service that queries multiple search engines in parallel and combines results.

## Features

- 🔍 **Multi-engine search** — DuckDuckGo + Brave Search in parallel
- ⚡ **Redis caching** — Cached results return in <100ms
- 🎯 **Result aggregation** — Deduplication + ranking across engines
- 📜 **Search history** — Track your past searches
- 🐳 **Docker Compose** — One command to start everything

## Quick Start

```bash
# 1. Clone
git clone https://github.com/atyou2happy/multi-search-service.git
cd multi-search-service

# 2. Configure
cp .env.example .env
# Edit .env, add your BRAVE_API_KEY (get one free at https://brave.com/search/api/)

# 3. Start
docker compose up -d

# 4. Open
# Frontend: http://localhost:3000
# Backend API: http://localhost:8000/docs
```

## Configuration

| Variable | Description | Default |
|----------|-------------|---------|
| `REDIS_URL` | Redis connection | `redis://localhost:6379` |
| `BRAVE_API_KEY` | Brave Search API key | (required) |
| `CACHE_TTL` | Cache TTL in seconds | `3600` |
| `MAX_RESULTS` | Max results per query | `50` |
| `SEARCH_TIMEOUT` | Timeout per engine (sec) | `10` |

## Tech Stack

- **Backend**: FastAPI + uvicorn
- **Cache**: Redis 7
- **Frontend**: React + Vite
- **Search**: duckduckgo-search + Brave Search API

## License

MIT
