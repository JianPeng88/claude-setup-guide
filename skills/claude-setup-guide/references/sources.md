# 来源、日期与验证边界

首次整理于 2026-12-11，v1.1.0 更新于 2026-12-14。

## 依据

本包以使用者的 Windows＋iPhone 配置、登录、身份验证、Apple 订阅操作记录及排错经验为线索，独立编写成给 AI 的流程。使用者反馈已经成功使用约一个月；这不是独立长期测试报告。

原参考文章介绍了 VPS、分流、设备检查、注册、身份验证、Apple 付款、Code 和验收。作者发布的网络 Skill 可见 [2004Aurora/zt-skill](https://github.com/2004Aurora/zt-skill)。本包未捆绑该 Skill、脚本或文章全文，不依赖朋友另装它。v1.0.1 根据实际使用反馈补充了独立编写的 VPS 执行手册、持续执行与工具分工、网络单独目标和进度字段；不是把另一台电脑的工具权限复制过来。

v1.1.0 根据分享者本机保留的购机和部署记录、域名解析记录、选中的 Clash 配置与官方商品列表，核对洛杉矶精简版和桌面分流。只收录公开商品信息与去除私人参数的模板。阿里云 DNS 记录证明使用了已有域名解析，不能据此指定购买域名的平台或后缀。

## 哪些经验不能扩大成保证

| 观察/记录 | 可得结论 | 不能据此保证 |
|---|---|---|
| 个人节点、Clash、iPhone 曾连接成功 | 这套技术路径曾可行 | 所有供应商/地区/账号都可用 |
| 指定 Windows 浏览器做过只读检查 | 当时检查范围内的发现 | 全机所有软件和浏览器都已清理 |
| DNS/WebRTC 配置曾修改并做核心测试 | 配置及核心路径当时通过部分检查 | 所有浏览器泄漏结果已复测通过 |
| Persona 显示完成 | 该身份流程完成 | 永久资格、付款、套餐及账号状态都通过 |
| 使用者反馈稳定使用约一个月 | 个案使用反馈 | 后续不会受限 |
| 这次包验证 | Skill 结构、文档链接、安装逻辑、隐私检查 | 新 VPS/新账号/新付款的完整真机验收 |

本包没有执行自动清理脚本。有关备份清理流程是在用户逐次授权后由 AI 根据当前环境实施。

## 重要官方来源

使用时重查以下来源；页面改名或重定向时从官方站内重新定位。套餐、支持地区、证件类型和页面按钮会变，不冻结为永久事实。

- Claude：[登录](https://claude.ai/)、[下载](https://claude.com/download)、[支持地区政策](https://www.anthropic.com/legal/supported-regions)、[帮助中心](https://support.claude.com/)、[身份验证](https://support.claude.com/en/articles/14328960-identity-verification-on-claude)、[服务状态](https://status.claude.com/)。
- Claude Code：[安装](https://code.claude.com/docs/en/setup)、[认证](https://code.claude.com/docs/en/authentication)、[Skills](https://code.claude.com/docs/en/skills)。
- Apple：[改区](https://support.apple.com/zh-cn/118283)、[礼品卡兑换](https://support.apple.com/zh-cn/118242)、[余额用途](https://support.apple.com/zh-cn/118245)、[付款方式](https://support.apple.com/zh-cn/111741)、[取消订阅](https://support.apple.com/zh-cn/118428)。
- 网络：[Clash Verge Rev](https://github.com/clash-verge-rev/clash-verge-rev/releases)、[Mihomo DNS](https://wiki.metacubex.one/en/config/dns/)、[Xray 文档](https://xtls.github.io/)、[Xray 官方安装器](https://github.com/XTLS/Xray-install)、[Let's Encrypt 验证方式](https://letsencrypt.org/docs/challenge-types/)。
- 整合安装器：[mack-a/v2ray-agent](https://github.com/mack-a/v2ray-agent)。普通 TLS 方案与安装器入口在 2026-12-14 重新查阅；每次真实部署仍需审阅选定版本与运行结果。
- [丽萨主机 9929 一期](https://lisahost.com/cart.php?gid=12) 的精简版订购按钮对应 `pid=65`。2026-12-14 核对了列表及按钮，未下单。退款有限制，参见 [服务条款](https://lisahost.com/index.php/announcements/2/Terms-Of-Service.html)。首期和续费需查看当次结算条件。
- Codex 安装位置参考：[OpenAI 官方 CLI 的 Skill 安装说明](https://developers.openai.com/api/reference/cli)。当前宿主已提供的 skills 根目录优先；本包兼容已存在的 `.codex/skills` 与新版 `.agents/skills`。

## 发布内容

只发布独立编写的说明、模板、核价工具、安装助手和验证文件。没有原始截图、个人邮箱、服务端 IP/域名、UUID、密钥、Cookie、收据、证件或本地备份。`node.example.com` 等为示例占位域名。

文件复制到你的电脑后可自行修改供个人或团队使用；第三方产品、商标、上游代码与网站条款仍归对应权利方。本包不代表 Anthropic、Apple 或任何网络/礼品卡商家的官方推荐。
