# Claude 新手上手助手

让 AI 带你一步步完成网络检查、旧配置核查、官方登录、身份验证、订阅和使用验收。能记录进度，下次说“继续”就从未完成处接着做。

**适合：**以 Windows 电脑＋iPhone 为主的个人用户；已有网络、账号或订阅的人可以跳过相应步骤。Mac 提供操作分支，但这份整理没有重新进行 Mac 全流程实测。

**这是一份给 AI 使用的操作说明，不是 Claude 客户端，也不会单独自动注册或付款。**开始配置之前，需要一个已经能工作的 AI 助手。Claude 尚未可用时，建议用 Codex 带着操作。

## 最简单的安装办法

把下面整段发给 Codex：

```text
请从 https://github.com/JianPeng88/claude-setup-guide 安装
skills/claude-setup-guide 这份 Skill。
先检查文件内容，再按当前 Codex 的 Skill 安装方式安装。
不要执行服务器安装、代理修改或账号清理；这次只安装 Skill。
如果已有同名版本，先备份再更新。安装后告诉我如何启动。
```

安装后新开一个聊天，发：

```text
使用 $claude-setup-guide 带我配置 Claude。我是新手。
先检查我已经具备什么，已经完成的不要重做。
一次只告诉我一个需要动手的步骤，说明在哪里点、成功是什么样。
每完成一步保存进度；密码、验证码、证件和付款由我自己处理。
```

以后继续：`使用 $claude-setup-guide 继续上次进度，先复查当前状态。`

## 下载后安装

[下载完整 ZIP](https://github.com/JianPeng88/claude-setup-guide/archive/refs/heads/main.zip)，解压后把文件夹交给 AI，并说“阅读安装说明，帮我安装里面的 Skill”。不要把整个仓库当成 Skill；实际入口是 `skills/claude-setup-guide/SKILL.md`。

有 Python 3.10 或更新版本时，也可在解压目录运行：

```powershell
python install.py --agent codex
```

安装助手只复制本包。已存在时会停止；需要更新时用 `--update`，旧版本会先完整备份在目标 skills 目录旁边的 `claude-setup-guide-backups` 中。无管理员权限要求。

Codex 目标选择：优先使用 `CODEX_HOME/skills`；否则复用现有 `~/.agents/skills` 或 `~/.codex/skills`；新环境使用 `~/.agents/skills`。如果当前工具明确给出不同目录，以它为准，可让 AI 使用 `--target-root` 指定 skills 根目录。

Claude Code 用户运行 `python install.py --agent claude-code`，然后在新会话使用 `/claude-setup-guide`。该方式要求 Claude Code 本身已经能工作。只有网页聊天、不能读写本机的 AI，可以按 [新手说明](QUICKSTART.md) 指路，但不能声称替你操作过电脑。

## 包含什么

| 模块 | 作用 |
|---|---|
| 起步与进度 | 识别设备、已有配置、实际需求，决定从哪开始 |
| 网络 | 已有节点诊断；可选自建 VPS、域名、TLS 节点、Clash 和 iPhone 配置 |
| 旧配置 | 浏览器、桌面客户端、Claude Code、第三方 API 的限定范围检查与备份清理 |
| 登录与验证 | 官方登录、浏览器错误、真实证件验证、申诉入口 |
| 订阅 | 区分 Apple、Google Play 和网页账单；买礼品卡前检查条件 |
| 使用与维护 | 网页/Code 验收、恢复购买、到期维护和常见故障 |

## 分享前和使用前知道这几点

- 整理者反馈自己已成功使用约一个月；这是个人使用记录，不是未来可用性或账号不受限的保证。
- 网络连通、身份验证、服务地区资格、支付和会员权益是不同的检查。美国 IP 不会自动改变账号资格或礼品卡适用地区。
- 不要求新手照搬旧教程里的时区、价格或页面按钮。实际使用时由 AI 查看当前官方说明和你的屏幕。
- 本包没有私人节点、邮箱、密码、证件、API 密钥或浏览器数据，也没有复制第三方教程全文。
- 本包的安装和验证不包含真实购买、申请账号或上传证件。付款前核实当前价格、周期、账号和地区条件。

版本：`1.0.0`。整理日期：`2026-12-11`。来源与验证边界见 [sources.md](skills/claude-setup-guide/references/sources.md)。
