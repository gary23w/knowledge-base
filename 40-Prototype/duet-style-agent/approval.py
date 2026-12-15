"""分级审批（借鉴 Claude Duet 的"打扰经济学"）。

- 高影响操作（发送/付款/订会）→ need-confirm，必须人工确认
- 白名单常设权限 → auto-approved，自动放行但留审计日志（可回滚）
- 其余 → need-confirm（默认保守）

核心指标：审批请求数 / 总任务数 = 打扰率，目标是靠白名单降低它。
"""
from __future__ import annotations

import json
from dataclasses import dataclass, field
from datetime import datetime
from pathlib import Path

from agent import Task


@dataclass
class ApprovalRecord:
    task_id: str
    action: str
    decision: str          # auto-approved / need-confirm / deferred
    reason: str
    timestamp: str = field(default_factory=lambda: datetime.now().isoformat(timespec="seconds"))


class ApprovalGate:
    def __init__(self, config_path: str | Path = "config.json"):
        cfg = json.loads(Path(config_path).read_text(encoding="utf-8"))
        self.standing: set[str] = set(cfg["standing_permissions"])
        self.high_impact: set[str] = set(cfg["high_impact_actions"])
        self.log: list[ApprovalRecord] = list()
        self.pending: list[Task] = list()   # 等待人工确认的任务

    def review(self, task: Task) -> ApprovalRecord:
        """对单个任务做出审批决定，返回审计记录。"""
        if task.action in self.high_impact:
            decision, reason = "need-confirm", "高影响操作，强制人工确认"
        elif task.action in self.standing:
            decision, reason = "auto-approved", "常设权限白名单，自动放行（留审计可回滚）"
        else:
            decision, reason = "need-confirm", "未列入白名单，默认保守确认"
        if decision == "need-confirm":
            self.pending.append(task)
        rec = ApprovalRecord(task.id, task.action, decision, reason)
        self.log.append(rec)
        return rec

    def stats(self, total_tasks: int) -> dict:
        """核心指标：审批请求数与打扰率。"""
        confirm = sum(1 for r in self.log if r.decision == "need-confirm")
        return {
            "总任务数": total_tasks,
            "审批请求数": confirm,
            "自动放行数": total_tasks - confirm,
            "打扰率": f"{confirm / total_tasks:.0%}" if total_tasks else "n/a",
        }
