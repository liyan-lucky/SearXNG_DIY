# SearXNG CI Image

为 GitHub Actions 工作流定制的 SearXNG 镜像，预配置 limiter 禁用、JSON API 启用、多搜索引擎。

## 与官方镜像的区别

| 配置项 | 官方镜像 | 本镜像 |
|--------|----------|--------|
| `server.limiter` | `true`（JSON API 返回 403） | `false` |
| `search.formats` | 仅 `html` | `html` + `json` |
| 搜索引擎 | 部分禁用 | Google/Bing/DDG/Brave/Qwant/Startpage/Mojeek 全部启用 |

## 使用方式

### GitHub Actions Service Container

```yaml
jobs:
  my-job:
    runs-on: ubuntu-latest
    services:
      searxng:
        image: ghcr.io/<your-username>/searxng-ci:latest
        ports:
          - 8080:8080
    steps:
      - name: Test SearXNG
        run: |
          curl -s "http://searxng:8080/search?q=test&format=json" | head -c 200
```

### 本地测试

```bash
docker build -t searxng-ci .
docker run -d -p 8080:8080 searxng-ci
curl "http://localhost:8080/search?q=漫画&format=json"
```

## 推送到 GHCR

推送到 `main` 分支会自动触发 CI 构建并推送到 GHCR。

首次使用需在 GitHub 仓库 Settings → Packages 中确认镜像可见性（Public/Private）。

镜像地址格式：

```
ghcr.io/<owner>/searxng-ci:latest
```

## 配置说明

- `settings.yml`：SearXNG 主配置文件，修改后推送到 main 即可自动重建镜像
- `Dockerfile`：基于 `searxng/searxng:latest`，COPY 配置文件并确保 limiter 禁用
- 如需修改搜索引擎列表或搜索行为，编辑 `settings.yml` 即可
