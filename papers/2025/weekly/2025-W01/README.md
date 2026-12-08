# Weekly Research — 2025-W01

**规范：** V3
**窗口：** 2024-12-29 ～ 2025-01-04
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-08T09:38:10+08:00

## 1. 结论

[七份 Daily](./_sources/DAILY_REUSE.md)的日期窗与独立复核已核。旧周稿用周一到周日，本次只按周日到周六的合同窗口取材，不改既有报告的候选日期。现表 15 个家族，14 项标准审阅、1 项深入审阅。新增证据主要修正了稳定性与正常收敛、生成与验证的预算、正确运行与产物可用性的区别。Ch28 增量已通过独立写后读回。后补 LightningDiT、LTX-Video 两组有限技报证据及原始发行入口止点，独立复核通过；没有把原模型或窗外工件重列为首发。

## 2. 来源覆盖

[日级复用与旧稿归属](./_sources/DAILY_REUSE.md)。以下为本周实际停点，外部保留与可执行下一步分列 §5。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | 七份 Daily §2 的本窗官方目录、发布日期和针对性停点 | 已检查 | 不扩为全部历史发布；各日外部保留见复用表 |
| SRC-ANTHROPIC | 七份 Daily，年初后三日未得完整同期 Research | 受阻 | 只在对应同期目录、具名原件或可靠公开边界可见时重开 |
| SRC-GOOGLE-AI | 七份 Daily §2/§5 含 Research/DeepMind 官方目录与具名时间 | 受阻 | Publications 历史日切片不足；已有停查家族不恢复 |
| SRC-META-AI | 七份 Daily 的 Blog 及 FAIR 目录切片 | 受阻 | 未恢复年初同期日级目录；可见选列不是全集 |
| SRC-QWEN | 七份 Daily §2；复用已核 Blog/RSS/作者发布切片 | 已检查 | 仅授这些入口实际范围 |
| SRC-DEEPSEEK | 七份 Daily §2、§4：技术报告与模型发布分别归属 | 已检查 | 不能外推机构未列研究 |
| SRC-MOONSHOT | 七份 Daily 记录的 Kimi Blog、变更记录和具名官方材料 | 已检查 | 仅所查的历史切片 |
| SRC-TENCENT-HUNYUAN | 沿用七份 Daily 的暂停记录，本周不访问 | 受阻 | 仅用户明确解除后复开 |
| SRC-ZAI | 七份 Daily 的 Research/日志与具名原件 | 受阻 | 早期完整官方日期目录不可恢复，已核具名项仍可用 |
| SRC-BYTEDANCE-SEED | 七份 Daily 的官方地区切片和作者原件 | 已检查 | 已报告中文接入未返实体，不用跨地区分母外推全集 |
| SRC-BAIDU-ERNIE | 七份 Daily 中可用日志、具名官方原件 | 受阻 | 年初完整技术目录未得；具名项不替整源 |
| SRC-XIAOMI-MIMO | 七份 Daily 的官方首发日期在窗后 | 不适用 | 只限 MiMo 注册发布线 |
| SRC-MINIMAX | 七份 Daily 的技术目录边界 | 受阻 | 缺同期目录或具名技术原件，不能记零发布 |
| SRC-ARXIV | 七份 Daily 的历史日程、主题筛选、原公告可见范围、精确 v1/修订；另对[具名差额](./_sources/WEEKLY_DELTA.md#具名论文日期链)只查必要公告日、同核心早稿和确版 | 受阻 | 原榜历史缺段、早稿论坛受限和具名例外见 §5；不重扫宽表 |
| SRC-MISTRAL | [News](https://mistral.ai/news/) 本次首屏不达 2025-01；[官方 release notes](https://docs.mistral.ai/resources/release-notes) 2025-01-13 Codestral 至 2024-11-18 记录跨窗 | 已检查 | 日期只授可见 API/产品日志和新闻片段 |
| SRC-AI2 | [Papers](https://allenai.org/papers?o=81)该请求未返可用同期日期段；[Research 实际旧页](https://allenai.org/research?o=81)可见 12-10、01-21、01-30，[Newsletter archive](https://allenai.org/newsletters?o=20)的 12 月、1 月通讯以及具名 v1 技报补充 | 受阻 | 机构 Research 日期卡与通讯不代原 Papers 目录；仅待同期可枚举 Papers 原始切片或具名官方日期原件 |
| SRC-BLACK-FOREST-LABS | [Research](https://bfl.ai/research)及 [Blog](https://bfl.ai/blog)首屏止于窗后；从 [01-16 Finetuning](https://bfl.ai/blog/25-01-16-finetuning)上一条到[具名 NVIDIA 合作预告](https://bfl.ai/blog/25-01-03-nvidia) | 受阻 | BFL 页面日期 01-02、路径日期 01-03，但所指新品的 [NVIDIA 正式公告](https://nvidianews.nvidia.com/news/nvidia-blackwell-geforce-rtx-50-series-opens-new-world-of-ai-computer-graphics)为 01-06；缺同期可定时快照。其跨硬件/精度宣传与后续产物不当本周技术证据。 |
| SRC-PHYSICAL-INTELLIGENCE | [Research/Blog](https://www.pi.website/blog)日期卡从 2025-01-16 FAST 至 2024-10-31 π0，跨本窗 | 已检查 | 仅官方可见研究卡 |
| SRC-WORLD-LABS | [Research & Insights](https://worldlabs.ai/blog)研究线 2025-09-16 至 2024-12-02；News 2025-10-28 至 2024-09-20 | 已检查 | 各分栏公开卡片范围 |
| SRC-SSI | [Updates](https://ssi.inc/updates) 三个日期块，近邻 2025-07-03 → 2024-09-04 | 已检查 | 所查的官方更新，不外推未公开技术 |
| SRC-REFLECTION-AI | [Blog](https://reflection.ai/blog)当前可见卡不达 2025；[Newsroom](https://reflection.ai/newsroom)可见片段在 2026 | 受阻 | 需同期官方日期目录或带日具名技术材料 |
| SRC-AMI-LABS | [Updates](https://amilabs.xyz/updates)机构公开启动为 2026-03-10 | 不适用 | 不涉及成员此前个人研究 |
| SRC-THINKING-MACHINES | [官方 News](https://thinkingmachines.ai/news/)现存最早技术发布晚于本窗 | 受阻 | 仍待覆盖此周的官方历史原件或可核的机构启动时间 |
| SRC-PRIME-INTELLECT | [Blog](https://www.primeintellect.ai/blog)可见 2025-02-28 公告至 2024-11-29 INTELLECT-1 发布 | 已检查 | 只授公开目录，事件不从后续模型日期倒推 |
| SRC-SAKANA-AI | [Blog](https://sakana.ai/blog/) 2025-01-15 Transformer² 和 2024-12-24 出现在相邻日期 | 已检查 | 仅这一编年切片 |
| SRC-RECURSIVE | [Updates](https://recursive.com/updates)公开启动报道从 2026-05-13/14 起，首批研究卡 06-11 | 不适用 | 不覆盖团队成员早先独立发表 |
| SRC-MIND-LAB | [Updates](https://www.mindlab.im/updates)最早公开介绍 2025-12-01 | 不适用 | 仅所注册的研究入口 |
| SRC-SAND-AI | [Research](https://sand.ai/research/)官方可见技术公开最早为 2025-04-21 MAGI-1 论文、代码及 MagiAttention | 受阻 | 公开历史目录没有跨窗；只有同期官方原件或目录可扩大 |
| SRC-EVERMIND | [Blogs](https://evermind.ai/blogs)可定位 2025-09-30 LoCoMo 文章，不达年初 | 受阻 | 需同期官方技术目录或具名原件 |
| SRC-METR | [Research](https://metr.org/research/)已读日期断面 2025-01-31 至 2024-11-22 | 已检查 | 仅公开研究目录，不作所有评估断言 |
| SRC-PYTORCH | [GitHub 第 2 页](https://github.com/pytorch/pytorch/releases?page=2)10 卡及[分发](https://pypi.org/pypi/torch/json)，2.5.1 与 2.6.0 夹窗 | 已检查 | 正式分发与源码预览/夜间版分开 |
| SRC-MEGATRON-LM | [GitHub 第 5 页](https://github.com/NVIDIA/Megatron-LM/releases?page=5)10 卡与 [megatron-core 包](https://pypi.org/pypi/megatron-core/json)，0.9.0 与 0.10.0 夹窗 | 已检查 | 不以普通提交作 release |
| SRC-DEEPSPEED | [GitHub 第 4 页](https://github.com/deepspeedai/DeepSpeed/releases?page=4)10 卡与 [DeepSpeed 分发](https://pypi.org/pypi/deepspeed/json)，0.16.2 与 0.16.3 夹窗 | 已检查 | 两个发布时间分别对读 |
| SRC-VERL | [GitHub 第 2 页](https://github.com/verl-project/verl/releases?page=2)7 卡与 [verl 包](https://pypi.org/pypi/verl/json)，0.1 与 0.2 夹窗 | 已检查 | 不以现代默认实现描述早期版 |
| SRC-VLLM | [GitHub 第 7 页](https://github.com/vllm-project/vllm/releases?page=7)10 卡与 [PyPI](https://pypi.org/pypi/vllm/json)，0.6.6.post1 与 0.7.0 夹窗 | 已检查 | 正式发布、制品和普通 PR 日期不同 |
| SRC-SGLANG | [GitHub 第 5 页](https://github.com/sgl-project/sglang/releases?page=5)10 卡，v0.4.1 至 v0.4.3 的可见区间；[PyPI](https://pypi.org/pypi/sglang/json)核 12-28 post1、12-30 两包、01-06 post4 | 已检查 | 可见发行卡不枚举所有 post；实际包身份独立核验 |
| SRC-TRITON-LANGUAGE | [GitHub 发行列表](https://github.com/triton-lang/triton/releases)未到目标周，定点官方 v3.1.0/v3.2.0 与 [PyPI](https://pypi.org/pypi/triton/json)相邻发行 | 受阻 | 已核具名编译器制品；需当期有界发布卡以补正式历史目录，不由分页空响应记零 |
| SRC-FLASHINFER | [GitHub 第 38 页](https://github.com/flashinfer-ai/flashinfer/releases?page=38)10 卡，post1 为 BJT 12-23，post2 为 BJT 02-01；[PyPI](https://pypi.org/pypi/flashinfer-python/json)首个对应包 01-09，论文复用 01-04 Daily | 已检查 | 不混标签、分发及论文，新周未重报同核心 |
| SRC-NCCL | [GitHub 第 2 页](https://github.com/NVIDIA/nccl/releases?page=2)不达目标周，定点 2.23.4-1 / 2.24.3-1，并核 [NVIDIA release notes](https://docs.nvidia.com/deeplearning/nccl/release-notes/rel_2-24-3.html)和[分发](https://pypi.org/pypi/nvidia-nccl-cu12/json) | 受阻 | 只保留具名标签、厂商说明与 wheel；需同期完整发布段，不声称全覆盖 |
| SRC-HF-TRANSFORMERS | [GitHub 第 12 页](https://github.com/huggingface/transformers/releases?page=12)10 卡和 [PyPI](https://pypi.org/pypi/transformers/json)，4.47.1 与 4.48.0 夹窗 | 已检查 | 不从模型卡更新反推框架发布 |
| SRC-KSERVE | [官方 Release 第 3 页](https://github.com/kserve/kserve/releases?page=3)实际读 10 条：相邻 `v0.14.1` 为 2024-12-25T04:23:53Z，`v0.15.0-rc0` 为 2025-01-27T21:59:47Z | 已检查 | 仅正式与候选 Release；不能推任意提交，未以限额的 API 空结果代替 |
| SRC-RAY | [GitHub 第 4 页](https://github.com/ray-project/ray/releases?page=4)底至[第 5 页](https://github.com/ray-project/ray/releases?page=5)首，另核 [PyPI](https://pypi.org/pypi/ray/json)2.40.0 与 2.41.0 | 已检查 | 各页 10 卡，检查区间不覆盖 nightly |
| SRC-MCP | [规范 Releases](https://github.com/modelcontextprotocol/modelcontextprotocol/releases)及 [Python SDK v1.1.3](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v1.1.3)、[v1.2.0](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v1.2.0) | 已检查 | 分开规范和 Python SDK；不据这个版本外推其他语言 SDK 或业务授权 |
| SRC-OPENREVIEW | 仅复用日报已查的具名早稿及原停止点 | 受阻 | 相关早稿需取得可读官方日期和确版；不探测用户停查身份 |
| SRC-LLAMA-CPP | 复用 [01-03 Daily b4406](../../01/03/README.md)具名精确发布 | 已检查 | 只支持该次请求级 adapter 变化与本次对照 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [SGLang 0.4.1.post2／post3](https://pypi.org/pypi/sglang/0.4.1.post3/json) | 2024-12-30 | 同版族将单请求 Prefill 作为调度选项、将请求 token ID 作为显式返回契约，不要求改变正常文本响应；2 + 2 + 1 = 5 | 标准完成 | 仅报告：两个补丁的具体行为及默认条件 |
| [MCP Python SDK v1.2.0](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v1.2.0) | 2025-01-04 | 将 Python 函数声明接入发现与参数校验，服务端上下文不在调用者 schema；2 + 2 + 1 = 5 | 标准完成 | 已有覆盖：`AGENT-MCP` [Ch83 · 授权](../../../../books/part-07-agent/83-mcp.md#mcp-不等于-tool-authorization) |
| [2 OLMo 2 Furious v1](https://arxiv.org/html/2501.00656v1) | 2025-01-03 | 一个训练压力测试和一个归一化组合消融，分别说明稳定性读取不能用终局收敛或单组件对比代替；2 + 2 + 3 = 7 | 深入完成 | 整合：`TRAIN-PRETRAINING` [Ch28 · 训练稳定性](../../../../books/part-04-training-system/28-pretraining.md#训练稳定性是多层系统问题)，已独立写后读回 |
| [Dynamic Scaling of Unit Tests v1](https://arxiv.org/html/2501.01054v1) | 2025-01-03 | 在同生成池/给定总验证预算下，按估计难度分配普通算法题的测试，检查是否比均匀分配更划算；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 · 独立评审预算与错放/错拒](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#judge-从被动-scorer-演进为有预算的-evidence-acquisition-policy) |
| [Multimodal Textbook v1](https://arxiv.org/html/2501.00958v1) | 2025-01-03 | 从宽松图文共现改作按讲解进度选帧并组织跨模态样本；分开字幕校订、OCR 和抽帧评价；2 + 2 + 2 = 6 | 标准完成 | 仅报告：局部语料构建对照，不把数据来源与表示质量的共同差额写成普遍规则 |
| [VideoRefer v1](https://arxiv.org/html/2501.00599v1) | 2025-01-03 | 把提供给对象编码器的时间证据与训练时描述/问答粒度分开对照；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23 · 帧预算、事件覆盖与补充读取](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#帧预算事件覆盖与补充读取) |
| [VideoAnydoor v1](https://arxiv.org/html/2501.01427v1) | 2025-01-03 | 参考外观和运动轨迹用不同输入约束，同一消融两套结果分开验；2 + 2 + 2 = 6 | 标准完成 | 仅报告：保留该受测编辑机制，不改变 Ch24 的一般生成框架 |
| [LUSIFER v1](https://arxiv.org/html/2501.00874v1) | 2025-01-03 | 先对齐输入表示接口，再训练下游表示几何，给出跨语言分任务反侧；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-RAG` [Ch76 · 编码变化按语料和请求分层重验](../../../../books/part-07-agent/76-rag.md#编码容量与读出路径改变后索引也要重新验收)；具体两阶段配方仅留本报告 |
| [CodeElo v1](https://arxiv.org/html/2501.01257v1) | 2025-01-03 | 用共同在线判题协议减少评估环境混杂，并显示语言和赛事分层会改变估计；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 · 评估绑定完整对象](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#第一个不变量评估声明必须绑定完整对象) |
| [WeAudit v1](https://arxiv.org/html/2501.01397v1) | 2025-01-03 | 用户发现、他人能否理解、是否可行动分账；保留多数同意不等于覆盖少数经验的反侧；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 · 评分与发现分开验收](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#judge-从被动-scorer-演进为有预算的-evidence-acquisition-policy) |
| [AutoPresent v1](https://arxiv.org/html/2501.00912v1) | 2025-01-03 | 显式统计执行失败，分离渲染后品质和整体交付成绩；否则生产失败被成功样本均分掩盖；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 · 环境、接口与需求各有失败分母](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#环境可运行接口实现和需求满足各有失败分母) |
| [Image Safety Judge v1](https://arxiv.org/html/2501.00192v1) | 2025-01-03 | 对限定的图像政策，先判明条件、证据不足再升级评审；2 + 2 + 2 = 6 | 标准完成 | 仅报告：限定政策和评价集的防御性结果，不为线上阻断或安全签字 |
| [PaD-TS v1](https://arxiv.org/html/2501.00910v1) | 2025-01-03 | 时序合成的单样本真实与总体边际、变量关联三个量可以相互反向，不能用一个指标验收；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-DATA` [Ch27 · 合成输出的边际、联合分布与下游效用分别验收](../../../../books/part-04-training-system/27-data.md#synthetic-data从先生成再打分到-specification-compilation)，见统计摘要扩样段 |
| [LightningDiT／VA-VAE 技报 v1](https://arxiv.org/html/2501.01423v1) | 2025-01-03 | 技报新增受控比较：表示对齐可使下游生成更易学而牺牲少量重建；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23 生成与重建分别验收](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#让坐标适合任务而不只适合重建) |
| [LTX-Video 技报 v1](https://arxiv.org/html/2501.00103v1) | 2025-01-03 | 只纳末步由 decoder 去噪的有／无对照，不重报原模型或 timestep-conditioned decoder；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限内部偏好，不改变原像素／生成分责，不外推时间或质量 |

## 4. 证据与知识整合

复用路径见 [日报证据表](./_sources/DAILY_REUSE.md)，不重复生成已审阅事件。两批独立准入校准见[原账](./_sources/WEEKLY_DELTA.md#首批独立准入校准)，不代替 §6 的整周复核。

### [SGLang 0.4.1.post2／post3](https://pypi.org/pypi/sglang/0.4.1.post3/json)

[签名摘要与比较底本](./_sources/WEEKLY_DELTA.md#已识别的工程材料)：实际比较相邻三个公开 wheel；post2 的 `server_args.py` 默认关闭 `prefill_only_one_req`，scheduler 的等待队列循环中，已接受一个请求后可停止继续附加。它改变该批次的组装，不是把整条引擎全局限制为只能处理一个请求，也不保证 TTFT 变好。post3 的 `return_token_ids` 默认关闭；显式开启后，scheduler 填 input/output IDs，detokenizer 传递这些字段，TokenizerManager 把相应 ID 列表加到输出。已存在的 skip-tokenizer 路径也可能有 output IDs；不把可选字段当作所有 HTTP 接口或 tokenizer 配置的必然响应。工件同时含设备/shape/dtype 配置和投机相关符号，但未运行或证明端到端可用，未披露基准。保持变更在本周报告，不因历史参数加入新章节内容。

### [MCP Python SDK v1.2.0](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v1.2.0)

对照北京 01-03 发的 [v1.1.3](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v1.1.3)，stdio、初始化选项和元数据类型是具体 SDK 修补，不能认成新版协议。v1.2.0 的 [Tool.from_function/Tool.run](https://github.com/modelcontextprotocol/python-sdk/blob/v1.2.0/src/mcp/server/fastmcp/tools/base.py#L28-L75)使用参数模型导出 JSON Schema，跳过带 SDK `Context` 注解的参数；[server.list_tools 与 call_tool](https://github.com/modelcontextprotocol/python-sdk/blob/v1.2.0/src/mcp/server/fastmcp/server.py)分别发布那个 schema 和从服务端当前请求取 Context，校验业务参数的调用另走 tool manager。路径可按静态源码复查，未执行 SDK 跨客户端测试；schema/上下文注入都不替 principal、policy、租户作用域或实际 effect 授权。Ch83 现有从能力声明到独立授权的边界已涵盖取舍，不为 SDK 升级重写。

### [2 OLMo 2 Furious v1](https://arxiv.org/html/2501.00656v1)

与 [11 月 26 日公开的模型及方案说明](https://allenai.org/blog/olmo2) 去重，本周新增的是确版技报给出的两类对照。§3.2 在主要通过缩短 warmup 使异常更快出现的 baseline 上，改变初始化后梯度范数尖峰分数从 0.40 降至 0.03，但该曲线收敛略慢。尖峰是相对过去窗口定义的读数，不等损失或外部能力；不能按这个实验证明初始化对任何生产训练都更好。§3.3.2 与 Fig.7 是另一组对照：分别变换 Attention/MLP 分支输出（不是归一化加过 residual 的整条流）和 Q/K 的 RMSNorm；联合版本 0.108 降至 0.069，并非任一个单改动都有足够作用。该比较是作者有限训练切片、未复现；不能从两张图合算收益、推广到任意架构或用相同阈值作为停止条件。Ch28 正文已承接多信号时间线，独立写后确认压力对照不替正常收敛、组合不替单组件检验，未把 Ch17 的算子解释复制进来。

### [Dynamic Scaling of Unit Tests v1](https://arxiv.org/html/2501.01054v1)

§3.2 的难度是指定 policy 反复采样后经已知测试估计的通过率，不是问题的固有标量。§4.2 Fig.6 比较相同预算下按预测通过率、真实通过率代理及均匀分配；MBPP Plus 增益较明显，§7 同时指出 HumanEval Plus 数据上的上浮有限，而且用于策略生成预算的代理不能自动适合验证器预算。§4.3 Table 2 在 HumanEval Plus、Llama3.1-8B 作为策略的切片里，CodeRM-8B 的 100 测试多数票相对单测试让 FRR 从 38.55 降至 22.71，却让 FAR 从 11.17 升至 16.48。Appendix D 以判为通过的样本为 FAR 分母（FP+TP），以判为不通过的样本为 FRR 分母（FN+TN），不是按真实类划分的常规 FPR/FNR。更多生成测试不是独立真值；生成、执行成本及错放/错拒都要单独验收，不外推到生产代码或训练收益。只保留普通算法题对照。

### [Multimodal Textbook v1](https://arxiv.org/html/2501.00958v1)

§3.2 用英文教程的 ASR、OCR 和关键帧组织按顺序读取的图文样本。§5.4/Table 6 的移除转写校订、移除 OCR、替换抽帧器是三个对照：更多关键帧不保证更好；原素材、语言模型校订和 OCR 另付制备/误差成本。另组语料的 perplexity 更低却不保证这一小样本任务表现，不能将数据差额归因给时序对齐一项。保留报告例证，不为一份英文教材数据增加长期主线。

### [VideoRefer v1](https://arxiv.org/html/2501.00599v1)

§3.2 给定可指对象的区域，在跨帧表示中合并时序信息，而不是把每一帧各自回答。§4.3/Table 5 的单帧与多帧比较，和 Table 6 改训练材料描述/问答类型的比较不可相加；长程遮挡与任意对象身份并未验证。[仓库](https://github.com/pageback/VideoRefer)另记 01-01 代码/基准事件，未证明同日已公开同核心全文或精确北京时间，不用于挪动论文归属。Ch23 已区分初始帧、时间索引、追加观察和实际可回答性。

### [VideoAnydoor v1](https://arxiv.org/html/2501.01427v1)

§3.2 的 Pixel Warper 把参考外观与轨迹条件接到编辑路径；§4.4/Table 4、5 分别测外观代理与跟踪一致性，不能由一者代另一者。人评为 20 位标注者、20 组片段，几个基线共同接收已编辑首帧；不意味着任意运动、遮挡或具身轨迹可行，附带 warping 和时序条件本身有算力/数据代价。保留该视频编辑例证。

### [LUSIFER v1](https://arxiv.org/html/2501.00874v1)

§3.2 第一阶段以英语训练 connector 和多语 encoder、冻结目标 LLM；第二阶段以对比目标适配表示端，不是推理时随接随用，也不是多语模型从未用过多语预训练。Table 2 的 IndicCrosslingual 收益不能覆盖 STS17/22 小幅反退；Table 3 表明两个训练环节不能同名。对检索的可迁移结论是改表示后按语种、语料和任务分别回归；Ch76 已有编码器、查询/文档表示、索引和按请求类型重验的原则，不声称已写入 LUSIFER 的跨语训练配方。

### [CodeElo v1](https://arxiv.org/html/2501.01257v1)

§3.3/§4.1 把普通编程竞赛提交交给同一个有私有用例/特殊判题的环境；估算 Elo 依赖同场人口和评分规则，不是模型独立的官方账号评级。§5.2–5.3 显示换语言和比赛组使估计变化，解题数很低时多通过一题也会撬动排名；单榜不能比较不同竞赛语言/资源预算，更不推生产仓库能力。Ch66 已绑定任务、harness、评分和比较的人口。

### [WeAudit v1](https://arxiv.org/html/2501.01397v1)

§4–6 的顺序是用户报告、他人能否理解、从业者判读行动性。三周研究面向 Stable Diffusion 2.0，45 名学生参与、10 位从业者访谈，并非随机治理措施试验；少数报告被专家理解却未获多数复核者理解，不能用同意率签问题真实性、公允或已修复。 [Qeios 01-29](https://www.qeios.com/read/B1LXNV)和 [正式 CSCW/PACM HCI](https://doi.org/10.1145/3757702)不用于倒改公告日。Ch66 已要求把评判稳定性与独立发现两类目的分验，保留人审裁决。

### [AutoPresent v1](https://arxiv.org/html/2501.00912v1)

§3.3 将执行成功作为全体样本的分项，单列可渲染子集的设计分，并在 overall 为执行失败保留零分，不按幸存者提拔生成器。§5.5/Table 6 的端到端细化对照只覆盖 GPT-4o 单页，未比较等费用整套幻灯片或编辑效果；新增生成、执行和渲染预算不能忽略。结构化原件可编辑还需要实际修改测试，Ch66 已区分可执行、呈现质量、原生可编辑性及真实交付。

### [Image Safety Judge v1](https://arxiv.org/html/2501.00192v1)

§3 把政策条件、较便宜的预筛和证据不足时的进一步判别分开；§4.1–4.3/Table 2–3 对照固定条件下的直接判别和完整政策输入。标注来自限定策略与有限构造数据，不提供实际流量的误拦/漏检、政策变更成本或部署保证；防御应用仍应人工审查边界案例、校准对应人口并独立核成本。HTML 渲染中的日期脚注与精确 [arXiv v1 记录](https://arxiv.org/abs/2501.00192v1)不同，按 v1 的公告联合界而非渲染日期归属；不采用 v2 或有害样本生成细节。

### [PaD-TS v1](https://arxiv.org/html/2501.00910v1)

§3/§4 Fig.5、Tables 5–7 的结果只支持受测时间序列：在 Energy 中加重对变量相关性分布的约束时，该指标先更接近原数据，但分量分布代理变差，权重过大两者都恶化。额外群体目标和分组采样也改变成本，作者表中合成配方的训练时间长于 Diffusion-TS。启发只用于独立度量边际、联合和真实下游可用性，不把单域的相关性量尺搬到其他生成任务；Ch27 已明确这三道检查。

### [LightningDiT／VA-VAE 技报 v1](https://arxiv.org/html/2501.01423v1)

[固定初版仓](https://github.com/hustvl/LightningDiT/commit/0e483457f4f142f57c5ca164f7d172880e1055a6)已有训练配置、采样与[整系统结果表](https://raw.githubusercontent.com/hustvl/LightningDiT/0e483457f4f142f57c5ca164f7d172880e1055a6/images/results.png)，其中已有组合版 rFID 0.28，但没有 v1 §6.2 Table 4 的同配置对照。1 月 3 日可确定的是 arXiv 版该组新证据，不把仓的 01-01/01-02 文字当作同一论文首公开证明。在作者的 LightningDiT-B/图像配置，DINOv2 特征对齐相对 naive 版使训练后生成 gFID `22.62→15.82`，同时重建 rFID `0.26→0.28`、PSNR 也下降；SAM 分支的 rFID 未随 gFID 一起变化，§5.2 也不建议把高维分支的结论照搬低维 tokenizer。不把整配方的训练效率宣传归给单项对齐。Ch23 已区分重建、坐标结构和固定下游生成消费者的质量及成本，保留报告中的局部对照即可。

### [LTX-Video 技报 v1](https://arxiv.org/html/2501.00103v1)

[作者发布记录](https://github.com/Lightricks/LTX-Video#december-20th-2024-new-checkpoint-v091)记 11 月模型先发、12-20 v0.9.1 的 timestep-conditioned decoder。再对读作者 [11 月固定说明](https://huggingface.co/Lightricks/LTX-Video/blob/84631c2/README.md)、[12 月固定说明](https://huggingface.co/Lightricks/LTX-Video/blob/00a16e1/README.md)和 [1 月仓库 link 补丁](https://github.com/Lightricks/LTX-Video/commit/d4269dbdb139c9c0d4a8e4330b4e8a1d5b105c25.patch)：前两者无 §4.4 的有／无末步去噪人评，后者确证指向 arXiv，但不解决作者把「研究论文」另标 12-31 的日界。只纳 01-03 arXiv 可确证的实验增量。§4.4 比较 decoder 条件 `t=0.05` 与 `t=0`，内部偏好称运动较大的场景更明显；正文未给各条件绝对成本、评价者独立性或足以推广长视频的结果。不把生成高频称为取回原图细节；Ch23 已要求把编码重建与预测 latent 上的生成质量分别验，不加重复机制段。

## 5. 缺口与下一步

**本窗终态保留项：** 以下外部缺口不用于正面证据，不进入 Books，不支撑无遗漏断言，按相应条件定点重开。

- **官方发行目录：** [逐卡读回](./_sources/WEEKLY_DELTA.md#官方发行列表补查)，不以 PyPI 代理 GitHub。Ai2 Papers、Triton、NCCL 仍缺同期有界官方目录，现有具名材料及日期卡不能补齐整个来源范围；只在可复查官方目录或具名原件到达时重开该行。
- **日期档案恢复点：** [01-04 Daily 的具名停点](../../01/04/README.md#5-缺口与下一步)中，GPT4Scene 需要同时期的同核心公开记录或作者日期更正；TAPE 不重开原验证论坛，只等独立可得的作者带日期原件。RetrievalAttention v3、Large Language Monkeys v3 只等精确版本公告（后者另需改动配置）；2501.00032/00073 只等可定日的公告或同核心正文，均不作正面证据。
- **本窗外部保留：** 七份日报 §5 中的停查项、同核心早稿、历史公告及机构切片限制仍隔离，不用作正面证据或无遗漏断言。具名 [SSM v1](https://arxiv.org/abs/2501.00658v1) 的同核心 ICLR 线索触发早稿检查：两个 OpenReview forum 本轮均返回人机验证，不重试受限入口；需作者带日期的同核心全文或官方历史公开证明来区分早稿和 01-03 arXiv 公开，恢复在 [具名日期表](./_sources/WEEKLY_DELTA.md#具名论文日期链)及其审阅停点，不用这个家族论证本周新增或更新 Books。

## 6. 复核

复核者：Erdos（非 W01 作者、非 Ch28 写入者）

结论：通过

七份日报 7/7 的标题、前一完整北京时间自然日及 §6 签署对齐；对回旧稿 Git blob，未叠加日级候选数或沿用旧周窗口。复用上一轮 13/13 的日期、贡献、对照限制和 Books 判断，包括 SGLang 三份 wheel、MCP 固定实现、动态单测 Table 2 及 Appendix D 分母。Textbook 是 Daily 题摘排除后新增的 Table 6 实质证据，不是日报已审贡献重列。Ch28 的 OLMo 2 实际段落和 Ch17 的归一化 owner 边界通过写后复核；PaD-TS 锚点及 LUSIFER 已有覆盖措辞已纠正。

本轮定点核 2/2 新增：LightningDiT 的初始 commit 文件树、README 和早版结果图已包含整系统成绩，但不是 v1 §§5.2、6.2 的受控反侧；LTX-Video 的两份固定早卡和 01-03 仓补丁与 v1 §4.4 分别对读，只纳新增的内部偏好证据。两项按精确 v1 和同 DOI 登记确认北京 01-03 的 arXiv 事件，不把提交、回顾日期或公开模型的时间当作同一事件。Ch23 的表示重建与生成消费者分验已有覆盖，第二项不增加长期规则。全表 15/15 已核。核[逐卡日期和止点](./_sources/WEEKLY_DELTA.md#官方发行列表补查)后，分发工件不再代原注册入口；Ai2 Papers、Triton、NCCL 的历史缺段仍按 §5 隔离。

排除分层抽检沿用 7 个具名样本：工程窗外的 KServe v0.14.1、机构预告 BFL、arXiv 日界 EnerVerse、早稿去重 Chunk-Distilled LM、范围边缘 MapEval／Graph G2PT／SeFAR；不称覆盖其余排除全集。安全仅保 Image Safety Judge 的防御性判断；原停查材料及 SSM 论坛未重开。上一轮分歧是两条可行动证据不能只等日期材料、分发包不能代发行列表；现已按以上范围闭合。用 `python3 -B scripts/validate_research.py --report papers/2025/weekly/2025-W01/README.md` 检查格式与一致性，机器通过不替代语义验收。
