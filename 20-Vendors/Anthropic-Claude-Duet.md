---
type: vendor
date: 2026-12-14
---

# Anthropic Claude Duet（主动式个人工作 Agent）

> 2026-12-09 结束 research preview，150+ 国家开放（EEA/英国/瑞士除外）。独立 App：iOS / Android / Mac / Web。
> 来源：[Changelog](https://claude.com/changelog/claude-duet-out-of-research-preview) · [帮助中心(中文)](https://support.claude.com/zh-CN/articles/17631495-开始使用-claude-duet) · [官方文章](https://claude.com/resources/articles/claude-duet-waitlist-lifted) · [36kr 报道](https://eu.36kr.com/zh/p/4107150671464201)

| 维度 | 说明 |
|---|---|
| 功能 | 主动式 Agent：全天候轮询邮箱/日历/工作群，不等指令主动捡任务干完；每早 briefing；语音/文本消息式交互；大任务产出文件（简报/财务模型/幻灯片/仪表板）；定时例程；Make 标签页集中产出，Tasks 标签页共享待办 |
| API/私有化 | 不支持。纯云服务：云端专属"云电脑"+ 远程浏览器；Mac 端可授权本地 Computer Use 与本地文件只读权限 |
| 价格 | 含在 Pro / Max / Ultra / Team 订阅内，无单独收费；Team 2026-12-17 默认开启；Enterprise 仍在私测 |
| 技术栈 | 默认 Claude Opus 5.5（长上下文）；Claude Marketplace 15,000+ Connectors/插件；复用 Claude 账户的 Memory/Skills/Connectors；主线程持久化，多频道共享记忆；可在 Duet 内拉起 Claude Project / Claude Code 会话 |
| 优点 | ① 交付成品而非步骤清单 ② 关机后云端持续运行 ③ 生态连接器长尾覆盖（无连接器站点走云浏览器）④ 预览期数据驱动调优：审批打扰减 1/3，低风险重复操作可设常设权限 ⑤ 过程透明度与跨产品总控台定位 |
| 缺点 | ① 不可私有化/无 API，企业数据出域 ② EEA/英国/瑞士合规未落地 ③ "审批减少"不等于风险降低，自主发邮件/付款仍需人工复核 ④ 依赖订阅生态，锁定 Claude 全家桶 |
| 适合场景 | 个人知识工作者/小团队的日程-邮件-群聊自动化；跨工具的会议纪要→原型/简报生成；作为跨 Claude 产品协同的入口 |

## 竞争格局
- vs OpenAI Dots / Meta Muse / xAI GrokBot：各家均从模型性能竞争转向 Personal Agent 产品化；Duet 差异化 = 云端持久运行 + 15k 连接器 + Claude Code 工程联动。

## 和我库里的对比
- vs [[_template-vendor]]：暂无同类本地/私有化 Agent 测评，后续可补充。

## 我们可以参考的点（原型/方案借鉴）

1. **三层解耦架构**（标准范式）：模型层（长上下文主力模型）× 运行时层（常驻云电脑/远程浏览器，随会话持久）× 生态层（连接器市场覆盖长尾）。做个人助理类原型时按此分层设计，替换各层为可控组件（如 Ollama + Playwright + MCP 连接器）。
2. **主动式 Agent 的调度节奏**：不是常驻轮询，而是"每早 briefing + 每隔几小时巡检 + 沉寂线程跟进"的事件驱动节拍——低成本高感知，值得在我们 40-Prototype 的 agent demo 中复刻为调度策略。
3. **打扰经济学**：把"审批请求次数"当作核心产品指标打磨（减 1/3）；对低风险重复操作引入"常设权限"白名单。我们设计人机协作审批流时应同样分级：高影响操作（发送/支付）强制确认，低风险操作默认放行可回滚。
4. **记忆与技能复用**：同一账户下 Memory/Skills/Connectors 跨产品、跨频道共享，主线程断点续跑。对应我们 70-Knowledge 概念卡/语料库的"一次沉淀、多 Agent 复用"思路。
5. **产出物形态**：交付可审阅可编辑的文件（简报/模型/幻灯片）而非聊天回复，集中在"Make"标签页。咨询交付也可借鉴：Agent 的产出按"文件级交付物 + 审阅工作流"组织。
6. **信任与合规教训**：地区性合规（EEA/UK/CH）未落地即被排除，说明隐私合规是此类产品最大阻力；我们做 30-Solutions 时应把"数据不出域/本地化部署"作为对 Duet 的核心差异化卖点。
