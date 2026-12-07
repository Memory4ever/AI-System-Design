# W24 来源与复用依据

2026-11-22 北京时间检查；自然窗 06-07～06-13，GitHub UTC 对照范围为 06-06 16:00（含）至 06-13 16:00（不含）。发行使用每张卡自己的 `released this` / `relative-time datetime`；项目目录的发布日期、签名/tag 提交、包首次上传不是同一字段。仅从当前项目相关官方列表取邻段、读有机制或纠错信号的说明；不翻普通 PR、组织提交或历史全集。

## 旧 ISO 周报原件

冻结的是原 ISO 窗口 **2026-06-08～06-14** 的原文，原候选表 **38 行**，不迁原日期、不换分、不继承旧 Gate。仓库中可读取的 commit `20407589620098ebaf209b5737a0510084907a63`，路径 `papers/2026/weekly/2026-W24/README.md`，Git blob `773131a30f8e461d00f29dbd2b4271a7c5072164`，原 bytes SHA-256 `391ddba7dd5f01eef7deeb82d80f31615731ac5242cb629a3a2047a882d3adb8`。用 `git cat-file -p 773131a30f8e461d00f29dbd2b4271a7c5072164` 可恢复原字节。旧 6 维评分史实与行数不是本轮分母；旧目录中转排名、目录发布日期、首公开和技术 artifact 也不互代。

## 七个日窗

下列已验 Daily 的**补充窗口**各覆盖一个自然日；旧小时窗只保原位。正文 §2 的来源范围、§4 已验身份、§5 全量具名限制及 §6 原验收分别复用，不加总候选，不重跑发现；原限制不因跨日聚合而自动解除。

