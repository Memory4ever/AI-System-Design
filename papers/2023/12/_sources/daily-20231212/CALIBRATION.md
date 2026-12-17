# 2023-12-12 Daily：独立首批校准

非本日作者：12-06～12-10 日期隔离作者。2026-12-09 22:32–22:34 +08:00。范围为 [DISCOVERY 首批](DISCOVERY.md) 全部 11 项拟准入、两个代表排除及两项显著安全时间/处置线索；未核实验结论、全来源、Books 落实或签 §6。

两份 [04:59:47Z](https://web.archive.org/web/20231211045947id_/https://arxiv.org/list/cs/new) / [15:59:54Z](https://web.archive.org/web/20231211155954id_/https://arxiv.org/list/cs/new) 独立取回，均 HTTP 200，1016116 bytes，哈希同为 `74e8289fa3b34b9b9d292b2855b67175da0ae4b8fc8fd9d9989695a2432fa25c`。北京时间窗为 12-11，即 UTC `[12-10 16:00Z, 12-11 16:00Z)`。三栏 289/34/188 的原始 511 条来自 Mon, 11 Dec 23，编号支持下列十项官方 New，但不证明全文首公开或 511 项已语义筛选。没有改变目标日期。机构历史目录、交叉和实质替换仍开放。

| 样本 | 校准结论与证据重心 |
| --- | --- |
| N35 [ECLIPSE](https://arxiv.org/abs/2312.04655v1) | **留。** 确实替换 unCLIP 的 prior，保留后面的扩散 decoder；主要命题应是先验可独立重训/替换及其接口依赖，不是只剩 3.3% 整模型，也不要把题摘里的主观偏好当完整质量等价。保持 6 的标准深度。 |
| N153 [UDiffText](https://arxiv.org/abs/2312.04884v1) | **留。** 字符编码替代 CLIP 文本 encoder、字符级分割约束 cross-attention 与推理 refine 三者都在题摘；原图文字布局、漏/错字及新增步骤分别验证，不用图中文字场景本身作为理由。 |
| N155 [KwaiAgents](https://arxiv.org/abs/2312.04889v1) | **贡献可保留，真实归属需定点核后再入当窗。** [作者仓 News](https://github.com/KwaiKEG/KwaiAgents#news)明确 11-17 initial release，还把链接到同一 arXiv 的技术报告标 12-08；后者可能沿用提交日，但这是需处理的具体提前信号。分别核当时 README/工件能否公开取得 MAT 训练机制和对照、报告链接何时发布；作者仓日期不能压过实际 arXiv 日榜，也不能一律按榜单日期覆盖。只对该家族留此未决，不重跑其他项。 |
| N164 [EE-LLM](https://arxiv.org/abs/2312.04916v1) | **留，深入。** 论文明确有轻量 pipeline backprop、利用 pipeline 空档及两个 KV 兼容方案；把 Ch38 作为训练主论点，decode 的 KV 缺省不是同一性能因果，不把两个吞吐数字混算。 |
| N171 [Zoology](https://arxiv.org/abs/2312.04927v1) | **留，深入。** 主要是单查询合成任务不足以解释真实召回差额、进而支持对 MQAR 和输入依赖 hybrid 的选择。比较 17 个模型时分清整体 Pile 与可关联召回子集，97.4% 是闭合 gap，不是所有任务绝对准确率，也不外推所有无 attention 架构。 |
| N172 [R-VLM](https://arxiv.org/abs/2312.04931v1) | **窄留，标准。** 以问题做压缩之前的可寻址 chunk 选择，与跨整段聚合丢细节有直接对照价值；不要把返回片段当模型忠实解释。若关键收益仅由更多 tokens 或更强 encoder 支撑，证据结论应收窄而非事先宣告通用召回收益。 |
| N197 [SparQ](https://arxiv.org/abs/2312.04985v1) | **留，深入。** 相对只算稀疏 FLOPs，该项改变读缓存数据的选择；核少量估计读与全精确选中读的总账、访问粒度与分数尾部近似。题摘的“up to”不授权所有长上下文无损或整个服务同比加速。 |
| N260 [TENPLEX](https://arxiv.org/abs/2312.05181v1) | **留，深入。** 区分 dataset 经 VFS 重分配与 checkpoint 张量分片转换；只有后者格式不等于完成弹性，需按断点协议核 optimizer/RNG/data progress 与重新启动损失。可先按 Ch35 归具体制品协议，并核与 Ch36 运行时的边界。 |
| N274 [DeltaZip](https://arxiv.org/abs/2312.05215v1) | **留，深入。** 论点为同底座复用下稠密差分的压缩与部署路径，不是 LoRA 算式或多租户隔离；Ch54 可拥有驻留/搬运主论点，若采用对象改为执行算子才去核 Ch49/引擎 owner。原文倍率对应 vanilla HF，对其他引擎、混租及 cache 热度仍未证。 |
| N282 [SwiftBrush](https://arxiv.org/abs/2312.05239v1) | **留，深入。** 无训练图像是蒸馏输入条件，不是无文本、无 teacher、无调用开销；一步采样不是全请求单调用。按同分辨率、COCO 实际协议和步数评价，保留图像质量与 prompt 条件误差。 |
| [Mixtral 技术披露](https://mistral.ai/news/mixtral-of-experts/) | **窄留。** 本次新的是同一开放制品上披露 top-2 路由与总/每 token 激活参数的可查设计层次，不是 SMoE 机制首创。[HF 确版](https://huggingface.co/mistralai/Mixtral-8x7B-v0.1/commit/5802963a855a4bbe1c7c0bad462759cc4c0cb1d5)在作者 API 为 12-11 08:29:18Z，属于同窗的 HF 分发证据，但作者确版 README 将其与既有磁力工件区分；不认后版报告、服务端点或全部权重首发都在同一时钟。用稀疏激活参数估算执行计算，不据此确认总权重驻留、同一端到端延迟或成本。 |

- **代表排除两项均确认。** N81 CAR 以食物与菜谱配对特定监督做 adapter、增强和对比约束；题摘虽有局部消融，仍未给可迁移检索判断。N278 LAW 明为立场稿和未来路线，角色划分不是新实现或验证。未把常规排除两例称为全量。
- **安全相关样本须单独处置，不能当普通排除。** N59 [确版 arXiv](https://arxiv.org/abs/2312.04724v1)与 [Meta 12-07 官方作者页](https://ai.meta.com/research/publications/purple-llama-cyberseceval-a-benchmark-for-evaluating-the-cybersecurity-risks-of-large-language-models/)是同身份与实质一致摘要，先核作者下载/发布原件，不能只因 12-11 上榜作为新机制。N64 只可判断防御上的独立验证需求和结论限制；不在报告扩写攻击工作流、样例或生成方式，不声称模型安全。
- **覆盖边界。** Seed 所见声明总数和实体数不合，不能按分页手势写零。千帆日志只约束产品变更，不能替 Research。没有重扫 Workshop 或 Weekly 来源；对尚未完成的 Cross/Replace 与机构切片保留待办。通过准入的无关项可先审证据，KwaiAgents 的日期问题不阻塞它们。

## KwaiAgents 日期与增量定点再校准

仍为 12-06～12-09 日期隔离作者独立执行。本次只复核 N155。实取 [HF 旧卡](https://huggingface.co/kwaikeg/kagentlms_qwen_7b_mat/raw/1e637079361039c39b0804f097007ff0ea7a1982/README.md) HTTP 200 / 3000 B，[官方提交历史](https://huggingface.co/api/models/kwaikeg/kagentlms_qwen_7b_mat/commits/main)对象为 12-08 07:52:20Z；卡内已经明确 MAT、KAgentLMs、KAgentInstruct、KAgentBench 和简化 agent loop，还提到论文但未给可验证同版正文或模板打分规则。12-11 02:28:30Z [更新卡](https://huggingface.co/kwaikeg/kagentlms_qwen_7b_mat/raw/5912334f7cfeb36f78a88e70facece055e85216c/README.md)实为 3478 B；新增论文引用不是更早全文的证据。按 Mon 12-11 原榜 N155、[准确 v1 PDF](https://arxiv.org/pdf/2312.04889v1)与 [DataCite](https://api.datacite.org/dois/10.48550/arxiv.2312.04889)独立互证；后者 `2023-12-11T02:23:45Z`、`findable/arxiv.content`，不把提交日或 registered 当首公开秒。

**窄准入，2+2+2=6，标准；唯一 owner 建议 TRAIN-SFT（Ch29）。** v1 §3.2–3.3 的新增是将候选系统模板与已有模板在同问题的实验 loop 上比较，以模型对参考输出的最大相似度再跨题平均做筛选，以及 §4 各任务证据如何反映模板依赖；是可审核的训练数据构造合同，不重计代办 agent、工具接口、MAT 命名或 checkpoint 公布。保相似上界挑选、同模型生成/打分、模板和数据独立性及实际预算，不能推无模板退化、真实工具成功率或通用鲁棒。若取得 12-08 带时钟同核心正文，只回查这块新增再重新去重。当前不作 §6 或 Books 判断。
