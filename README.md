# SearXNG 定制化 CI 镜像

为 GitHub Actions 工作流定制的 SearXNG 镜像，预配置 limiter 禁用、JSON API 启用、多搜索引擎。

中文漫画搜索会同时查询咚漫和腾讯动漫的公开站内搜索，返回作品详情链接。可以用 `!dongcomic`、`!qqcomic` 单独查询。这些链接表示找到了作品，章节的访问情况由下游另行验证。

## 仓库名

```text
liyan-lucky/SearXNG_DIY
```

## 当前状态

当前事实以 [`docs/CURRENT_STATUS.md`](docs/CURRENT_STATUS.md) 为准。该文件记录镜像地址、与官方镜像区别、构建状态、目录职责和合规边界。

## 与官方镜像的区别

| 配置项 | 官方镜像 | 本镜像 |
|--------|----------|--------|
| `server.limiter` | `true`（JSON API 返回 403） | `false` |
| `search.formats` | 仅 `html` | `html` + `json` |
| 搜索引擎 | 部分禁用 | Google/Bing/DDG/Brave/Qwant/Startpage/Mojeek 全部启用 |

## 镜像地址

```text
ghcr.io/liyan-lucky/searxng_diy:latest
```

## 使用方式

### GitHub Actions Service Container

```yaml
jobs:
  my-job:
    runs-on: ubuntu-latest
    services:
      searxng:
        image: ghcr.io/liyan-lucky/searxng_diy:latest
        ports:
          - 8080:8080
        options: --health-cmd "wget -qO- http://localhost:8080/healthz || curl -sf http://localhost:8080/ || exit 1" --health-interval 10s --health-timeout 5s --health-retries 10
    steps:
      - name: 测试 SearXNG
        run: |
          curl -s "http://searxng:8080/search?q=test&format=json" | head -c 200
```

### 本地测试

```bash
docker build -t searxng-diy .
docker run -d -p 8080:8080 searxng-diy
curl "http://localhost:8080/search?q=漫画&format=json"
```

## 自动构建

推送到 `main` 分支会自动触发 CI 构建并推送到 GHCR。

首次使用需在 GitHub 仓库 Settings → Packages 中确认镜像可见性（Public/Private）。

## 目录结构

```text
Dockerfile                        镜像构建文件
settings.yml                      SearXNG 主配置文件
.github/workflows/publish.yml     CI/CD 自动构建和推送
docs/                             文档、状态、规范和维护说明
```

## 配置说明

- `settings.yml`：SearXNG 主配置文件，修改后推送到 main 即可自动重建镜像
- `Dockerfile`：基于 `searxng/searxng:latest`，COPY 配置文件并确保 limiter 禁用
- 如需修改搜索引擎列表或搜索行为，编辑 `settings.yml` 即可

详细文档：

```text
docs/CURRENT_STATUS.md          当前仓库状态
docs/development_standards.md   仓库开发规范
docs/maintenance.md             日常维护说明
docs/审计与排错记录.md          审计与排错记录
```

## 合规声明

本仓库仅维护 SearXNG 配置和构建文件。不包含付费 API 密钥、用户数据、搜索日志或受保护资源。不鼓励将本镜像用于违反搜索引擎服务条款的大规模自动化爬取。

SearXNG 及其搜索引擎均为各自权利人的独立项目和服务。本仓库与 SearXNG 项目、搜索引擎厂商或任何被搜索网站没有从属、授权、赞助或背书关系。

使用者应自行确认其所在地区的法律法规、搜索引擎服务条款以及数据采集合规要求，并自行承担使用风险。

## 贡献要求

贡献者提交 PR 或 Issue 时，应确认提交内容由自己原创，或已取得合法授权。不接受付费 API 密钥、绕过限制配置或未授权第三方内容。

详见 [`CONTRIBUTING.md`](CONTRIBUTING.md)。

## 权利人请求

如果你是搜索引擎厂商、SearXNG 项目或其他权益的权利人，并认为本仓库中的配置或镜像存在问题，请通过 GitHub Issue 联系维护者。

## License

本仓库采用 MIT License。上游 SearXNG 采用 AGPL-3.0 许可证。仓库内第三方内容如另有许可证或来源说明，以对应文件中的说明为准。
