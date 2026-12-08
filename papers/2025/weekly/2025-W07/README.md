# Weekly Research — 2025-W07

**规范：** V3
**窗口：** 2025-02-09 ～ 2025-02-15
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-08T09:57:01+08:00

## 1. 结论

本周最值得保留的是三个不能互相代签的验收：后端替换必须分验数值尺度、输入表示和计划状态；训练执行分组不能改变有效 token 人口；算子输出匹配不等计时对象已覆盖。下面只采用支持这些判断的精确版本和有限对照，不把静态读码写作实测，不把总分或榜单提升写成量产结论。

按 02-16 周日汇编的默认北京时间窗口，逐份复用 [七份已验收 Daily](./_sources/DAILY_REUSE.md)，不移动事件或重开全组；Git `2040758` 的周一至周日旧稿只作[具名线索](./_sources/LEGACY_DATES.md)。周级证据表有 **17 个家族**（8 项深入，9 项标准）。其中 SGLang 只补 `v0.4.2.post4`，不重复计已验收 `v0.4.3`；同族多事件只计一次。已有日级 Books 结果照实复用；主线已整合 Ch23 两处、Ch66 一处，三处实际写入均由非写入者复核。历史目录与准入保留项的覆盖权限见 §5。

## 2. 来源覆盖

