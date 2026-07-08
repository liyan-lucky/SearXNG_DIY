# 第三方来源说明

本文件用于记录仓库中引用或依赖的第三方来源。

## 上游依赖

| 依赖 | 版本 | 许可证 | 说明 |
|------|------|--------|------|
| searxng/searxng | latest | AGPL-3.0 | SearXNG 元搜索引擎官方镜像 |

## 配置引用

`settings.yml` 中启用的搜索引擎均为 SearXNG 内置引擎，无需额外安装或配置密钥：

| 引擎 | 说明 |
|------|------|
| Google | SearXNG 内置，无需 API 密钥 |
| Bing | SearXNG 内置，无需 API 密钥 |
| DuckDuckGo | SearXNG 内置，无需 API 密钥 |
| Brave | SearXNG 内置，无需 API 密钥 |
| Qwant | SearXNG 内置，无需 API 密钥 |
| Startpage | SearXNG 内置，无需 API 密钥 |
| Mojeek | SearXNG 内置，无需 API 密钥 |

## 贡献者要求

如提交内容参考了第三方配置、脚本、文档或模板，请在 PR 说明和本文件中补充：

- 来源名称；
- 原作者或项目；
- 原始链接；
- 许可证或授权说明；
- 修改内容说明。

## 商标声明

仓库中出现的搜索引擎名称和服务标志仅用于说明配置目标，相关权利归各自所有者所有。
