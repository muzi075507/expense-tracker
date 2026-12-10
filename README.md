# 极简记账本 (Expense Tracker)

命令行记一笔支出，按月汇总：总共花了多少、哪类花得最多。

## 用法

```bash
# 记一笔
python expense_tracker.py add 35 餐饮 --note 午饭

# 看本月汇总
python expense_tracker.py month

# 看指定月份
python expense_tracker.py month 2026-11

# 列出最近 10 笔
python expense_tracker.py list
```

`month` 输出示例：

```
2026-12：共 3 笔，总支出 150.00 元
  日用：100.00 元（67%）
  餐饮：50.00 元（33%）
```

## 数据

- 记录存在 `expenses.csv`（脚本同目录），是个人数据，已在 `.gitignore` 中排除，不会提交。
- `expenses.example.csv` 是格式示例，可复制为 `expenses.csv` 开始用。

## 运行测试

```bash
python -m unittest test_expense_tracker.py -v
```

## License

MIT
