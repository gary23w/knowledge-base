# duet-style-agent

参考 `../../20-Vendors/Anthropic-Claude-Duet.md` 中的第 2、3 条借鉴点，做一个最小可运行的本地原型：

- **事件驱动巡检节奏**（借鉴点 2）：不常驻轮询，而是「每早 briefing + 每隔 N 小时巡检 + 沉寂线程跟进」三段式节拍，用调度器模拟。
- **打扰经济学 / 分级审批**（借鉴点 3）：高影响操作（如发送、付款）强制人工确认；低风险重复操作进入常设权限白名单，自动放行但可回滚；审批请求数作为核心指标统计。

> 纯本地演示：无真实邮箱/日历连接，用 mock 数据源模拟「连接的应用」；LLM 调用可选（无 API Key 时走规则模式）。

## 运行

```bash
# 前置：安装 uv（https://docs.astral.sh/uv/）
cd 40-Prototype/duet-style-agent

# 安装依赖并运行（uv 会自动建 Python 3.12 环境）
uv run main.py            # 单次演示：跑 3 轮巡检，输出 briefing / 审批日志 / 指标
uv run main.py --watch    # 常驻模式：按配置间隔巡检（Ctrl+C 退出）
```

## 依赖

- Python 3.12（uv 自动管理）
- 无第三方依赖（stdlib 实现）；接真实 LLM 时再按需加 `anthropic` / `openai`

## 如何验证

1. `uv run main.py` 应依次输出：morning briefing → 第 1/2/3 轮巡检发现的任务 → 每个任务的审批结果（auto-approved / need-confirm）→ 汇总指标（任务数、审批请求数、打扰率）。
2. 白名单验证：`config.json` 中把 `send_digest_email` 加入 `standing_permissions` 后重跑，该任务应从 "need-confirm" 变为 "auto-approved"，且审批请求数下降。
3. 沉寂跟进验证：第 2 轮巡检对「上一轮未处理」的任务应标记 `follow_up` 并升级提示。

## 结构

- `main.py` — 入口与调度循环
- `agent.py` — 巡检、任务发现、沉寂跟进逻辑
- `approval.py` — 分级审批（高影响确认 / 白名单放行 / 审计日志）
- `sources.py` — mock 数据源（模拟邮件/日历/群聊）
- `config.json` — 巡检间隔、白名单、高影响操作清单
