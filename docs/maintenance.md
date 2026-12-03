# 仓库维护说明

## 1. 分支策略

```text
main    主工作分支，CI 默认从此分支构建镜像。
```

所有修改默认直接提交到 `main`。

## 2. 镜像构建流程

推送到 `main` 分支时自动触发：

```text
1. 检出代码
2. 登录 GHCR
3. 提取镜像元数据（标签：latest + commit SHA）
4. 构建候选镜像，在 GitHub 托管机器上验证 JSON API 和站内搜索结果
5. 验证成功后推送镜像到 ghcr.io/liyan-lucky/searxng_diy
```

## 3. 配置变更

修改 `settings.yml` 后推送即可自动重建镜像。常见变更：

- 启用/禁用搜索引擎
- 调整搜索参数
- 修改安全策略

**禁止**在 `settings.yml` 中添加付费 API 密钥或私有令牌。

## 4. 上游更新

当 `searxng/searxng` 上游发布安全更新时：

1. 更新 Dockerfile 内的官方镜像摘要，再触发构建
2. 验证新镜像功能正常
3. 确认下游 workflow（ComicReader_Rules）兼容

## 5. 文件放置规则

```text
Dockerfile              镜像构建文件
settings.yml            SearXNG 配置
.github/workflows/      CI/CD workflow
docs/                   文档
```

禁止在仓库根目录随意新增脚本、临时文件或二进制文件。

## 6. 下游依赖

本镜像被以下仓库引用：

```text
ComicReader_Rules/.github/workflows/generate-remote-rules.yml
ComicReader_Rules/.github/workflows/discover-domains.yml
```

镜像地址变更时，需同步更新下游 workflow 中的 `image` 引用。
