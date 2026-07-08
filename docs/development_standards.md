# 仓库开发规范

当前事实入口：`docs/CURRENT_STATUS.md`。

## 1. 分支原则

```text
main    主工作分支，所有修改和构建结果直接维护在这里。
```

## 2. 根目录白名单

根目录只允许以下文件：

```text
README.md
LICENSE
.gitignore
.editorconfig
Dockerfile
settings.yml
COMPLIANCE.md
DISCLAIMER.md
CONTRIBUTING.md
SECURITY.md
NOTICE.md
COPYRIGHT
THIRD_PARTY_NOTICES.md
MAINTAINERS.md
```

根目录只允许以下目录：

```text
.github/
docs/
```

其他脚本、临时文件、压缩包不得放在根目录。

## 3. 目录职责

```text
.github/workflows/    CI/CD workflow
docs/                 文档、状态、规范和维护说明
```

## 4. 配置变更规范

- `settings.yml` 中不得添加付费 API 密钥或私有令牌；
- 启用新搜索引擎前，应确认该引擎无需密钥且不违反服务条款；
- 禁用引擎时，应在 `settings.yml` 中显式标记 `disabled: true`，而非直接删除；
- 变更后应本地测试或触发 CI 构建验证。

## 5. Dockerfile 变更规范

- 基础镜像必须使用 `searxng/searxng:latest`；
- 只允许 COPY 配置文件和必要的 sed 替换；
- 不允许安装额外软件包或执行复杂构建步骤；
- 保持镜像层尽可能少。

## 6. 文档同步要求

以下内容变化时，必须同步更新 `docs/CURRENT_STATUS.md`、`README.md` 和相关专项文档：

- 镜像地址或标签策略；
- 配置项变更；
- CI/CD workflow 变更；
- 下游依赖关系变化。
