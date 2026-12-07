# 2024-09-21 Daily 原始证据

[报告正本](../../21/README.md)，只检查北京时间 2024-09-20。

## 原榜与日期

[官方 arXiv 早窗回放](https://web.archive.org/web/20240920001850id_/https://arxiv.org/list/cs/new)页面仍是 Thursday 19 September（377/51/230）。随后 [03:21:17Z](https://web.archive.org/web/20240920032117id_/https://arxiv.org/list/cs/new)与 [15:32:42Z](https://web.archive.org/web/20240920153242id_/https://arxiv.org/list/cs/new)完整目标榜为 Friday 20 September，317 New、61 Cross、243 Replacement。两体 1,844,915 bytes，SHA-256 `c196218402fbdebd8a4db86266ba8af320b390f80e01be05d04cb32d7747b862`。[DataCite 同窗](https://api.datacite.org/dois?client-id=arxiv.content&query=registered%3A%5B2024-09-19T16%3A00%3A00Z+TO+2024-09-20T16%3A00%3A00Z%7D&page%5Bsize%5D=12&sort=name)实返回 total=515，范围含 CS 以外。直接榜面给公告身份，登记只作边界辅助。

按训练、推理、数据、优化、多模态生成、普通 VLA、检索、模型评价与防御边界，从原榜限定分类列 117 New、10 Cross、75 Replacement 宽标题线索。进一步按完整题摘要和具名撤回/前史选证据，再做原版比较。跨分类一身份不重复。没有把 621 条宽榜都列作逐项待办。

## 代表性取件与正负校准

- [DeepMind Michelangelo 页面](https://deepmind.google/research/publications/117639/)原 `datePublished=2024-09-19T00:00:00Z`，页面只有摘要并指同一个 arXiv v1；尚无前日同期完整技术正文。采用本日原榜 New #192 的 exact 正文证据，不给前日索引增加机制评分。
- [Mastering Chess with a Transformer Model](https://arxiv.org/html/2409.12272v1)的 64 格输入、合法走法掩码和 query/key 起点终点读出确属 §§3–4 的工程差额。结果依棋规、引擎标注与专项棋局，未给可复用语言/模型系统机制的受控证据。首批准入校准后不纳为候选。


## 机构事件与具名停止点

- 历史公开切片用 OpenAI RSS 与日志、Anthropic 原档、DeepMind p4／博客 p9、Meta p9/p10 与 9 月工程档确认可见边界，均不以现行 Research 首屏证明全部历史内容。[Anthropic 本窗较早回放](https://web.archive.org/web/20240919181905id_/https://www.anthropic.com/news)是本次 CDX 目标带唯一 200 给定快照。Google 与 FAIR 的既有验证身份不重新访问。
- [Qwen #934](https://github.com/QwenLM/Qwen3/pull/934) 的页面 `createdTime=07:09:21Z`、`mergedTime=07:09:32Z`，经 exact 变更读到上线模型示例、工具消息解析例子和服务模型 ID，未因此推出协议、模型或生产执行变化。Qwen2-VL 的 [46b5a0e](https://github.com/QwenLM/Qwen3-VL/commit/46b5a0e0031a345596fe75bce34f11dbf877b6cc.patch)只把示例请求的文本模型 ID 改回视觉模型 ID。地址当前重定向到新仓命名，但比较固定 SHA。
- [CogVideo #317](https://github.com/zai-org/CogVideo/pull/317#event-14334630527) 原 GitHub UI 的精确 `createdTime/mergedTime` 按 UTC 保存，补丁中的 DeepSpeed 选择和文本 encoder 分支是真正技术差额。稍晚 [1f6d903](https://github.com/zai-org/CogVideo/commit/1f6d9032cc0818533ff9d0cda0f2e5fd751fa45e.patch) 当前只能看到 commit 时间和运行样脚本，已知时间证据不足推独立公开日期。API 速率限制后改同方公开 HTML 事件；不使用消息文本顺序来断定普遍首发。
- Seed 本次英文请求按页面逐段读实际正文串。页标 0/20/40/60 的论文仅返回分页与 52 总数；博客仅首 2 条，同一目录在不同返回中列 43／31。具名 Seed-Music 作者项目已属 09-17 原稿／相邻项目工件，缺项不写零覆盖。ERNIE 的现行技术博客、V1.5 官方段和 MiniMax 中英文旧新闻无法提供完整目标日册，精确缺件将在正本 §5 隔离。


## 精确相邻版检查

- R392 MM-SHAP v2/v3 只改两段与说明，已有同任务的两类分量。R402 Self-Controlled Memory v2/v3 的 94 段相同。R429 MAC-SQL v4/v5 的 105 段相同。R446 CGEC v1/v2 仍用同语法纠错和 NaCGEC/NLPCC 主表，改叙述与附录说明，暂无可隔离的新模型行为。
- R499 EXTRACT v2 已同步上一实际技术差额；v3 只是已报告模拟段视图的文字变化，无新训练、真实对象控制或安全证明。R515 LaMamba v2/v3 91 段多数逐字相同，核心 Mamba/局部 attention 未重新评估。
- R548 MMEvol 主体保旧方法，v2→v3 的正文 99 段只有前部措辞，未复算同族训练。R569 多 Agent 合作 v1→v2 63 段完全相同。R573 LOLA v2→v3 只补受测模型描述。R583 UI 元素排列 v1→v2 121 段实质不变，并已按前日 v1 的评测人口处理。R611 音频编码器语义诊断 v1→v2 108 段完全相同。
- R568 Jina Embeddings v2→v3 的 Table 2 明写原有按任务的 LoRA 映射；旧 v2 方法已逐项命名同样任务和 adapter。随后表序前移一位，MRL/检索非对称的训练、对照和统计需沿原家族，不拿新版排版重复认作新能力。

## 定点校正与排除

- Anthropic [同期正式新闻回放](https://web.archive.org/web/20240923001116id_/https://www.anthropic.com/news)的根页面原文 gz 32,250 B，SHA-256 `a07cf17cefd8a2485ba6105602a6bc4e6089e389f08de1a5fce4df5d62e83b2a`，还原后 Contextual Retrieval 卡给 `publishedOn=2024-09-19T19:21:00.000Z`。早窗已公开 [PR #92](https://github.com/anthropics/claude-cookbooks/pull/92) 的双索引方法不重列，窗内合并 18:42:43Z 与公开技术文 19:21Z 分角色。更晚的迁移页午夜字段由同期原站精确值校正。
- R476 [精确 PDF v1](https://arxiv.org/pdf/2404.18982v1) 与 [v2](https://arxiv.org/pdf/2404.18982v2)在 HTML 404 后分别恢复 5,210,844 和 7,507,849 bytes，经 PDFKit 逐版读主论述。例子及概念性批评扩充，未新增可隔离的任务人口、固定模型/基线与评价结果。不从临时的生成例断言模型归纳机制。R477 [v1](https://arxiv.org/html/2405.05175v1) 与 [v2](https://arxiv.org/html/2405.05175v2) 比较防守和评估节，v2 附录 A.5 的标签一致性属于新增，旧防守和旧主结果不重记。按范围仅采用聚合评估。
- 普通排除抽检 N24 的纯信号应用、N28 学科应用、N90/91 行业定位，N301 的独立景观重建仅题材相邻；针对专项棋类实际查看方法与任务边界。宽题名不是后续全文待办，正式保留的论文和修订使用对应 exact 版本。

- [Diffusers #9482](https://github.com/huggingface/diffusers/pull/9482) GitHub 页面 `createdTime=2024-09-20T06:53:15Z`，早期时间线先列 `8cba16a0a781541743d67f4c4600e0d7f363758a`，后有同一早窗 06:59:04Z 的文档机器人记录。其保存的 I2V 草稿区分后续 09-21 提交和 10-15T20:37:07Z 合并。不把支线时序当全部功能上线。
