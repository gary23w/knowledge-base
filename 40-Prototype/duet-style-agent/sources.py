"""mock 数据源：模拟 Claude Duet 连接的应用（邮箱/日历/群聊）。

每轮巡检时返回新的"事件"，任务发现逻辑据此生成候选任务。
"""
from __future__ import annotations

import random
from dataclasses import dataclass


@dataclass
class Event:
    source: str      # 来源应用：email / calendar / chat
    action: str      # 建议的后续动作（如 send_email / draft_reply）
    summary: str     # 人类可读摘要
    stale: bool = False  # 是否为"上一轮就出现、至今未处理"的沉寂线程


# 固定脚本 + 少量随机，保证演示可复现
_SCRIPT = [
    Event("calendar", "book_meeting", "客户 A 想约下周二 15:00 的电话会"),
    Event("email", "draft_reply", "供应商发来报价单，需要起草回复"),
    Event("chat", "summarize_meeting", "产品群里刚结束一场评审，需要纪要"),
]

_RANDOM_POOL = [
    Event("email", "send_email", "账单提醒：逾期账单需要发送催款邮件"),
    Event("email", "make_payment", "订阅续费提醒：需完成一笔付款"),
    Event("calendar", "book_meeting", "团队周会时间冲突，需要改期"),
    Event("chat", "draft_reply", "老板在群里 @ 我要数据，需要起草回复"),
]


def fetch_events(round_no: int) -> list[Event]:
    """第 1 轮返回固定脚本；之后每轮随机抽 1~2 条，并复现上一轮未处理项为 stale。"""
    events: list[Event] = []
    if round_no == 1:
        events.extend(_SCRIPT)
    else:
        # 随机事件
        for e in random.sample(_RANDOM_POOL, k=random.randint(1, 2)):
            events.append(e)
        # 沉寂线程：固定复现一条，标记 stale
        stale = Event("email", "draft_reply", "供应商报价单仍未回复（上一轮已发现）", stale=True)
        events.append(stale)
    return events
