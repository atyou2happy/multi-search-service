# Proposal: Multi-Search Service MVP

> 日期：2026-04-09 | 状态：待确认

## 问题描述

搜索信息时需要在多个搜索引擎之间切换，效率低且无法对比结果。需要一个统一的搜索聚合工具，一次查询多个引擎，聚合展示结果。

## 解决方案

构建一个轻量级的搜索聚合服务：
- **后端**（FastAPI）：并行查询多个搜索引擎，聚合去重，Redis 缓存
- **前端**（React）：统一搜索界面，分引擎/聚合视图切换
- **MVP 引擎**：DuckDuckGo（免费无需key）+ Brave Search（免费需key）

## 目标用户

个人使用（自托管）

## 核心价值

1. 一次搜索，多引擎结果
2. Redis 缓存减少重复请求
3. 结果去重和排序
4. 搜索历史记录

## 不做什么（MVP 排除）

- ❌ 用户认证/多用户
- ❌ SearXNG 自建集成
- ❌ 浏览器插件
- ❌ API 对外开放
- ❌ 搜索结果持久化到数据库

## 技术栈

| 组件 | 技术 |
|------|------|
| 后端 | FastAPI + uvicorn |
| 缓存 | Redis |
| 前端 | React + Vite |
| 搜索引擎 | DuckDuckGo (duckduckgo-search) + Brave Search API |
| 部署 | Docker Compose |

## 成功标准

- [ ] 输入关键词，2秒内返回聚合结果
- [ ] DuckDuckGo 和 Brave 并行查询
- [ ] 相同查询缓存命中时 <100ms 返回
- [ ] 前端简洁可用