| 北京自然日 | 已验日报及限制 |
| --- | --- |
| 06-07 | [06-08 日报](../../../06/08/README.md)、[§5](../../../06/08/README.md#5-缺口与下一步)：Google Publications／Meta historical list，两日层次的日期保留；保 [51 具名记录](../../../06/_sources/daily-20260608/V3_RECOVERY_BLOCKERS.md#51具名终态日期保留非本轮候选证据books通过)，不由常规 arXiv 无公告推全球无首发。 |
| 06-08 | [06-09 日报](../../../06/09/README.md)、[§5](../../../06/09/README.md#5-缺口与下一步)：112 旧日期层、8 个联合界仍跨日、H-CSC 当前纠错、Google/Meta 等历史目录缺口；具名原界和重开条件保在日报。 |
| 06-09 | [06-10 日报](../../../06/10/README.md)、[§5](../../../06/10/README.md#5-缺口与下一步)：52 旧日期身份和 8 新日期保留、Fable/Mythos 不同版本卡边界、Google/Meta/MiMo 等准确目录段；Qwen 和 MiniMax 已恢复切片不重新记为故障。 |
| 06-10 | [06-11 日报](../../../06/11/README.md)、[§5](../../../06/11/README.md#5-缺口与下一步)：Google/Meta/Kimi 目录、五个公开日保留及三中心反例。DiffusionGemma 官方事件与后续软件集成不重复声称首发。 |
| 06-11 | [06-12 日报](../../../06/12/README.md)、[§5](../../../06/12/README.md#5-缺口与下一步)：Acoda 11755 print/online 冲突、六日期项、11673/11907 中心争议和历史目录；MSA 同家族按已验日稿使用，不拿当前 SM100 artifact 替 H800 测试配置。 |
| 06-12 | [06-13 日报](../../../06/13/README.md)、[§5](../../../06/13/README.md#5-缺口与下一步)：DPOP 12505 跨日，Google/Meta 批次缺口；公开标题去重补检未给全学科召回。 |
| 06-13 | [06-14 日报](../../../06/14/README.md)、[§5](../../../06/14/README.md#5-缺口与下一步)：Google/Meta/Moonshot 当日历史目录，未用具名无匹配授零。 |

## 周频入口与精确事件

机构目录和项目列表使用在 11-22 保存的原始响应（含同工作区缓存的官方响应；不复用其他周判断），以及以下可复查入口与现场 tag。停止位置、周判定和剩余限制见[正式报告 §2](../README.md#2-来源覆盖)。

| 入口和停止段 | 原始字段或入选判断 |
| --- | --- |
| [Ai2 Latest offset 18](https://allenai.org/research?o=18) | MolmoMotion 06-17 → olmo-eval 06-12 → OlmoEarth 05-19；原 Papers 精选仅年份的历史发表与 Latest 是不同覆盖。 |
| [Mind Lab Updates](https://www.mindlab.im/updates) 与[本体](https://www.mindlab.im/zh/updates/macaron-v1-preview) | 06-07 目录和稿头 `06.07.2026` 同指 Preview。作者模型卡可定点追 [snapshot 33a6452](https://huggingface.co/mindlab-research/Macaron-V1-Preview-749B/blob/33a64528dc0d12dc31f3bfdd793c9317ae0ad219/README.md)；官方 API 对象 `createdAt=2026-06-05T10:00:59Z`、`lastModified=2026-06-09T02:57:11Z` 只指 repository 字段，不回拨作者发布或证明当日 artifact 全部文件已公开。首发日取作者 dated release；不要从现 main 的 July V1 路由代码补写 Preview。 |
| [NCCL 主列表](https://github.com/NVIDIA/nccl/releases) | core v2.30.7-1 `2026-06-04T22:33:08Z` 至 v2.31.2-1 `2026-08-11T00:24:08Z` 无中间 core 卡；同页 [EP tag](https://github.com/NVIDIA/nccl/releases/tag/nccl-ep-v0.1.0) `2026-06-08T22:54:11Z`（北京 06-09）、[Python wrapper tag](https://github.com/NVIDIA/nccl/releases/tag/nccl4py-v0.3.1) `2026-06-11T18:45:48Z`（北京 06-12）。后者只是同一 EP 接口的包装/版本诊断证据，不当作另一个算法或已测兼容矩阵。 |
| [FlashInfer rc1](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.6.13rc1) | `2026-06-10T05:33:26Z`，PyPI [JSON](https://pypi.org/pypi/flashinfer-python/json) 对应首上传 `2026-06-10T05:41:02.022022Z`（两者非同一事件）。同一包 06-17 UTC rc2、06-24 UTC GA 均窗外；修复以 [#3367](https://github.com/flashinfer-ai/flashinfer/pull/3367.patch)、[#3439](https://github.com/flashinfer-ai/flashinfer/pull/3439.patch) 及 tag 路径定点核，只复查纠错，不以 PR 作者日期替发版。 |
| [Transformers p3](https://github.com/huggingface/transformers/releases?page=3) | [5.11.0](https://github.com/huggingface/transformers/releases/tag/v5.11.0) `2026-06-10T16:32:44Z`（北京 06-11），[5.12.0](https://github.com/huggingface/transformers/releases/tag/v5.12.0) `2026-06-12T14:39:40Z`（北京 06-12）；5.10.2 北京 06-05、5.12.1 北京 06-16，停止邻段。5.11 模型接入和 dtype 修正仅列版本信号；5.12 MiniMax-M3-VL 接入不新证明生成算法，LFM2 packing 和组合 dtype 是特定实现约束，不从简短 release 行泛化。 |
| [SGLang p2](https://github.com/sgl-project/sglang/releases?page=2) | [v0.5.13](https://github.com/sgl-project/sglang/releases/tag/v0.5.13) `2026-06-13T00:17:49Z`，前 0.5.12.post1 05-27、后 0.5.14 06-27 北京。核心 Spec V2 工作通过 release 的 [#26997](https://github.com/sgl-project/sglang/pull/26997.patch) 连回 accepted path 与实际 tree-width。默认 worker 迁移、不同后端和状态类型、cache 进入 UnifiedTree 是分别验的条件，不因列在同个 release 就普遍兼容。 |
| [KServe v0.19.0](https://github.com/kserve/kserve/releases/tag/v0.19.0) | 原冻结表同件，own `2026-06-14T03:09:11Z`，北京 06-14；计划 [#5430](https://github.com/kserve/kserve/issues/5430) 的 06-10、[支持表](https://github.com/kserve/kserve/blob/master/RELEASES.md) 的 06-12、签名提交都不取代 release。RC0 北京 05-28 单独，停止当前列表相邻段。 |
| [EverOS p3](https://github.com/EverMind-AI/EverOS/releases?page=3) | v1.0.0 `2026-06-06T05:50:36Z` / v1.0.1 `2026-06-16T13:50:05Z` 夹窗；不把下一次发布写回周内。 |
| [Prime Intellect Blog](https://www.primeintellect.ai/blog)／[RL at 1T](https://www.primeintellect.ai/blog/rl-at-1t-scale) | 缓存列表卡曾写 06-10，当前稿头 06-22；当前目录模型过滤页也显 06-22。文章开头说发行 v0.6.0，而[同版本发行](https://github.com/PrimeIntellect-ai/prime-rl/releases/tag/v0.6.0) own `2026-06-23T01:01:31Z`，实际 tag 窗外，未恢复可归 June 10 的同核心文章。 |
| [Recursive Updates](https://recursive.com/updates)／[First Steps](https://recursive.com/updates/first-steps-toward-automated-ai-research) | 目录及 Related 卡 06-11，正文可见稿头 10-18（正文现链接的 archive 时间戳 08-15，不是 06-11）。[厂商仓库](https://github.com/recursive-org/first-steps-toward-automated-ai-research) 可见一提交、当前 OID `a962ec43e2e3d7c018e59a2ece623fe6e232fdfb`，并不提供 June 11 正文公示证据。定位该仓库的官方 API 一次 HTTP 403，停止；不再访问替代获取路径。05-13 融资新闻不是技术稿。 |

## 有信号的排除和旧项去重

- [Agentic Environment Engineering survey 2606.12191v1](https://arxiv.org/abs/2606.12191v1)：旧档称正文受阻，本轮只需完成贡献初筛。完整题摘按环境建模、合成、评价、应用归纳既有方法及开放问题，未披露原创机制、实验对照或可修正已有选择的证据。因此在贡献前关闭，不需要决定它的全球首公开；可见提交 06-10 UTC 不等公开。旧 24 分只在冻结件中。
- [FastContext 2606.14066](https://arxiv.org/abs/2606.14066)：官方当前 v4 明示撤回（提交历史 v4 06-30 UTC、withdrawn）。不打开或采用撤回版本的技术材料，不把原 18 分渡入本轮。旧日期仍原位。
- [EverMind 的同厂比较](https://evermind.ai/blogs/everos-vs-mem0-benchmark-comparison) 06-11，阅读比较表、来源与解释。没给匹配 checkpoint、检索预算、judge/重复及 mispair 的消解，不能支持推断新记忆机制或将优劣归给系统；其他四卡是选型／产品介绍，非可归因的系统变化。
- BFL Blog 06-17 案例 → 06-04 端侧部署卡，Research 09-22 → 03-03；Sakana 06-15 Marlin 发布 → 06-05 RSI Lab，个别 Marlin 资料的生成时刻不是发布。SSI／AMI 只到可见 Updates，融资/合作不纳入；Reflection Blog 有效不代 Newsroom；不扩组织动态。
- [AA-AgentPerf 06-12 首发稿](https://artificialanalysis.ai/articles/aa-agentperf/)是旧档同一家族；[测量者 live 说明](https://artificialanalysis.ai/methodology/agentperf)以后更新，不能用后来模型/阈值倒补 launch。记录测量的是固定轨迹下的服务承载，不是运行工具后 Agent 的自主任务成功率；厂商配置与系统功耗分母见 [NVIDIA 同日技术说明](https://developer.nvidia.com/blog/nvidia-achieves-leading-agentic-coding-performance-on-first-agentic-ai-benchmark/)。Ch66 已有这个分层，不外推 leaderboard 倍率。
- [06-09 ModelOpt/TensorRT 导出说明](https://developer.nvidia.com/blog/model-quantization-turn-fp8-checkpoints-into-high-performance-inference-engines-with-nvidia-tensorrt)是旧档同一家族：CLIP、显式 Q/DQ、具体 builder/引擎与 RTX 6000 Ada 及 batch 128 的样例，不是 TensorRT-LLM 新版本，也不证明一般 LLM 端到端收益。仅定点核身份/限制，不展开其他 TensorRT release。
- 旧 Anthropic 生物材料只冻结，不纳入现范围或转述；旧安全研究只保来源及防御测量边界，不打开对抗附件或保留攻击实现细节。已验 MSA、VIA-SD 等日报同家族在本周不制造第二份首发审阅。Paper curation 页不决定日期；不将旧 recall 线索表升级成扫全月任务。
