# Daily Research — 2025-04-07

**规范：** V3

**窗口：** 2025-04-06 ～ 2025-04-06

**状态：** 完成

**Books：** 纳入本次

**检查时间：** 2026-12-02T16:08:37+08:00

## 1. 结论

北京 04-06 无 arXiv 常规公告。三个独立发布家族均完成证据审阅和 Books 处置：Llama 4 的激活、总驻留与服务容量须分开（已有覆盖）；vLLM v0.8.3 的 V1 局部注意力不证明混合 KV 独立回收，也不能与当版 MooncakeStore 自动组合（空子块归并约束整合至 Ch14）；Transformers v4.51.0 修正多模态静态 KV 初始化时的消费层身份混淆（整合至 Ch45）。Meta 英文技术正文采用历史快照，不改 04-06 日报的首次公开边界。两处实际写后与日级独立复核均已通过；本窗无未处理的可执行项，只保留 §5 的外部来源边界。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [04-13 官方 Research 索引与 News RSS 实读](../_sources/daily-20250407/SOURCES.md) | 已检查 | 04-10 / 04-02 夹窗，RSS 无当窗条目；限可读目录和 RSS |
| SRC-ANTHROPIC | [04-08 Research 实页](https://web.archive.org/web/20250408222840id_/https://www.anthropic.com/research)与 [News](https://www.anthropic.com/news) | 已检查 | Research 发布字段 04-08 / 04-03 夹窗，限历史可见卡和 News 切片 |
| SRC-GOOGLE-AI | [4 月 Research Blog](https://research.google/blog/2025/04/)、[DeepMind Blog 存档与 ICASSP 具名线索](../_sources/daily-20250407/SOURCES.md) | 已检查 | 会议起点不是论文公开；限目录和具名线索 |
| SRC-META-AI | [Blog p5、英文历史正文与已定时同族官方帖](../_sources/daily-20250407/DISCOVERY.md#拟入选三条发布三个家族) | 已检查 | 官帖在本窗；不认英文原页此前不存在或 Behemoth 已发，受限权重未下载 |
| SRC-QWEN | [官方 Blog p2](https://qwenlm.github.io/blog/page/2/) Qwen3 与 [p3](https://qwenlm.github.io/blog/page/3/) QVQ-Max 夹窗 | 已检查 | 限 Blog 分页，不以第三方代码兼容当官发 |
| SRC-DEEPSEEK | [API Change Log](https://api-docs.deepseek.com/updates/#date-2025-03-24) 03-24 / 05-28 夹窗 | 已检查 | 限发布日志与具名实现去重 |
| SRC-MOONSHOT | [Kimi Blog](https://platform.kimi.com/blog) 04-07 调价、03-03 Muon；[具名边界](../_sources/daily-20250407/SOURCES.md) | 已检查 | 限该目录；Kimi-VL 仓建档非发版 |
| SRC-TENCENT-HUNYUAN | 用户暂停，未访问 | 受阻 | 不作零命中判断，只在用户恢复授权后重开 |
| SRC-ZAI | [现 Research、实际历史重放和发布说明](../_sources/daily-20250407/SOURCES.md) | 受阻 | 当期目录或具名精确官发未恢复 |
| SRC-BYTEDANCE-SEED | [04-27 Research 历史实页](https://web.archive.org/web/20250427134132id_/https://seed.bytedance.com/en/research)，04-10 / 04-03 夹窗 | 已检查 | 限实际可见 Research 卡 |
| SRC-BAIDU-ERNIE | [中文博客 06-30 历史页和具名定位](../_sources/daily-20250407/SOURCES.md) | 受阻 | 最近快照不夹窗，缺当期技术目录或具名原件 |
| SRC-XIAOMI-MIMO | [第一代官方仓](https://github.com/XiaomiMiMo/MiMo)与 [具名 04-26 建档](../_sources/daily-20250407/SOURCES.md) | 已检查 | 限首代具名入口，不把建档视为发布 |
| SRC-MINIMAX | [双语现目录、Agent 重定向及历史 News](../_sources/daily-20250407/SOURCES.md) | 受阻 | 可读 News 卡不代当期 Research/Agent |
| SRC-ARXIV | [2025 官方日程换算](../_sources/daily-20250407/DISCOVERY.md#周末公告) | 已检查 | 周日计划公告落北京 04-07 08:00，不扫周一榜或 Catchup |
| SRC-TENSORRT-LLM | [NVIDIA 配套官文和对应 #3302](../_sources/daily-20250407/SOURCES.md#按需与表外具名停点) | 已检查 | 官文当窗但未建立独立机制证据；后续版本不回填 |
| SRC-LLAMA-CPP | [#12767 合入和 Llama 4 具名支持](../_sources/daily-20250407/SOURCES.md#按需与表外具名停点) | 已检查 | 不把当窗合入或窗外 text-only 兼容当本日发布包 |
| 表外：[vLLM](https://github.com/vllm-project/vllm/releases/tag/v0.8.3) | rc1、正式 tag、PyPI 与 [三条具名变更及 exact tag](../_sources/daily-20250407/EVIDENCE.md#vllm-v083原生窗口兼容门与空-attention-子状态) | 已检查 | 仅查窗口注意力、KV 交接、空子状态正确性与 V1 兼容门，不全扫版本 |
| 表外：[Transformers](https://github.com/huggingface/transformers/releases/tag/v4.51.0) | 稳定版时钟、[#37014](https://github.com/huggingface/transformers/pull/37014) 和 [生成代码两版比较](../_sources/daily-20250407/EVIDENCE.md#transformers-v4510静态-kv-必须绑定实际消费层的设备) | 已检查 | 限多模态 KV 放置及两条具名加载差额；不为兼容模型另计发布 |
| 表外：[SGLang](https://github.com/sgl-project/sglang/releases/tag/v0.4.5) | 具名 Llama 4 正式 Release 与 PyPI 时钟 | 已检查 | 确认下一窗口，不重扫项目或预写 04-08 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Meta Llama 4 Scout / Maverick](https://www.linkedin.com/posts/aiatmeta_today-is-the-start-of-a-new-era-of-natively-activity-7314365947975217152-bDKM) | 2025-04-06 | 同激活预算下总权重与上下文不同，交错全局与块内局部并区分位置处理；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`MODEL-LONG-CONTEXT` [Ch22 §Local 与 Global](../../../../books/part-02-model/22-long-context.md#local-与-global-attention-是互补算子不只是精度成本折中)；仅报告 iRoPE 与该时期部署具体配置，不另写 Ch21/23 |
| [vLLM v0.8.3](https://github.com/vllm-project/vllm/releases/tag/v0.8.3) | 2025-04-06 | 区分窗口可见性与实际分配、V0/V1 互斥，修正不同后端的空 attention 中间状态；2 + 2 + 2 = 6 | 深入完成 | 整合：`MODEL-SELF-ATTENTION` [Ch14 §FlashAttention](../../../../books/part-02-model/14-self-attention.md#flashattention-优化的是执行不是模型语义)；空子块状态编码与乘加条件，历史兼容限制仅报告 |
| [Transformers v4.51.0](https://github.com/huggingface/transformers/releases/tag/v4.51.0) | 2025-04-06 | 多模态静态 KV 初始化先识别 decoder 再推层设备，防止同编号异模块误归属；2 + 2 + 2 = 6 | 深入完成 | 整合：`INFER-KV-CACHE` [Ch45 §从连续 Tensor 到 Block 管理](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#从连续-tensor-到-block-管理)；先确认消费层再确定执行设备 |

## 4. 证据与知识整合

### [Meta Llama 4 Scout / Maverick](https://www.linkedin.com/posts/aiatmeta_today-is-the-start-of-a-new-era-of-natively-activity-7314365947975217152-bDKM)

本窗以定时官帖入选；[历史英文正文、初始公开模型代码及容量账](../_sources/daily-20250407/EVIDENCE.md#meta-llama-4权重容量注意力可见性部署容量)支持同 17B active 下 Scout 109B / 16 专家 / 10M 与 Maverick 400B / 128 routed 专家 / 1M 的不同工作点。Maverick 的 MoE 层不是只跑一个专家，还跑共享一路；图文 early fusion 不取消视觉前端。Scout 的 256K 训练、10M 代码 NLL、针检索、部署可配置长度是四种不同证据。局部 RoPE 按不重叠块，而全局层无 RoPE；仅相应 NoPE 路径打开选项后按位置调 Q 的温度。初期 vLLM 的 TP8/8×H100 对 Scout 为 1M、Maverick FP8 约 430K，不能从单 H100 INT4 装载或额定 10M 推高并发 SLO。Behemoth 不是已发权重，实验 Arena 版不替正式 checkpoint 评价。Ch22 已有全局/局部、训练距离和目标任务分别验收的原则；Ch21/23 保有 MoE 驻留与 early fusion 边界，不为历史例子重复写章。

### [vLLM v0.8.3](https://github.com/vllm-project/vllm/releases/tag/v0.8.3)

[正式 tag 证据](../_sources/daily-20250407/EVIDENCE.md#vllm-v083原生窗口兼容门与空-attention-子状态)表明：#14097 的纯窗口路径可释放窗外 block；混合全局/滑窗的规格仍归一为全局、单组分配，不能拿少读代少存。#12957 的旧 `KVTransferParams` 文字已撤，实际为 V0 侧 store 和示例 proxy；先收本 rank 的层 KV 打包及另存 hidden，取对象后逐层散布到本地，不是逐层在途传输。非默认 KV transfer 退回 V0 或在强制 V1 时拒绝，不和 Llama 4 V1-only 自动组合。#15492 早在 03-26 合入，本窗首次进入正式包，不另报首次公开：V1 MLA 的普通/分块 Prefill 混批出现零长度子段，FA2 `+inf`、FA3 `-inf`；归并先统一到 `-inf`，另一段 LSE 有限时空段权重为零。归并仍读取两边输出，空段向量须有限、由生产端置零或在乘加前显式屏蔽，否则 `0 × NaN` 仍会传播；双空未由该 patch 定义。Ch14 已在原重标推导后补入此数值约束，不把 patch 当作全掩码、其他后端或线上服务的正确性证明。

### [Transformers v4.51.0](https://github.com/huggingface/transformers/releases/tag/v4.51.0)

[#37014 与 v4.50.3/v4.51.0](../_sources/daily-20250407/EVIDENCE.md#transformers-v4510静态-kv-必须绑定实际消费层的设备)显示旧实现只在点分路径匹配层号，视觉塔同编号可能污染文本层映射；新版先以 `get_decoder()` 对象定位模块，过滤候选路径后分层或找父模块的整段映射。无此接口保留旧回退；CPU/disk 的存放位置不等实际执行设备。Gemma-3-4B-it BF16 的新增版本测试是视觉塔异构分派下的文本两步回归，不是所有拓扑、动态迁移或多模态输入实测。`weights_only` 只强化指定调用，已有 RNG 限定作用域并非本版首次引入；safetensors FP8 dtype 映射不等 FP8 原生算子。Ch45 已在连续预留与按需扩展之间补入首次物化前的消费层身份和执行设备约束，不改分页或迁移机制。

## 5. 缺口与下一步

- **本窗无剩余可执行项。**
- **外部终态保留项：** [智谱、百度、MiniMax 的当期技术片段](../_sources/daily-20250407/SOURCES.md)未恢复；仅取得真实同窗官发或能夹住本窗的当期目录时，定点重开相应来源。混元未访问，只在用户恢复授权后重开。这些受阻范围不用于正面证据、Books 或无遗漏断言，不作零命中判断。

## 6. 复核

复核者：主会话（非作者）。

结论：通过

[独立回执：两处实际写后与日级签收](../_sources/daily-20250407/INDEPENDENT.md#两处实际写后与日级签收)覆盖三个家族的准入、正式证据与 Books 处置，逐字对照两个实稿与 PRE，核过两肩和各自唯一来源标记，并核本窗公告时钟、来源停点与代表排除。vLLM 修词已区分空段零权重与向量参与乘加，保留双空边界。复核不包括运行时复现或生产性能背书。

机器校验：V3 通过，仅验证结构及可判定的一致性。
