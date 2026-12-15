"""duet-style-agent 入口：演示「事件驱动巡检 + 分级审批」两小时的核心机制。

用法：
    uv run main.py             # 单次演示：briefing + 3 轮巡检 + 指标汇总
    uv run main.py --watch     # 常驻模式：按 config.json 间隔巡检（演示用秒级加速）

无第三方依赖，Python 3.12 stdlib 实现。
"""
from __future__ import annotations

import json
import sys
import time
from pathlib import Path

from agent import morning_briefing, run_round
from approval import ApprovalGate

BASE = Path(__file__).parent
CONFIG = BASE / "config.json"
DEMO_ROUNDS = 3


def run_demo(rounds: int = DEMO_ROUNDS) -> None:
    gate = ApprovalGate(CONFIG)
    print("\n".join(morning_briefing()))

    all_tasks = []
    for r in range(1, rounds + 1):
        tasks = run_round(r)
        print("  —— 审批 ——")
        for t in tasks:
            rec = gate.review(t)
            icon = "✅ 自动放行" if rec.decision == "auto-approved" else "⚠️ 需人工确认"
            print(f"  {icon}: {t.id} ({t.action}) — {rec.reason}")
            t.status = rec.decision
        all_tasks.extend(tasks)

    print("\n📊 指标汇总（核心：打扰率，目标靠白名单降低）")
    for k, v in gate.stats(len(all_tasks)).items():
        print(f"  {k}: {v}")
    print(f"  待人工确认队列: {[t.id for t in gate.pending]}")
    print("  审计日志条数:", len(gate.log))


def watch_mode() -> None:
    """常驻模式：真实按间隔巡检（演示把小时压缩为秒）。"""
    cfg = json.loads(CONFIG.read_text(encoding="utf-8"))
    interval_s = cfg["patrol_interval_hours"]  # 演示：1 小时 = 1 秒
    gate = ApprovalGate(CONFIG)
    print("👀 watch 模式启动（Ctrl+C 退出），间隔(演示):", interval_s, "秒")
    r = 0
    while True:
        r += 1
        tasks = run_round(r)
        for t in tasks:
            gate.review(t)
        try:
            time.sleep(interval_s)
        except KeyboardInterrupt:
            print("\n退出前指标：", gate.stats(r * len(tasks)))
            break


if __name__ == "__main__":
    if "--watch" in sys.argv:
        watch_mode()
    else:
        run_demo()
