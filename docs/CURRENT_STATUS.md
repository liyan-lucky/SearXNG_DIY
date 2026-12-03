# 当前仓库状态

更新时间：2026-12-03

## 定位

`SearXNG_DIY` 是 SearXNG 搜索引擎的定制化 CI 镜像仓库，为 `ComicReader_Rules` 项目的域名发现和规则生成 workflow 提供禁用 limiter、启用 JSON API 的 SearXNG 服务容器。

## 镜像地址

```text
ghcr.io/liyan-lucky/searxng_diy:latest
```

## 与官方镜像的区别

| 配置项 | 官方镜像 | 本镜像 |
|--------|----------|--------|
| `server.limiter` | `true`（JSON API 返回 403） | `false` |
| `search.formats` | 仅 `html` | `html` + `json` |
| 搜索引擎 | 部分禁用 | 通用搜索加百度、咚漫和腾讯动漫公开站内搜索 |

## 当前构建状态

- 基础镜像：Dockerfile 固定官方镜像摘要
- 自定义配置：`settings.yml`
- CI/CD：推送到 `main` 分支自动构建并推送到 GHCR
- 发布门槛：运行候选镜像，验证 JSON 搜索、两个站点的精确书名和聚合结果，再发布镜像

## 目录职责

- `Dockerfile`：镜像构建文件，基于官方镜像追加配置
- `settings.yml`：SearXNG 主配置文件
- `engines/comic_sites.py`：咚漫与腾讯动漫公开作品搜索
- `tests/smoke_search.py`：容器和公开站点集成验证
- `.github/workflows/publish.yml`：CI/CD 自动构建和推送
- `docs/`：文档、状态、规范和维护说明

## 合规边界

本仓库仅维护 SearXNG 配置和构建文件。不包含付费 API 密钥、用户数据、搜索日志或受保护资源。不鼓励将本镜像用于违反搜索引擎服务条款的大规模自动化爬取。

任何功能、配置或流程变化时，必须同步更新本文件、根 README 和相关维护文档。
