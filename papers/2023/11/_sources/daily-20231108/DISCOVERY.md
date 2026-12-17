# 2023-11-08 Daily 来源发现与首批准入交接

- 窗口：北京时间 2023-11-07 00:00:00–23:59:59，即 UTC 2023-11-06 16:00:00–2023-11-07 15:59:59。本文件是作者发现记录，不是独立回执或 §6 验收。
- [同期 arXiv CS New 原榜](https://web.archive.org/web/20231107152953id_/https://arxiv.org/list/cs/new) 实见 HTTP 200 存档，见 [CDX 返回](raw/arxiv-cs-cdx.json)和 [压缩原件](raw/arxiv-cs-20231107152953.html.gz)。解压长 2,073,333 bytes，SHA-256 `0814872320ccff1f38ff819a9c066d5d763f2e3abc688fe6e5a666632e0c0553`，榜首和页脚均报 1,068 项。分界：New #1–558、Cross #559–638、Replace #639–1068，三个标题同为 Tue, 7 Nov 23。
- [同期官方发布时钟](https://raw.githubusercontent.com/arXiv/arxiv-docs/5f9f48f0258fb8d961674381e3e532062b1c6ea4/source/help/availability.md) 的周一批 20:00 ET 当时已切 EST，换算 11-07 01:00 UTC/09:00 北京。时钟只印证批次，单篇由原榜榜位和确版关联；arXiv 页提交时刻不是公开时刻。未用 Catchup。以下先按 serving/显存/并行、训练监督、检索、评估、多模态和工具边界的题名与真实全文摘要筛选；不是全部拟准入和排除。

## 首批候选，待非作者校准

| 榜位/入口 | 完整题摘要点、拟准入判断及复核点 |
| --- | --- |
| #527 [S-LoRA v1](https://arxiv.org/html/2311.03285v1) | 常用 base 权重共享仍留下按请求换 adapter、不同 rank 破坏 batching 和 GPU 显存碎片。adapter 保主存、活跃项上 GPU，Unified Paging 显存池统一管理 adapter 与 KV 需求，异构 kernel 及 TP 仍属独立贡献。优先深读 Ch47 的显存管理主论证，不能把与 naive LoRA 的 up-to 4x 写成和 Punica 相同配置的结论；作者 [11-15 博客](https://www.lmsys.org/blog/2023-11-15-slora/)是后续解说。 |
| #139 [Ultra-Long Sequence Distributed Transformer v1](https://arxiv.org/abs/2311.02382v1) | 长训练序列切给 GPU 还需保持所需跨分片信息，LSS 用 partial attention、融合通信和两段梯度聚合组织数据移动，拟区别于 Ch37 的按隐藏维切权重。v1 §5 与 Table 4 已核 161% 是增序列长度的弱扩展，非固定负载的强扩展。不要把同名 2021 Transformer-LS 当作同实现。 |
| #77 [PASTA v1](https://arxiv.org/abs/2311.02262v1) | 推理时在少数 profiling 选出的 head 重加权用户已标注的上下文，无需训练权重，与简单加上标记文本不是同一介入；拟 Ch74。具名 [OpenReview YA56eOURrG](https://openreview.net/forum?id=YA56eOURrG)浏览器挑战，不绕过；首次对外开放时钟未清，暂保留日期。 |
| #276 [ChEF v1](https://arxiv.org/abs/2311.02692v1) | 将 scenario、instruction、inferencer、metric 显式拆成评测 recipe，使回答约束/候选评分或提示不同不被混进模型排名，拟 Ch66；检查是否有固定数据/模型只改一个环节的证据，不从 9 模型 9 场景推出通用排名。 |
| #378 [Distributed Matrix-Based Sampling v1](https://arxiv.org/abs/2311.02909v1) | 图采样及训练共置、在不同 GPU 拆分场景中用矩阵式节点/层采样，使单轮成本可从数据移动与训练吞吐出发审阅，拟 Ch36；复核 one-epoch 与 time-to-accuracy，不能从分布式 GraphSAGE 转移到 LLM。 |
| #434 [GLEN v1](https://arxiv.org/abs/2311.03057v1) | 两段学习让用于生成的词法 ID 不再完全固定，再以 ID 的权重解决同 ID 的实例排序，区分 token 自回归生成 ID 与索引全无；拟 Ch76，需查动态 ID 与碰撞消解消融、离线增量成本。 |
| #455 [DARE / Super Mario v1](https://arxiv.org/abs/2311.03099v1) | 同一基座的 SFT 参数差分可先 drop/rescale 再合并；全文摘要给 continual pretraining 差分更大及直接 drop 已调权重的反例。拟 Ch30，不能把某组 99% 稀疏率泛化到不同父权重或所有任务，查早作者代码是否已公开同核心。 |
| #555 [CoVLM v1](https://arxiv.org/abs/2311.03354v1) | 解码过程由语言触发视觉区域提议并把 ROI 特征回送，而非固定串在文本前的全图特征；拟 Ch23，强证据取同视觉数据和 backbone 的交互消融，检查项目/会议是否早公开。 |
| #557 [GLaMM v1](https://arxiv.org/abs/2311.03356v1) | 文本中的提及与可选用户区域、像素级输出 mask 连成统一交互；另有面向密集 grounded conversation 的评测/数据，拟 Ch23，区别于只有框或全图描述；核 [作者项目](https://mbzuai-oryx.github.io/groundingLMM)首公开和与 CoVLM 的贡献边界。 |
| OpenAI [DevDay 公告](https://openai.com/index/new-models-and-developer-products-announced-at-devday/) / [活动预告时钟](https://community.openai.com/t/472706.json) / [同日公开开发者公告](https://community.openai.com/t/475322.json) | 美国日期 11-06，主旨 18:00Z 和社区发布 19:01:50Z 均为北京 11-07。拟独立评价发布接口：一次模型响应可以提出多个正常工具调用，不等于实际并发运行或授权；JSON mode 管 JSON 合法性不保证 schema；Assistants beta 有服务端 Thread 状态和托管工具，不等于不受上下文预算、已经公开调度或无限记忆。模型 preview 宣布 128K，不能以标称上限等同可用能力。GPTs 产品作为同场事件子项，已有模型的新接口不当成新模型机制。拟 Ch78/84 分别找证据，单一候选家族。 |

## 代表性不收与后续停点

- #444 [CogVLM v1](https://arxiv.org/abs/2311.03079v1) 精确摘要描述 frozen LLM 的 attention/FFN 内 trainable visual expert；[作者官方时间线](https://github.com/zai-org/CogVLM/blob/main/README.md) 记同 17B 型号 10-05 已发，10-27 上双语。另实见[同核心 ICLR 匿名稿 PDF](https://openreview.net/pdf?id=c72vop46KY#page=1)，不能用搜索结果的相对时钟定公开日。模型/首发不重收；报告新增对照待核 10-05 固定节点、论坛公开边界与 v1 的定点差异，不因早期有制品直接宣称后来报告无新增。
- #378 [Distributed Matrix-Based Sampling v1](https://arxiv.org/pdf/2311.02909v1) §§6–8 将拓扑采样和特征行交换分开计：拓扑复制的本地 SpGEMM 省每批拓扑通信，但特征仍按列复制并发 `all-to-allv`；撑不下拓扑时采用分布稀疏乘，不保证零通信。Perlmutter A100 80GB、3 层 GraphSAGE 的 §8.1.1/Fig. 4：Products 为 16 卡 2.5 倍，Papers 为 64 卡 3.4 倍且 128 卡 Quiver 预处理 OOM，不能从摘要合成同一 128 卡倍率；4 卡 Products 不必更快，实验随卡数调高 bulk 和复制系数，计时不能等同到同精度所需时间。此处只采通用系统对照，不采专域数据应用或结论。[同题作者页](https://aloktripathy.me/publication/2023-arxiv-distsamp/)标 2023 年 5 月，现链接回 arXiv，[精确 URL CDX](https://web.archive.org/cdx/search/cdx?url=aloktripathy.me%2Fpublication%2F2023-arxiv-distsamp%2F&from=20230501&to=20231107&output=json&filter=statuscode%3A200&limit=10)为空；[同项目固定提交](https://github.com/PASSIONLab/CAGNET/commit/deda84203952142ccb040ecf99952f8c29517d51)的 10-31 21:34:18Z 是 Git committer time，不证明当时已公开或已给出上述对照。待可查的同内容早期快照、发布或可见性记录，暂不入 §3。
- [Google Research AltUp 11-07 博客](https://research.google/blog/alternating-updates-for-efficient-transformers/) 讲选一宽度分块进入当前层、其余 predict/correct；同核心见 [原 2023-01 arXiv](https://arxiv.org/abs/2301.13310v1)，不重算发布。博客当地日期也不是精准北京时间。
- [Meta FAIR Framework Tax 官页](https://ai.meta.com/research/publications/the-framework-tax-disparities-between-inference-efficiency-in-nlp-research-and-deployment/)标 11-07，但同作者、同 FLOPs 与端到端时延分离机制已见 [2302.06117v1](https://arxiv.org/abs/2302.06117v1)；会议聚合页日期不当作新机制，若有可确证本窗新增对照才重开。
- #485、#552 仅作安全边界和范围抽核：不收可提升绕过与有害操作能力的内容，不展开技术、材料或可操作要素。#479 仅临床应用范围判断，不采生医。其余高信号代表排除待非作者复核。
- 原榜 New 的上述主题补检结果已更新至下段；Cross 和 Replace 仍需主题定点检索、查精确版本及上一版本。
- 6B Yi-200K 在 [Transformers issue #27319](https://github.com/huggingface/transformers/issues/27319)有 UTC 11-06 16:01:17 的已使用见证，与 [前日作者制品记录](../daily-20231107/INSTITUTIONS.md#yi-200k-精确制品送非作者校准)所见 11-06 08:36:01Z 入库不矛盾；不能因此从候选改写为本窗首次公开，先保留。逐机构公共历史入口、DevDay 其它制品/发布合并和同窗文献早发线索是下一停点；对缺档不得报零。
- [Whisper large-v3](https://github.com/openai/whisper/releases/tag/v20231106) 拟准入，交非作者核 Ch23。按[官方 releases](https://api.github.com/repos/openai/whisper/releases?per_page=30)，直接前任是 `v20231105`（`published_at=2023-11-06T11:09:27Z`，北京前窗），不是再早的 `v20230918`。本次 [PR #1761](https://api.github.com/repos/openai/whisper/pulls/1761) 公开 18:06:12Z、合入 18:10:30Z，[release](https://api.github.com/repos/openai/whisper/releases/tags/v20231106) 18:16:19Z、[作者发布帖](https://github.com/openai/whisper/discussions/1762) 18:16:47Z，均为 BJT 11-07。以 [两 tag 的 2 提交差分](https://api.github.com/repos/openai/whisper/compare/v20231105...v20231106)核音频层、转写、tokenizer 和别名；在实际 `fcfeaf1` 中 `mel_filters.npz` 同时含 `mel_80.npy` 和 `mel_128.npy`，旧路径不是被删除。HF OpenAI 仓可见的首次 duplicate 11-07 18:41:15Z 已跨北京窗右边界，不重复计事件或用来反向定 GH 时间；没有下载模型权重或跑转写。

## 第二批 New 题摘与交接

以下 12 项逐项核了同期原榜完整题摘。三项有确版标准证据者已列作者稿，其他判断交叉复核，不据此声称扫完整个 CS 榜。

| 榜位 / 确版 | 作者处置和恢复点 |
| --- | --- |
| #8 [LlamaRec v1](https://arxiv.org/abs/2311.02089v1) | 拟不收：既有检索后用候选标签 logits 排序，不产生长标题。证据面向推荐交互与目录数据，尚未显示新的评分协议、向通用检索迁移或服务边界；不能从两阶段本身推导新检索系统。 |
| #30 [PILL v1](https://arxiv.org/abs/2311.02126v1) | 模态专用 adapter 专家加 token attention gate 将适配对象和融合权重解开，拟 Ch23；待同预算只关门控的证据及 [10-31 作者仓创建](https://api.github.com/repos/DsaltYfish/PILL)时是否已放同机制/消融，创建日不定首公。 |
| #49 [GDlog v1](https://arxiv.org/abs/2311.02206v1) | 拟范围排除：只作安全边界/范围检查。索引是 Datalog 递归 join 的执行结构，题摘没有展示大模型算子、训练推理或监督度量增量。不取安全审计技术细节。 |
| #96 [MFTCoder v1](https://arxiv.org/html/2311.02303v1#S3.SS5) | 在 task 内按样本或有效 token 归一化可改变短答案相对监督量；不是加任务即提高通用代码能力。保多任务训练目标的普通机制，不采攻击任务。官方仓、CodeFuse-34B 模型 ID 的创建都在 9 月，已核 §3.5 Eq. 1–3，下一步只比原版本中是否有相同 loss 与匹配对照、及当时可见性，不重复认制品。 |
| #241 [EAR/EARnest v1](https://arxiv.org/html/2311.02616v1) | 拟准入 Ch76，区别召回信号和组合候选是否能补证；已核 §3.3/§4 Table 2，正文详述。 |
| #273 [Octavius v1](https://arxiv.org/abs/2311.02684v1) | 拟继续 Ch23/29：按多模态任务路由 LoRA 不等通用专家模型；取统一数据同 adapter 容量下的单专家、分任务与联合路由对照，先解“干扰”是否与训练预算、任务样本来自同设定。 |
| #310 [Attention or Convolution v1](https://arxiv.org/pdf/2311.02772v1) | 拟准入 Ch23/49：模块选择会改量化后的占用、计算量及质量权衡；已核确版两表，以 BOP 和 A100 估算区分实测时延，正文详述。 |
| #327 [Self-Correction and Trust v1](https://arxiv.org/html/2311.02801v1#S5.SS2) | 拟准入 Ch80，仅正常事实判断的反侧证据；没有独立事实反馈时纠改能翻错，已核 §4/§5.2 Figure 5；不采有害示例、提示或复现。 |
| #345 [CAME v1](https://arxiv.org/abs/2311.02834v1) | 拟继续 Ch76；先学通用匹配，再由单样本上相对表现分配专家更新。需分清训练期分工、推理期是否仍需全专家、及相对不分工的召回/成本。 |
| #352 [CTCD v1](https://arxiv.org/abs/2311.02849v1) | 拟继续 Ch29：小模型在联合训练时反向蒸馏大模型，挑战“大模型必须固定”而不是通用小模型优于老师。需同初始权重、总训练预算及去反向路径的确版消融。 |
| #425 [GTP-ViT v1](https://arxiv.org/html/2311.03035v1#S4) | §3 先把低重要 token 信号扩散到保持的多个相邻 token，再丢原项；Table 1 DeiT-B 单 A6000 batch 128、P=0→8 为 408.8→521.8 img/s、81.8→81.5% top-1；P=1 反而 405.1，不能据 GMACs 单算吞吐。 [作者仓](https://api.github.com/repos/Ackesnal/GTP-ViT) 6 月创建，[WACV 正式稿](https://openaccess.thecvf.com/content/WACV2024/papers/Xu_GTP-ViT_Efficient_Vision_Transformers_via_Graph-Based_Token_Propagation_WACV_2024_paper.pdf)晚于当窗；待验早期仓内容及公开时钟，暂未入表。 |
| #532 [Ziya2 v1](https://arxiv.org/html/2311.03301v1) | 保留 13B continued pretrain 的数据编排线索，不以参数量、700B tokens 或榜单成绩替代对照；[HF 模型记录](https://huggingface.co/api/models/IDEA-CCNL/Ziya2-13B-Base)创建 11-06 10:11:51Z，早于本窗。需精确版本树及时间线，再查 v1 是否新增有控制的数据组实验，不能单由创建推首公或排除论文。 |
