# Daily Research — 2025-01-12

**规范：** V3
**窗口：** 2025-01-11 ～ 2025-01-11
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T14:04:49+08:00

## 1. 结论

在已核来源范围内，确认 **2 个独立材料家族**：保留已完成标准审阅的 llama.cpp CUDA 三值执行提案，只补原北京时间窗口内漏收的 Data-Juicer 2.0 作者预览稿，不重扫已验收来源。

- Data-Juicer 2.0 先用小样本探测过滤器速度，再在可交换的组内调整执行顺序；这是减少无用工作，不是改变数据配方或重排训练样本。增量写入 [Ch27](../../../../books/part-04-training-system/27-data.md#输入流水的吞吐与顺序是不同合同)，保留语义验收、试探成本和固定顺序回退，不采用普遍加速或全局最优主张。
- llama.cpp 将已有的三值权重格式接入 CUDA 的矩阵向量、矩阵矩阵与反量化执行路径。单卡低 batch 测试可见收益，但较大的 prompt batch 并非总赢高精度基线。该案例只支持已写入 Books 的「格式要与实际 kernel 匹配」及「按请求形状验收益」，不改书稿。

腾讯混元全源及 Google/OpenReview 一个家族按用户指示停查；智谱历史研究目录及 arXiv 旧日公告原件未恢复，不计为零命中或无遗漏。

arXiv 的一个易误收例子是 FPGA Transformer 训练论文 `2501.06663v1`：相关性成立，但索引所示 1 月 11 日是 UTC 提交日；同期规则和精确 DOI 一起限定其 arXiv 公告为北京时间 **1 月 14 日**，不归本窗。没有用论文登记数量代替当日贡献量。

## 2. 来源覆盖

查询、分类、首屏范围、日期原值与排除样本详见[原始记录](../_sources/daily-20250112/DISCOVERY.md)。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方研究索引](https://openai.com/research/index/)和[官方 RSS](https://openai.com/news/rss.xml)跨过目标日，邻窗站内检索发现的 1/13 Economic Blueprint 是政策，非研究。 | 已检查 | RSS 只代表收录栏目。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research) 与 [Alignment Science 一月分组](https://alignment.anthropic.com/)；该分组 reward-hacking 研究的作者页标 1/21。 | 已检查 | 可见档案与目标主题搜索范围，无具名未决项。 |
| SRC-GOOGLE-AI | [Google Research 2025-01](https://research.google/blog/2025/01/)、[DeepMind Publications 第 3 页](https://deepmind.google/research/publications/page/3/)及 [News 第 8 页](https://deepmind.google/blog/page/8/)跨窗核模型、推理和多模态题目；其余 Google 不暂停。 | 已检查 | `FDruZlKWUb` 家族明确停查，见 §5；出版目录与原始论文事件非同一日期口径。 |
| SRC-META-AI | 静态 Publications 入口不可用，转[官方 Publications 结果第 10 页](https://ai.meta.com/results/?content_types%5B0%5D=publication&page=10&sort_by=most_recent)，2/6→1/4 跨窗；[官方博客第 12 页](https://ai.meta.com/blog/?page=12)亦跨窗。 | 已检查 | 可见检索切片无当日候选，不将目录日期当作论文首公开日。 |
| SRC-QWEN | [原 Blog 第 4 页](https://qwenlm.github.io/blog/page/4/)至 1/14 Process Supervision，[第 5 页](https://qwenlm.github.io/blog/page/5/)首条为 2024-12-25，跨过目标日停止。 | 已检查 | 无。 |
| SRC-DEEPSEEK | [官方更新日志](https://api-docs.deepseek.com/updates/)与[公告索引](https://api-docs.deepseek.com/news/news250120/)，核到 12/26 V3、1/15 App、1/20 R1。 | 已检查 | 无。 |
| SRC-MOONSHOT | [平台 Blog](https://platform.kimi.com/blog)读至跨窗；[团队公开仓](https://github.com/MoonshotAI)核 Kimi-k1.5，repo 创建 1/19 UTC，[论文](https://arxiv.org/abs/2501.12599) v1 提交 1/22 UTC，均不作当日发布。 | 已检查 | 可见档案与目标主题搜索范围。 |
| SRC-TENCENT-HUNYUAN | 用户要求全源停查，未访问原入口或镜像。 | 受阻 | 窗口内覆盖未知，见 §5。 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)首查、[发布目录](https://docs.z.ai/release-notes/new-released)、[zai-org](https://github.com/zai-org)与历史别名 THUDM；CogVideo 更新 1/8 LoRA→2/28 DDIM，GLM-4 公开记录跨窗。 | 受阻 | 当时研究目录切片未恢复；已检查可见主题发布。 |
| SRC-BYTEDANCE-SEED | [Research](https://seed.bytedance.com/en/research)、[论文目录](https://seed.bytedance.com/en/public_papers)和团队仓；官网 2025 正序 feed 论文首篇 1/14、博客 1/6 征稿→1/20 语音，读过日期上界即停。 | 已检查 | 结果只代表官网当前公开归档及选定主题。 |
| SRC-BAIDU-ERNIE | [文心技术入口](https://ernie.baidu.com/blog/zh/)、[研究列表](https://ernie.baidu.com/zh/research/)、[官方 repo releases](https://github.com/PaddlePaddle/ERNIE/releases)；[千帆 2025 年 1 月产品更新](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2025年1月)在 1/10 与 1/13 之间无记录。 | 已检查 | 千帆表仅证产品变化，不补写成早期论文完整目录。 |
| SRC-XIAOMI-MIMO | [MiMo](https://mimo.xiaomi.com/)和[团队公开仓按创建升序](https://api.github.com/orgs/XiaomiMiMo/repos?type=public&sort=created&direction=asc&per_page=10)，MiMo 首个仓为 2025-04-26 UTC，目标窗前无该项目的发布入口。 | 不适用 | 无。 |
| SRC-MINIMAX | [中英技术档案](https://www.minimax.io/blog)与 Agent Tech Blog，定位官方新闻 [1/10 S2V-01](https://www.minimax.io/news/s2v-01-release)、[1/12 I2V-01-live](https://www.minimax.io/news/i2v-01-live-release)，[MiniMax-01 权重许可证](https://github.com/MiniMax-AI/MiniMax-01/blob/main/LICENSE-MODEL)标 1/15。 | 已检查 | 只确认已恢复发布切片，非所有历史分栏。 |
| SRC-ARXIV | [同期公告规则](https://raw.githubusercontent.com/arXiv/arxiv-docs/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md)显示当窗无常规公告；DataCite 同窗登记 0，公告日正对照有记录；分组查询失败后做日期与主线主题窄补查。 | 受阻 | 常规公告和 DOI 切片已核；旧历史日公告原件仍不可得，不能排除未知例外公告、重要修订或撤回。 |
| SRC-OPENREVIEW | 仅记录 Google 根帖 `FDruZlKWUb` 的用户停查例外；未打开、未试镜像。全站例行会议扫描不在本次触发范围。 | 受阻 | 与 Google 行同一家族，不重复计独立缺口；见 §5。 |
| SRC-LLAMA-CPP | 日期/系统主题补检命中具名三值 CUDA 路径，定点追到 [#11183](https://github.com/ggml-org/llama.cpp/pull/11183#issue-2781046192) 和同批 [#11166](https://github.com/ggml-org/llama.cpp/pull/11166)、[#11130](https://github.com/ggml-org/llama.cpp/pull/11130)，核 PR 起帖、改动、合入边界。 | 已检查 | 1 个提案事件；未做日常 releases 或普通修复 PR 全扫。 |
| 表外：[作者技术博客](https://rohitbandaru.github.io/blog/Transformer-Design-Guide-Pt2/) | 当日查询找到一篇 Transformer 架构导读，读原作者的范围和相关设计段。 | 已检查 | 综述既有机制，未提出足以改变设计判断的新证据；不再为该排除项追时区。 |
| 表外：[Data-Juicer](https://datajuicer.github.io/data-juicer/en/v1.4.4/index.html#news) | 只查 2.0 论文：作者 News 标 1 月 11 日；[历史 README](https://github.com/datajuicer/data-juicer/blob/da1793b6c8f9d789cdff9b802c0b9da28b6c0d4a/README.md#L40)保留同一日期与[预览原件](https://dail-wlcb.oss-cn-wulanchabu.aliyuncs.com/data_juicer/DJ2.0_arXiv_preview.pdf)的直接链接。 | 已检查 | 只确认具名作者公开事件；不补造具体公开时刻，不扫项目其他发布。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [llama.cpp #11183：CUDA TQ2_0](https://github.com/ggml-org/llama.cpp/pull/11183#issue-2781046192) | 2025-01-11 | 既有 ternary GGML 格式受执行后端限制 → 提案让 CUDA 的 MMVQ/MMQ 能消费 TQ2_0，并提供反量化路径 → 在对应 GPU 与 batch 上可以比较直接量化计算和原高精度路径；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`INFER-TENSORRT-LLM` [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md#从表示压缩到可执行路径) |
| [Data-Juicer 2.0（作者预览）](https://dail-wlcb.oss-cn-wulanchabu.aliyuncs.com/data_juicer/DJ2.0_arXiv_preview.pdf) | 2025-01-11 | 固定顺序或只移动已融合过滤器不能适应输入变化 → 以当前数据的小样本探测算子速度，也为未融合且可交换的过滤提出物理重排 → 在不改配方语义的前提下比较执行计划；2 + 1 + 2 = 5 | 深入完成 | 整合：`TRAIN-DATA` [Ch27](../../../../books/part-04-training-system/27-data.md#输入流水的吞吐与顺序是不同合同) |

## 4. 证据与知识整合

### [llama.cpp #11183：CUDA TQ2_0](https://github.com/ggml-org/llama.cpp/pull/11183#issue-2781046192)

**事件与机制。** 本项是上游 PR 提案公开，不是早期 ternary 格式首发，也不是合并、稳定版或上线。初帖的源时间 `2025-01-10T20:10:49Z` 即北京时间 1 月 11 日；检查时上游 PR 页仍标为 Open，不将 fork 的提交记录当成上游合入。[最初的机制补丁 `970b5ab`](https://github.com/ggml-org/llama.cpp/commit/970b5ab7ca1a335b178f6831534b066d529c90c5.patch)有 `convert.cu` 的 F16/F32 反量化注册、`mmvq.cu` 的矩阵向量分发，以及 `mmq.cuh` 的 tile load、MMA/DP4A 路径。输入权重按 TQ2_0 压紧读取，加载时解出供计算使用的整数 lane；这不是硬件直接按三值位宽做乘法。量化 kernel 使用 Q8_1 激活，作者对照的 CPU 路径使用 Q8_K，跨后端不因此数值等价。后续 diff 的修订不回填为当日实现。

**局部成立，不能外推。** PR 作者用 `llama-bench` 测 TriLM-3.9B。在 RTX 3090 上，`tg128`（无 prompt、生成 128、batch=1，20 次）TQ2_0 为 262.27 tok/s，F16 为 95.14；`pp2048`（无生成、处理 2048 token，10 次）batch=128 时反而是 5542.26 对 5693.27 tok/s。RTX 4090 的 `tg128` 表中分别为 330.38 对 103.10 tok/s，不能替别的设备选型。作者在 WikiText-2 raw test 上报告，在 token embedding 与 output tensor 同为 F16 时，F16/TQ2_0 PPL 分别约 11.1508/11.1517；只能说该配置的该数据集结果接近。跑分对应精确构建 SHA、CUDA/driver 配置、真实请求并发和服务 SLO 为 `Not Disclosed`，也没有只切换 kernel 的消融来分离格式、驻留流量和计算路径的贡献。本次静态检验代码及公布对照，未编译、未复现。

**Books：已有覆盖。** [Ch49「从表示压缩到可执行路径」](../../../../books/part-05-inference-system/49-tensorrt-llm.md#从表示压缩到可执行路径)已把 weight artifact、反量化、额外 launch、访存、实际执行分开计费，并在三值 PTQ 段指出 CPU TQ1_0 与 GPU TQ2_0 不能混拼同质量端到端速度；[制品可移植段](../../../../books/part-05-inference-system/49-tensorrt-llm.md#quantized-artifact-的-portability-必须包含-scale-semantics-与-kernel-path)要求把 scale、kernel/ISA、硬件和实际行为/延迟验证绑定。#11183 给出这项原则在 CUDA 上的局部对照，不改变边界或补齐生产证据；不追加机制段落。

### [Data-Juicer 2.0（作者预览）](https://dail-wlcb.oss-cn-wulanchabu.aliyuncs.com/data_juicer/DJ2.0_arXiv_preview.pdf)

**日期与版本。** [作者发布史](https://datajuicer.github.io/data-juicer/en/v1.4.4/index.html#news)明列 2025-01-11 发布论文；现行条目后来改链 arXiv。[作者仓库 1 月 13 日的固定版本](https://github.com/datajuicer/data-juicer/blob/da1793b6c8f9d789cdff9b802c0b9da28b6c0d4a/README.md#L40)在同一日期条目直接连到 16 页预览，补足日期与正文的关系。1 月 13 日是仓库记录的提交日期，不是发布日；原服务的 1 月 10 日 `Last-Modified` 也不证明何时对公众开放。采用作者标明的日期归窗，不补造时刻。后来才公告的 [arXiv `2501.14755v1`](https://arxiv.org/abs/2501.14755v1) 是同一家族，不作为新事件重计，也不用后版补写本次证据。

**机制与对照。** 预览 §5.5.1（第 9–10 页）写明 Adapter 从待处理数据随机取小批探测，默认至多 1,000 条；按样本上的算子速度，在可交换 Filter 组内优先较快的算子，未融合的算子也可参加。§6.2.1（第 12 页、图 8）比较两条图文配方（5/13 个算子，分别 2/5 个可融合），分开看未融合、只融合与继续重排的阶段用时。图上两条配方继续重排都优于只融合；这只是作者该对照的方向。该节写 58 万图文对，§6.1.1 的基准数据写 56 万，不能自行统一；该消融的精确运行配置、探测是否计时、重复不确定性及重排前后留存样本核验均未披露。未核实现、不重跑实验，不采用具体提速比例、规模宣传或全局最优保证。

**Books：整合。** [Ch27「输入流水的吞吐与顺序是不同合同」](../../../../books/part-04-training-system/27-data.md#输入流水的吞吐与顺序是不同合同)原有容量探测、放置和迭代器交付顺序的分工，但没有区分清洗配方的语义与过滤器的物理先后。新增段落保留固定顺序作重放基线；只有对同一不变记录可交换、且不改变必要错误或副作用时，才允许按探针结果重排。依据单条样本耗时、通过率及探测开销判断是否省工，是工程推断，不是论文已证的优化器性质。遇到变换、跨样本状态或可观察副作用时不过依赖；探针失配或留存样本及错误语义对照不过就保留原配方。这不改变后段的数据放置、迭代器交付与训练身份规则。

## 5. 缺口与下一步

无当窗可执行待办。以下是本窗终态保留项，不用于正面证据、Books 或无遗漏断言，只在满足各自条件后定点重开：

- `SRC-TENCENT-HUNYUAN` 全源。用户要求停止；本次不取官网、项目同源入口或镜像。需用户解除停查，或明确授权以带时间与版本的同日官方原件验收；之后仅重开 §2 对应行和实际受影响事件。
- Google / OpenReview `FDruZlKWUb` 唯一家族。用户要求停止；不查正文、版本、勘误及其镜像，归属与贡献均不判断。如解除授权，本窗仅需核该根帖的准确首公开日和同版全文或同等作者原件，更新 §2 的 Google/OpenReview 两行而不重扫其他 Google。
- 智谱 Research 的当时按日目录未恢复。当前公告与历史 CogVideo/GLM-4 官方材料不提供其他同日研究的完整目录；只有取得 1 月 11 日附近带日期的原始目录切片或同日具名发布/论文原件才重开 §2 的智谱行。未核部分不用作全覆盖断言。
- arXiv 旧日原始公告不能通过现行 catchup 取回。常规公告推导和目标窗 DOI 检索不作未知例外的保证；若出现该日的具名异常公告、旧 ID 的重要修订或撤回原件，只重开这一事件。

不属于本窗：[2501.06663v1](https://arxiv.org/abs/2501.06663v1) 的 arXiv v1 公告限定在北京时间 2025-01-14，留作 **报告日 2025-01-15** 的 Mainline 线索；本报告不判断该日在 Books 是否有可采用的新边界。

## 6. 复核

复核者：`/root`（独立于增量报告作者 `/root/jan12_delta_author`）。

结论：通过

只复核此次新增家族及其依赖项；重新获取固定提交的原 README，确认作者 1 月 11 日发布记载直接链接该 PDF，区别仓库提交日、文件修改时间和后来的 arXiv。复核原预览 §5.5.1、§6.2.1 及图 8，保留两条配方的局部结果和原文数据量差异，不把重排的推断当实测。Ch27 段落实了可交换条件、探测开销和回退，并由非写入者对实际段落和邻文通过复核。日期窗口和 #11183 旧证据不变；V3 校验通过。

**原验收（不含 Data-Juicer 2.0）。** 复核者：`/root`（非报告作者）；结论：通过。

独立复算同期 arXiv 规则与三个 DOI 登记切片、OpenAI RSS、Seed 官方两类日期边界，核 Anthropic 原始时间、Qwen 档案和 MiniMax 两侧官方发布。抽验 FPGA 精确 v1／DOI、Transformer 设计导读和两项同源 Vulkan PR 的窗外或准入排除。唯一候选 #11183 已独立核起帖原字段、首补丁与作者跑分表中的正反配置，并读回 Ch49 现有机制；PR 不是发布，比较不是线上验收。源状态纠正后 V3 与 Markdown 检查通过。没有重跑非必要宽目录或访问停查范围；§5 的外部保留仍不支持全覆盖结论。
