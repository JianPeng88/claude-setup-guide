# Claude 新手上手助手

让 AI 连续完成已授权的网络检查、旧配置核查、官方登录、订阅和验收，记录进度并续接。也可只搭自己的 VPS 网络，暂不登录 Claude。

**适合：**以 Windows 电脑＋iPhone 为主的个人用户；已有网络、账号或订阅的人可以跳过相应步骤。Mac 提供操作分支，但这份整理没有重新进行 Mac 全流程实测。

**这是一份给 AI 使用的操作说明，不是 Claude 客户端，也不会单独自动注册或付款。**开始配置之前，需要一个已经能工作的 AI 助手。Claude 尚未可用时，建议用 Codex 带着操作。

内置完整 VPS 路线：选购 → 域名/DNS → SSH → 服务器体检与安装 → 证书/续期 → Clash → 网络验收。无需另装 `vps-node-from-zero`；本包独立编写，没有捆绑第三方原始 Skill。实际自动操作能力取决于宿主提供的终端、联网和浏览器工具。

## 最简单的安装办法

把下面整段发给 Codex：

```text
请从 https://github.com/JianPeng88/claude-setup-guide 安装
skills/claude-setup-guide 这份 Skill。
先检查文件内容，再按当前 Codex 的 Skill 安装方式安装。
不要执行服务器安装、代理修改或账号清理；这次只安装 Skill。
如果已有同名版本，先备份再更新。安装后告诉我如何启动。
```

安装后确认加载的是 **1.0.1 或更新版**，新开一个聊天，发：

```text
使用 $claude-setup-guide，读取我的进度并检查当前工具能力。
我是新手，采用持续执行模式：先集中补齐必要信息，然后连续完成已授权的技术工作。
已经完成的不要重做；需要密码、验证码、证件、付款或新的重要授权时再暂停。
每个阶段保存进度，最后实际验证结果。
```

以后继续：`使用 $claude-setup-guide 继续上次进度，先复查当前状态。`

**只想先搭 VPS：**在上面的请求里加上“本次只搭我自己的 VPS 网络，暂不登录 Claude。已有 QuickQ 保留作回退。先读取包内 VPS 购买模块和部署执行手册，技术操作由你执行。”预算尚未提供时 AI 会询问一次，并继续可独立完成的检查与查价；购买由本人决定。

## 下载后安装

[下载完整 ZIP](https://github.com/JianPeng88/claude-setup-guide/archive/refs/heads/main.zip)，解压后把文件夹交给 AI，并说“阅读安装说明，帮我安装里面的 Skill”。不要把整个仓库当成 Skill；实际入口是 `skills/claude-setup-guide/SKILL.md`。

有 Python 3.10 或更新版本时，也可在解压目录运行：

```powershell
python install.py --agent codex
```

安装助手只复制本包。已存在时会停止；需要更新时用 `--update`，旧版本会先完整备份在目标 skills 目录旁边的 `claude-setup-guide-backups` 中。无管理员权限要求。

Codex 目标选择：优先使用 `CODEX_HOME/skills`；否则复用现有 `~/.agents/skills` 或 `~/.codex/skills`；新环境使用 `~/.agents/skills`。如果当前工具明确给出不同目录，以它为准，可让 AI 使用 `--target-root` 指定 skills 根目录。

Claude Code 用户运行 `python install.py --agent claude-code`，然后在新会话使用 `/claude-setup-guide`。该方式要求 Claude Code 本身已经能工作。只有网页聊天、不能读写本机的 AI，可以按 [新手说明](QUICKSTART.md) 指路，但不能声称替你操作过电脑。

## WorkBuddy 或其他宿主

先让宿主确认自己的用户级 Skill 目录，不把 Codex 路径直接照搬。如果本机已确认 WorkBuddy 使用 `~/.workbuddy-ai/skills/`，在解压目录的 PowerShell 中可运行：

```powershell
python install.py --target-root "$env:USERPROFILE\.workbuddy-ai\skills" --update
```

`--update` 每次更新时都要明确传入，旧版会备份；它不是后台自动更新。只更新 Skill 文件，保留 `~/claude-setup-private/progress.md` 和现有网络/账号。若 Git 克隆发生 TLS 问题，可以下载上面的官方仓库 ZIP，不关闭证书校验。

启动时说“读取已安装的 claude-setup-guide/SKILL.md，确认版本并按持续执行模式继续”。如果自然语言未触发读取，提供本机实际安装路径；不要宣称所有宿主都支持同一种 `$` 或 `/` 调用语法。安装目录正确也不等于宿主拥有浏览器或 SSH 权限，执行时需分别检查。

## 1.0.0 用户如何更新

把仓库链接发给原来的 AI，要求“阅读新版 README，使用原 Skill 目录备份更新到 1.0.1 或更新版，保留已有进度。这次仅更新 Skill，不动网络、账号和服务器。更新后确认入口版本及 `references/02a-server-runbook.md` 存在”。在新的聊天里继续原进度，不需要重新购买或搭建。

## 包含什么

| 模块 | 作用 |
|---|---|
| 起步与进度 | 识别设备、已有配置、实际需求，决定从哪开始 |
| 网络 | 独立 VPS 目标、购买比较、DNS/SSH/部署执行手册、TLS/续期、Clash 和可选 iPhone |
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

版本：`1.0.1`。更新日期：`2026-12-14`。修正网络单独目标、持续执行分工、VPS 部署细节和证据范围；来源与验证边界见 [sources.md](skills/claude-setup-guide/references/sources.md)。
