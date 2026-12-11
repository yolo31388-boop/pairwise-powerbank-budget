# pairwise-powerbank-budget

## 场景

在商场借共享充电宝，柜子显示有四个空位，扫码之后弹出一个坏的

## 说明

这是一个业务项目，入口在 fullstack/pipeline.py。请根据需求修复现有实现，并保持现有目录结构与接口约定。

## 接口

- prepare(items)：可选的批量预处理。
- process(batch, options=None)：处理一批业务记录，返回与 batch 等长的结果列表。
- reset()：清理跨批状态。
