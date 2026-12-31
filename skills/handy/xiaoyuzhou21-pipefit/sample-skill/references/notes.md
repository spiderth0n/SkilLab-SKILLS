# 参考说明

本文件被 `SKILL.md` 以 Markdown 链接引用，用来演示
`pipefit skill validate` 的引用存在性检查：引用必须指向
包内真实存在的文件，路径大小写须与实际文件名完全一致。

## frontmatter 字段速查

- `name`（必填）：小写 kebab-case，长度 2–64 字符，
  应与文件夹名一致。
- `description`（必填）：10–1024 字符，写清做什么、何时触发。
- `version`（可选）：语义化版本，如 `0.1.0`。
- `license`（可选）：SPDX 标识符，如 `MIT`。
- `tags`（可选）：逗号分隔的小写标签，最多 10 个。

## 常见错误

- 缺少 `description`：校验器报 PF-SKILL-E025。
- 引用了不存在的文件：校验器报 PF-SKILL-E030。
- 正文中出现下载即执行之类的危险指令：校验器按
  P0 阻断级报 PF-SKILL-E040，打包会被拒绝。
- 文件夹中混入隐藏文件或符号链接：分别报
  PF-SKILL-E011 与 PF-SKILL-E013。

完整规则见项目文档 `docs/skill-pack.md`（内部文件名，
正文命名为 pipefit skill）。
