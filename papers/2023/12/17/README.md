# Daily Research — 2023-12-17

**规范：** V3
**窗口：** 2023-12-16 ～ 2023-12-16
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-09T22:25:49+08:00

## 1. 结论

实取的 arXiv 常规公告没有本窗新批，早晚均为 12-15 的旧榜。架外的一项新增成立：A100 单卡挑战赛会场报告披露了基座质量与训练成本的联合筛选，以及超 24 小时却未在所测任务带来明显收益的数据变体。一项候选已完成标准作者审阅；不授跨模型或 LoRA 的因果结论，未写 Books。其他具名会议和机构缺口按 §5 隔离。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 RSS](https://openai.com/news/rss.xml) 1,450 项换算至 BJT，窗内没有记录、邻条为 12-14；[Research 近档](https://web.archive.org/web/20231217114420id_/https://openai.com/research)作者初抓 TLS 失败，非作者重试 HTTP 200、50,436 B，但未见可解析研究标题/正文链接 | 受阻 | 需要同期可枚举 Research/News 载荷，RSS 未枚举的范围不写零 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)查看现行分页；同期 12-15～18 exact CDX 返回空；[12-07 原文](https://www.anthropic.com/news/evaluating-and-mitigating-discrimination-in-language-model-decisions)窗外 | 受阻 | 同期可枚举目录或具名早期原件 |
| SRC-GOOGLE-AI | [DeepMind P7](https://deepmind.google/research/publications/page/7/) 12-15 夹至 19 无当日标签；[12 月 Blog](https://research.google/blog/2023/12/) 定日条目，无本窗具名原稿 | 受阻 | [一般论文库](https://research.google/pubs/)同期不提供已确认的逐日清单；12-18 CDX 快照 TLS 失败 |
| SRC-META-AI | [官方博客 p8](https://ai.meta.com/blog/?page=8)可定位 [2023-12-07 Purple Llama 原发布](https://ai.meta.com/blog/purple-llama-open-trust-safety-generative-ai)，在窗外；[研究入口](https://ai.meta.com/research/)现行精选，12-15～18 exact CDX 超时 | 受阻 | FAIR 同期论文与技术博客日期切片；博客对照不代替全日档案 |
| SRC-QWEN | [旧站末段 p9](https://qwenlm.github.io/page/9/)从 2024-01-23 跨到 2022-11-14 附近，可见条目无本窗记录；[Qwen](https://github.com/QwenLM/Qwen)与[Qwen-VL](https://github.com/QwenLM/Qwen-VL)默认分支覆盖本窗的查询实返空 | 已检查 | 仅所见旧站和主分支，不外推其他渠道 |
| SRC-DEEPSEEK | [官方站](https://www.deepseek.com/)和 [DeepSeek LLM](https://github.com/deepseek-ai/DeepSeek-LLM)仓，本窗默认分支实返空 | 受阻 | 当时研究目录或可定日的具名正文 |
| SRC-MOONSHOT | [官网历程](https://www.moonshot.cn/)确认组织 2023 年已成立，[平台博客](https://platform.kimi.com/blog)现行页、同期 CDX 超时 | 受阻 | 2023-12 技术目录或同日官方发布，不判不适用 |
| SRC-TENCENT-HUNYUAN | 用户暂停，未访问 | 受阻 | 仅获授权才恢复 |
| SRC-ZAI | 两个默认分支按 API 返回 UTC 时间裁到本窗：CogVLM 6 条（VQA 接入、README、模板、合入），ChatGLM3 0；[25c2f1e](https://github.com/zai-org/CogVLM/commit/25c2f1e)与 [HF 工件](https://huggingface.co/zai-org/cogagent-vqa-hf/commit/a2c2a1ed81cfb511db0f56b12c9d76a484fe63dd)见文本/产物绑定，不重计 12-15 论文 | 受阻 | [Research](https://www.zhipuai.cn/zh/research)其余同期论文目录不可枚举 |
| SRC-BYTEDANCE-SEED | [2023 年目录 API](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&count=20&page_token=0&order_desc=true) US/CN × 论文/博客各限 offset 0/20；US 论文声明 12、实得 11，最新可见 Vista-LLaMA 12-12 BJT、次项 PixelLM 12-04；其余空 | 受阻 | 1 个未返回实体或同期博客/外部直接原件，不能用空目录填零 |
| SRC-BAIDU-ERNIE | [千帆 2023 年 12 月变更表](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2023%E5%B9%B412%E6%9C%88) 12-15 介绍视频直接接 12-20 计费/SDK，无本窗条目；[ERNIE Blog](https://ernie.baidu.com/blog/zh/)同期 CDX 超时，[官方仓](https://github.com/PaddlePaddle/ERNIE)默认主线实返空 | 受阻 | 千帆可枚举段已处理；仍缺技术博客同期档或明确日期候选 |
| SRC-XIAOMI-MIMO | [发行人披露](https://ir.mi.com/static-files/29a59068-f19f-4199-9114-4450211c9461#page=11)首发 MiMo 开源在 2025-04 | 不适用 | 只限 MiMo 项目 |
| SRC-MINIMAX | [官方 Blog](https://www.minimax.io/blog)与[中文](https://www.minimaxi.com/blog)现行条目，CDX 重放入口 TLS 失败；备案不是技术正文 | 受阻 | 早期 MiniMax 技术正文及发布日期 |
| SRC-ARXIV | [早档](https://web.archive.org/web/20231216050321id_/https://arxiv.org/list/cs/new)和[右缘](https://web.archive.org/web/20231216154821id_/https://arxiv.org/list/cs/new)均为 Fri 15 Dec，403/52/253 到第 708 项。按当期日程与 DataCite 阳性/本窗 UTC 零登记交叉核对。只核覆盖边界不重审旧榜 | 已检查 | 非例行事件须有具名同期公告才重开，不对架外发布断言 |
| SRC-OPENREVIEW | [NeurIPS 定点场次](../_sources/daily-20231217/DISCOVERY.md#复核后精确切分会议场次)：12-15 10:00 CT 后的 FMDM 与 LLM Efficiency Challenge；12-16 CT 10:00 前的 SSL、FL@FM、Robot Learning 与 ML for Systems。实得 A100 幻灯、4090 回放及旧稿，核两轨现场新增 | 受阻 | 开放场次时标和实取已知材料已处理；无法枚举部分 workshop 现场首次公开的原始记录，不用会议日代稿件首发 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Percent-BFD：NeurIPS 单卡微调报告（A100 赛道）](https://neurips.cc/media/neurips-2023/Slides/83962.pdf) | 2023-12-16 | 单卡墙钟约束下，联合筛选基座的任务表现和每样本耗时，再淘汰超预算而无已测收益的数据变体；2 + 1 + 2 = 5 | 标准完成 | 仅报告：固定比赛配额与有限候选对照，不改变既有 SFT 学习或优化机制 |

## 4. 证据与知识整合

### [Percent-BFD：NeurIPS 单卡微调报告（A100 赛道）](https://neurips.cc/media/neurips-2023/Slides/83962.pdf)

[NeurIPS 赛程](https://neurips.cc/virtual/2023/competition/66594)对应 Ao Liu 的 presentation 83962（12-15 美西 12:15，对应北京时间 12-16 04:15，落入主办合作者的 New Orleans 赛程段）。同期演讲新增的是具体对照，不重计会前权重、仓库或后来论文。[赛制](https://llm-efficiency-challenge.github.io/challenge.html)为单 A100 40GB 或单 4090 分轨、24h、HELM 子集及保密任务；本文不把两个轨的分数混作硬件对照。

幻灯第 3–4 页按作者所述同一单 GPU、LoRA、每设备 batch 2、梯度累积 4，比较 Qwen-14B、Llama2-7B/13B、Llama-33B 的任务指标与平均每样本训练秒数；选择表现较优而不是最快的 Qwen-14B。第 5 页的数据变体 V2 在 Qwen-14B 上被团队估为需约 30 小时，且所测数学/摘要未观察到明显效果，超过竞赛 24 小时。这是本队工作点，不是严格的显著性检验；第 5–6 页同时修改了数据集组合和采样，不能把后续变化归给移除合成数据。第 8 页给最终 bf16、LoRA rank 8 配方，不把它补为全部试验的条件。样本长度分布、重复运行和不确定性未披露；并发/SLO 不适用。只保留 [Ch29](../../../../books/part-04-training-system/29-sft.md) 范围内的历史预算反例，不改书，不推胜出因素、可复制的绝对训练耗时或普适配方。

4090 轨只作代表排除：[83966 会场回放](https://neurips.cc/virtual/2023/83966)和[字幕](https://sl-subtitles.b-cdn.net/132685/subtitles.vtt) 03:10–04:22 给先测基座任务、再按表现选样，07:22–07:49 说明最佳验证点约 16 小时。[旧精确项目对象](https://raw.githubusercontent.com/Upaya07/NeurIPS-llm-efficiency-challenge/f37e2c42bedeec164e734975a75b33272b6c1dd3/README.md)已有反向选样、验证损失选点及按 global step 的训练/验证曲线，最低约 2k，后段略高而不是持续单调变差；旧对象的提交日不是公开日。会场已证的具体新增是把最优点与墙钟对应：16 小时是选中点，24 小时是预算，不是两种等价模型的配平训练对照。只保出处纠正，未见足以另入的新机制或对照，不用 2024 年报告倒填。智谱工件及会场边界见 [DISCOVERY](../_sources/daily-20231217/DISCOVERY.md)。

## 5. 缺口与下一步

- **本窗终态保留项**：按 §2 各来源给定的恢复条件，仅在取得可枚举的同期机构原载荷、Seed 缺实体的题名与日期，或特定 workshop 相对旧稿新增的可定日作者技术原件时，重开相应项。FL 隐私相关项仅接受安全的防御聚合评估，未采用攻击细节。以上不用于正面证据、不进入 Books、不支持无遗漏判断；混元仅显式恢复才查。

## 6. 复核

复核者：相邻日期作者（12-11～12-15，非本日报告作者）
结论：通过

[独立校准](../_sources/daily-20231217/CALIBRATION.md)复放两个窗内真实日榜及精确 UTC 登记窗，确认旧批 403/52/253，未重审 708 个旧栏目位；抽核机构覆盖的 OpenAI、Qwen、Seed、百度和智谱分支时钟/补丁。按 BJT 窗分别验 SSL、Robot Learning、FL@FM、ML for Systems、FMDM 和单卡竞赛的具名时段；会议抽核五份早稿（FedTPG、HePCo、FOCUS、UVD、MLAgentBench）及 ZeRO++ 的旧稿和窗外场次，并核隐私项仅限防御处置。不将抽核扩大为未枚举目录的全量验证。

[证据终查](../_sources/daily-20231217/EVIDENCE_RECHECK.md)覆盖全部正式候选（A100 一项）：恢复主办方原幻灯，重算公开日，复核对照、成本、归因限制及 `TRAIN-SFT` 仅报告判断。4090 实播回放及字幕并比对旧项目和曲线，只保留约 16 小时选点这个墙钟澄清，未重复入选。确认本日报无必要 Books 修改，未写书。V3 校验及本日报 Markdown 差异检查通过；§5 外部保留项不视作正面证据或覆盖通过。
