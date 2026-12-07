# Daily Research — 2024-10-28

**规范：** V3
**窗口：** 2024-10-27 ～ 2024-10-27
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T02:01:41+08:00

## 1. 结论

- GLM-4-Voice #32 在本窗首次公开可核的 contributor 提案中，用 `BitsAndBytesConfig` 把示例服务的装载固定为 NF4 4-bit、BF16 计算及 GPU 0。PR 标题提到 8-bit，代码未提供这一分支。提案改变了已有的设备放置，并未在本窗取得维护者支持或运行证据。本报保留这个装载约束的具体案例，不改 Books。
- arXiv 本窗仍展示 Friday 25 October 原榜。192 个同期归档索引记录只有同一指纹，实际回放确认该日期；按北京窗口查的 DOI 注册返回 0。OAI 命中系早期论文的元数据日期，不列为本窗版本事件。固定来源按所列边界处理，外部缺口见 §5。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/)、[原 RSS](https://openai.com/news/rss.xml) 与 [API Changelog](https://developers.openai.com/api/docs/changelog)，可读 10 月条目、API 10-17→10-30 | 已检查 | 历史范围限 RSS、API 日志和可读研究目录 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)、[News](https://www.anthropic.com/news)、[API 日期日志](https://docs.anthropic.com/en/release-notes/api)，定点保 10-24 Analysis tool 已属前窗 | 已检查 | 新闻和研究当前首页的旧日期不完整，API 阴性限其原日志 |
| SRC-GOOGLE-AI | [DeepMind Publications 第 3 页](https://deepmind.google/research/publications/page/3/)／[4 页](https://deepmind.google/research/publications/page/4/)、[Blog 第 8 页](https://deepmind.google/blog/page/8/)／[9 页](https://deepmind.google/blog/page/9/)、[Google Research 2024](https://research.google/pubs/?category=2024)；[Vertex](https://cloud.google.com/vertex-ai/generative-ai/docs/release-notes) 10-22→10-28、[Gemini](https://ai.google.dev/gemini-api/docs/changelog) 10-03→10-31 | 已检查 | 10-28 Vertex 是定点窗外交接。公司现有研究档以实际页面段为限 |
| SRC-META-AI | [FAIR Research](https://ai.meta.com/research/)、[FAIR Blog 第 10 页](https://ai.meta.com/blog/?page=10)／[11 页](https://ai.meta.com/blog/?page=11)及 [Engineering 10 月](https://engineering.fb.com/2024/10/)，定点核旧 Llama 3.2 量化属前窗 | 已检查 | 沿原门禁停止两个前窗权重历史请求，本窗未涉及新门禁权重 |
| SRC-QWEN | [技术目录第 5 页](https://qwenlm.github.io/page/5/)与[第 6 页](https://qwenlm.github.io/page/6/)，第 5 页日期 09-19→11-12 相邻 | 已检查 | 限官方列出的历史技术资料 |
| SRC-DEEPSEEK | [Research](https://www.deepseek.com/)、[API 日志](https://api-docs.deepseek.com/updates/) 09-05→12-10 | 已检查 | 当前门户与历史 API 分责，不从无条目推断全站阴性 |
| SRC-MOONSHOT | [平台博客](https://platform.kimi.com/blog)、[Changelog](https://platform.kimi.com/blog/posts/changelog) 09-30→11-04、[作者项目](https://github.com/MoonshotAI) | 已检查 | 限上述可读历史段和项目索引 |
| SRC-TENCENT-HUNYUAN | 用户已决定停止整源，本次未访问 | 受阻 | 保留在 §5，仅在明确重开时核同一日期 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)、[News 第 3 页](https://www.zhipuai.cn/zh/news?page=3)、[官方发布](https://docs.z.ai/release-notes/new-released)、[GLM-4 main](https://github.com/zai-org/GLM-4/commits/main/?since=2024-10-26&until=2024-10-28)、[CogVideo main](https://github.com/zai-org/CogVideo/commits/main/?since=2024-10-26&until=2024-10-28)、[GLM-4-Voice main](https://github.com/zai-org/GLM-4-Voice/commits/main/?since=2024-10-26&until=2024-10-28)和 [PR 时段](https://github.com/zai-org/GLM-4-Voice/pulls?q=is%3Apr+updated%3A2024-10-26..2024-10-28) | 已检查 | 当前窗内一项具体提案。关闭、合入、撤销及替代工件按各事件性质隔离 |
| SRC-BYTEDANCE-SEED | [Research](https://seed.bytedance.com/en/research)、[Papers](https://seed.bytedance.com/en/public_papers)、[GitHub](https://github.com/ByteDance-Seed)，及官方 API 2024 type 1/2 的 0、20、40 页 | 受阻 | 两类返回总数 52、43，末页 `has_more=false`，但原默认语言只取回两个窗外对象；US 切片补回论文 47、博文 2。AutoKaggle 标的是提交日，具名日期差额见 §5 |
| SRC-BAIDU-ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/)、[sitemap](https://ernie.baidu.com/sitemap-0.xml)、[仓库发布](https://github.com/PaddlePaddle/ERNIE/releases)、[develop 精确范围](https://github.com/PaddlePaddle/ERNIE/commits/develop/?since=2024-10-26&until=2024-10-28) | 受阻 | develop 定点无提交，现存旧日期档未给出夹住本窗的技术目录，详 §5 |
| SRC-XIAOMI-MIMO | [项目](https://mimo.xiaomi.com/)与[作者仓](https://github.com/XiaomiMiMo/MiMo)确认所跟踪 MiMo 研究系列始于 2025 | 不适用 | 本窗早于登记的研究系列 |
| SRC-MINIMAX | [英文技术目录](https://www.minimax.io/blog)、[中文目录](https://www.minimaxi.com/blog)、[作者 GitHub](https://github.com/MiniMax-AI)、[Agent 博客](https://agent.minimax.io/docs/techblog)及双语新闻第 9、10 页 | 受阻 | 新闻页壳之外，直读双语数据页 8–10 各 6/5/0，只有历史末端可查，详 §5 |
| SRC-ARXIV | [本窗官方 `cs/new` 原回放](https://web.archive.org/web/20241027060712id_/https://arxiv.org/list/cs/new)实际表头 Friday 25 October，411 New／52 Cross／279 Replacement 属前期；192 条同指纹，[公告时刻表](https://info.arxiv.org/help/availability.html)和 DOI 辅证 | 已检查 | 两个边缘回放的 TLS 未返回，成功原页和同时段完整目录仍足以辨别周末公告边界 |

[原始来源和日期记录](../_sources/daily-20241028/SOURCE_NOTES.md)

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [GLM-4-Voice #32：加载量化参数时维持放置契约](https://github.com/zai-org/GLM-4-Voice/pull/32) | 2024-10-27 | 提案实际把模型类型和设备写成固定选择，提供会改变原有放置语义的实物反例。2 + 2 + 1 = 5 | 标准完成 | 仅报告 · 一次公开的装载兼容提案及设备反例 |

## 4. 证据与知识整合

### [GLM-4-Voice #32：加载量化参数时维持放置契约](https://github.com/zai-org/GLM-4-Voice/pull/32)

[公开打开事件](https://data.gharchive.org/2024-10-27-11.json.gz) `43242359017` 绑定 10-27T11:23:05Z 当时原 [b5530ee patch](https://github.com/zai-org/GLM-4-Voice/commit/b5530eeb57d03861aefbf0f66c490bc120816496.patch)。`model_server.py` 原来按传入设备加载并放置模型。提案使用 NF4 + double quant、BF16 计算，将 `quantization_config` 送入加载器并硬编码 GPU 0。`requirements.txt` 增加 bitsandbytes 和 accelerate 等依赖。虽然标题写 4-bit/8-bit，构建参数只有 4-bit，没有条件分支。评估应分别看可载入性、设备选择、语音模型实际任务与内存，没有由提案给的数字。Ch49 现有低位路径与后端验收框架已足以定位，具体分支只报告。下一日该 patch 合入后被撤销，另一个有条件的实现必须按自身证据归日。

## 5. 缺口与下一步

### 本窗终态保留项

- 腾讯混元全源仍依用户停止。待用户明确重开，同一日期定点恢复。
- Seed 2024 补检后仍有 52 条论文声明与 47 条可见正文之差。AutoKaggle 当时的可公开独立作者正文未恢复。文心现存博客、可读仓库日期段不能证明早期技术档完整。MiniMax 双语数据页的两个末端落在 10-23 和次年 02-09，完整日档仍缺。可验证的同期原目录/原产品技术材料到达后按对应来源定点重开。三项均不支持本窗阳性、Books 或无遗漏判断。
- arXiv 边缘快照发生 TLS 读取失败，成功等角色同窗原页加目录及公告计划已经闭合来源日界。各 OAI 元数据行不作为本窗原版正文或修订。前窗权重的门禁与未授权论坛的已停身份未在本窗重开。

### 窗外交接

- [Seed AutoKaggle 目录](https://seed.bytedance.com/en/public_papers/autokaggle-a-multi-agent-framework-for-autonomous-data-science-competitions)写 10-27，对应 [arXiv v1](https://arxiv.org/abs/2410.20424v1) 当天的提交。arXiv 首登记为 10-29T03:14:17Z，独立的榜单角色按 10-29 审，不以现行聚合页回推。
- [Vertex 10-28 官方发布](https://cloud.google.com/vertex-ai/generative-ai/docs/release-notes#October_28_2024)列 Whisper large-v3/large-v3-turbo Model Garden 渠道与现有 LoRA 训练 notebook 的独立变化，须按实际发布日期和渠道给后窗。
- GLM-4-Voice #32 10-28 UTC 合入及 [e4fb10a 撤销](https://github.com/zai-org/GLM-4-Voice/commit/e4fb10a6fb053b2da73ec04a4902bb081598aa74.patch)另作生命周期证据，后续 CLI `053118d` 的对象时间是北京时间 10-29 00:00:27，实际首次公开另核。CogVideo #432 的 10-28 合入只变 README，原提案 10-18 UTC。本窗不重复计。

## 6. 复核

复核者：/root（非作者）
结论：通过

核实 14 个到期来源的实际切片和停止位置；复算 192 条同指纹、实际可读 Friday 原榜与本窗 DataCite 0，区分 OAI 的 36 条旧元数据。对读完整 GitHub 公共事件、精确原补丁与晚合入，确认唯一候选的强制 NF4 和设备绑定，Books 已有框架足以承载。按日榜外的工程说明、渠道和历史日期分层抽查普通关闭，核 #33、#432、待界定的 Vertex、Seed 标注与明示受限来源。Seed／MiniMax 的只读补检保可见目录及缺口，不作全量附件复审。V3、内部链接和 Git 空白校验通过。
