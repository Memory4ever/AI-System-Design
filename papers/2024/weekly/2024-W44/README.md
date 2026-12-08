# Weekly Research — 2024-W44

**规范：** V3
**窗口：** 2024-10-27 ～ 2024-11-02
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-08T15:12:26+08:00

## 1. 结论

11-03 汇编。逐份确认七份已验 Daily 的来源窗、完成状态和独立回执；只复用。周级三件正式 Release 和三件对应 PyPI 分发分列，另有 π₀ 作者首发。四个家族已通过独立复核，其中 PyTorch、Transformers 承接前版，只审本窗的实际修订。Ai2 同核已验，不加族；FLUX.1 Tools 两种日期不能互相替代，未入池。未改 Books。

## 2. 来源覆盖

每日来源仅取 [W44 七日实查切片](../_sources/DAILY_REUSE.md#2024-w44)及[具名停点](./_sources/FIRST_BATCH.md#日级复用与归属)。机构来源依据 [2024 可核目录与分页](../_sources/INSTITUTIONS.md#16-家目录实际范围与恢复点)定点到本周；版本来源复用 [正式 A 清单](../_sources/RELEASES_A.md#正常窗口恢复正式-release-对象清单)、[正式 B 清单](../_sources/RELEASES_B.md#全年-github-release-时钟索引)和 [PyPI](../_sources/PYPI.md#2024-w44)三种入口。停止位置是各入口的可见范围，不是历史全域覆盖。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | 7 日切片：检查 5、受阻 2 | 受阻 | 原日同期一手档 |
| SRC-ANTHROPIC | 检查 4、受阻 3 | 受阻 | 原日同期带日期技术档 |
| SRC-GOOGLE-AI | 检查 3、受阻 4 | 受阻 | 对应原日官方历史段；不访问暂停对象 |
| SRC-META-AI | 检查 3、受阻 4 | 受阻 | 对应原日历史目录与具名原件 |
| SRC-QWEN | 检查 6、受阻 1 | 受阻 | 对应原日官方目录缺段 |
| SRC-DEEPSEEK | 检查 6、受阻 1 | 受阻 | 对应原日同期原件 |
| SRC-MOONSHOT | 检查 4、受阻 3 | 受阻 | 当期机构技术目录，不以产品记录代替 |
| SRC-TENCENT-HUNYUAN | 七日均暂停；周级不访问或绕行 | 受阻 | 仅用户授权可恢复 |
| SRC-ZAI | 检查 2、受阻 5 | 受阻 | 同期 Research 入口或具名稿 |
| SRC-BYTEDANCE-SEED | 检查 3、受阻 4 | 受阻 | 按涉及日期、语言目录和确版原件补 |
| SRC-BAIDU-ERNIE | 受阻 7，原日报仍保留所见技术/配置条目 | 受阻 | 同期模型技术目录，不能用服务配置填补 |
| SRC-XIAOMI-MIMO | 7 日均早于 MiMo 官方项目公开线 | 不适用 | 不外推小米其他团队 |
| SRC-MINIMAX | 受阻 7 | 受阻 | 同期可定日技术原件 |
| SRC-ARXIV | 7 日检查，复用日报所列窄主题、原榜、定点元数据 | 已检查 | 只及原日报实际范围；不使用 Catchup |
| SRC-MISTRAL | News 旧切片和发布档对看：Ministraux 10-16、Batch API 发布档 11-06 均窗外 | 已检查 | 限已存目录与发布档 |
| SRC-AI2 | Research offsets 81/90/99/108，Papers 2024 实际年页及主题子集；10-28 Hybrid Preferences 定点去重 | 已检查 | 收录时间不当首发，主题页不声称全召回 |
| SRC-BLACK-FOREST-LABS | Blog sitemap 具名四页；FLUX.1 Tools 当前日签 11-01、slug 与制品指向 11-21 | 受阻 | 缺同期可定日公告或公开分发证明，见 §5 |
| SRC-PHYSICAL-INTELLIGENCE | Research 末项 10-31 π₀；下一技术项 2025-01-16 FAST，02-04 openpi | 已检查 | 官博日期、arXiv 公告与代码/权重交付分开 |
| SRC-WORLD-LABS | 09-20 新闻链接、12-02 Research 最早技术卡 | 受阻 | 同期官方档；人员外链不作机构研究 |
| SRC-SSI | 09-04 更新至 2025 相邻，现页止于 Back | 受阻 | 同期范围内原件；不扩高风险主题 |
| SRC-REFLECTION-AI | Blog 可见最早卡 2025-08-09，Newsroom 更晚 | 受阻 | 2024 机构一手技术档 |
| SRC-AMI-LABS | Updates 自报 2026-03-10 公开启动 | 不适用 | 限该发布线 |
| SRC-THINKING-MACHINES | Connectionism 至 2025-09-10，News 至 2025-10-01 | 受阻 | 同期研究档或可定日官方起点 |
| SRC-PRIME-INTELLECT | 官博 10-11 INTELLECT-1 开训与 11-29 交付夹界 | 已检查 | 不以开训计划代训练完成 |
| SRC-SAKANA-AI | 官博长页 2025-01 至 2023-07，沿 2024 页内范围，英日标题去重 | 已检查 | 不打开科学应用或高风险实施材料 |
| SRC-RECURSIVE | 官页公开启动及首技术线均 2026 | 不适用 | 限该发布线 |
| SRC-MIND-LAB | Updates 最老自报 2025-12-01 公开研究介绍 | 不适用 | 限机构公开研究线 |
| SRC-SAND-AI | 官研 2025-04-21 三卡及两具名仓 Release | 受阻 | 2024 同期官方目录或带日制品 |
| SRC-EVERMIND | 官方 Blog 最早可核卡 2025-11-18 | 受阻 | 2024 自有研究原件 |
| SRC-METR | Research 当年一般评测切片；限定普通度量，11-22 RE-Bench 不前移 | 已检查 | 风险条目只据目录排除，不取操作材料 |
| SRC-PYTORCH | A p1 跨界；v2.5.1 正式 10-30，确版补丁见 §4 | 已检查 | 限该发布和对应 PyPI，区别 W42 v2.5.0 |
| SRC-MEGATRON-LM | A p1 末页，core_r0.9.0 10-24 已在 W43 | 已检查 | 本窗正式对象零，限已查列表 |
| SRC-DEEPSPEED | A p1–2，v0.15.3 10-23→v0.15.4 11-09 夹界 | 已检查 | 本窗正式对象零，限已查列表 |
| SRC-VERL | A p1 至底，11-01 v0.1rc 为当时对象；同日 PyPI 0.1rc0 独立 | 已检查 | RC 不是稳定版或通用兼容承诺 |
| SRC-VLLM | A p1–2 至底，无本窗对象；0.6.3/post1 正式在 W42 | 已检查 | Qwen 当日兼容提示不是 vLLM release |
| SRC-SGLANG | A p1 至底，0.3.4.post1 10-22 在 W43；0.3.5 的 11-04 分发在 W45 | 已检查 | 本窗正式对象零，区分发行和包 |
| SRC-TRITON-LANGUAGE | A p1 至底，无 2024 正式对象；3.1.0 的 10-15 PyPI 在 W42 | 受阻 | 裸 tag 只接受同版同期公开时钟 |
| SRC-FLASHINFER | B p1–4 至底，无本窗正式对象 | 已检查 | 限版本列表，不为零命中扫主线 |
| SRC-NCCL | B 原接口恢复后八个具名旧对象实取皆 404；厂商技术档另列 | 受阻 | 缺具名同版同期正式公开时钟，不否定版本或包 |
| SRC-HF-TRANSFORMERS | B p1–3 至底；10-29 v4.46.1，4.46.0/4.46.2 分属 W43/W45 | 已检查 | 只取本版兼容差额，不移基础版日期 |
| SRC-KSERVE | B p1 至底；10-16 v0.14.0 在 W42，本窗无正式对象 | 已检查 | 不把容器或 RC 倒作正式发行 |
| SRC-RAY | B p1–2 至底；2.38.0 10-24 在 W43，本窗无正式对象 | 已检查 | 限官方列表 |
| SRC-MCP | B 协议页 1、Python 1、TS 3 至底；TS 0.1.0 10-23 窗前，协议及后续 TS 11-06 窗后 | 已检查 | 规范标号不是发布时间 |
| SRC-OPENREVIEW | 10-30 未触发；10-31/11-01 具名受阻；11-02 已验有限集合 | 受阻 | 只沿原日证据；挑战和暂停对象均不重开 |
| 补检：[PyPI](https://pypi.org/) | 本窗三件：Transformers 4.46.1、torch 2.5.1、verl 0.1rc0 | 已检查 | 首件上传时钟与正式 Release 分开 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Transformers v4.46.1](https://github.com/huggingface/transformers/releases/tag/v4.46.1) | 2024-10-29 | 重要修订：确版 dtype 装载与 export 分支纠错；[W43 同家族](../2024-W43/README.md#4-证据与知识整合)，不重复评分 | 深入完成 | 仅报告：历史版 dtype 与 export 反例，不新增 Ch49 数值或导出机制 |
| [PyTorch v2.5.1](https://github.com/pytorch/pytorch/releases/tag/v2.5.1) | 2024-10-30 | 重要修订：改 CUDA SDPA 选择优先级、修 AOT 编译边界重复应用 AMP；[W42 同家族](../2024-W42/README.md#4-证据与知识整合)，不重复评分 | 深入完成 | 仅报告：现有 Ch49 数值与后端分责已涵盖；不把历史默认优先级写成通用配置 |
| [Physical Intelligence π₀](https://www.pi.website/blog/pi0) | 2024-10-31 | 单一 Transformer 用模态专属两套权重，block mask 分出可复用的观测前缀与反复更新的连续动作块；3+3+2=8 | 深入完成 | 已有覆盖：`MULTIMODAL-EMBODIED-VLA` [Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#action-representation)，已区分可复用观测 KV、每步候选去噪和实际控制时钟；保当期原论文作为报告实例 |
| [verl v0.1rc](https://github.com/verl-project/verl/releases/tag/v0.1rc) | 2024-11-01 | 首个公开 RC 的训练态到 vLLM 的真实 copy/sync/offload 交接；3+2+2=7 | 深入完成 | 已有覆盖：`TRAIN-DISTRIBUTED-TRAINING` [Ch36](../../../../books/part-04-training-system/36-distributed-training.md#L2342) 已区分权重同步与阶段资源实际交还；不重授 HybridFlow 论文结论 |

## 4. 证据与知识整合

### [Transformers v4.46.1](https://github.com/huggingface/transformers/releases/tag/v4.46.1)

[#34409](https://github.com/huggingface/transformers/pull/34409.diff) 把 Parameter/Tensor 类型检查移到完整模块路径走完之后，保留缺属性与最终非 Tensor 反侧，未指定 dtype 时才沿原有 dtype 路径；新增 TorchAO 用例实传 dynamic int8 activation/int8 weight，注释里的 int4 不是测试条件。[#34376](https://github.com/huggingface/transformers/pull/34376.diff) 用显式 `bitwise_or_` 替代原位 `|=`，是 ONNX 可导出算子表示修补，不改 sliding-window mask 数学、也不变成非原位。另留 [#34380](https://github.com/huggingface/transformers/pull/34380.diff) 的 FX 边界、[#34460](https://github.com/huggingface/transformers/pull/34460.diff) 的 LLaVA 旧 processor 与图像输入分支；不借这些变更重报 W43 的 loss 分母或证明推理加速。

### [PyTorch v2.5.1](https://github.com/pytorch/pytorch/releases/tag/v2.5.1)

[#138587](https://github.com/pytorch/pytorch/pull/138587.diff) 的 CUDA SDPA 确版顺序为 Flash、efficient、math、cuDNN，去掉原来把 cuDNN 前置的偏好。这不是移除 cuDNN：具名 SM90 测试在默认选择 Flash、显式限制到 cuDNN 后选 cuDNN；同测试还保留无 Flash 支持而可用 cuDNN 的非 nested 分支。另一个独立修复 [#138659](https://github.com/pytorch/pytorch/pull/138659.diff) 在 AOT Autograd 调 compiler 时关闭外层 autocast，避免对 joint graph 已追踪的 AMP 再套一次；对照是 CPU BF16、math SDPA、同种子以及原测试给定的 dropout/RNG 配置，不是所有后端的数值等价。包安装、cpuinfo 和 MPS 纠错不作为上述派发或 AMP 的证据。

### [Physical Intelligence π₀](https://www.pi.website/blog/pi0)

作者页明确 10-31 并链接同核心正文；[11-02 Daily](../../11/02/README.md#2-来源覆盖)只用于判 11-01 arXiv 公告不是首次公开。技术取 [v1 §IV 与附录 B/D](https://arxiv.org/html/2410.24164v1)：图像和语言走预训 VLM 权重，robot state 和 noisy action tokens 按输入类型固定走 action expert，不另用学习路由；两套权重通过共享 self-attention 交换；固定的三块 mask 使 observation KV 可保留，流积分每步重算 action suffix。作者用 10 次积分，Appendix D / Table I 的 RTX 4090 推理 73 ms on-board、86 ms off-board，不等控制频率：20 Hz 组每 16 步/0.8 s 重推，50 Hz 组每 25 步/0.5 s 重推；作者试过 temporal ensembling 反而变差。Fig.7 的 160k steps 对照不是等 FLOPs，small 对照同时改容量及预训，不能把总体收益单归 flow/head/预训。只取普通桌面操作；不许诺未知本体、现实安全、任意动作可执行或硬实时。

### [verl v0.1rc](https://github.com/verl-project/verl/releases/tag/v0.1rc)

[10-02 Daily 的 HybridFlow 论文](../../10/02/README.md#4-证据与知识整合)原归属不动。首个 RC 的新证据是固定实现：[FSDP worker](https://github.com/verl-project/verl/blob/v0.1rc/verl/trainer/ppo/workers/fsdp_workers.py#L219-L239)为 vLLM 分支创建 sharding manager；[manager](https://github.com/verl-project/verl/blob/v0.1rc/verl/trainer/ppo/hybrid_engine/fsdp_vllm.py#L35-L104)在进入时取 full/sharded state dict，根据分支传 `hf` 或 `dtensor` 给权重同步，退出时 offload 推理权重并恢复训练态；这不是零拷贝、在途 KV/请求迁移或任意 micro-DP，源码明示未考虑 micro-DP。另一路 `hf` rollout 不从本段推同样行为。RC 没有复现实验；不回填 stable v0.1、后来 vLLM V1 或任意模型拓扑支持。

## 5. 缺口与下一步

**本窗可执行事项：** 已处理，详见 §6。

**本窗终态保留项：** FLUX.1 Tools 官页日签和同期开工件不一致，缺发布方带日期的同期公告或明确可证公开的同版构件才重开，只限 [BFL 具名争议](./_sources/FIRST_BATCH.md#代表排除与恢复)。NCCL B 清单八个具名 Release 已恢复后均 404，只待同版同期正式公开时钟；Triton 裸 tag 同理，不以目标 commit 时间替代。日级拒绝及机构历史档只按 §2、对应日 §5 与[具名停点](./_sources/FIRST_BATCH.md#日级复用与归属)重开；暂停混元、指定论坛及替代渠道不访问。保留项不用于正面证据、Books 或无遗漏断言。

## 6. 复核

复核者：主协调（非作者）
结论：通过

核 10-28～11-03 七份已验 Daily 及三处 OpenReview 原触发，A/B/包时钟与 π₀ 官方、arXiv 公告分开。独立实读 HF #34409 路径类型检查与 #34376 原位算子导出表示、PyTorch v2.5.1 确版 SDPA 顺序和 #138659 AOT AMP 避免重复；核 π₀ v1 附录三块、固定 expert 和 observation 不被 noisy action 更新，作者控制频率不等 inference latency；核 verl RC FSDP snapshot 到 hf/dtensor 同步与退出卸载，不代 HybridFlow 论文或稳定版。抽检 Ai2 已验、BFL 日期/访问条件与后窗版本。现有 Ch26/36/49 承载机制，只保确版反例、未改 Books。V3 校验通过；未运行历史模型。
