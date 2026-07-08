## 变更类型

- [ ] 配置变更（settings.yml）
- [ ] 构建文件变更（Dockerfile）
- [ ] CI/CD 变更（workflow）
- [ ] 文档变更

## 文件放置检查

- [ ] 新文件放在了正确的目录
- [ ] 根目录没有新增不应出现的文件

## 合规检查

- [ ] 不包含付费 API 密钥或私有令牌
- [ ] 不包含绕过限制的配置
- [ ] 第三方来源已记录

## 测试

- [ ] 本地构建测试通过（`docker build`）
- [ ] JSON API 可用（`curl .../search?q=test&format=json`）
