# Tasks: Multi-Search Service MVP

> 日期：2026-04-09 | 状态：待确认

## Task 1: 项目初始化与基础设施
**复杂度**: L1 | **模式**: Quick | **路由**: 直接编辑
- [ ] 创建 `.gitignore`、`LICENSE`（MIT）
- [ ] 创建 `README.md` + `README_CN.md`（双语模板）
- [ ] 创建 `.env.example`
- [ ] 创建 `docker-compose.yml`
- [ ] 创建 `kilo.json`
- [ ] 初始 git commit

## Task 2: 后端基础框架
**复杂度**: L2 | **模式**: Standard | **路由**: OpenCode
- [ ] 创建 `backend/app/main.py`（FastAPI 入口、CORS、路由）
- [ ] 创建 `backend/app/config.py`（环境变量管理）
- [ ] 创建 `backend/app/models.py`（SearchResult, SearchResponse, HistoryItem）
- [ ] 创建 `backend/requirements.txt`
- [ ] 创建 `backend/Dockerfile`

## Task 3: 搜索引擎模块
**复杂度**: L3 | **模式**: Standard | **路由**: Kilocode (code)
- [ ] 创建 `backend/app/search/base.py`（BaseSearchEngine 抽象基类）
- [ ] 创建 `backend/app/search/duckduckgo.py`（DuckDuckGo 实现）
- [ ] 创建 `backend/app/search/brave.py`（Brave Search 实现）
- [ ] 创建 `backend/app/search/__init__.py`（引擎注册表）

## Task 4: 缓存与聚合模块
**复杂度**: L3 | **模式**: Standard | **路由**: Kilocode (code)
- [ ] 创建 `backend/app/cache.py`（Redis 缓存，get/set/invalidate）
- [ ] 创建 `backend/app/aggregator.py`（结果去重、排序、聚合）
- [ ] 集成到 `/api/search` 路由

## Task 5: API 路由完善
**复杂度**: L2 | **模式**: Standard | **路由**: OpenCode
- [ ] 实现 `GET /api/search`（并行查询 + 缓存 + 聚合）
- [ ] 实现 `GET /api/history`（搜索历史）
- [ ] 实现 `GET /api/health`（健康检查）
- [ ] 错误处理和超时控制

## Task 6: 单元测试
**复杂度**: L2 | **模式**: Standard | **路由**: OpenCode
- [ ] 测试 DuckDuckGo 搜索（mock）
- [ ] 测试 Brave 搜索（mock）
- [ ] 测试聚合去重逻辑
- [ ] 测试缓存命中/未命中
- [ ] 测试 API 端点

## Task 7: 前端搜索界面
**复杂度**: L3 | **模式**: Standard | **路由**: Kilocode (code)
- [ ] 初始化 React + Vite 项目
- [ ] SearchBar 组件（输入框 + 搜索按钮 + 引擎选择）
- [ ] ResultCard 组件（标题、摘要、来源、链接）
- [ ] ResultList 组件（结果列表 + 加载状态）
- [ ] api.js 服务层（fetch 封装）
- [ ] App.jsx 整合

## Task 8: 前端 Dockerfile 与联调
**复杂度**: L2 | **模式**: Quick | **路由**: 直接编辑
- [ ] 创建前端 Dockerfile（Node + Nginx）
- [ ] docker-compose 联调测试
- [ ] 确认前端→后端→搜索引擎全链路通畅

## Task 9: 集成测试
**复杂度**: L2 | **模式**: Standard | **路由**: OpenCode
- [ ] 端到端搜索测试
- [ ] 缓存验证
- [ ] 多引擎并行查询验证
- [ ] 错误场景测试（超时、引擎不可用）

## Task 10: 文档与交付
**复杂度**: L1 | **模式**: Quick | **路由**: 直接编辑
- [ ] 完善 README（安装、配置、使用说明）
- [ ] GitHub 仓库描述
- [ ] 最终 QA 检查
