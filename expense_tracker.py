"""极简记账本：记一笔支出，按月汇总。

数据存在 expenses.csv（本脚本同目录），每行：日期,金额,分类,备注。
属于个人数据，不会随代码提交（见 .gitignore）。

用法：
    python expense_tracker.py add 35 餐饮 --note 午饭
    python expense_tracker.py month
    python expense_tracker.py month 2026-11
    python expense_tracker.py list
"""

from __future__ import annotations

import argparse
import csv
import os
import sys
from collections import defaultdict
from datetime import date, datetime

DATA_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "expenses.csv")
HEADER = ["date", "amount", "category", "note"]


def parse_date(text: str) -> date:
    return datetime.strptime(text, "%Y-%m-%d").date()


def load(path: str = DATA_FILE) -> list[dict]:
    if not os.path.exists(path):
        return []
    with open(path, newline="", encoding="utf-8") as f:
        return sorted(csv.DictReader(f), key=lambda r: (r["date"], r["category"]))


def save(rows: list[dict], path: str = DATA_FILE) -> None:
    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=HEADER)
        writer.writeheader()
        writer.writerows(rows)


def add_expense(amount: float, category: str, note: str = "",
                day: date | None = None, path: str = DATA_FILE) -> dict:
    """记一笔支出。"""
    if amount <= 0:
        raise ValueError("金额必须大于 0")
    if not category.strip():
        raise ValueError("分类不能为空")
    day = day or date.today()
    row = {"date": day.isoformat(), "amount": f"{amount:.2f}",
           "category": category.strip(), "note": note}
    rows = load(path)
    rows.append(row)
    rows.sort(key=lambda r: (r["date"], r["category"]))
    save(rows, path)
    return row


def month_summary(rows: list[dict], year_month: str) -> dict:
    """某月（YYYY-MM）的汇总：总支出、笔数、按分类小计（从大到小）。"""
    datetime.strptime(year_month, "%Y-%m")
    picked = [r for r in rows if r["date"].startswith(year_month)]
    by_category: dict[str, float] = defaultdict(float)
    for r in picked:
        by_category[r["category"]] += float(r["amount"])
    total = sum(by_category.values())
    return {"month": year_month, "total": total, "count": len(picked),
            "by_category": sorted(by_category.items(), key=lambda kv: -kv[1])}


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description="极简记账本。")
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_add = sub.add_parser("add", help="记一笔支出")
    p_add.add_argument("amount", type=float, help="金额（元），如 35")
    p_add.add_argument("category", help="分类，如 餐饮、交通、日用")
    p_add.add_argument("--note", default="", help="备注，如 午饭")
    p_add.add_argument("--date", type=parse_date, default=None, help="补记日期，默认今天")

    p_month = sub.add_parser("month", help="看某月汇总")
    p_month.add_argument("year_month", nargs="?", default=date.today().strftime("%Y-%m"),
                         help="月份 YYYY-MM，默认本月")

    p_list = sub.add_parser("list", help="列出最近的记录")
    p_list.add_argument("-n", type=int, default=10, help="显示条数，默认 10")

    args = parser.parse_args(argv)

    if args.cmd == "add":
        row = add_expense(args.amount, args.category, args.note, args.date)
        print(f"已记 {row['date']}：{row['category']} {float(row['amount']):,.2f} 元"
              + (f"（{row['note']}）" if row["note"] else ""))
        return 0

    rows = load()
    if args.cmd == "month":
        s = month_summary(rows, args.year_month)
        if s["count"] == 0:
            print(f"{s['month']} 还没有记录。")
            return 0
        print(f"{s['month']}：共 {s['count']} 笔，总支出 {s['total']:,.2f} 元")
        for category, amount in s["by_category"]:
            print(f"  {category}：{amount:,.2f} 元（{amount / s['total'] * 100:.0f}%）")
        return 0

    if not rows:
        print("还没有任何记录，先用 add 记一笔。")
        return 1
    for r in rows[-args.n:]:
        print(f"{r['date']}  {r['category']}  {float(r['amount']):,.2f} 元"
              + (f"  {r['note']}" if r["note"] else ""))
    return 0


if __name__ == "__main__":
    sys.exit(main())
