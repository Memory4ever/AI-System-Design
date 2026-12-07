# 2024-01-04 Books 写后独立复核

复核者：Aquinas（非日报作者、非这两段书稿写者）。本次只验北京时间 2024-01-03 来源窗中的两项既定写入；对读[独立 PRE](INDEPENDENT_BOOKS_PRE.md)、[日报 §3–4](../../04/README.md#3-候选与判断)、精确 v1、工作树实际差分和写后正文相邻论证。两处通过；不签整日，不修改书稿或报告。

## Ch24：通过

- `SF-2024-ARXIV-2401-01008` / `MULTIMODAL-GENERATIVE-PARADIGMS`。[实际 Ch24](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#不改生成目标时预测计算值仍是一层新的近似) 唯一实体段落位于既有“先分辨被替代的 producer”与学习式 feature predictor 之间，补的是不同于旧 residual、旧整层输出和当前 feature 预测的一个操作点。对读[精确 v1 §3–5](https://arxiv.org/html/2401.01008v1#S3)：从 Q/K 得到的 attention map 才是缓存状态；保原步网格，复用步仍以旧 map 读取当步 V；PHAST 按层决定是否重算，不是整步跳过。写后没有把旧 map 当旧 V 或旧输出，也没搬用原文的晚复用启发作通则。
- Table 2 的 SD1.5/DPM++ 20 步、13 步和 PHAST：FID 27.11、27.39、27.95；PHAST 对未扰动轨迹 PSNR 23.02，13 步为 17.16，不能冲销 FID 反退或 Fig. 6 的细节损失。饱和 A40 46 GB、连续 5 分钟的每图均值和单图总显存是不同协议；12157 MiB 不是单独 map 大小。书稿只保留两笔成本分账及净费不合时刷新或完整求值，没有吞吐/P95、显存节约、生成质量或不同 sampler 保证。日报 §3/§4 的采用对象及限制与实际段落一致；待作者把旧“待写后复核”更新为此 POST。

## Ch22：通过

- `SF-2024-ARXIV-2401-01325` / `MODEL-LONG-CONTEXT`。[实际 Ch22](../../../../../books/part-02-model/22-long-context.md#共同前提先验证目标距离上的位置有效性) 唯一实体段位于“模型有效性不等于系统容量”之后、CoPE 以查询改变距离单位之前；[Ch13](../../../../../books/part-02-model/13-position-encoding.md#选择位置接口还要固定任务与训练史) 继续拥有 LaMPE 按长度校准位置与局部粒度的论证。对读 [Self-Extend v1 §3.2/Fig. 3](https://arxiv.org/html/2401.01325v1#S3.SS2)：邻窗保相对距离，远端分组并平移接缝；合并的是未归一分数，只对完整因果可见集合做一次 softmax。同一分母会改变近邻的归一权重；没有两套已经归一的输出，也没因此淘汰远 token 或缩 KV。
- 精确 v1 §4/Table 2 的作者设置，Vicuna 16K 底座下 Self-Extend 16K→25K 的 Qasper 35.16→34.42；PG19 只读测试书首句；v1 未给 FlashAttention 加速/同长度服务证明。书稿保留远端分辨率折损、相位/组大小/窗口条件、近远分测及回到已验位置或窗口的退路。日报 §3/§4 得出同样的有限采用，不重复 Ch13 推导，不扩成稀疏计算、服务容量或统一增益；同样只需作者同步签收投影。
