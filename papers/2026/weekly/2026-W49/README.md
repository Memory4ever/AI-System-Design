# Weekly Research — 2026-W49

**规范：** V3
**窗口：** 2026-11-29 ～ 2026-12-05
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-06T12:07:11+08:00

## 1. 结论

七份已验收 Daily 共 382 个事件行，归并为 368 个家族。周频补查新增 17 个不重复家族（8 机构／评价，9 工程），合计 **385 个**，不把版本链、重复发布和补充解释再算一次。周补 4 项深入（其中 2 项是版本发布约束例外）、13 项标准；1 项整合、2 项已有覆盖、14 项仅报告。保留原日所有处置、证据及日期，不重复变更 Books。

本周最有长期价值的差额是：**即便每次都传全量新权重，也可以改变谁收哪片，而不必先把全量汇集到一处。** 将全量分片直传与依赖共同旧版本的稀疏差分并列写入 Ch35，并说明部分落地后禁止混代生成。其余材料提示两个边界：缓存页共享与逻辑状态发布不是同一件事；评估可保留严重失效、未观察和作用域约束而不被一个平均分抹掉。

## 2. 来源覆盖

日频仅复用 [11-30 至 12-06 七份日报](./_sources/DAILY_REUSE.md)，实际覆盖 11-29～12-05。机构、工程原始停点见[周频机构](../_sources/2026-W49/ORG.md)、[周频工程](../_sources/2026-W49/INFRA.md)。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | 复用七日 Research／RSS 与 Dots 具名报告。 | 已检查 | 联合声明与 Anthropic 同家族，不作技术实证。 |
| SRC-ANTHROPIC | 复用七日 Research／News 及四个 Claude Code 精确发行版本。 | 已检查 | Code、独立研究和 Bedrock 版本按各自实际身份归并。 |
| SRC-GOOGLE-AI | 复用 Google/DeepMind 官方博客、目录可见切片与具名 AI Studio 变更。 | 受阻 | 年度 Pubs 不支持全周逐日枚举，指定停查项保持原状态。 |
| SRC-META-AI | 复用 Meta 研究站与 FAIR 所见公开发布。 | 受阻 | 缺 FAIR 论文带日界的完整正式切片。 |
| SRC-QWEN | 复用 Qwen Cloud、研究站、Code 与 Qwen4 模型工件；vLLM 周频仅定点核同发布。 | 受阻 | 动态研究目录和早日切片不完整；已核模型与代码事件独立有效。 |
| SRC-DEEPSEEK | 复用官网、新闻和 API 记录及具名政策原件。 | 受阻 | 月份不能锚定该 PDF 的首公开日本周或窗外。 |
| SRC-MOONSHOT | 复用原 Blog、精确 CLI／Desktop 版本及日期边界。 | 已检查 | 不把 canary 当正式稳定版。 |
| SRC-TENCENT-HUNYUAN | 按七日日报继承暂停，未查原目录或替代入口。 | 受阻 | 不作零命中断言。 |
| SRC-ZAI | 复用 Research「全部」、正式版本和具名发布。 | 已检查 | 合作部署或仓库更新时间不等新模型首发。 |
| SRC-BYTEDANCE-SEED | 复用研究和论文、博客按语言分页、具名 VeOmni 发行。 | 已检查 | 未扩至暂缓应用或普通提交。 |
| SRC-BAIDU-ERNIE | 复用技术博客与官方发行停点。 | 已检查 | 不把品牌发布当模型系统证据。 |
| SRC-XIAOMI-MIMO | 复用可见研究卡、MiMo-Code 与具名原件。 | 受阻 | 无日期研究卡不能补足日序。 |
| SRC-MINIMAX | 复用中英目录、M4／Forge V2／FLE 精确原件。 | 已检查 | 分开模型、训练系统和评价合同；不合并性能或排名结论。 |
| SRC-ARXIV | 复用 7 个实际日窗及对应公告。跨日版本按基 ID 归并。 | 受阻 | 精确版本与首公开疑点保留原日缺口；周末零公告不等任何来源都无文章。 |
| SRC-MISTRAL | [News](https://mistral.ai/news/) 最新可见卡从 12-03 Crash Dynamics 经 12-02 Keyrings、内容标记及 GLM 上云，12-01 Voxtral、11-30 Clipstral，到上一月 Le Chonk；检查具名技术文。 | 已检查 | Crash Dynamics 为暂缓的科学/工程领域模型；GLM 上云不是新模型机制；内容标记为 Keyrings 家族附属部署事实。 |
| SRC-AI2 | [Papers](https://allenai.org/papers) 为精选、以 venue/年份为主；[Latest](https://allenai.org/research) 12-03 Molmo 3 → 11-30 Olmicro 与合辑 → 11-25/11-23，逐篇核详情日期和作者报告。 | 受阻 | 新闻切片已覆盖，精选 Papers 不支持对未列日级原始论文作零命中断言；如有带日期的完整公开目录或具名遗漏，再补该项。 |
| SRC-BLACK-FOREST-LABS | [Research](https://bfl.ai/research) 12-03 FLUNG → 09-22；[Blog](https://bfl.ai/blog) 12-03 FLUX 3.1、12-02 TEXTUR → 10-15。 | 已检查 | FLUNG 为 Daily 复用；[FLUX 3.1](https://bfl.ai/blog/flux-3-1) 为更新、接口与展示，未披露足够隔离新增机制的对照；[TEXTUR](https://bfl.ai/blog/textur1-graswald) 是服装业务实例。 |
| SRC-PHYSICAL-INTELLIGENCE | [主页](https://www.pi.website/) 最新 10-13 API beta → 04-16，核 [Research](https://www.pi.website/research) 精选条目和 [Blog](https://www.pi.website/blog) 入口，无可确认为本窗的具名发布。 | 受阻 | 研究页所见精选无逐项时间，Blog 路径不能替代完整日序；有带日期技术稿或具名项目后定点复核。 |
| SRC-WORLD-LABS | [Research & Insights](https://www.worldlabs.ai/blog) 首 11-12 Atlas → 11-05 Frameboy，均早于下界。 | 已检查 | 无本窗目录项，不重开 Atlas。 |
| SRC-SSI | [Updates](https://ssi.inc/updates) 最新 07-26；[主页](https://ssi.inc/) 无其他带日期研究项。 | 已检查 | 算力合作不当作模型能力或训练效率实证。 |
| SRC-REFLECTION-AI | [Blog](https://reflection.ai/blog) 11-30 Iris 发布族，置顶 Mr. Beam 详情仍为 11-20；[Newsroom](https://reflection.ai/newsroom) 12-02、11-30 的合作新闻 → 11-20。 | 已检查 | 只审安全测量和发布边界；不采可用于复现滥用的内容。商业合作、政策倡议和同日子材料不另计。 |
| SRC-AMI-LABS | [Updates](https://amilabs.xyz/updates) 仅 03-10 启动；[主页](https://amilabs.xyz/) 为方向与联系。 | 已检查 | 未见本窗带日期技术发布。 |
| SRC-THINKING-MACHINES | [Connectionism](https://thinkingmachines.ai/blog/) 首 11-13 4-bit；[News](https://thinkingmachines.ai/news/) 11-24 Mantic → 11-20 Inkling 2 Mini。 | 已检查 | 无本窗目录项。 |
| SRC-PRIME-INTELLECT | [Blog](https://www.primeintellect.ai/blog) 12-01 Fused Load Balancing → 11-19 RL Residency；定点比较 10-29 基线 Mega MoE 及 Ch36。 | 已检查 | 性能证据为作者技术文的受限对照；本次未核对应实现代码或复现，不扩大为全仓提交审计。 |
| SRC-SAKANA-AI | [Blog](https://sakana.ai/blog/) 12-03 Antler 合作、12-02 应用、11-30 子公司 → 11-26；[官方 GitHub](https://github.com/orgs/SakanaAI/repositories?type=all) 定位上述相关项及 [ShinkaEvolve 官方 release feed](https://github.com/SakanaAI/ShinkaEvolve/releases.atom)（最新 11-13 UTC）。 | 已检查 | REST 403 后用发布 feed；不对全组织普通提交作零活动断言。前周 ShinkaEvolve 修复不重列。 |
| SRC-RECURSIVE | [Updates](https://recursive.com/updates) 首 Flint 目录列 10-21、详情列 10-18；下一官方具名文章 06-11。两个 Flint 日期均早于窗口。 | 已检查 | 不为窗外 Flint 裁定首次公开冲突。 |
| SRC-MIND-LAB | [注册旧域](https://macaron.im/mindlab) 跳往官网；[Publications](https://www.mindlab.im/publications) 7 条（首 10-16）；[Updates](https://www.mindlab.im/updates) 首 11-26 Multi-LoRA → 11-05 MoL2。 | 已检查 | W48 已处理部署增量，不重开。 |
| SRC-SAND-AI | [组织](https://github.com/SandAI-org) → [MAGI-1 release Atom](https://github.com/SandAI-org/MAGI-1/releases.atom) 无 entry（feed 自身更新时间非 release）、[MagiAttention Atom](https://github.com/SandAI-org/MagiAttention/releases.atom) 最新 v1.1.8 为 11-07 UTC；官网所指 [MAGI-2 技术公告](https://sand.ai/blog/magi-2) 11-24。 | 已检查 | GitHub REST 403，以官方 Atom 和 HTML 交叉确认；不把一般 commit 算成稳定发行，也不由旧公告预告推本周已有新报告。 |
| SRC-EVERMIND | [入口](https://evermind.ai/)和[官方博客](https://evermind.ai/blogs)日期非顺序，按可见日期判断；最近 11-19 系列，技术置顶 09-04；未见 11-29～12-05 的新日期。 | 已检查 | 不将长期活动宣传卡视为新技术发布。 |
| SRC-METR | [Research](https://metr.org/research/) 首 11-20；[Notes](https://metr.org/notes/) 12-05、12-01、11-30 → 11-16；[Updates](https://metr.org/blog/) 首 11-24 → 11-05。 | 已检查 | Notes 是作者署名、低于正式 Research 的低审阅强度研究便签；不把解释性观察作独立因果验证。 |
| SRC-PYTORCH | [Releases](https://github.com/pytorch/pytorch/releases)首 30 条停止于窗前；最新 v2.15.0（10-29 北京）。 | 已检查 | 无本窗正式发行。 |
| SRC-MEGATRON-LM | [Releases](https://github.com/NVIDIA/Megatron-LM/releases)，最新 core_v0.20.1（11-20 北京）。 | 已检查 | 无本窗发行，不把一般合入当版本发布。 |
| SRC-DEEPSPEED | [Releases](https://github.com/deepspeedai/DeepSpeed/releases)，11-29 v0.20.2 → 11-25 v0.20.1。 | 已检查 | 与 [11-30 Daily](../../11/30/README.md)同事件，已写 Ch35 的 checkpoint/RNG 不重写。 |
| SRC-VERL | [Releases](https://github.com/verl-project/verl/releases)，12-03 v0.10.0；首 30 条跨过下界；定点读 pinned RFC 与合入变更。 | 已检查 | 旧合入日期不移动，研究对象是此次版本公开的部署合同。 |
| SRC-VLLM | [Releases](https://github.com/vllm-project/vllm/releases)，最新 v0.34.0（11-17 北京）；12-04 [Qwen4 联合说明](https://blog.vllm.ai/2026/12/04/qwen4-35b-a3b)。 | 已检查 | 无当周正式 release；联合工程说明复用模型家族，不推发布版本或任意部署支持。 |
| SRC-SGLANG | [Releases](https://github.com/sgl-project/sglang/releases)，12-05 v1.0.0；首 30 跨周下界。 | 已检查 | 只取具实质差额的混合缓存默认，不逐标签计数。 |
| SRC-TRITON-LANGUAGE | [Releases](https://github.com/triton-lang/triton/releases)首屏 8 项，最新 3.9.0（10-28 北京）。 | 已检查 | 无本窗编译器发行，不是 NVIDIA 推理服务器。 |
| SRC-FLASHINFER | [Releases](https://github.com/flashinfer-ai/flashinfer/releases)：12-03 v0.7.7rc1、12-04 v0.7.6.post1，底座 11-25 v0.7.6。 | 已检查 | RC 重列的 Hopper barrier 纠错已在旧正式版；只取 post1 的独立 artifact 选择差额。 |
| SRC-NCCL | [Releases](https://github.com/NVIDIA/nccl/releases)跨 12-03 NCCL4Py 到 11-24 core。 | 已检查 | Python release 不等 NCCL core 或任何后端兼容。 |
| SRC-HF-TRANSFORMERS | [Releases](https://github.com/huggingface/transformers/releases) 12-02 5.25.0、12-03 5.25.1、12-04 5.26.0 → 11-25 5.24.1。 | 已检查 | 递归 cache 的兼容沿同家族，不以新版本号把行为重新首发。 |
| SRC-KSERVE | [Releases](https://github.com/kserve/kserve/releases)，最新 v0.22.0-rc0（11-28 BJT）。 | 已检查 | 无窗内发行。 |
| SRC-RAY | [Releases](https://github.com/ray-project/ray/releases) 12-05 2.61.0，首段核至 11-25 的维护发行。 | 已检查 | 限版本内默认认证与监控接入差额，不扫安全修补条目或复现步骤。 |
| SRC-MCP | [协议发行](https://github.com/modelcontextprotocol/modelcontextprotocol/releases)，最新 2026-07-28（07-29 北京）。 | 已检查 | 无当周协议发版，不拿主分支或 SDK 提案作正式协议。 |
| SRC-OPENREVIEW | 复用当周 Daily 的具名 WorldPrism 等身份问题；定点查看 [NeurIPS 正式出版](https://proceedings.neurips.cc/)、会议目录与 12-04 ED 回顾。 | 受阻 | 具名旧附件仍缺；会议目录和会务回顾不足以证明周内有可归属的整会首发，不扫全文。 |
| SRC-TENSORRT-LLM | 具名 [v1.4.0rc5](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v1.4.0rc5)，核 release 前 12 项至周窗前。 | 已检查 | 仅 RC 已披露的默认 KV 路径适用边界，不视为稳定行为。 |
| SRC-LLAMA-CPP | 具名正式 [v1.1.1](https://github.com/ggml-org/llama.cpp/releases/tag/v1.1.1) 12-04 的共享 SWA cell；一般滚动构建不纳入。 | 已检查 | 状态释放条件是特定 cache 版本；模型支持列表不独立计分。 |
| SRC-KUEUE | 具名 [v0.21.0](https://github.com/kubernetes-sigs/kueue/releases/tag/v0.21.0) 11-30 及 CapacityBuffer，首屏 12 项越过周窗。 | 已检查 | 同日维护支不重复收录，限 alpha 合同。 |

没有其它独立的周级按需触发；原日已经点查的来源仍由原日报承载。来源停止线不等全站、所有提交或会议目录完整覆盖。

## 3. 候选与判断

只列 17 个周新增。七份 Daily 的完整证据与首次公开／重要版本由[复用及跨周去重记录](./_sources/DAILY_REUSE.md)承载。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Mistral Clipstral](https://mistral.ai/news/mistral-multimodal-embed/) | 2026-11-30 | 共用图文相似空间时，视频改时空汇聚路径而非另创一个索引空间；2+1+2=5 | 标准完成 | 仅报告：Ch23 的受限表示／对照实例，不能推出统一部署预算的收益。 |
| [Mistral Voxtral Transcribe 3](https://mistral.ai/news/voxtral-transcribe-3-tech-deep-dive/) | 2026-12-01 | 将语义 VAD 的预告与确定的 turn end 分开，以不同代价交换提前反应、误截和取消；2+1+2=5 | 标准完成 | 仅报告：特定语音配置不授生成或副作用的通用提交权。 |
| [Mistral Keyrings / TextOrca](https://mistral.ai/news/keyrings-textorca-watermark/) | 2026-12-02 | 固定目标采样边缘时，重复输出多样性和多键检测误报需要分别控制；同一文字重打分隔离检测器贡献；2+2+2=6 | 标准完成 | 仅报告：Ch48/72 不把理想零假设下的检测当作者归属或真实部署保证。 |
| [Ai2 DR Tulu 2](https://allenai.org/blog/dr-tulu2) | 2026-12-01 | 把搜索速率和相关干扰文档放到训练方可控制的离线反馈环境；2+2+2=6 | 标准完成 | 仅报告：训练模拟可作为条件分支，不是线上检索策略；Ch33 原有分责不变。 |
| [Ai2 Molmo 3](https://allenai.org/blog/molmo3) | 2026-12-03 | 共享 grounding 时保留 2D 样本监督，不把缺失的 3D 标签当作 3D 训练真值；2+1+2=5 | 标准完成 | 仅报告：有限 3D 指代对照，不外推真实控制，Ch23 不改。 |
| [Reflection Iris Safety Evaluations v1](https://reflection.ai/blog/iris-safety-evaluations) | 2026-11-30 | 正常请求的帮助、有害／灰区请求对策及多轮分别记分；拒绝不是实测危害能力；2+2+2=6 | 标准完成 | 仅报告：固定套件是 Ch66 受限评估实例，不升级安全宣称。 |
| [Prime Intellect Fused Load Balancing](https://www.primeintellect.ai/blog/fused-load-balancing-mega-moe) | 2026-12-01 | 设备内按当前批负载计划临时执行副本，同一 router／home 参数和 optimizer 不随之迁移；2+2+2=6 | 标准完成 | 仅报告：已知原理的新 kernel 对照，Ch36 的 owner、物化、反向回归和回退仍成立。 |
| [METR incident-investigation practice](https://metr.org/notes/2026-12-01-takeaways-from-practicing-incident-investigation/) | 2026-12-01 | 被评系统的转录须与独立运行记录分责，调查助手不能拥有事故归因；2+2+2=6 | 标准完成 | 仅报告：受限观察，不替 Ch72 的授权与防御监测合同，也不定量外推。 |
| [verl v0.10.0](https://github.com/verl-project/verl/releases/tag/v0.10.0) | 2026-12-03 | 在不依赖旧 baseline 的全量更新里删除不必要的集中汇集与冗余收件；装载全版后才解禁；3+3+2=8 | 深入完成 | 整合：`TRAIN-CHECKPOINT` [Ch35 在线权重交接](../../../../books/part-04-training-system/35-checkpoint.md#格式转换与在线交接让目标消费者接收到同一候选)。 |
| [SGLang v1.0.0](https://github.com/sgl-project/sglang/releases/tag/v1.0.0) | 2026-12-05 | 混合缓存的 recurrent state 与 KV 不必同频发布；增加恢复重算以减少中间状态驻留及搬运；2+3+2=7 | 深入完成 | 已有覆盖：`INFER-SGLANG` [Ch51](../../../../books/part-05-inference-system/51-sglang.md) 已解释 token 级命中和稀疏状态恢复的选择及密集回退。 |
| [FlashInfer v0.7.6.post1](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.7.6.post1) | 2026-12-04 | 已有可用 AOT 工件时避免为更窄内核冷启动当场编译；2+1+2=5 | 标准完成 | 仅报告：具体 fused MoE 选择改变，不是通用 AOT／JIT 性能排序。 |
| [NCCL4Py v0.7.0](https://github.com/NVIDIA/nccl/releases/tag/nccl4py-v0.7.0) | 2026-12-03 | 异步 wait 超时与真实通信完成分开，缓冲回收检查实际完成合同；2+2+2=6 | 标准完成 | 仅报告：限对应库、设备 IR 和支持的链路，Ch55 不改。 |
| [Transformers v5.25.x](https://github.com/huggingface/transformers/releases/tag/v5.25.0) | 2026-12-02 | 验证回滚不能把递归状态当作能按前缀切片的普通 KV；2+2+2=6 | 标准完成 | 已有覆盖：`INFER-SPECULATIVE-DECODING` [Ch48](../../../../books/part-05-inference-system/48-speculative-decoding.md) 已划分逐位置备份和状态重算。 |
| [Ray 2.61.0](https://github.com/ray-project/ray/releases/tag/ray-2.61.0) | 2026-12-05 | 集群认证默认和监测抓取的接入要求一起变；2+2+1=5 | 深入完成 | 仅报告：发布／安全合同例外，只写上线兼容边界。 |
| [TensorRT-LLM v1.4.0rc5](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v1.4.0rc5) | 2026-12-02 | 分块 prefill 并不能替代 cache 容量验收，RC 明确限定默认路径可用性；2+2+1=5 | 深入完成 | 仅报告：限该预发布与配置的兼容边界。 |
| [llama.cpp v1.1.1](https://github.com/ggml-org/llama.cpp/releases/tag/v1.1.1) | 2026-12-04 | 滑窗退出要对同一物理 cell 的所有序列所有者判断后才可回收；2+2+2=6 | 标准完成 | 仅报告：补一个版本证据，既有 Ch47 活跃消费者限制不改。 |
| [Kueue v0.21.0](https://github.com/kubernetes-sigs/kueue/releases/tag/v0.21.0) | 2026-11-30 | 框架在队列许可、容量预计可用和 Pod 调度放行之间新增可观察状态；2+2+2=6 | 标准完成 | 仅报告：alpha 实现；Ch60 已分开准入和训练进程就绪。 |

## 4. 证据与知识整合

### [Mistral Clipstral](https://mistral.ai/news/mistral-multimodal-embed/)

技术文 Model/Training 与 Benchmark Results。帧共用图像 ViT，视频再过时空汇聚；文本用另一 encoder 与视觉向同一相似空间对齐。保留输入长宽比不等每个 token 保存原分辨率。作者以各方法最佳已试输入尺寸比较，未固定相同分辨率、视窗或索引硬成本；不足以批准统一的通用吞吐或容量收益。

### [Mistral Voxtral Transcribe 3](https://mistral.ai/news/voxtral-transcribe-3-tech-deep-dive/)

Architecture 与 End of Turn：因果音频流、转录延迟条件、语义 VAD 分别管理。疑似结束可预先准备；检测到用户继续说话可放弃未提交的结果。LiveKit 切片的阈值对照展示误截与延迟的交换，不勾连任意环境的 TTFT/执行许可；声学推测不批准真正的外部提交。

### [Mistral Keyrings / TextOrca](https://mistral.ai/news/keyrings-textorca-watermark/)

作者 §§2–7 区分采样多样性与多键搜索校正；旧共享随机验证是引用的基线，不归功本次。对相同基线输出重打分可控制生成端变动，以区分检测器改变；单模型受控设置、理想随机函数假设与限定编辑条件不等任何部署的误报或归属。数字签名和统计检测也不是同一种证据，不写检测或规避操作。

### [Ai2 DR Tulu 2](https://allenai.org/blog/dr-tulu2)

DR-Anything/Training in simulation 和[技术稿](https://allenai.org/papers/dr-tulu2)训练环境：训练侧拥有索引、任务、规则及评分；有支持集的任务配相关而未必正确的文档，让外部检索条件成为可控变量。同一 Qwen3.5-4B 起点的作者对照只能支持其模拟到配置过的实网评估，网站人口、污染、索引成本及框架预算须另验，不能推出线上应选弱检索器。

### [Ai2 Molmo 3](https://allenai.org/blog/molmo3)

作者 Grounding 与 2D-to-3D augmentation，加[技术报告](https://allenai.org/papers/molmo3)的 2D 增广和 3D 标签遮罩。共用 pointer/视觉 grounding 后可加分割读出，没 3D 标签的二维数据不向三维占位值传播损失。受控去增广边界是所测指代检测，不单独证明所有监督、模型选择、遮挡或闭环控制性能。

### [Reflection Iris Safety Evaluations v1](https://reflection.ai/blog/iris-safety-evaluations)

作者 evaluation structure 与公开结果，只保防御测量边界。分别记录合理请求帮助和有害或模糊请求处理；静态多轮后续输入不按模型实际回答重新采样，也没有真实工具效果，不等适应性或部署安全评估。语言、人群、监控、权限、发布均不可从得分补证，不采用操作性细节。

### [Prime Intellect Fused Load Balancing](https://www.primeintellect.ai/blog/fused-load-balancing-mega-moe)

作者 Dynamically Replicating、Exact Backward、Across Nodes、Benchmarks。固定 owner 的旧路径在负载平衡时简单；当前批热点出现后，GPU 从相同计数生成计划，先算 native，机内临时权重到齐才借空闲执行位，FP32 局部梯度按规定次序回 home。代价是节点内互联、暂存、路由映射和梯度合并；跨节点仍传 token 而不借同一机制迁权重。合成偏斜和真实路由 trace 的层级回放不能外推整网收敛、SLO 或 bitwise 等同；Ch36 已有设备计划与临时物化方案。

### [METR incident-investigation practice](https://metr.org/notes/2026-12-01-takeaways-from-practicing-incident-investigation/)

署名 Notes 的 Summary：内部案例比对 evaluator 转录与独立观测，助手提出线索，人决定事故归因。日志一致只强化受覆盖运行事实，未证明看不到动作就没发生，也未给机制因果、召回率或通用防御效果。12-02 版本记录纠正的是附录 C.3 的缓解状态，不改变此测量命题，不重复评分。不抄测试过程。

### [verl v0.10.0](https://github.com/verl-project/verl/releases/tag/v0.10.0)

固定发行的 [Sharded NIXL RFC](https://github.com/verl-project/verl/blob/v0.10.0/docs/advance/sharded_nixl_weight_sync.md) §§Motivation/Design/Alternatives、[#8395](https://github.com/verl-project/verl/pull/8395)与同步实现。传统集中 gather 的优点是能对一致整件装载；当训练和 rollout 的 TP/PP/EP 不同、每个消费者只需一部分时，后端声明的布局选择层、专家和受支持的 TP 切片，训练分片拥有者直接写给真正的接收者。逐桶校验、应用和生成恢复是不同条件，部分失败可能混代：经理阻断其恢复入口、等旧传输停止、以完整一轮修复。未声明或不兼容的布局仍保全量／普通 loader；rank-local fast path 限 vLLM 相应 BF16/TP/本地权重路径，不给其它入口原子保证。[#8542](https://github.com/verl-project/verl/pull/8542)的提前返回另需 backend 支持不可变 snapshot，并不与此快速直传自动组合。两项 PR 早于本周，事件为此次发行，不重算首公开日期。Ch35 在原稀疏差分前补入密集路径，保留原 baseline、XOR 与 ACK/fence。未运行上游 GPU 或生产测试。

### [SGLang v1.0.0](https://github.com/sgl-project/sglang/releases/tag/v1.0.0)

发行与 [#49886](https://github.com/sgl-project/sglang/pull/49886)的限定实现：默认稀疏路径在分叉、结束（PD Prefill 有 prompt 完成边界）发布混合模型的递归快照，sliding-window 分支还须随 chunk 管理。尾部重用人口占多时少付中间快照和搬运，内部前缀恢复可能加 Prefill。不能从 prompt cache 命中率推出所有快照已驻留；密集发布、局部重算各有成立条件。Ch51 的持久布局和恢复粒度已有该机制；不把 11-13 合入当当周首次机制公开。同版本的 opt-in 实验性统一内存池是另一个分配策略，不是快照默认行为的前提，也不单独计家族。

### [FlashInfer v0.7.6.post1](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.7.6.post1)

[固定差分](https://github.com/flashinfer-ai/flashinfer/compare/v0.7.6...v0.7.6.post1.diff)核 fused MoE 的条件选择：H100 在通用预装 AOT 工件可用时避免重新 JIT，缺时仍可进入特化。只支持这套 artifact 使用变化，不证明冷启动普遍更快或吞吐保证。12-03 RC 所列 Hopper 修复已在 W48 的同一实现，不当成新修订。

### [NCCL4Py v0.7.0](https://github.com/NVIDIA/nccl/releases/tag/nccl4py-v0.7.0)

Compatibility Notes 与异步 API：调用等待遇到超时未为资源所有者签发设备完成，缓冲和信号生命周期还要看 operation。依赖相应 NCCL host library 与 device IR；Python 层不自动验证后者，EFA GDA 不支持该异步 flush 组合。没有把工件接口等同跨后端性能或生产兼容。

### [Transformers v5.25.x](https://github.com/huggingface/transformers/releases/tag/v5.25.0)

Generation/Cache 与 [v5.25.1](https://github.com/huggingface/transformers/releases/tag/v5.25.1)、[#51518](https://github.com/huggingface/transformers/pull/51518)限定模型的 continuation：长度截断能裁历史 KV，却不能从已覆盖的递归状态推出早先的 state；应保目标位置的恢复资格或重算。PR 公开、合入和两个发行各有日期，v5.26.0 的其它集成不增加此家族。Ch48 已讲备份与重算的交换；不证明任意 recurrent backend 均通过发布回归。

### [Ray 2.61.0](https://github.com/ray-project/ray/releases/tag/ray-2.61.0)

对官方发布说明中集群与 Prometheus 两块联读：认证默认变化影响已部署 scrape 和实例接入，升级时验证最新安装边界、可观察性与凭据配对。属于真实发布和安全约束，5 分只对受影响的版本行为定点深入，不扩大到其它安全条目。没有证明租户隔离或端到端安全，不复现滥用。

### [TensorRT-LLM v1.4.0rc5](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v1.4.0rc5)

RC 精确 Known Issues 给出默认 KV manager 的适用范围：计算虽能 chunk，累计状态仍需容量，该版本披露有特定组合下的可用性异常。版本部署合同的例外只核相关路由和替代路径的说明；不把 RC 当稳定基线，不提供异常复现，不外推所有 chunked prefill 或后续版本。

### [llama.cpp v1.1.1](https://github.com/ggml-org/llama.cpp/releases/tag/v1.1.1)

正式版 core/cache 变更是共享滑窗 cell 的生命周期例子：序列 A 离开范围时若 B 还读同一物理位置，不可覆盖。必须在所有持有者退出后判断释放；若所有权追踪不可信，保守保留比按一条逻辑序列提前重用安全。仅适用其对应 cache 修复，Qwen4 增加支持及滚动 build 活动不另列。

### [Kueue v0.21.0](https://github.com/kubernetes-sigs/kueue/releases/tag/v0.21.0)

正式版中的 alpha [CapacityBuffer #17781](https://github.com/kubernetes-sigs/kueue/pull/17781)：队列可以基于 autoscaler 的容量信号推进 admission，但每个 PodSet 的 buffer 释放前仍可用调度 gate 暂停 Pod；Pod Ready、训练 world 成立各另验。需要生产者正确反馈可用容量及开关开启，不是对全部云容量承诺的度量。低峰、已保留节点或禁用 alpha 时，原 quota/admission 仍合理。

### 三条跨来源演进

1. **状态权威、传输与消费不能共用完成条件。** [DeepSpeed](../../11/30/README.md)解决可恢复训练布局，[verl](https://github.com/verl-project/verl/releases/tag/v0.10.0)把已存在的分片映射给不同 rollout 计划，权重版本完整安装后才允许生成；[数值与年龄错配的原日对照](../../12/03/README.md)则说明收到同版本也不保证概率语义一致。固定同步路径容易对账；跨布局直传减冗余但增加证明谁消费、何时就绪的成本。
2. **计算选择、逻辑保留、实际可回收按三份状态记账。** [M4](../../12/05/README.md)将正式读集合提前确定不是推测预取；SGLang 选择何时发布 recurrent snapshot，llama.cpp 要等所有逻辑读者退出才回收共享位；[Reflex 与取消试验](../../12/05/README.md)限制的是实际未提交工作和后端资源。这些是相邻层机制，不构成可叠加的加速保证；难恢复时保原密集状态，资源未知时先对账。
3. **评分可压缩，证据边界不能压缩。** [FLE](../../12/06/README.md)在评委内部先处理硬失败，再聚合；Iris 的固定多轮不测实际副作用，METR 独立观测不由被评系统自证。单模型、窄场景的平均值仍方便观察趋势，发布或业务处置要另看可执行观测、归属、失败分母和准入，缺少任一项时不把高分写成通行证。

## 5. 缺口与下一步

以下本窗终态保留项不用于正面证据、Books 或无遗漏断言；取得所列材料后只定点重开受影响项。

- Tencent 混元与原日具名停查继续保持，不查替代入口。Google／Meta/FAIR／Qwen／MiMo 的部分日序与 Ai2 Papers、Physical Intelligence 的完整带日目录未证。已有具名证据有效；只在取得本窗官方快照或带日期的具名原件时补对应时段，不重扫日频组。
- [具名 DeepSeek PDF](https://fe-static.deepseek.com/chat/transparency/b1175a43248a48eecf814aea5f31a97ee12a229b3f11fc782d68e3d89424752e.pdf#page=1)封面月份不足以落周；需同版官方日期。WorldPrism 及其它精确首公开/版本受阻以[七份 Daily 的各自 §5](./_sources/DAILY_REUSE.md)为准，WorldPrism 要可核日期的早期完整稿或原作者公开记录才比较归属。NeurIPS 会议可见日程和 ED track 回顾不提供某篇的首次全文日期；若出现具名且确属本窗的正式版本信号，只开启该候选。
- 跨周只引用已验收 W48 的训练损失证据、FlashInfer 前一正式版和已核制度背景，不重开原日期。窗外无本次需执行的历史工作；Learning State 无未暂停的历史 Report 游标。

## 6. 复核

复核者：独立智能体 `/root/dec06_org`；`/root/w49_infra` 另对 Ch35 实际写入与相邻正文复核。

结论：通过

独立逐项核 17 个周补家族的主张、日期、证据及处置，核两个 5 分版本合同例外的深入范围；抽检 FLUNG、FlashInfer 旧修复、NeurIPS 回顾和 Olmicro 的边界、机构目录与发布停止线。重新核对七份 Daily 的实际窗、验收状态和归并：382 个原日事件、368 个日复用家族、加 17 个后为 385 个；43 个固定来源行加 4 个具名触发入口齐全。这是对周频新增的逐项复核与日报复用的定点核对，不是重新阅读全部日材料。

对照固定版 verl 设计、Ch35 既有 Moonshot/delta 段落及实际写入，确认区分全量直传、稀疏差分和混代失败屏障，保留旧基线和恢复边界，不扩到所有 backend。修正 Ai2 入口日期配对、RC 重列与第二次发布、METR 小修订和 Olmicro 排除口径。七份 Daily 及本周 V3 格式一致性、42 项窗口回归、本地 Markdown 链接和 `git diff --check` 通过；未自行运行上游、性能或现场实验。
