# Design: Multi-Search Service MVP

> 日期：2026-04-09 | 状态：待确认

## 架构

```
[React 前端] → [FastAPI 后端] → [DuckDuckGo]
                     │          → [Brave Search]
                     ↓
                  [Redis 缓存]
```

## 目录结构

```
multi-search-service/
├── multi-search-service/
│   ├── backend/
│   │   ├── app/
│   │   │   ├── __init__.py
│   │   │   ├── main.py          # FastAPI 入口
│   │   │   ├── config.py        # 配置管理
│   │   │   ├── models.py        # Pydantic 模型
│   │   │   ├── search/
│   │   │   │   ├── __init__.py
│   │   │   │   ├── base.py      # 搜索引擎基类
│   │   │   │   ├── duckduckgo.py
│   │   │   │   └── brave.py
│   │   │   ├── cache.py         # Redis 缓存层
│   │   │   └── aggregator.py    # 结果聚合去重
│   │   ├── requirements.txt
│   │   └── Dockerfile
│   └── frontend/
│       ├── src/
│       │   ├── App.jsx
│       │   ├── components/
│       │   │   ├── SearchBar.jsx
│       │   │   ├── ResultCard.jsx
│       │   │   └── ResultList.jsx
│       │   └── services/
│       │       └── api.js
│       ├── package.json
│       └── Dockerfile
├── tests/
│   ├── unit/
│   └── integration/
├── docker-compose.yml
├── .env.example
├── .gitignore
├── LICENSE
├── README.md
└── README_CN.md
```

## API 设计

### 搜索

```
GET /api/search?q={query}&engines={ddg,brave}&limit=20

Response:
{
  "query": "搜索词",
  "results": [
    {
      "title": "标题",
      "url": "https://...",
      "snippet": "摘要",
      "source": "duckduckgo|brave",
      "score": 0.95
    }
  ],
  "total": 42,
  "cached": false,
  "elapsed_ms": 1234
}
```

### 搜索历史

```
GET /api/history?limit=20

Response:
{
  "history": [
    {
      "query": "搜索词",
      "timestamp": "2026-04-09T05:00:00Z",
      "result_count": 42
    }
  ]
}
```

### 健康检查

```
GET /api/health → {"status": "ok", "redis": "connected"}
```

## 核心模块设计

### 搜索引擎基类

```python
class BaseSearchEngine(ABC):
    @abstractmethod
    async def search(self, query: str, limit: int) -> list[SearchResult]: ...
    
    @property
    @abstractmethod
    def name(self) -> str: ...
```

### 缓存策略

- Key: `search:{sha256(query+engines+limit)}`
- TTL: 1小时
- 仅缓存成功结果

### 聚合算法

1. 按域名+标题相似度去重（保留 source 标记）
2. 按出现次数 + 引擎权重排序
3. 去重后按 score 降序返回

## 配置

| 环境变量 | 说明 | 默认值 |
|---------|------|--------|
| REDIS_URL | Redis 连接 | redis://localhost:6379 |
| BRAVE_API_KEY | Brave Search API Key | (必填) |
| CACHE_TTL | 缓存时间（秒） | 3600 |
| MAX_RESULTS | 最大结果数 | 50 |
| SEARCH_TIMEOUT | 搜索超时（秒） | 10 |

## Docker Compose

```yaml
services:
  backend:
    build: ./multi-search-service/backend
    ports: ["8000:8000"]
    env_file: .env
    depends_on: [redis]
  
  frontend:
    build: ./multi-search-service/frontend
    ports: ["3000:3000"]
    depends_on: [backend]
  
  redis:
    image: redis:7-alpine
    ports: ["6379:6379"]
```
