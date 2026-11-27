# GEO Agent Audit Lite (开源 Lite 版)

> 创作者爱发电主页 / Afdian Creator Page：**https://afdian.com/a/dismuse**

零第三方依赖、纯 Python 3.10+ 标准库实现的 **网站 AI Agent 友好度与 `llms.txt` / `robots.txt` / `mcp.json` 快速体检工具**，用于快速识别 HTML Soft-404 假阳性幻觉。

## 实测背景（10 个国内主流技术与 AI 平台）
基于 MIT 开源探测引擎 `Octopus agent-ready-radar` 对 `afdian.com`、`mbd.pub`、`xiaobot.net`、`v2ex.com`、`juejin.cn`、`sspai.com`、`deepseek.com`、`moonshot.cn`、`coze.cn`、`feishu.cn` 的实测：
- `/robots.txt` 有效率 **10/10 (100.0%)**
- `/llms.txt`、`/llms-full.txt`、`/agents.md`、`/.well-known/mcp.json`、`/.well-known/mcp`、`/.well-known/ai-plugin.json` 有效率均为 **0/10 (0.0%)**
- 其中 `llms.txt`、`agents.md` 与 MCP 路径共产生 **25/25 (100.0%)** 的朴素 HTTP 200 假阳性（24/25 为 HTML/跳转/登录页幻觉）。

## 快速开始
```bash
python geo_lite.py --domains example.com
python geo_lite.py --self-test
```

## Lite（开源） vs Pro（完整工具包）
| 功能 | Lite（本仓库 MIT 开源） | Pro v1.0（[爱发电主页](https://afdian.com/a/dismuse)） |
| :--- | :---: | :---: |
| `/robots.txt`、`/llms.txt`、`/.well-known/mcp.json` 基础检测 | ✅ | ✅ |
| HTML Soft-404 假阳性识别 | ✅ | ✅ |
| 完整 `Octopus agent-ready-radar` 批量并发扫描引擎 | — | ✅ |
| 中文化 HTML 可视化体检报告 + `llms.txt` / `robots.txt` 优化模板 | — | ✅ |

> 开源致谢：探测思想与基准参考自 MIT 开源项目 `miuuyy/Octopus-SI-OS`。本项目由 AI 辅助研发，并已通过自动化单元测试验证。
