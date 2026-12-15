"""巡检与任务发现（借鉴 Claude Duet 的调度节奏）。

三段式节拍：每早 briefing → 每隔 N 小时巡检 → 沉寂线程跟进。
不常驻轮询，每轮是独立的一次"看一眼所有连接的应用"。
"""
from __future__ import annotations

from dataclasses import dataclass, field

from sources import Event, fetch_events

_task_seq = 0


@dataclass
class Task:
    id: str
    source: str
    action: str
    summary: str
    stale: bool = False
    follow_up: bool = False   # 是否为本轮升级的"沉寂跟进"
    status: str = "discovered"


def discover_tasks(round_no: int) -> list[Task]:
    """把一轮事件转成候选任务；stale 事件升级为 follow_up 并提示。"""
    global _task_seq
    tasks = []
    for ev in fetch_events(round_no):
        _task_seq += 1
        t = Task(
            id=f"T{_task_seq:03d}",
            source=ev.source,
            action=ev.action,
            summary=ev.summary,
            stale=ev.stale,
            follow_up=ev.stale,
        )
        if ev.stale:
            # 沉寂跟进：不是新任务，而是把上一轮的提醒升级
            t.summary += " → [跟进] 已沉寂，建议本轮处理"
        tasks.append(t)
    return tasks


def morning_briefing() -> list[str]:
    """每早 briefing：日程摘要 + 首要任务（演示用静态内容）。"""
    return [
        "📋 今日 briefing",
        "  - 10:00 团队站会（日历）",
        "  - 供应商报价单待回复（邮件，沉寂中）",
        "  - 建议首要任务：起草报价回复 → 草稿会自动生成供审阅",
    ]


def run_round(round_no: int) -> list[Task]:
    print(f"\n⏰ 第 {round_no} 轮巡检（模拟每 4 小时一次）")
    tasks = discover_tasks(round_no)
    for t in tasks:
        tag = "🔁 沉寂跟进" if t.follow_up else "🆕 新任务"
        print(f"  {tag} {t.id} [{t.source}/{t.action}] {t.summary}")
    return tasks
