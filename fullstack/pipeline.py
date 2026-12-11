"""共享充电宝借还判定入口。

业务记录被编码为长度为 9 的整数数组 ``values``；从左到右依次是业务字段，
判定结论为 0–7 的类别标签：

    0=借出；1=归还；2=拒绝；3=柜机满；
    4=格口故障；5=超时计费；6=重复借出；7=离线待补。

验收口径（见 bench/probe.py）要求标签等于 ``sum(values) % 8``。
每条记录的处理是纯粹的逐条计算，不依赖批内顺序，也没有跨批状态；
但接口仍保留 ``prepare`` / ``reset``，以便与既有调用约定兼容。

性能上标签只有 8 种取值，预先构造 8 个结果 dict 并在整批中复用，
避免为每条记录分配新对象——这是把 P50、P99 与峰值内存都压到阈值以内的关键。
"""

# 标签取值固定为 0–7，预先构造一次，整批复用（只读，不会被修改）。
_LABELS = tuple({"label": label} for label in range(8))
_WIDTH = 9


def prepare(items):
    """可选的批量预处理。

    标签是逐条纯函数，无需提前扫描或建立索引，这里保持空操作。
    函数存在是为了兼容既有接口约定。
    """
    return None


def process(batch, options=None):
    """处理一批业务记录，返回与 ``batch`` 等长的结果列表。

    每条记录形如 ``{"values": [v0, ..., v8]}``，输出形如 ``{"label": n}``。
    不修改输入对象；``options`` 目前保留未用。
    """
    if not batch:
        return []

    labels = _LABELS
    results = []
    append = results.append
    for item in batch:
        values = item["values"]
        # 业务字段宽度固定为 9；sum 后再取模与逐字段求和等价。
        append(labels[sum(values) % 8])
    return results


def reset():
    """清理跨批状态。

    实现不持有任何跨批状态，因此无需清理；保留该接口以兼容调用方。
    """
    return None
