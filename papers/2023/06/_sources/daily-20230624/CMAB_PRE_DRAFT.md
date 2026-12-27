# 06-24 CMAB：Ch14 写前复核稿

拟写入 `MODEL-SELF-ATTENTION` 的「Latent Routing 是 Attention 的替代分支，不是免费等价」，在该节现有四条槽读取分支之后、「固定共享汇总与动态参数的容量边界」之前。前节回答哪些 query 能直接读历史；后节转向固定共享状态的另一种参数化。只申请这一段，不改 Ch19、Ch22 或其他 Books。作者拟稿，未写入、未获独立写前认可。

> 如果后来只需读取有限摘要，可先固定一小组可学习的 bottleneck queries，再把同一历史的追加变成增量更新。[CMAB](https://arxiv.org/html/2306.12599v1#S3.SS1)对每个固定 query 保存归一化后的旧读出和旧分母的对数。若旧、新分母分别为 `C`、`C'`，就将旧读出乘 `C/C'`，再按 `exp(s_i)/C'` 合入新增 Value（`s_i` 是该 query 对新增项的分数，实际在对数尺度求比例）。只有输入仅追加、query 与投影不变、旧 K/V 不随新项重新编码，才等价于对同一固定 query 读全量历史。初始仍须扫描全部数据；槽数、宽度和读出形状固定时，更新成本随新增项数增长。更新后的槽先做槽间 self-attention，再供下一次 cross-attention 读取，下游看到的不是原始 K/V。原文只在图像补全和时序点过程任务验证取舍，不支持替换因果 LM 的任意逐 token 寻址。需要回看具体记录或换 query 重读时，仍须保留明细、检索接口或普通 Q/K/V。<!-- source-family:SF-2023-ARXIV-2306-12599 -->

精确证据：v1 §3.1、Appendix B.1 更新式（用 normalized output 与 `log(C)` 而非持久 M/L/O 的实现承诺），§4.1–4.3 Tables 2–3 两类适用任务。更新界以模型维度、槽数固定计；不采用 loss 排名、数据隐私、运行提速或 checkpoint 等价的普遍主张。
