# 合规审计记录

## 当前结论

本仓库当前定位为 SearXNG 搜索引擎的定制化 CI 镜像仓库，为 `ComicReader_Rules` 项目的域名发现和规则生成 workflow 提供 JSON API 可用的 SearXNG 服务容器。

## 已检查项目

- README 已包含项目定位、使用方式、配置说明和合规边界；
- LICENSE 已补充 MIT 许可；
- DISCLAIMER.md 已补充免责声明；
- CONTRIBUTING.md 已补充贡献者来源和内容边界要求；
- SECURITY.md 已补充安全反馈范围；
- THIRD_PARTY_NOTICES.md 已补充第三方来源登记要求；
- NOTICE.md 已补充商标和项目独立性声明；
- COPYRIGHT 已补充版权归属和禁止提交内容说明。

## 镜像内容检查

当前镜像基于 `searxng/searxng:latest` 官方镜像，仅追加自定义 `settings.yml` 配置文件：

- `server.limiter: false` — 禁用 API 速率限制，允许 CI 环境中 JSON API 正常访问；
- `search.formats: [html, json]` — 启用 JSON 输出格式；
- 启用 Google、Bing、DuckDuckGo、Brave、Qwant、Startpage、Mojeek 等公开搜索引擎。

镜像不包含：

- 任何付费 API 密钥或令牌；
- 用户数据、搜索历史或日志持久化；
- 漫画图片、章节正文、付费内容或受保护资源；
- 反爬绕过、登录伪造、验证码破解或专有客户端协议模拟代码。

## 仍需长期注意

1. 上游 `searxng/searxng` 镜像更新后，应及时重建本镜像以获取安全补丁；
2. `settings.yml` 中不应添加任何付费 API 密钥或私有令牌；
3. 不应将本镜像用于违反搜索引擎服务条款的大规模自动化爬取；
4. 如搜索引擎厂商提出合规要求，应及时调整引擎配置或移除相关引擎；
5. 不建议在仓库描述、README 或 Release 中使用"破解""绕过限制"等表述。

## 风险评级

- 许可证缺失风险：已处理；
- README 法律声明不足风险：已处理；
- 上游镜像安全风险：需定期跟踪上游更新；
- 搜索引擎服务条款风险：无法通过仓库文档完全消除，建议收到厂商请求后及时调整配置；
- 密钥泄露风险：当前未发现，但需确保 `settings.yml` 中不添加任何密钥。
