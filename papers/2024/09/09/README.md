# Daily Research — 2024-09-09

**规范：** V3
**窗口：** 2024-09-08 ～ 2024-09-08
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T18:26:31+08:00

## 1. 结论

北京时间 09-08 无 arXiv 常规公告，完整档案显示周五榜延续至下一日。识别 1 个有技术增量的材料家族。CogVideoX 的 SAT→Diffusers 转换将原先隐含的模型构造配置改为显式输入，改变了采样配置及保存精度的默认行为。同日公开的 RIFE 补丁修正预处理的宽高补边，次日才合入主分支。两件证据完成定点深入审阅，版本行为仅报告，Books 整合 0 项。历史来源的外部限制见 §5。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [相邻 Research 原档](https://web.archive.org/web/20240909045642id_/https://openai.com/research/)、RSS 09-05 至 09-10 和 API 08-29 至 09-12。 | 已检查 | 仅覆盖当期精选、公开 RSS 与 API 更新。 |
| SRC-ANTHROPIC | [09-10 News 回放](https://web.archive.org/web/20240910090730id_/https://www.anthropic.com/news)，定点确认 09-04 Enterprise 与 09-10 Workspaces。 | 已检查 | 无当窗具名技术增量。 |
| SRC-GOOGLE-AI | DeepMind Publications p4 的 09-07 至 09-19、Google Research 2024 年主题筛、Gemini API 08-30 至 09-13。 | 受阻 | Google Research 的年份与刊会目录缺当日确切发布信息。已停 OpenReview 身份未查。 |
| SRC-META-AI | FAIR 精选、官方 Blog p10–11 的 08-29 至 09-18，工程 09 月 09-04 至 09-10。 | 受阻 | FAIR Research 未恢复当日日级历史目录。 |
| SRC-QWEN | [Blog p6](https://qwenlm.github.io/page/6/)08-29 Qwen2-VL 至 09-19 Qwen2.5，代码时间范围与 72B 工件定点。 | 已检查 | 09-09 仓库说明事件与 09-17 权重工件均在窗外。 |
| SRC-DEEPSEEK | 09-05 V2.5 官方 API，主分支 V2/Coder V2 当日为空，V2.5 作者工件 09-06 至 10-08。 | 已检查 | 无。 |
| SRC-MOONSHOT | 官方平台 Blog 09-02 至次年 02 月，更新日志 08-28 至 09-30，Mooncake 当日主分支无提交。 | 已检查 | 无。 |
| SRC-TENCENT-HUNYUAN | 用户停止全源与同身份。 | 受阻 | 仅用户明确恢复且原入口可读时重开。 |
| SRC-ZAI | Research p2 至 2025-12-07、旧发布说明的 2025-04，定点查 GLM-4/CogVideo 历史主分支。 | 受阻 | 窗内两个 CogVideoX PR 事件已处理。历史 Research 的当日日级目录缺失。 |
| SRC-BYTEDANCE-SEED | 2024 论文接口 US 页标 0/20/40/60 为 19/18/10/0，Blog 0/20/40 为 2/0/0。CN 论文前三页无数组，CN Blog 只得到首屏 2 条。 | 受阻 | US 47/52 论文、2/31 博客，CN Blog 计数为 43，均未取得当日完整历史档。 |
| SRC-BAIDU-ERNIE | ERNIE 官方 Blog 现代公开段与主仓旧 release/v1.5 指定日期范围。 | 受阻 | 历史目录和当期原始技术稿缺失。 |
| SRC-XIAOMI-MIMO | 官方 repo 初期记录与技术报告均从 2025 年出现。 | 不适用 | 无。 |
| SRC-MINIMAX | 新闻 EN/ZH p9–10 到页底，最旧分别北京时间 2025-02-10 / 2024-10-23，定点核 08-31 原会。 | 受阻 | 缺本日发布档。 |
| SRC-ARXIV | [窗内首端](https://web.archive.org/web/20240907161307id_/https://arxiv.org/list/cs/new)至[末端](https://web.archive.org/web/20240908151602id_/https://arxiv.org/list/cs/new)仍显示 Friday 6。后窗出现 Monday 9，DataCite 同日注册为 0，见[原始记录](../_sources/daily-20240909/DISCOVERY.md#arxiv-单日闭合)。 | 已检查 | 覆盖原公告和登记交叉验证。 |
| SRC-TENSORRT-LLM | NeMo 线索触发 [0.12.0 GitHub](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v0.12.0)与 [PyPI](https://pypi.org/pypi/tensorrt-llm/0.12.0/json)；两处发布均为 08-29。 | 已检查 | 未把后续兼容描述算作本日 release。 |
| 表外：[NVIDIA NeMo Aligner](https://github.com/NVIDIA/NeMo-Aligner/releases) | 核 v0.4.0 的 GitHub、wheel、当日 main 和后出的 24.09 组件清单。 | 受阻 | 09-08 回顾线索无可核的具体版本及当期发布原件。 |

查阅[完整来源和版本边界](../_sources/daily-20240909/DISCOVERY.md)。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [CogVideoX 转换与帧插值兼容性](https://github.com/zai-org/CogVideo/pull/253#event-14172993622) | 2024-09-08 | SAT→Diffusers 新增显式的结构、VAE、调度和输出精度契约，并分开记录同日公开的 RIFE 补边修正。2 + 2 + 2 = 6 | 深入完成 | 仅报告 采用精确版本的转换与帧预处理边界。 |

## 4. 证据与知识整合

### [CogVideoX 转换与帧插值兼容性](https://github.com/zai-org/CogVideo/pull/253#event-14172993622)

**已合并的转换器。** #253 在北京时间 09-08 合入 main。其[精确补丁](https://github.com/zai-org/CogVideo/commit/203f56c580a00619c20d67bb432a4a986b12d6f6.patch)把 Transformer 层数、attention heads、是否用 RoPE、VAE scaling 以及 scheduler 的 SNR shift 变成参数。固定的 timestep spacing 从 linspace 改为 trailing。Tokenizer 和 text encoder 再由可配置名字改为同一个 T5 标识。由此，转换后能否得到可运行且行为正确的模型，既取决于张量键与形状，也取决于配置分支和采样口径。

旧脚本的 FP16 开关默认启用。新脚本明确拒绝同时选择 FP16 与 BF16，两者都没选时以 FP32 建立转换的 Transformer 与 VAE，再 strict 装载张量。保存前仅当选择了对应低精度才对整个 pipeline 执行相应的 dtype 转换，不以 checkpoint 原始 dtype 自动决定结果。以上是[固定代码](https://github.com/zai-org/CogVideo/blob/98466e674c873867967ad7fcb4e27242aea8e5c6/tools/convert_weight_sat2hf.py#L208-L289)的分支结论。没有转换或推理实跑、逐张量或生成结果回归、GPU 及端到端时延对照。交付方仍须同时核对配置与实际序列化产物。通用约束由 [TRAIN-CHECKPOINT](../../../../books/part-04-training-system/35-checkpoint.md) 的构造状态、dtype/shape 及配置兼容段承载，这里仅报告具体版本。

**当日公开的补边提案。** [#254 原公开时点](https://github.com/zai-org/CogVideo/pull/254#issue-2512281774)和当日 [202484e](https://github.com/zai-org/CogVideo/commit/202484e77f5b3b271484fd6dafc7ee0952ac29c4.patch)表明，旧补边把宽度补量送入了上边，新 tuple 把宽、高补量放到右、下。输入为 NCHW，按 [PyTorch 2.4 pad 口径](https://docs.pytorch.org/docs/2.4/generated/torch.nn.functional.pad.html)，只要宽需要补边，两个表达式的结果尺寸就不同。与之同日的 README 提到颜色异常的精度归因，这只是诊断记录。BGR→RGB 补丁、删除该诊断和 main 合并都发生在 09-09。没有证据将颜色问题归为 dtype 或证明当日已有集成修复。

**代表性排除。** TensorRT-LLM 0.12 的正式发布与包登记都是 08-29，NeMo Aligner v0.4.0 的 wheel 和 GitHub 事件均为北京时间 09-24。暂不可定位回顾中提到的 09-08 具体事件。Qwen2-VL 的 README/链接维护实际是次日。日期角色、边界与其余各源见[定点筛选](../_sources/daily-20240909/DISCOVERY.md#定点版本边界)。

## 5. 缺口与下一步

**本窗终态保留项。** 下列材料不用于正面证据、Books 或无遗漏断言。

- Google Research、Meta FAIR、智谱、百度文心、MiniMax 缺可复查的 09-08 日级历史目录。Seed 论文和 Blog 返回数组与总数不一致。各条当前只采用实际可见阶段和确定性原件。取得同期原作者可解析日档、带日期的同身份声明或精确发布工件后，定点重开 §2 对应行。
- NeMo Aligner 09-08 只在事后回顾出现未具名 release 线索。已经核过 GitHub 和 PyPI 的公开版本日、主分支和期号组件表。取得该版本或镜像的名称及当日公开 release、tag 公告或 registry 记录时，重开该事件。
- 混元全源与同身份、已停 Google/OpenReview 身份继续维持原停止条件。需用户明确恢复及同身份的可用原始材料。

窗外日期交接：09-09 arXiv Monday 榜与 CogVideoX #254 后两补丁、合入均归下一自然日。

## 6. 复核

复核者：`/root`（非报告作者）

结论：通过

核对两件 CogVideoX 工件及其 GitHub 事件时间。打开转换器补丁的构造、strict 加载、T5 固定标识、scheduler 和保存分支，核对 RIFE 两种 pad tuple 对 NCHW 的尺寸影响。次日颜色补丁和合入保留各自归属。检查四个原榜快照哈希、相邻榜及 DataCite 注册范围，并分层抽检 Qwen 日期、Seed 停止页、NeMo 双发布、TensorRT-LLM 和历史目录缺口。两件证据只支撑具体实现和兼容边界，Books 无改动。V3 单报校验、Markdown 内链和工作区/暂存区 whitespace 检查通过。
