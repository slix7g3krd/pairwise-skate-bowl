# pairwise-skate-bowl

## 领域

游戏、图形与多媒体

## 主题

滑板碗池研磨状态与回放

## 说明

板面连续扫掠、研磨状态复位、输入时间重采样。

初始状态下 `game/skate.py` 中所有函数抛出 `NotImplementedError`，测试全部失败。
修复实现后运行：

```bash
python -m pytest -q
```

期望全部通过。