日源为接受过独立复核的原记录复用，日期和恢复入口见[逐日表与停点](./_sources/DAILY_REUSE.md)；以下结果不把宽榜、旧索引或暂停项当成完整覆盖。周源原件、精确页码、上传时刻和边界见[周源与触发记录](./_sources/WEEKLY_SOURCES.md)。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | Research、官方 RSS/版本线，02-12 Model Spec 成项及 arXiv 归并 | 受阻 | 02-11 只有相邻专题快照及具名原件，无覆盖该日索引 |
| SRC-ANTHROPIC | Research/News、02-10 Economic Index、02-13 更新和 02-24 相邻公告 | 受阻 | 02-11 窗尾、02-14 傍晚 Research 动态目录未恢复 |
| SRC-GOOGLE-AI | DeepMind Publications 第 3 页、News 第 8 页和 Google Research 专题/2 月 Blog；作者论文按 ID 去重 | 受阻 | 02-10、11、14、15 的研究日期层不完整；PAR 正文时刻、单一授权暂停项分别隔离 |
| SRC-META-AI | FAIR 公告/Blog、Research 快照及作者同源 arXiv；SAM 2.1 分发未当新机制 | 受阻 | 02-11、14、15 无可判完整研究目录 |
| SRC-QWEN | Blog 第 3、4 页相邻 01-28／02-25；核定 VideoMME 文案修改的具名补丁 | 受阻 | 修改的同期公开时刻仍缺，不能由 commit 代证 |
| SRC-DEEPSEEK | 官方发布线 R1→V3 更新、官方模型和具名周边，排除第三方部署与建库当首发 | 已检查 | 结论限公开技术目录与具名版本 |
| SRC-MOONSHOT | K1.5 至 Kimi Latest 02-17/MoBA 02-19 相邻线及官方仓库 | 受阻 | 02-13、15 的早期技术 Blog 历史切片未恢复 |
| SRC-TENCENT-HUNYUAN | 按授权暂停整源与关联/不能隔离材料 | 受阻 | 仅用户恢复后重开，不访问、不补检、不取镜像 |
| SRC-ZAI | 官方 Research/版本史、具名 GLM 版本和限窗仓库 | 受阻 | 七日目标期 Research 历史切片未恢复 |
| SRC-BYTEDANCE-SEED | Research、Publications 及具名工件，VideoWorld 为两个事件；UltraMem 不重报 | 受阻 | 02-11 快照错代，具名工件和 arXiv 不能替完整机构日档 |
| SRC-BAIDU-ERNIE | Blog、官方仓库及首代 4.5/X1 邻界 | 受阻 | 02-10～15 的早期技术目录断层，后续制品不补窗 |
| SRC-XIAOMI-MIMO | 首代官方发布与建库均在 2025-04 | 不适用 | 只指 MiMo 研究线，不泛化其它团队 |
| SRC-MINIMAX | 中英文 Blog、Agent 技术入口及 01-15/02-28 公告夹界 | 受阻 | 02-11～15 的历史目录未恢复，具名主题定点不证明全日 |
| SRC-ARXIV | 12 类重点主题，02-10～14 New/Cross 与已恢复 Replacement；两端 02-09/15 无例行批次；旧稿仅补具名 v1 | 受阻 | 02-10 非 cs.AI 和 02-13 历史 Replacement 缺段；不使用 Catchup |
| SRC-MISTRAL | Research 新闻相邻 02-06 Le Chat、02-17 Saba | 已检查 | 只授可见技术目录，Saba 窗外 |
| SRC-AI2 | Papers 精选、Latest Research `o=81` 的 01-30→02-25 日期段及二月通讯；02-11 iOS | 受阻 | 具名公告可用，Papers 没有完整历史日期切片 |
| SRC-BLACK-FOREST-LABS | Research 至 05-29，Blog 可见目录和 01-16 官方 Finetuning API 界 | 受阻 | 无目标周历史 Research / Blog 全段，不能从二月字符串无匹配推零 |
| SRC-PHYSICAL-INTELLIGENCE | 官网 Research 和 Blog：02-04 π0 到 02-26 Teaching Robots | 已检查 | 仅可见公开目录 |
| SRC-WORLD-LABS | Research 与 Insights 各读到跨窗前后的日期卡 | 已检查 | 仅可见公开目录 |
| SRC-SSI | Updates 全三段与主页技术公告 | 已检查 | 限公开日期卡 |
| SRC-REFLECTION-AI | Blog、Newsroom 与早期技术定点；可见公开提纲 08-09 | 受阻 | 可见材料晚于本窗，尚无同期机构日期层 |
| SRC-AMI-LABS | Updates 2026-03-10 正式启动 | 不适用 | 只指该公开机构入口 |
| SRC-THINKING-MACHINES | Connectionism / News 到列表末尾，公开启动 02-18 | 不适用 | 只指该机构公开研究入口，不计成员个人研究 |
| SRC-PRIME-INTELLECT | Blog 02-06 SYNTHETIC-1 计划→02-20 制品 | 已检查 | 只授夹界可见项目卡 |
| SRC-SAKANA-AI | Blog 01-30 TinySwallow→02-25 TAID、官方组织及限时主题补检 | 已检查 | 不以置顶仓库更新或目录空段断言无其它公开 |
| SRC-RECURSIVE | Updates 和公开启动在 2026，早期具名研究卡 2026-06 | 不适用 | 只指该机构公开研究入口 |
| SRC-MIND-LAB | Updates 最早 2025-12-01，Publications 更晚 | 不适用 | 只指该机构公开研究入口 |
| SRC-SAND-AI | 官网可见研究、MAGI-1、MagiAttention 底稿和权重 04-21 起 | 已检查 | 不以可见首卡证明此前无其它团队活动 |
| SRC-EVERMIND | Blogs 和 EverMemOS 精确 v1 定点 | 受阻 | 当前入口不能还原 2025-02 研究日期层 |
| SRC-METR | Research 01-31～02-27；两项当窗评价分开核 | 已检查 | 只采用良性 GPQA 与独立常规算子测量，不采用风险方法或暂停关联结果 |
| SRC-PYTORCH | GitHub Releases 第 3 页尝试、v2.6/v2.7 标签和 torch 文件史 | 受阻 | wheel 窗内无项；历史 GitHub 分页超时 |
| SRC-MEGATRON-LM | Releases 第 6 页及 megatron-core 文件史，0.10.0 为 02-18 北京 | 受阻 | 缺窗口源码分发/RFC 历史段 |
| SRC-DEEPSPEED | v0.16.3→v0.16.4 GitHub 与 PyPI 邻界；第 4、5 页尝试 | 受阻 | 相邻正式制品已核，历史标签分页不完整 |
| SRC-VERL | Releases 第 2 页，v0.2 02-15 23:18:59 北京，PyPI 02-16 00:13 | 已检查 | PyPI 属 W08 的分发事件，不改 GitHub 发布归属 |
| SRC-VLLM | v0.7.2→v0.7.3 GitHub/PyPI 邻界，第 8 页可见段 | 受阻 | 第 8 页未覆盖本窗，不能以相邻稳定版代完整 Release 列表 |
| SRC-SGLANG | post3/post4、v0.4.3、后继 post 标签/制品与补丁 | 已检查 | v0.4.3 已由 Daily 验收；post4 不借新版本授支持矩阵 |
| SRC-TRITON-LANGUAGE | v3.2.0→v3.3.0 和核心编译器 PyPI 文件史 | 受阻 | GitHub 历史分页不可用；文件层无本窗正式工件 |
| SRC-FLASHINFER | 0.2.0.post2→0.2.1→post1→post2 及精确补丁/PyPI 邻界 | 已检查 | 只限已检查版本的数值、接口与回放，不把测试推广到所有组合 |
| SRC-NCCL | v2.25.1-1→v2.26.2-1，NVIDIA wheel 与 Release Notes | 已检查 | 只限可见正式通讯库版本和工件 |
| SRC-HF-TRANSFORMERS | 4.48.3→4.49.0 标签及文件史 | 已检查 | 不把依赖项目 README 当本源发行 |
| SRC-KSERVE | 0.15.0-rc0→rc1 及 PyPI，第 4 页缓存对读 | 受阻 | 所查正式发行无本窗项；GitHub 历史第 4 页错代 |
| SRC-RAY | 2.42.0→2.42.1→2.43.0；PyPI 仅 2.42.1，补丁看至最终状态 | 已检查 | 未运行集群或容量测试 |
| SRC-MCP | 相邻规范、Python SDK 精确预发布 wheel 与 v1.2.1 对读 | 已检查 | GitHub RC 页在独立首批不可读；可据 PyPI 元数据和源码重查，不宣称规范变更 |
| SRC-OPENREVIEW | 只查具名早稿/后刊及 MaRS；精确身份与约束见日报停点 | 受阻 | 部分论坛/API challenge；没有用会期推单稿，指定暂停家族不访问 |
| SRC-MLSYS | ThunderServe 正式会议记录，随 02-15 Daily 定点 | 已检查 | 会后条目不作 v1 公告证明 |
| SRC-DEEPGEMM | 建库触发，官方 Open Source Week Day 3 | 已检查 | 窗外正式发布，不能用仓库建立时间替代 |
| SRC-DEEPEP | 相邻制品线索定点查官方 Day 2 | 已检查 | 窗外，不重计其它项目使用同模型 |
| SRC-TENSORRT-LLM | 双 dev 制品及 v0.17/v0.18 源码发行邻界 | 受阻 | 缺同构建源码身份或清单，不倒灌后版正文 |
| SRC-LLAMA-CPP | Ai2 Swift/GGUF 的 C++ 后端引用 | 受阻 | 缺初版 App Store build 与 C++ 依赖锁对应，不阻 App 公告的有限采用 |
| SRC-JAX | 旧稿具名线索；v0.5.0→v0.5.1 和 PyPI | 已检查 | 相邻正式发行不落本窗 |
| 表外：[KTransformers](https://github.com/kvcache-ai/ktransformers) | 复用 02-16 Daily 对精确 v0.2.1 的原件、实现和 Books 判断 | 已检查 | 不再评分，不外推动态页池 |
| 表外：[NovaSky](https://novasky-ai.github.io/posts/sky-t1-7B/) | Sky-T1 32B 学术技报触发；对照 01-10 Preview、02-13 作者博客与 02-11 仓库记载 | 已检查 | 7B/mini 工件与 32B 技报区分；不由 README 回顾证明工件首次可下载日 |
| 表外：[Goedel-Prover 项目](https://goedel-lm.github.io/) | 旧稿 v1 提交/公告争议触发；对照固定窗前模型卡、项目页历史文件与确版正文 | 已检查 | 早期权重与已有方法不重报，只取当窗 v1 新实验切片 |

其余按需源未见独立触发：MLCommons、Stanford CRFM、LM Eval Harness、USENIX、TorchTitan、Kubeflow、llm-d、Gateway Inference、Kueue、A2A。使用某评测框架不是其本身发生变更；不为填表展开全站。旧稿移窗、同核去重和代表排除见[精确日期记录](./_sources/LEGACY_DATES.md)。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [SGLang v0.4.2.post4](https://pypi.org/pypi/sglang/0.4.2.post4/json) | 2025-02-10 | 纠正采样验证表示和无 Graph 的 KV index 使用；2+2+2=6 | 深入完成 | 已有覆盖：`INFER-SPECULATIVE-DECODING` [Ch48 · 验证是分布契约](../../../../books/part-05-inference-system/48-speculative-decoding.md#lossless-verification-是分布契约)、[Ch49 · 验证执行计划](../../../../books/part-05-inference-system/49-tensorrt-llm.md#验证执行计划数值接口与状态分别负责) |
| [Efficient-vDiT v1](https://arxiv.org/html/2502.06155v1) | 2025-02-11 | 稀疏读写与少步蒸馏可分验，两种处理各有质量反侧；2+2+2=6 | 标准完成 | 已有覆盖：`INFER-TENSORRT-LLM` [Ch49 · 逻辑 Mask 与物理执行](../../../../books/part-05-inference-system/49-tensorrt-llm.md#逻辑-mask-固定后才规划物理执行与构建环境)、[Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md) |
| [Sparse Autoencoders for Scientifically Rigorous Interpretation of Vision Models v1](https://arxiv.org/html/2502.06755v1) | 2025-02-11 | 将局部干预与 SAE 重建误差分账；2+1+2=5 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23 · 反事实诊断与局部表示干预](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#反事实诊断与局部表示干预) |
| [InSTA v1](https://arxiv.org/html/2502.06776v1) | 2025-02-11 | 导航训练数据扩大覆盖时，任务可行、轨迹完成和迁移各有弱点；2+2+1=5 | 标准完成 | 已有覆盖：`TRAIN-DATA` [Ch27 · 合成条件、接纳和训练效用各有合同](../../../../books/part-04-training-system/27-data.md#synthetic-data从先生成再打分到-specification-compilation) |
| [Ai2 OLMoE iOS](https://allenai.org/blog/olmoe-app) | 2025-02-11 | 具名量化工件、本地 Swift 消费与设备边界；2+2+1=5 | 标准完成 | 仅报告：特定模型/应用交付，不增加通用量化或部署原则 |
| [Ray Data 2.42.1](https://github.com/ray-project/ray/releases/tag/ray-2.42.1) | 2025-02-12 | 合法非尾部输出队列先耗尽时不误退出；2+1+2=5 | 深入完成 | 仅报告：删除版本局部错误断言，不改变跨系统调度合同 |
| [Sky-T1 学术技报 v1](https://arxiv.org/html/2502.07374v1) | 2025-02-12 | 扰动训练轨迹结构与内容，给出数值内容不能任意损坏的反例；2+2+2=6 | 标准完成 | 已有覆盖：`TRAIN-SFT` [Ch29 · 轨迹结构与独立 held-out](../../../../books/part-04-training-system/29-sft.md#为什么少量高质量数据也可能有效) |
| [Goedel-Prover v1 技术证据](https://arxiv.org/html/2502.07640v1) | 2025-02-12 | 对同题的不同形式化补充编译、保义和证明成功各自的对照；2+1+2=5 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 · 提交规范与原题意图分开验收](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#形式验证先证明所提交规范意图忠实度仍需独立验收) |
| [DarwinLM v1](https://arxiv.org/html/2502.07780v1) | 2025-02-12 | 用短恢复后分数选择待最终恢复的剪枝结构；2+2+2=6 | 标准完成 | 已有覆盖：`INFER-TENSORRT-LLM` [Ch49 · 结构搜索与最终恢复分账](../../../../books/part-05-inference-system/49-tensorrt-llm.md#irregular-compute-要先归一为-gemm--epilogue-contract) |
| [METR DeepSeek-V3 GPQA 对照](https://metr.org/evaluations/deepseek-v3-report/) | 2025-02-12 | 在原题与改写、小规模留出对照中检查题面记忆解释；2+1+2=5 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 · 保义变体与普通调用噪声](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#先区分保义变体与普通调用噪声) |
| [FlashInfer v0.2.1 发布族](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.2.1) | 2025-02-13 | MLA 尺度、RoPE 输入、split QK/VO 计划及 Graph 状态分别纠错，02-14 post1 为同族兼容续项；2+2+2=6 | 深入完成 | 已有覆盖：`INFER-TENSORRT-LLM` [Ch49 · 验证执行计划](../../../../books/part-05-inference-system/49-tensorrt-llm.md#验证执行计划数值接口与状态分别负责)、[Ch47 · 分页状态交接](../../../../books/part-05-inference-system/47-pagedattention.md#分页状态如何交给其它算子) |
| [MCP Python SDK v1.3.0rc1](https://pypi.org/pypi/mcp/1.3.0rc1/json) | 2025-02-14 | 预发布 SDK 实现 server lifespan、并发处理及既有初始化字段接线；2+2+1=5 | 深入完成 | 已有覆盖：`AGENT-MCP` [Ch83 · 生命周期与版本合同](../../../../books/part-07-agent/83-mcp.md#lifecycle-与-version-contract)及[实际授权](../../../../books/part-07-agent/83-mcp.md#mcp-不等于-tool-authorization) |
| [METR Kernel Engineering](https://metr.org/blog/2025-02-14-measuring-automated-kernel-engineering/) | 2025-02-14 | 参考正确性、有效分母、完整计时对象分别验收；3+2+2=7 | 深入完成 | 整合：`PLATFORM-EVALUATION-SYSTEM` [Ch66 · Correctness Identity](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#kernel-benchmark-必须先闭合-correctness-identity)，实际写后通过 |
| [CAPI v1](https://arxiv.org/html/2502.08769v1) | 2025-02-14 | 输入人口不同，单独拟合 teacher 聚类目标头而非直接沿用 student 头 EMA；2+2+2=6 | 深入完成 | 整合：`MULTIMODAL-REPRESENTATION` [Ch23 · 离散表示](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#离散表示)，PointGAC 后，实际写后通过 |
| [ImageRAG v1](https://arxiv.org/html/2502.09411v1) | 2025-02-14 | 让已有参考图生成器消费检索结果并核实图片库和重排边界；2+2+1=5 | 标准完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24 · 参考来源、提取及消费者](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#参考的来源提取时刻与注入消费者要一起保留) |
| [EQ-VAE v1](https://arxiv.org/html/2502.09509v1) | 2025-02-14 | 用解码侧重构目标约束 latent 变换，分验重构与生成；2+2+2=6 | 深入完成 | 整合：`MULTIMODAL-REPRESENTATION` [Ch23 · 让坐标适合任务](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#让坐标适合任务而不只适合重建)，Re-Bottleneck 后，实际写后通过 |
| [verl v0.2](https://github.com/verl-project/verl/releases/tag/v0.2) | 2025-02-15 | 把动态 token 分组预算与 EOS 后有效目标人口分开；2+2+2=6 | 深入完成 | 已有覆盖：`TRAIN-DISTRIBUTED-TRAINING` [Ch36 · Data Parallel](../../../../books/part-04-training-system/36-distributed-training.md#最简单的扩展data-parallel) 的有效 token 分母、[Ch32 · 终止边界](../../../../books/part-04-training-system/32-ppo.md#时间单位终止边界与代理目标) |

## 4. 证据与知识整合

所有精确补丁/段落、反证、外推边界和当前书稿对读见[作者证据](./_sources/EVIDENCE.md)；arXiv 日期只用 v1 及可核公告界，不用提交日替代。

### [SGLang v0.4.2.post4](https://pypi.org/pypi/sglang/0.4.2.post4/json)

`#3407` 按整批是否 greedy 选择树校验所需的索引表示，`#3411` 分开 eager 临时 KV 索引与 Graph 路径预分配地址。静态源码和测试只证明分支接口与回归意图，不签任意温度、硬件或速度。[v0.4.3 的实际独立证据](../../02/15/README.md#sglang-v043)另在日报，不双录。Ch48 的 proposal/verify 分责和 Ch49 的执行状态验收已涵盖。

### [Efficient-vDiT v1](https://arxiv.org/html/2502.06155v1)

§3 与附录 D Table 7：时空 tile mask 限制读位置，MLCD 改去噪步数。Base 的高稀疏 1:7 组 VBench 总分从 76.12% 升至 77.15%，CD-FVD 却从 172.64 变差到 322.28；未加 mask 的 MLCD 也不是逐项无损（CD-FVD 190.50）。不由总分或一次速度判无损；限作者视频模型和受测设置。Ch49 已区分逻辑 mask 和物理执行，Ch24 单独承担步数与蒸馏费用。

### [Sparse Autoencoders for Scientifically Rigorous Interpretation of Vision Models v1](https://arxiv.org/html/2502.06755v1)

§3.3、§5 将坐标修改的增量回加到原激活，保原残差，因而不是把整份 SAE 重建接进模型再归因。选出的方向只能按原冻结视觉模型、特征与修改条件解释，不能签唯一概念或跨模型因果。Ch23 已区分局部写入、重建误差、任务读出。

### [InSTA v1](https://arxiv.org/html/2502.06776v1)

§§4–6、Figures 10–11、App. E 支持把普通导航的任务可做、轨迹完成、弱评审与迁移分开。100 个站点的可行性人类比较只用一位任务作者；held-out 轨迹仍由同类系统生成，部分全人标设置未显示显著增量。Ch27 已要求可行前缀、接纳与迁移分验，不采用风险操作或自主工作流。

### [Ai2 OLMoE iOS](https://allenai.org/blog/olmoe-app)

官方公告和所链接原件支持指定 iPhone 15 Pro/受支持后续机型、M 系列 iPad、Q4_K_M GGUF 和 Swift 应用物料；不是 OLMoE 架构新发布。作者 IFEval 只是一项切片，不能推广 41 tok/s、跨设备可用或隐私保证。版本化部署例留报告，不补写 Ch49 的既有概念。

### [Ray Data 2.42.1](https://github.com/ray-project/ray/releases/tag/ray-2.42.1)

`#50210` 最终形态取消“空迭代器只能尾部出现”的断言并继续消费剩余队列；中间尝试的 wrapper 已在同 PR 撤回。变长和多 buffer 测试只覆盖该回归，不证明分布式顺序、吞吐或死锁自由。

### [Sky-T1 学术技报 v1](https://arxiv.org/html/2502.07374v1)

§§4.1–4.2／Table 2 的同底座扰动中，重排会退步，整体改坏数字也会崩溃；长度、语义可用性和组织结构不能混成“内容无关”。不重报一月 32B Preview。[02-13 独立的 7B/mini 工程报告](https://novasky-ai.github.io/posts/sky-t1-7B/)在 AIME/AMC 的阶段与采样预算对照中，部分 RL 分支提高小 k 命中但大 k 不一律胜出；训练数据、算法和分组有变，不证明通用 SFT/RL 次序。两种事件在同一项目家族说明，不替小模型首下载定日；Ch29 已有结构、长度、过滤和实际采样预算分责。

### [DarwinLM v1](https://arxiv.org/html/2502.07780v1)

§§3.4–3.5 和 Table 4：无恢复时两组相近，作者 1B token 恢复后差距扩大；这是恢复后比较候选结构的局部证据，不是最佳恢复量或部署提速。Ch49 已明确可用短恢复后的代理选结构，仍将最终恢复、硬件价和质量分别计量。

### [Goedel-Prover v1 技术证据](https://arxiv.org/html/2502.07640v1)

只采用 Tables 1、2、7 对照，不重报早期权重与已写入窗前项目页的双形式化器。两个例子给出相同原题对不同形式写法的证明成功差异；编译门、模型对原题语义的判定、Lean 对提交命题的证明接受是三个不同对象。Table 7 两路混合在 ProofNet 不高于较好的单路，作者未给等数据预算归因，不能推广成混合总优或语义已证。Ch66 已明确 kernel 只对所提交形式命题签字、原题到形式语句须另验，因而不增写局部配方。

### [METR DeepSeek-V3 GPQA 对照](https://metr.org/evaluations/deepseek-v3-report/)

只看 GPQA Performance Verification / Fig. 3 的原题、改写和 18 道额外题。改写与小留出收窄了“记住公开题面”解释，却不审计训练污染；题难及改写等价性未闭。Ch66 已以保义变体区别调用重复，局部对照不新增原理。

### [FlashInfer v0.2.1 发布族](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.2.1)

`#787` 配对 exp2 及尺度，`#793` 明确 RoPE 由上游准备，`#795` 补稀疏 wrapper 的 split QK/VO 参数交接及测试关键字，不能由等维测试推任意异维组合。`#803` 另属回放计划状态问题；[post1](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.2.1.post1) 的签名/JIT 变更单作兼容续项。Ch47/49 已区分消费表示、数值与状态三路；没有设备实测。

### [MCP Python SDK v1.3.0rc1](https://pypi.org/pypi/mcp/1.3.0rc1/json)

用两版发行 wheel 验 SHA256 后静态比较 `mcp/server/session.py` 与 `mcp/server/lowlevel/server.py`：初始化响应这版接入 `instructions`，server lifespan 管资源，任务处理/取消另外管理。`instructions` 早在 2024-11-05 schema，取消不等回滚外部副作用；Ch83 已区分能力声明、执行及授权。只签 SDK 预发行工件与代码，首批独立校准者未确认 GitHub RC 页。

### [METR Kernel Engineering](https://metr.org/blog/2025-02-14-measuring-automated-kernel-engineering/)

只采用 Task Filtering、Model solution filtering 与 Remaining limitations 可分离的非操作性评测结论：所测任务必须有可判别输出；参考正确性和计时完整性是两种判断；过滤后分母及不可比较结果不能混回原榜。1–3 级筛掉 45/250 个任务，与另排 17 份计时不可比的候选解不是同一个分母。固定形状、naive PyTorch、单卡推断，不签跨设备、训练或生产性能。Ch66 已写入完整计时对象及分母的区别，不包含风险方法。

### [CAPI v1](https://arxiv.org/html/2502.08769v1)

§3.1 与 Table 1(c) 的纯遮盖预测中，完整 patch 和 masked query 进入不同的消费者；teacher 聚类头在自己的输入上产生软目标。局部同 MLP 头比较不代表所有 iBOT 不稳，分类 attentive pooling 与密集冻结特征读出也不是统一线性测试。Ch23 实际补入的是为何独立拟合目标头；不把原 teacher encoder 的 EMA 去掉。

### [ImageRAG v1](https://arxiv.org/html/2502.09411v1)

§§3、5.3–5.4，Tables 3–4：既有图像条件接口可消费动态检索，省去 RAG 专训不免准备图库、重排和条件输入；不同生成器需要的图库规模不同，重排并非每项正增益。Ch24 已由生成消费者负责是否需要参考、如何读取与最终回归。

### [EQ-VAE v1](https://arxiv.org/html/2502.09509v1)

§§3.2–3.3、Tables 1–2：直接贴近两份 latent 可退化，解码变换后的 latent 并用对应像素目标保内容要求。原训练目标仍在单位变换分支保留；重构质量与特定生成器的 gFID 分开看。等迭代不等总 FLOPs，不证精确等变。Ch23 已实写解码侧约束，保留普通重构、变换重构与下游生成分验。

### [verl v0.2](https://github.com/verl-project/verl/releases/tag/v0.2)

`#118/#136` 管 GPU 上的变长 token 预算与微批次，`#213` 管多 EOS/源轨迹有效位置的掩码；`#102` 修显示损失，不概括为梯度目标变化。Ch36 与 Ch32 已分别解释跨分片分母与真实终止人口。GitHub 发布入 W07，PyPI 分发与 W08 边界已协调，不重复评分或借窗口外制品证明 W07 运行。

### 本周综合（含已验收 Daily）

1. **后端能装入，不等互换。** FlashInfer 把尺度、位置和计划分开；[KTransformers v0.2.1 日级证据](../../02/16/README.md)把单 token 路径导入与动态页池/显存可用分开；[Matryoshka Quantization 日级判断](../../02/12/README.md)进一步说明共享低比特产物不替每种消费者做质量回归。
2. **分组不是训练目标。** verl 的有效 token 分母必须保持原人口；[LASP-2 日级证据](../../02/13/README.md)则要求先有可结合的状态摘要，不能把 softmax K/V 直接当线性累积状态；[蒸馏缩放日报](../../02/14/README.md)把 teacher 生成成本与 student 训练费用分别验。三处都不能用一个执行工程指标代替实际目标和分母。
3. **覆盖集随工件与验收改变。** [VideoWorld 初始工件](../../02/11/README.md)与[补齐的 tokenizer/CALVIN 工件](../../02/15/README.md)对应两次具名事件，不把后到工件回填首日；METR 的筛后分母也不能回填全套指标。它们与核验对象是否相同有关，不等两个项目使用同一评价方法。

## 5. 缺口与下一步

**已关闭的可执行工作：** Ch23/Ch66 三处完成独立写后；MCP 的 RC 用两份精确 wheel 和哈希实查；Goedel-Prover 核窗前固定原件与 v1 Tables 1、2、7 的新增证据。PAR 对回[已验收 02-14 Daily](../../02/14/README.md#poly-autoregressive-prediction)，其 v1 北京时间 02-13 的技术证据已处置，不是周候选；前一日机构摘要仍不能证明全文提前公开。

**本窗终态保留项：** 以下外部材料已隔离，不用于正面证据，不进入 Books，不支撑无遗漏断言。只有相应具名原件或明确授权到达时才定点重开。

- **日源历史段和授权边界。** [具名日期和源](./_sources/DAILY_REUSE.md#保留和定点恢复)（另含 OpenAI 02-11）缺原日期段；arXiv 只缺 02-10 非 cs.AI 重点 Replacement 与 02-13 重点 Replacement。接受同期官方日期切片/完整寄送件、具精确身份的历史快照或同日官方修订原件；后者仅恢复该事件。混元与指定 OpenReview 家族须用户明确解除才重开，不以其它归档替代授权。
- **具名日级未决。** VideoMME 需含更正文案的同期可公开版本或成功发布；Social Deduction 的两个确版已对读，早稿公开资格只等固定 SHA 的成功部署时刻或当时可访问快照，不用 commit 代证。OpenReview 已触发各家族与 MaRS 需旧根 note、同核正式附件的公开时间或已证独立修订，不以会议日期代证。精确搜索对象与位置见[日报停点](./_sources/DAILY_REUSE.md#保留和定点恢复)和[旧稿停点](./_sources/LEGACY_DATES.md#不按旧稿移入本窗)。
- **周源历史段。** Ai2 Papers、BFL、Reflection、EverMind 的目标技术目录，以及 PyTorch、Megatron-LM、DeepSpeed、vLLM、Triton、KServe 的目标 GitHub/源码段，当前只有可见原件、相邻 release 或发行仓文件。待目标期可核带日期的官方段/官方发行清单（或只影响某一事件的原件）到达，按[周源各行](./_sources/WEEKLY_SOURCES.md)定点恢复；不据局部取回断言本周无其它事件。
- **制品关联与早稿。** TensorRT-LLM 两个 dev 构建需自己的源码标识或正式构建清单才可采用变更内容；Ai2 首版 App Store 与 C++ 后端需具名构建/锁文件方可提升到实装后端断言。CounterMATH、ThinkDiff 的日期包络跨周，需当期官方原榜/寄送件或明确标时的同核作者发布；LLaDA 作者回标与实际链接工件不符，需 02-09～15 公开的同内容材料才能重开。当前都不支撑当窗正面证据或 Books。

**不属本窗：** verl PyPI 分发在 02-16，已和 W08 协调；Mistral Saba、MUDDFormer（[已验收 02-20 Daily](../../02/20/README.md)）及[定点确认的后续 arXiv 批](./_sources/LEGACY_DATES.md#不按旧稿移入本窗)都不补入 W07。本报告不派发其它日期或周。

## 6. 复核

复核者：Erdos（非 W07 作者、非 Ch23／Ch66 三处写入者）

结论：通过

逐份核 7/7 份 Daily 的日期、前日窗口及独立 §6；对回旧稿的错窗。检查 §2 的 14 个日源复用行、29 个周源行及 7 个实际触发源，核有限历史页、中断、具名工件的不同证据权限。17/17 候选核日期、核心命题、反证和 Books 决定；复算其中 9 个 arXiv v1 的 DOI 原字段，并对读应用发布、工程补丁／制品、两个 METR 报告的限定证据。复算 MCP 两个 wheel 哈希，核 v1.3.0rc1 生命周期／并发和旧规范字段；不靠 RC 网页。核 FlashInfer 独立四条件与 post1、Ray 的最终补丁、verl 两时钟与 EOS 分母，复查 Goedel 固定早版只支撑旧机制、v1 只补对照。纠正 SAE 的确版标题，补足 Efficient-vDiT 的直接反侧；PAR v1 已由 02-14 Daily 验收，只复用。

写后三处核实际段落与相邻正文：[Ch23 EQ-VAE](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#让坐标适合任务而不只适合重建)分普通重构、变换重构与生成，不授精确等变；[Ch23 CAPI](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#离散表示)分输入人口与目标头，限纯 MIM 证据；[Ch66 METR](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#kernel-benchmark-必须先闭合-correctness-identity)分参考正确性、任务分母和测量完整性，保留不可比而非误判失败。三项为已整合，无须追加 Books 写入。

分层核 9 个具名例外：VideoMME（纠错内容与公开日分开）、Social Deduction（固定两版 14 页文本对照，不以提交代部署）、PAR（摘要不是早发全文）、LLaDA（日期／权重）、CounterMATH 和 ThinkDiff（日期包络跨窗）、verl PyPI（跨窗口的独立分发）、Mistral Saba（机构公告窗外）、Show Me the Work（访谈提供需求证据但不构成通用机制增量）。另核 MaRS 的可见登记边界，不重开原受限论坛。未复抓 Daily 全组、改动候选归属、访问暂停来源、复现或复核所有普通排除；§5 缺口与停止规则仍有效。结构校验：`python3 -B scripts/validate_research.py --report papers/2025/weekly/2025-W07/README.md`，通过只代表格式与一致性。
