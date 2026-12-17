# 2023-12-08 Daily：两条 Cross 与 Qwen 独立准入

复核者：Pascal（非本日作者）。仅核来源日 2023-12-07 BJT 的[两条 Cross](DISCOVERY.md#cross-和-replace-主题续扫)与 72B-Chat 具名修订。不重复 [#439/#505/#539](REVISION_REVIEW_FIRST_THREE.md)，不签日报 §6。

| 材料 | 独立确版与窄处置 |
| --- | --- |
| Cross #315 [Generalized Hopfield v1](https://arxiv.org/html/2312.03012v1#Sx1.SSx5) | **准入**。独立复取 [Thu 7 Dec cond-mat](https://web.archive.org/web/20231207050913id_/https://arxiv.org/list/cond-mat/new) 200、250900 B，New #4；[Wed 6 Dec cond-mat](https://web.archive.org/web/20231206141820id_/https://arxiv.org/list/cond-mat/new) 200、236296 B，不含该 ID。v1 Results、Figs.5–8：非线性与温度影响学习过程中访问的鞍点、分叉和初始条件敏感性；两记忆分析明确区分鞍点拓扑与终态 feature→prototype 转换，两者相关而非一个证明另一个。扩大到更多记忆的结果是受限数字分类仿真，不推出同一阈值或 Transformer 的普遍分叉、生物动力学事实。 |
| Cross #346 [Invariance & Causal Representation Learning v1 §§2、4.2–4.3](https://arxiv.org/html/2312.03580v1#S4.SS2) | **准入**。唯一 v1 提交为 12-06 16:16:31Z，按同期规则最早 12-07 01:00Z；独立复取 [DataCite](https://api.datacite.org/dois/10.48550/arXiv.2312.03580) 的具名 `arxiv.content / findable` 登记为 12-07 02:27:17Z，两界均在 BJT 12-07，复用原榜 Cross 旁证而非把登记写成公告。Theorem 1 限只观察潜变量经未知单射变换形成的输入、另观察标量目标；不受限表示的可逆重参数化可由预测头抵消，预测鲁棒不能单证潜因果坐标。Theorem 2 即使真实与拟合的标量预测机制为线性且潜空间维数至少二，仍构造非线性可逆变换；不否定额外结构、多个目标或专门干预下的识别。可先对照 Ch5 的等价类与功能／坐标分界，不由该理论反例证明部署模型的内部因果。 |
| [Qwen-72B-Chat `c23acd5`](https://huggingface.co/Qwen/Qwen-72B-Chat/commit/c23acd50b623e0087fc17486f4ef98b11658ace5.diff) | **按制品纠错窄准入，建议仅报告。** 复取 [作者提交史](https://huggingface.co/api/models/Qwen/Qwen-72B-Chat/commits/main) 对应该提交 12-07 03:10:18Z（BJT 11:10:18）；补丁仅一行 `key_size`→`query.size(2)`。[该树实际文件](https://huggingface.co/Qwen/Qwen-72B-Chat/resolve/c23acd50b623e0087fc17486f4ef98b11658ace5/modeling_qwen.py) 显示已交换 query 的序列轴、仅进入非量化 KV/Torch 2 且存在 `attention_mask` 的分支；变的是展开后的 query 行数，key 列和后续非原地填充不在此 diff。只证局部形状修订，前一步空因果掩码处理不重计；未执行，不认证所有掩码、FlashAttention、量化分支、吞吐或新权重。 |

仅这些具名结果可交作者，未关闭其余来源、待比修订或全日证据。
