# Weekly Research — 2024-W07

**规范：** V3
**窗口：** 2024-02-11 ～ 2024-02-17
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-08T14:13:20+08:00

## 1. 结论

三处确版纠错分别涉及 ZeRO-3 leaf 的反向归约参与序列、vLLM 前缀命中后的 LoRA 后缀映射、SGLang 重编码前后的用量计量边界，均已深入；其中两项为同家族重要修订，不重复评分。另对 FlashInfer 正式发行完成一项标准审阅：C++ 的逻辑位置入口与 Torch 的执行流是两条边界。ZeRO-3 leaf 的反向归约参与边界已整合到 Ch41，独立写后复核通过；未运行历史回归。

七份已验收 Daily 只复用原窗口、证据和实际 Books 写后；不把 Gemini 1.5 等已审事件再列到本周。

## 2. 来源覆盖

[七日实际复用](_sources/DAILY_REUSE.md)关联日级 §2–6、独立回执、具名触发和停止点。周频用 [16 家机构实取账](../_sources/INSTITUTIONS.md#16-家目录实际范围与恢复点)、[恢复后的 Release A 正式对象](../_sources/RELEASES_A.md#正常窗口恢复正式-release-对象清单)、[Releases B](../_sources/RELEASES_B.md#2024-02)和 [PyPI 本周切片](../_sources/PYPI.md#2024-w07)。Release A 七个项目原 API 实取 9 页、全年目标范围 85 个命名对象；按 `2024-W07` 的北京时间 02-11～02-17 切片只命中下表三件，均已审阅。公告、包和首个 PR 分别用原时钟；不改候选日期。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | 七日 RSS/原档及具名报告，Sora 旧产品页/技术稿回放、Memory 停点 | 受阻 | 不以现 RSS/回放捕获互替，不猜首公开日 |
| SRC-ANTHROPIC | 七日 Research/News 与具名政策条目，02-17 邻点实际退到 02-10 | 受阻 | 缺对应日期可枚举旧目录；不采用操作细节 |
| SRC-GOOGLE-AI | DeepMind 具名项目及 Google 二月 Blog/论文库；Gemini 早报告已验，Premise Order 隔离 | 受阻 | Publications 无完整逐日可见层 |
| SRC-META-AI | FAIR p19、工程月档及 V-JEPA 同期可见性 | 受阻 | 官网短日签与可定时事件不能直接证明同稿首公开日 |
| SRC-QWEN | 七日博客和具名仓切片；RSS 44 项，02-04 邻接之后新条目 | 已检查 | 限已见博客、仓片，不推全组织 |
| SRC-DEEPSEEK | 七日旧站与具名 DeepSeekMath；同期目录档不足 | 受阻 | 同期可定日正式技术原件 |
| SRC-MOONSHOT | 七日旧站/具名仓及局部限流停点 | 受阻 | 同期有正文的官方入口或具名公开技术原件 |
| SRC-TENCENT-HUNYUAN | 用户暂停，未访问 | 受阻 | 仅用户授权恢复 |
| SRC-ZAI | 日级 Research/发布说明及 ChatGLM3 具名查询止点 | 受阻 | 早期具体目录或具名确版发布 |
| SRC-BYTEDANCE-SEED | 实复用 2024 目录分页和日稿具名差额 | 受阻 | 标称 52、实际未返对象的切片不计零 |
| SRC-BAIDU-ERNIE | 日级千帆/ERNIE 当前及旧官方切片 | 受阻 | 产品表或主线无项不足以替历史研究稿 |
| SRC-XIAOMI-MIMO | 日级发行人披露及作者仓确认 2025 才有该注册公开模型 | 不适用 | 限 MiMo |
| SRC-MINIMAX | 02-16 日稿所查中英文末页、技术目录及旧站入口 | 受阻 | 中文近邻 2024-10、英文 2025-02 不涵盖当窗 |
| SRC-ARXIV | 七日原榜／必要组合、当窗版本与实际 §3–6，只复用 | 已检查 | 限所查类别和发表路径，不用 Catchup、不作绝无遗漏 |
| SRC-MISTRAL | News 旧页及历史 API 档，01-16 → 02-26 夹 W07 | 已检查 | 只限官方可列事件 |
| SRC-AI2 | Papers 的 2024 页／主题检索与 Research p81→108 夹界；1 月至 2 月具名事件按共享账 | 已检查 | 收录年份不代正文日级层，后续发布不移日期 |
| SRC-BLACK-FOREST-LABS | 官网 08-01 公开启动与首个模型公告 | 不适用 | 限该公开发布线，不推注册日期 |
| SRC-PHYSICAL-INTELLIGENCE | Research 底项 10-31 π₀ | 受阻 | 不能以首个可见项目断本窗起点 |
| SRC-WORLD-LABS | Research 12-02 首可见，News 有晚于 W07 的组织外链 | 受阻 | 需同期官方技术原件或明确公开起点 |
| SRC-SSI | Updates 09-04 融资至 2025 人事，主页无具体首日 | 受阻 | 缺可定日同期技术档或明确起点 |
| SRC-REFLECTION-AI | Blog 9/13 + Load more、Newsroom 所见后期卡 | 受阻 | 需 2024 同期正式目录，投资方年份不代 |
| SRC-AMI-LABS | 2026-03-10 明确官方上线 | 不适用 | 限该公开路径 |
| SRC-THINKING-MACHINES | Connectionism/News 底在 2025-09/10 | 受阻 | 最早可见卡不证明本窗不存在 |
| SRC-PRIME-INTELLECT | Blog 2024 片段下界 04-23 | 受阻 | Q1 无可定日正式目录或具名同期正文 |
| SRC-SAKANA-AI | Blog 的 01-16 到 03-21 早期切片及中日同核筛选 | 已检查 | 融资和研究方向不作新机制；限可见官方档 |
| SRC-RECURSIVE | 官方公开于 2026 走出 stealth | 不适用 | 限该公开研究线 |
| SRC-MIND-LAB | Updates 2025-12-01 官方自我介绍与 Publications | 不适用 | 限注册的公开研究线 |
| SRC-SAND-AI | Research 三卡均在 2025-04-21；官网未给 2024 起点 | 受阻 | 需同期可定日正式正文或制品 |
| SRC-EVERMIND | Blogs 最早实见 2025-11-18，首页为现产品 | 受阻 | 年度早期资料未得，不代机构起点 |
| SRC-METR | 官方 Research 的 2023-07-31→02-29 任务规范夹界 | 已检查 | 只核良性评价、日期和目录，不取风险任务或攻击操作 |
| SRC-PYTORCH | 恢复原 API 本窗无正式对象，01-31 2.2.0 至 02-23 2.2.1 夹界；PyPI 本窗无首件 | 已检查 | 限所见 Release 与分发，不推全主线 |
| SRC-MEGATRON-LM | 恢复原 API 本窗无正式对象，core_v0.4.0 到 core_v0.5.0 夹界；复用本窗包切片 | 已检查 | 限正式对象、非所有主线 |
| SRC-DEEPSPEED | 0.13.2 Release ID `141658681`、`2024-02-12T17:19:27Z` → 北京 02-13；同日 PyPI、确版 #5008/#5074 | 已检查 | 参数集合归约时点、触发条件；不推任意 MoE 可用 |
| SRC-VERL | 恢复原 API 到末，本窗无正式对象，最早 11-01 RC；包无本窗首件 | 已检查 | 限可见正式渠道，不推无研发 |
| SRC-VLLM | 0.3.1 Release ID `142422160`、`2024-02-16T23:06:09Z` → 北京 02-17；同日包、#2688 固定 worker 代码 | 已检查 | 索引正确性非新 prefix cache，CuPy 不是一切路径 |
| SRC-SGLANG | 0.1.12 Release ID `141536159`、`2024-02-11T14:49:18Z` → 北京 02-11；同日 14:45:55.273711Z 首件、#174 | 已检查 | 历史计量边界不代费用，旧压缩 FSM 不重列 |
| SRC-TRITON-LANGUAGE | 恢复原 API 至末，2024 无正式 Release 对象；PyPI 本窗无首件 | 已检查 | 只结算正式对象和包；旧裸 tag 的公开时钟仍未证，不推无开发或无其它发布渠道 |
| SRC-FLASHINFER | 02-16 v0.0.2 Release 对象、#69/#111 与固定预发行快照已取且独立准入通过 | 已检查 | 不据 Release 判初版包首公开；现 tag 指向后续提交 |
| SRC-NCCL | 2.20.3 [厂商档](https://docs.nvidia.com/deeplearning/nccl/archives/nccl_2203/release-notes/index.html) 02-12 Last updated；官方精确 2.20.3 redist 清单 URL 返回 404，原公开 API 恢复后具名对象 404 | 受阻 | 缺明确同版固件/发行时钟，不把文档更新时间当首发 |
| SRC-HF-TRANSFORMERS | 4.37.2 → 下个 4.38 稳定 tag，p2 范围及 PyPI 本窗无首件 | 已检查 | 只结算正式对象，不称无附属改动 |
| SRC-KSERVE | 01-27 v0.12.0-rc1 → 02-26 v0.12.0 稳定，GitHub 与 PyPI 夹窗 | 已检查 | 只结算正式和 RC 对象 |
| SRC-RAY | 02-06 2.9.2 → 02-23 2.9.3；实际来源范围见发行索引 | 已检查 | Release 与首传可能不同日；均窗外 |
| SRC-MCP | GitHub 规范及两 SDK 已查至末，最早 TS 是 10 月 | 不适用 | 限本注册协议，不代历史工具接口 |
| SRC-OPENREVIEW | 复用 Chain-of-Table、Tandem、Social Reward、GRIT 的具名日级触发 | 受阻 | 仅对应确期论坛/原稿恢复，不重试限制、不开会议全池 |
| SRC-LLAMA-CPP | 复用 02-12、13、14、18 日稿四个实际触发 | 已检查 | 固定主线与选定修订，不扩到所有 PR |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [DeepSpeed v0.13.2](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.13.2) | 2024-02-13 | 将 leaf 梯度提交和本地激活专家的钩子分开；同家族重要修订，不重复评分 | 深入完成 | 整合：`TRAIN-DEEPSPEED` [Ch41](../../../../books/part-04-training-system/41-deepspeed.md#zero-算法为什么还需要-runtime) 的显式 leaf 反向归约参与边界；[独立 POST 通过](_sources/EVIDENCE.md#ch41-写入与独立-post) |
| [vLLM v0.3.1](https://github.com/vllm-project/vllm/releases/tag/v0.3.1) | 2024-02-17 | 已缓存前缀之后按真正执行后缀构造 LoRA 映射；同家族重要修订，不重复评分 | 深入完成 | 已有覆盖：`INFER-VLLM` [Ch50](../../../../books/part-05-inference-system/50-vllm.md#可复用-kv-首先是一份语义契约) 的 KV 语义与 adapter 资产身份；版本索引纠错仅留报告 |
| [SGLang v0.1.12](https://github.com/sgl-project/sglang/releases/tag/v0.1.12) | 2024-02-11 | jump-forward 重编码后保持原 prompt 与累计 completion 的计量身份；2+2+2=6 | 深入完成 | 仅报告：`INFER-SGLANG` [Ch51](../../../../books/part-05-inference-system/51-sglang.md) 已分字符、重编码与 KV；纠错范围是旧字段，不改 Ch70 计费边界 |
| [FlashInfer v0.0.2](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.0.2) | 2024-02-16 | 正式交付 C++ batch attention 的可选 RoPE 位置与 Torch 绑定的 current stream；2+1+2=5 | 标准完成 | 已有覆盖：`INFER-KV-CACHE` [Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#非-prefix-复用先修位置再核上下文依赖) 区分逻辑位置与缓存身份；确版 API 细节仅留报告 |

## 4. 证据与知识整合

### [DeepSpeed v0.13.2](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.13.2)

固定 Stage3 在父 leaf 的需梯度输入 hook 全部触发时，走该组参数的原归约例程，本地无梯度项以零参加；不是将整个 leaf 合成一次 collective。同版 #5074 限制为有需梯度输出但无可挂钩输入才报错。与 [W03 v0.13.0](../2024-W03/README.md#deepspeed-v0130) 的取参和 ZeRO-1/2 目标 rank 修订分开；需要相容的父路径，各 rank 的参与序列和峰值仍需验证。[固定钩子与反侧](_sources/EVIDENCE.md#deepspeed-v0132)；[Ch41 实际整合与独立 POST](_sources/EVIDENCE.md#ch41-写入与独立-post)。

### [vLLM v0.3.1](https://github.com/vllm-project/vllm/releases/tag/v0.3.1)

旧版已经对命中的前缀切片，#2688 才把 LoRA 位置映射、以及打开 prompt logprobs 的选择索引一起切到 `prompt_len - prefix_len`；没开 prompt logprobs 时保一个末端选择。不重建被跳过的 logprob，不把映射同形当跨 adapter 的 KV 正确。CuPy 的 graph/collective 条件是同版独立项，不能给这处切片归因系统稳定性或速度。[新旧具体代码与 owner](_sources/EVIDENCE.md#vllm-v031)。

### [SGLang v0.1.12](https://github.com/sgl-project/sglang/releases/tag/v0.1.12)

#174 的旧计量从会随 jump-forward 重编码而增长的 `input_ids` 取 prompt；确版另存原 prompt 长度，completion 用累计输入加当前输出再扣原 prompt。保存计数发生在图像 padding 和长提示截断之前，不据此确认这些分支的用量正确性。量尺是运行时 token 视图，不是生成调用数、原字边界、完整发票或跨版 API。Release 精确时间 02-11 14:49:18Z，02-05 压缩 FSM 官稿不重入。[旧稿、确版和已覆盖原理](_sources/EVIDENCE.md#sglang-v0112)。

### [FlashInfer v0.0.2](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.0.2)

02-16 Release 具名交付 #69 和 #111；[同窗预发行快照](_sources/EVIDENCE.md#flashinfer-发行时序和独立准入)给出两条独立边界：C++ batch decode 的 Q 位置可显式提供，否则仍为 `seq_len - 1`；paged K 可加请求级偏移。所核 Torch batch decode 绑定传 current stream，但 Q 位置实参仍是 null，不能把该入口写成可自订位置，或外推到所有绑定及同步正确性。两项实现早已公开合并；现 tag 剥到公告后的 CI 提交。以本周 Release 计交付，不据此断定初版包首公开、首 tag 字节或性能。

### 跨日复用

- [RoCo](../../02/13/README.md#4-证据与知识整合)通过历史变化选择可淘汰域，[Tandem](../../02/15/README.md#tandem-transformers-v1)用过去表征约束后续块。两者都不能把当前的可见状态当作完整历史，但前者是驱逐可行集合，后者是生成数据依赖，与 vLLM 的执行索引不是同一个机制。
- [Gemini 1.5 的早版](../../02/16/README.md#gemini-15-pro-官方预览)支持区分容量、针读出与任务利用；[128K 训练数据](../../02/17/README.md#data-engineering-for-scaling-language-models-to-128k-context-v1)的域份额与域内长度对照解决不同问题。复用实际 Ch22 决定，不合并实验效果或另立家族。

## 5. 缺口与下一步

**本窗终态保留项：** [七日具名恢复条件](_sources/DAILY_REUSE.md#本周具名停止与恢复)包括 Sora、V-JEPA、OpenAI Memory、Premise Order、Chain-of-Table、Social Reward、GRIT、Mercury 与当期机构档；只以各项要求的有公开日期同期原件、精确版本或非操作性聚合勘误定点重开。NCCL 2.20.3 的同版发行时钟仍受限，须取得带公开日期的厂商同版发行或包公告才重开，不重试受限旧查询；Triton 旧裸 tag 只有取得可证公开时刻的原件才重开，不把 Release 列表或包的结果外推。混元只在用户明示授权时重开。上述外部保留不用于正面证据、Books 或无遗漏断言。

## 6. 复核

复核者：主协调者（非本周作者、非本周 Books 写入者）

结论：通过

02-12～02-18 的七份 Daily、日级触发、机构与工程范围均已核，A 三个对象与已审版本一致。四候选核实：ZeRO-3 leaf 反向提交条件及零梯度、vLLM 位置索引错位边界、SGLang 原 prompt 计量与 FlashInfer 分阶段绑定位置。跨读 FlashInfer 的公告、预发行快照和 Torch 绑定排除条件，未把 current stream 当成 Q 可传。Ch41 实际窄段与相邻取参、归约、次级分片规则分工已独立 POST。代表排除见确版证据账和逐日沿用入口。
