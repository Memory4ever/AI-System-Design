# 2025-W23 独立复核记录

复核者 `weekly_org`，未参与本周正本、证据区或 Books 写入。检查范围为北京时间 2025-06-01～06-07。语义复核在正本 26 个家族落盘后进行。以下记录实际检查及修订请求，完成状态以 [正本 §6](../README.md#6-复核) 为准。

## 日期、停止范围与去重

- 从 [七份 Daily](DAILY_REUSE.md) 核对首尾完整自然日和各自通过记录，逐份 §3 重数为 0、59、54、50、31、28、0，共 222。归一化 arXiv ID 或原始 URL 后得到 222 个键；站外同家族比较按 [PAPER_DELTA](PAPER_DELTA.md#合并范围和交接) 的四条原身份。PosS、MMR-V、Advancing Multimodal Reasoning、Watermarking、CLIP/MaMMUT、Kinetics、DMS 已由各自 Daily 的同 ID 结果承接。
- 独立复算 [两批 DataCite 原字段](EXACT_DATACITE_01.json.gz) 和 [第二批](EXACT_DATACITE_02.json.gz) 内所有 18 个新收论文的 unique-v1 × 当时 EDT cutoff/公告日 × `arxiv.content/findable registered`。其中 17 个上下界处于同一北京时间日，日期与 §3 逐条一致。RoboRefer 包络 06-05～06，作者 [06-06 公告](https://github.com/Zhoues/RoboRefer#-updates) 同日分别声明论文和 benchmark 工件，采用论文事件。数据不支持把日期跨界的三项放进 §3。工程使用 [上游 tag PyPI 时间](RELEASE_RANGE.json)，核 release、版本内修订和首次包分发为不同事件。
- 核机构命中 Mistral Code（06-04 私测、Continue 与已有模型/管理能力组合）、Ai2 CBS（06-03 博客与同题原稿的实验/数值分工）和 METR（06-05 作者日期）；邻近网站材料依 §2 记录实际窗口，晚于本窗的首条不能作本窗零命中。Gateway 的 06-05 文档与 #559 较早的 10 replicas/H100/ShareGPT 试验重复，同 PR 的 6 replicas 版本不能反向给新稿另立第一次实验。ColQwen2 Preview 只定于本 tag 的已支持模型分支，排除检索机制或正式包变化。
- [原 Daily §5](DAILY_REUSE.md) 的 Hunyuan 全源及一条同身份 arXiv Stop 沿原位置，Seed 具名论坛拒绝后保留日期恢复，撤回不恢复。llm-d 缺有日期的同期 RFC 全文。复核时提示正本遗漏这些具名链接，作者已补入 §5。按原窗口分别保留 SynthRL 作者声称 06-01 与 arXiv v1 的版本身份不闭合、Contextual Integrity 出版方只给月份、CBS 过截止与最终号月份冲突；未取归档项目维持具名重开，均不用作正面准入。

## 全部候选的主张与证据边界

| 材料家族 | 独立核对位置与处理边界 |
| --- | --- |
| DeepSpeed | [#7302](https://github.com/deepspeedai/DeepSpeed/pull/7302/files) 的 stage 3 梯度写后范数和 [#7309](https://github.com/deepspeedai/DeepSpeed/pull/7309/files) 的 stage 1/2 低精度 offload staging 分开；world size 1 回归不能外推吞吐。 |
| NCCL | [2.27.3 release notes](https://docs.nvidia.com/deeplearning/nccl/release-notes/rel_2-27-3.html) 的 MNNVL 和 NVLS 分属两条故障策略，前者取消静默 fallback、后者新增 graceful fallback。 |
| TensorRT-LLM | [RC Known Issues](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v0.21.0rc0) 确认 #4693/#4835 未进入该包；NIXL、Fabric Memory 与 KV Handoff 的状态分别处理。 |
| Sparse-vDiT | [§4–5](https://arxiv.org/html/2506.03065v1) 的预先校准、静态图形和三种模式 kernel、整头跳过阈值分别有证据；只采用受测 CogVideoX 的边界，未查其他来源或扩写结果。 |
| StreamBP | [§3/4](https://arxiv.org/html/2506.03077v1) 的切分 VJP 是数学上的精确梯度，顺序与并行浮点数值不必逐位一致；ZeRO-2 通信受 accumulation/batch 联合变化，不能归为单 kernel。 |
| GUI-Actor | [§3–5、表 10](https://arxiv.org/html/2506.03143v1) 的 patch 多正样本、候选验证成本与仅 49 个 OSWorld-W 项目区分；grounding 并不授予行动权限。 |
| Surfer-H | [§2–4、表 5](https://arxiv.org/html/2506.02865v1) 的固定 checker 与多个 policy、受限重试成本支持局部 Pareto 对照；checker 是单独模块，最终评判需要另看。 |
| PyTorch | [#152287](https://github.com/pytorch/pytorch/pull/152287/files) 的位置重映射不等于所有 CUDA Graph 无重录；[#149144](https://github.com/pytorch/pytorch/pull/149144/files) 是单独的 barrier 设备选择职责。 |
| METR | [How did we find…](https://metr.org/blog/2025-06-05-recent-reward-hacking/) 中 Claude 3.5 Sonnet (New) RE-Bench 子集有 2 共同命中，两路各漏 2 和 1。只采用监控和裁定分工。 |
| ReSA | [§2.2–3.6、Algorithm 1](https://arxiv.org/html/2506.04108v1) 明示已消费 token 与重新构造 K/B 是不同对象；质量配对和单卡吞吐各自限定。§3.5.2 和题摘给不一致 INT4 摘要数字，正文只取条件。 |
| Shortcut Neuron | [§§3–5、表 4和图 4](https://arxiv.org/html/2506.04142v1) 区分对实验性污染模型的干预与参考榜相关性，不能认证未知训练数据或真实能力。 |
| OpenThoughts | [§4–5 及附录](https://arxiv.org/html/2506.04178v1) 区分数据源、teacher、过滤、混合与预算；局部 recipe 证据不跨训练方式和评测人口。 |
| Voyager | [§4.2–4.4、§5/图 8](https://arxiv.org/html/2506.04225v1) 支持 RGB/深度的共同生成和按相机读写缓存；RealEstate10K 和点筛除消融不能覆盖任意相机或动力学。 |
| Dynamo | [0.3.0 release](https://github.com/ai-dynamo/dynamo/releases/tag/v0.3.0)、#965 的注册或 pool、#1030 的引用传递与 #1115 的 SSD 路径是不同职责；Python 3.12 的 KVBM 范围未被其他后端的宣传扩大。 |
| RoboRefer | [§§3–4、表 4/7](https://arxiv.org/html/2506.04308v1) 的专用 depth encoder 和过程 reward 分别验，可读结论限定视觉任务，不跨各真实机器人设置。 |
| Urania | [§2.1/4 算法 1/5](https://arxiv.org/html/2506.04681v1) 以对话记录为邻接单元；轮转阶段和最终关键词后处理分账。原记录至摘要的匹配仅内部评估，本文 DP 保证只对应外部摘要。 |
| Evaluation is All You Need | [§2 表 1](https://arxiv.org/html/2506.04734v1) 的一次相同配置重跑量到成对绝对波动，不估全采样方差。只取协议与复核结论。 |
| ECoRAG | [§3.2.2/表 3](https://arxiv.org/html/2506.05167v1) 每次扩入固定排序的下一证据，受最大 token 截止；evaluator 为同 reader 的标签蒸馏，并非独立真值或重新检索。 |
| Common Pile | [§2/4.3 图 2](https://arxiv.org/html/2506.05209v1) 源级清单与 1.7B/28B 预算对照支持有限训练效用；跨 7B dataset/recipe 不能由同一比较解释，更不单独证明许可合规。 |
| Diagonal Batching | [§3/4.5 表 2](https://arxiv.org/html/2506.05229v1) 的依赖是同层上一段和同段上一层；只验证可分组的层和不同低精度顺序下的差异，不给 SLA。 |
| Video World Model | [§3–5 图 2/6](https://arxiv.org/html/2506.05284v1) 的静态、近期动态与代表性历史槽职责可分；大视角跨度的鬼影直接限制几何复用，短期信息不能替代持久世界状态。 |
| MINT-CoT | [§3、§4.4](https://arxiv.org/html/2506.05331v1) 给出标记后插入、投影与逐步视觉选择。作者 SFT 记录 token F1；RL 的在线样本没有视觉索引 GT。 |
| Search Arena | [§3.2/图 6–7](https://arxiv.org/html/2506.05334v1) 支持含支持引文与无关引文都与偏好正相关，矛盾引文在所用回归上不显著；约百个英文会话/意图切片及代理标注限定推断。 |
| EOC-Bench | [§4.5/表 4](https://arxiv.org/html/2506.05287v1) 同任务构造末帧与均匀采 8/32 帧的条件对照，增帧对 past slice 明显且对各 present 组合并非单调；证据支持具体信息权限诊断。 |
| FlashInfer | [#1028](https://github.com/flashinfer-ai/flashinfer/pull/1028) 的 wrapper mask 复位与 POD/Blackwell 兼容修正分开；[post1](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.2.6.post1) 的安装/CI 不重复为运行机制。 |
| verl | [发布说明 #1903](https://github.com/verl-project/verl/discussions/1903) 与 tag 内 SGLang sample rollout 路径把 turn、工具响应、完成和训练消费分开；vLLM 对应 prototype；06-09 PyPI 交下一窗。 |

## 排除样本与书稿写后检查

查 AmbiK 的 §4.4、§7，VisCoder 的 §§4–5、Tables 1–2，SLM Agent 的摘要及 §4，MedAgentGym 和 ComfyUI-Copilot 的完整题摘。分别检验纯文字且只有单意图的适用域、同库执行反馈的增量、缺同条件路由对照、领域应用与现有工作流的排除理由。核离窗交接的 exact IDs 和已审 Daily duplicate 代表项，未反向扫七份 Daily 的其余明确排除全文。核对作者留存并定点回读 DeepSpeed、PyTorch、FlashInfer 和 TensorRT-LLM 的版本或纠错信号；未展开无关 PR、全站附件和拒绝入口。

[Ch45 的实际段落](../../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#token-replay-identity-必须包含-kv-construction-path)符合 ReSA Algorithm 1。它说明稠密重建活动 KV 与块索引、已经提交的 token 保留，成本记入定期重算与索引，未赋予逐位等价、通用容量或上线保证。在现有 construction provenance 与后继 KV drop/reposition 两段之间插入，其他段落未被该写入覆盖。原暂存对象 `bc8b61d6cc2aa49b42e8bc162303fe19cd09c763` 保留。已有覆盖逐组核到原正文的职责：Ch41 Offload 与 activation 两轴、Ch55 Handoff、Ch49 execution graph、Ch52 KVBM、Ch66 视觉状态和协议覆盖、Ch27 授权与过滤、Ch72 DP 后处理、Ch76 sufficient context 与证据消费。

检查时正本分布 26 个家族，16 深入、10 标准；1 整合、14 已有覆盖、11 仅报告。修订请求已交作者修正文、候选或关闭理由；以完成修订和正本 §6 的结果为准。工作区机械校验与 `git diff --check` 通过。
