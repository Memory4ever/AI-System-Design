# 2023-03-22 Daily：首组九项与具名发布独立准入

复核者：Laplace（非本日报作者）。只核 [发现记录](DISCOVERY.md)指定九项、Bard、Bing Image Creator 和 NVIDIA 单一发布，不代后续证据、Books 或整日 §6。

北京来源日 03-21，UTC `[2023-03-20T16:00Z, 2023-03-21T16:00Z)`。独立重取 HTTP 200 的[实际存档公告](https://web.archive.org/web/20230321011040id_/https://arxiv.org/list/cs/new)（`/tmp/asd-march22-audit/cs-20230321011040.raw`）与作者缓存 `/tmp/asd-march22-writer/cs-first.raw` 的 SHA-256 一致，页头 `announced Tue, 21 Mar 23`，实际 952 行。按编号从 New #1–522 定位这九条完整题摘及 arXiv 家族，九份 exact v1 HTML 均实取 HTTP 200（`/tmp/asd-march22-audit`），以下链接为明确章节或表位置。公告日不替代全球首公开，未用分页未闭的 DataCite 或后版正文替此批定日。

| 原榜 / exact v1 | 准入与证据边界 |
| --- | --- |
| [#78 KGQA](https://arxiv.org/html/2303.10368v1#S5.SS1) | **保留为受控扩展及诊断，不称新 KGQA 架构。** §5.1/Table 1 固定 SimpleQuestions 问答拆分，图从 718.9 万到 2.921 亿三元组、同时邻接关系数变化；Table 3/4 分开问答准确率、分类与检索排序路径的训练/测试费用，Table 5/6 再定位子环节。例：BERT 分类测试随图规模 45.9→76.4 ms，中档 84.5，非单调；类别、候选和硬件配置须绑定，不比较不同数据榜或任意检索服务。 |
| [#110 DeAR](https://arxiv.org/html/2303.10431v1#S4.SS1) | **保留限防御性公平评价。** §4.1–4.2 加性残差用于减小特定标签表征差，不证明身份信息消失。Table 1/2 按各评价人口比较，Table 3 的 CLIP ViT-B/32 ImageNet 58.08→55.84 是零样本性能代价，不能用“相仿”抹去退步。只核方法与公开聚合，不取素材或采用个体识别。 |
| [#129 CoMAC](https://arxiv.org/html/2303.10457v1#S3.SS2) | **保留限一般持续多模态适配。** §§3.2–3.4 的模态内多增强加权、跨模态伪标签融合、历史类队列承担不同责任；§4.3 纯增强平均和去掉融合权重均有退化，Table 1 的时间顺序/均值不能替代逐域结果。该测试期更新依赖增强、历史统计和选择器成本，伪源样本不是额外真值，不取实体导航或媒体。 |
| [#132 SPDF](https://arxiv.org/html/2303.10464v1#S3.T2) | **保留。** §2.2 稀疏训练再恢复稠密更新不是部署后压缩；§3.2–3.4 区分稀疏/稠密微调及任务差异。1.3B、75% 稀疏度的约 2.5× 是 Table 2 的前后向 FLOPs 比，GPT-2 Small 相同稀疏度约 1.65×；不称通用墙钟加速，训练 token、稀疏预训练与稠密微调预算分别核。 |
| [#179 CLIP4MC](https://arxiv.org/html/2303.10571v1#S5.SS1) | **保留限普通 Minecraft 模拟。** §5.1 区分实体表征和共享帧编码后的多时间间隔运动表征，为训练奖励提供不同线索。Table 1 原 CLIP4MC R@1 11.9、MineCLIP(scratch) 12.2；作者在测试集按 R@1 选模型，不能把检索或代理相似度当独立验证的环境达成。只取普通模拟聚合、不用视频、实际动作实现或泛化到真实行动。 |
| [#250 Cheap Talk](https://arxiv.org/html/2303.10733v1#S4) | **保留限预定义玩具协作。** 在模拟环境中信号只有进入指定状态对队友有用，发现该状态与已知情况下使用通道分开。§7.1/7.3 和 Fig. 4 的 SPBMaze 消融在移除互信息或使用阶段的协作学习时回落至随机结果。该证据不含真实网络的隐蔽通道发现、突破权限、安全性或任意团队协作认证。 |
| [#256 MAST](https://arxiv.org/html/2303.10757v1#S4.T5) | **保留。** §3 对时频维度逐阶段池化，§4 重跑同可下载 AudioSet 的 AST：Full mAP 38.9→39.0，103.4→25.6 GMAC，参数 88.1M→51.3M。原训练/测试音源缺失超过 20%，只能用同一下载子集；表中 MAC 比约 4.0×，不采用摘要 5× 或当设备时延。只读文本和表。 |
| [#262 多模态奖励](https://arxiv.org/html/2303.10766v1#S4.T1) | **保留。** Table 1 同一空间/场景图模型下 SCST 加多模态奖励，CIDEr 103.1→104.2 而 BLEU-4 32.1→31.9；底部特征的 AoANet 也有独立奖励对照。仅见 MSCOCO 特定评分取舍，不能把场景图代理或奖励评价等同事实、全面能力或部署成本。 |
| [#295 PanGu-Sigma](https://arxiv.org/html/2303.10845v1#S4) | **保留。** §2.2 继承稠密参数、固定稀疏路由与 §4 专家计算/存储分离分别核。同一稀疏架构的 plain 异构训练才是 Fig. 9 的 6.3× 基线，增量同时包括 ECSS、并行、融合、重计算等，不是 ECSS 单因子，也不是对稠密方法或任意 GPU。锁定 Ascend 910 512 卡、MindSpore 1.6、激活与总参数的口径。 |

### 具名发布

- [Bard 官方](https://blog.google/innovation-and-ai/products/try-bard/)元数据 14:00Z（北京时间 22:00）。确有美国、英国早期试用、轻量 LaMDA 版本、多候选稿及用户反馈/交互条件；未发布可验证的新架构、单独反馈算法或能改变判断的对照。**只在来源记录保留开放试用事件**，不写成新技术候选或研究结论。
- [Bing Image Creator 官方](https://blogs.microsoft.com/blog/2023/03/21/create-images-with-your-words-bing-image-creator-comes-to-the-new-bing/)原稿 `article:published_time=2023-03-21T13:00:12Z`（北京时间 21:00:12）。DALL·E 接入 Bing/Edge、Creative 模式分阶段放量，披露拦截/提示及显式生成标识。没有公开共享语义、路由、防护实现证据或实操对照，**只作应用发布/防护界面事实**，不取媒体、不把声明当有效性证书。
- [NVIDIA 通讯社发行稿的公开发布头](https://www.globenewswire.com/news-release/2023/03/21/2631624/0/en/NVIDIA-Launches-Inference-Platforms-for-Large-Language-Models-and-Generative-AI-Workloads.html)在发布方的公开检索文本显示 `March 21, 2023 11:52 ET | Source: NVIDIA`。当日 `America/New_York` 为 EDT (UTC−04)，即 15:52Z、北京时间 23:52，落窗；作者缓存的通讯社直连返回拒绝页，不称直连 200，也不规避访问限制。[NVIDIA Newsroom 同稿](https://nvidianews.nvidia.com/news/nvidia-launches-inference-platforms-for-large-language-models-and-generative-ai-workloads)独立定同一标题及 L4、L40、H100 NVL、Grace Hopper 的工作负载区分，TensorRT/Triton 软件层，以及 L4 私有预览、L40 渠道可得、Grace Hopper 送样和 H100 NVL 预期交付的不同状态。**只保窄发布事实**，不把日期标签、上限倍率、采购可用或数据中心性能当已验实际交付。

结论：指定九项通过有限准入；Bard/Bing 为具名来源事件，NVIDIA 的发行时间与发布范围按上述界定。不签剩余条目、正式证据、Books 或 §6。
