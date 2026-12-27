# Daily Research — 2023-02-23

**规范：** V3
**窗口：** 2023-02-22 ～ 2023-02-22
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-26T10:33:30+08:00

## 1. 结论

九个家族已完成证据审阅和独立复核。Hyena 的输入门控交替与短、长序列算子对照留作历史证据；整段 FFT 并行不等定长递推 Decode，Ch22 已覆盖通用取舍。其余条目为已有覆盖或仅报告，无 Books 写入。708 条唯一 DOI 只是当窗登记切片，缺同期 CS 原榜，不能据此排除未获的 Cross/Replace。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 News RSS](https://openai.com/news/rss.xml) 1492 条按原戳裁窗为零 | 已检查 | 只限实际 Feed，不证明完整历史 Research |
| SRC-ANTHROPIC | Research 同窗精确 CDX 空，[03-09 近邻](https://web.archive.org/web/20230309171557id_/https://www.anthropic.com/research)窗外 | 受阻 | 缺可读当日目录或具名原发 |
| SRC-GOOGLE-AI | 同窗 Atom 唯一是 Natural sciences 回顾，超项目范围；Pubs/DeepMind 精确 CDX 空 | 受阻 | 需两机构同期题录或可核日期的具名正文；Blog 不能补 |
| SRC-META-AI | [Newsroom 单条](https://about.fb.com/news/2023/02/meta-quest-direct-touch-use-your-fingers-in-vr/)是产品手势功能；[FAIR 本窗首页](https://web.archive.org/web/20230222114043id_/https://research.facebook.com/publications/)十卡，实际分页跳回 02-06，已按实际日期和早稿定点比 | 受阻 | 缺本窗可读后续分页或可核具名正文 |
| SRC-QWEN | [通义千问具名产品首发](https://www.alibabacloud.com/en/press-room/alibaba-cloud-unveils-new-ai-model-to-support?_p_lc=1) 04-11 | 不适用 | 不外推 Alibaba 集团 |
| SRC-DEEPSEEK | 官网精确 CDX 空，当前 Research 目录非同期 | 受阻 | 缺可读当窗题录或具名原发 |
| SRC-MOONSHOT | Kimi 官方 Blog 精确 CDX 空；[具名组织公开披露](https://www1.hkexnews.hk/listedco/listconews/gem/2024/1101/2024110102491.pdf#page=2)所列上海 Moonshot AI 2023 年 4 月成立 | 不适用 | 仅具名项目，不推断前身与个人活动 |
| SRC-TENCENT-HUNYUAN | 用户暂停，未访问 | 受阻 | 唯一重开条件为用户解除暂停 |
| SRC-ZAI | [GLM-130B 当窗接口](https://api.github.com/repos/THUDM/GLM-130B/commits?since=2023-02-21T16%3A00%3A00Z&until=2023-02-22T15%3A59%3A59Z&per_page=100)403，Research 精确 CDX 空 | 受阻 | 缺同期日级题录或具名原发 |
| SRC-BYTEDANCE-SEED | [英语公开论文目录](https://seed.bytedance.com/en/public_papers)对应 2023 年 API 11 条且无下一页，02-20 和 05-25 标签间没有本窗目录记录 | 已检查 | 只限现在回填，不以标签改公开日 |
| SRC-BAIDU-ERNIE | [ERNIE develop 同窗](https://api.github.com/repos/PaddlePaddle/ERNIE/commits?sha=develop&since=2023-02-21T16%3A00%3A00Z&until=2023-02-22T15%3A59%3A59Z&per_page=100)403，技术 Blog 精确 CDX 空 | 受阻 | 仓限额不等于无材料，缺原始日级稿 |
| SRC-XIAOMI-MIMO | [发行披露](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/0527/2025052700616.pdf#page=3)首个开源 MiMo 推理语言模型为 2025-04 | 不适用 | 仅 MiMo 路线 |
| SRC-MINIMAX | [官方 Blog](https://www.minimaxi.com/blog)精确历史索引无本窗匹配 | 受阻 | 缺同期原目录或具名有日发布 |
| SRC-ARXIV | [全 CS/CL 与定窗登记](../_sources/daily-20230223/DISCOVERY.md#来源与停止点)精确 CDX 均空，实际近邻只有 Mon 20 Feb 旧榜；DataCite 3 页 708 项专题发现 | 受阻 | 缺实际 Wed 22 Feb New/Cross/Replace，单项联合定日不替全天公告 |

## 3. 候选与判断

九条日期与主线范围据[独立准入](../_sources/daily-20230223/ADMISSION_COORDINATOR.md)。日期只表示各自可核的 arXiv v1 事件；[分层排除与原件](../_sources/daily-20230223/DISCOVERY.md)不作全榜覆盖。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Deep Transformers without Shortcuts v1](https://arxiv.org/html/2302.10322v1#S3.SS2) | 2023-02-22 | 通过初始化 attention 和信号传播控制改变删 skip 的可训练性；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MODEL-TRANSFORMER-LAYER` [Ch17 深度信号传播](../../../../books/part-02-model/17-transformer-layer.md#不计算归一化也要控制信号与导数的深度传播) |
| [MaskedKD v1](https://arxiv.org/html/2302.10494v1#S3.T1) | 2023-02-22 | 由完整读图的学生限制教师所见 patch；2 + 2 + 2 = 6 | 标准完成 | 仅报告：视觉蒸馏局部算账及过裁反例 |
| [Dual Pseudo Training v1](https://arxiv.org/html/2302.10586v1#S5.T2) | 2023-02-22 | 分类器的伪标可教生成器，后者再供分类训练样本；2 + 2 + 2 = 6 | 标准完成 | 仅报告：低标注图像配方的条件性收益，非通用数据流水线 |
| [On Calibrating DPMs v1](https://arxiv.org/html/2302.10688v1#S4.SS1) | 2023-02-22 | 固定 score 时按时刻校准期望，改变采样分布和目标上界；2 + 2 + 2 = 6 | 标准完成 | 仅报告：依样本估计和 solver 选择的局部反例 |
| [Hyena Hierarchy v1](https://arxiv.org/html/2302.10866v1#S3.SS1) | 2023-02-22 | 输入门控交替共享长卷积，整段复杂度与逐 token 状态需分验；2 + 2 + 2 = 6 | 深入完成 | 仅报告：具体门控交替及短、长长度实测留作源证据，通用整段与在线边界已由 Ch22 承载 |
| [kNN-Adapter v1](https://arxiv.org/html/2302.10879v1#S3.SS3) | 2023-02-22 | 学习邻居温度及融合权重，在有限候选概率条件下适配域；2 + 2 + 2 = 6 | 标准完成 | 仅报告：白盒模拟、尾质量分配、外部索引与向量接口共同限制 |
| [Optical Transformers v1](https://arxiv.org/html/2302.10360v1#S3.SS2) | 2023-02-22 | 点积原型给整网模拟提供部分光噪和精度预算；2 + 1 + 2 = 5 | 标准完成 | 仅报告：采样硬件误差与估计系统功耗不等实机收益 |
| [Lift, Map, Detect v1](https://arxiv.org/html/2302.10326v1#S4.T1) | 2023-02-22 | 多次遮罩重建距离成为普通分布移位读出；2 + 1 + 2 = 5 | 标准完成 | 仅报告：不同数据/遮罩/度量的比较不授部署阈值 |
| [DiagFusion v1](https://arxiv.org/html/2302.10512v1#S5) | 2023-02-22 | 用共同实例身份合并遥测并据依赖图排序故障候选；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-TRACE` [Ch69 关联证据与确认根因的边界](../../../../books/part-06-ai-infrastructure/69-trace.md#跨层-trace-只能提出因果候选不能自动证明根因) |

## 4. 证据与知识整合

### [Deep Transformers without Shortcuts v1](https://arxiv.org/html/2302.10322v1#S3.SS2)

§3 用目标协方差构造 attention 初始化，不是从现有 checkpoint 直接去掉残差。§4 的 WT103 36 层、Adam 对照中，机械删 skip 即使保 LN 也失败；E-SPA 才能救回，普通结构达到相近训练 loss 更快。约五倍是受测迭代，不是端到端时延；C4 Table 2 中 E-SPA 无 LN 的配置仍用归一过的 skip，不能用它证明同时不需两者。Ch17 已承载初始化传播、实际收敛与任务质量应分验的取舍。

### [MaskedKD v1](https://arxiv.org/html/2302.10494v1#S3.T1)

学生读全图，最后层 CLS attention 决定教师保留哪些 patch。A6000/FP32/batch 128 的 DeiT-S→DeiT-Ti、98/196 patch 配置，教师理论 4.6→2.3 GFLOPs，学生 74.9→75.1 top-1；教师吞吐单独测，串行两路的局部延迟约少 21%。教师改为 DeiT-B 且只留 49 patch 时，DeiT-S 79.7→78.9；不能把少读一半推成任意模型整训快一倍。

### [Dual Pseudo Training v1](https://arxiv.org/html/2302.10586v1#S5.T2)

先用半监督教师打实图伪标，再由条件扩散器生成带类样本供分类重训；少数有标实图进生成训练时也用伪标。ImageNet 的 ViT-B/4 有两标签/类时 64.9→69.5 top-1，1% 标签时只有 75.3→75.4；生成 FID 是另一个对照。额外生成训练、采样和错误传播均未被这些单项收益抵消，也不支持任意合成比例。

### [On Calibrating DPMs v1](https://arxiv.org/html/2302.10688v1#S4.SS1)

固定 score、逐时刻减去估计均值，§4.1 只证明逆向 SDE 的 KL 上界更紧，不保证真实 KL 或 ODE 结论相同。CIFAR-10 三阶 solver 在标称 10 NFE（实际 9）时 FID 23.96→53.50，标称 20（实际 18）时 3.89→3.32。估计样本、噪声日程与 solver 都入账；生成代理样本不等真实训练分布，局部 FID 不代 likelihood。

### [Hyena Hierarchy v1](https://arxiv.org/html/2302.10866v1#S3.SS1)

价值分支交替共享长卷积与输入相关的逐位置乘法门；不生成全 token 对矩阵，也非 softmax Attention 近似。The Pile 的 355M、15B-token 对照为 GPT/Hyena PPL 9.1/9.2、训练 FLOPs 4.77/3.93×10^19；合成回忆和下游 zero-shot 结果分开。§4.4 受测 batch 64 的二阶算子相对 FlashAttention 在约 4K–8K 才跨过，不是生产 Decode 或 SLO。Ch22 用两路输入生成核的另一分支解释并行与在线状态的边界，并对 Laughing Hyena 的低阶近似另作验证；这不等同原 Hyena 的门控分解。具体历史对照仅留日报，不修改书稿。

### [kNN-Adapter v1](https://arxiv.org/html/2302.10879v1#S3.SS3)

域内训练切片建立 prefix embedding→next-token 索引，验证集学习融合和距离温度。Table 3 在白盒 GPT-2 模拟 top-5，并把未观测质量均匀分给尾部；BookCorpus 的 kNN-LM→adapter PPL 20.70→17.39，低于固定融合但未追平 full 接口的 10.35。查询向量、词表、近邻索引与候选概率都要取得，纯文本接口无法据此等价；不是实测商用 endpoint。

### [Optical Transformers v1](https://arxiv.org/html/2302.10360v1#S3.SS2)

以宽 768 模型抽样点积在 SLM 原型测系统性误差，再用该原件校准整网模拟；不是把模型以相同条件实跑在光芯上。模型宽度与 shot noise 效率关系、SRAM 读写、驻留权重及量化假设仍属估算框架。多次平均的原型精度不证低光下整网质量或服务能效。

### [Lift, Map, Detect v1](https://arxiv.org/html/2302.10326v1#S4.T1)

分多轮遮罩并用域内扩散模型补全，取原图与各重建的特征距离中位数。12 个有方向数据对平均 AUROC 0.907，CIFAR-10→CIFAR-100 只有 0.607，低于预训练特征基线的 0.806。遮罩粒度、距离表征和重复去噪影响成本与分数；不能从聚合指标设置跨域放行阈值。

### [DiagFusion v1](https://arxiv.org/html/2302.10512v1#S5)

以服务实例对齐 trace/log/metric，再据 trace 与部署拓扑输出根因候选排序和故障类别。两数据源分别按时间切分；第二组不公开且不外推到 LLM Serving。Table IV 在 D2 用 GloVe 替换时 A@1 0.671 高于完整的 0.646，类别 F1 却由 0.800 变为 0.747；Table V 线上单例时间也不普遍优于专用基线。Ch69 已保留多源对齐和独立验证根因的职责，不把这组诊断成绩称为自动修复或因果证明。

[逐项证据、反侧与 Books 落点](../_sources/daily-20230223/EVIDENCE.md)。

## 5. 缺口与下一步

本窗终态保留项（不用于候选、正面证据、Books 或无遗漏断言）：

- 缺 Wed 22 Feb 的 CS New/Cross/Replace 原榜或同期原始邮件；[Analyzing Multimodal Objectives v1](https://arxiv.org/abs/2302.10305v1) 的日期联合区间跨日，具名 OpenReview 论坛挑战页、API 403、精确 CDX 空，须同窗具名作者同版原件时间或实际公告才重开。
- 机构按 §2、[具名来源与停点](../_sources/daily-20230223/DISCOVERY.md#来源与停止点)恢复同期实际题录（FAIR 缺后续分页；受限仓需可核原始日志或同版具名发布），Hunyuan 仅在用户明确解除暂停后重开。保留项不参与正面判断。

## 6. 复核

复核者：本对话协调者（非本日报和拟议书稿的作者）

结论：通过

[独立终审](../_sources/daily-20230223/FINAL_INDEPENDENT.md)复用[首批准入](../_sources/daily-20230223/ADMISSION_COORDINATOR.md)，实核九项确版证据、反侧、Books 处置、日期约束及分层排除。Ch22 提议已关闭，无 Books 写入或待写后复核。V3 结构校验通过，来源缺口保留在 §5。
