# 2024-09-27 Daily 原始覆盖

仅北京时间 2024-09-26，UTC [2024-09-25T16:00Z, 2024-09-26T16:00Z)。[日报](../../27/README.md)。

[窗内早段 01:05:06Z](https://web.archive.org/web/20240926010506id_/https://arxiv.org/list/cs/new)仍为 Wednesday 榜；[08:55:37Z](https://web.archive.org/web/20240926085537id_/https://arxiv.org/list/cs/new)和 [14:56:42Z](https://web.archive.org/web/20240926145642id_/https://arxiv.org/list/cs/new)实际返回 Thursday, 26 September，395 New、68 Cross、230 Replacement，均 2,047,384 B，SHA-256 `4b19150e7821976c6ff6373368473742f7acbf110b730906b492e449ac9d2803`。按主要计算分类和题名初选 144 New、19 Cross、80 Replacement，随后查看题摘、实质证据和版本差分，宽榜不逐项深读。

[DataCite 当窗](https://api.datacite.org/dois?client-id=arxiv.content&query=registered%3A%5B2024-09-25T16%3A00%3A00Z+TO+2024-09-26T16%3A00%3A00Z%7D&page%5Bsize%5D=1000&sort=name)实际 total 1591，按页读取，登记日期不自动替公开日。

[Meta #150](https://github.com/meta-llama/llama-models/pull/150)原页面 createdTime 09-25T17:28:13Z、mergedTime 17:29:42Z，页面另有 17:29:55Z 时间事件。技术稿和正式发布以北京时间 09-26 核，[合作方 HF 说明](https://huggingface.co/blog/llama32)日期字段是午夜，不能提前抢权重首发。固定作者 `1156e8676f57de65e085abde5b5e6bf79857ae6f` 的对应模型卡确认 1B/3B、11B/90B、输入输出与上下文。两份 HF raw README 当前需授权，由公开作者 Git 精确卡支持，未请求模型权重。

[AlphaChip 作者说明](https://deepmind.google/blog/how-alphachip-transformed-computer-chip-design/)与 [Nature Addendum](https://www.nature.com/articles/s41586-024-08032-5)的正式出版日期都是 09-26，后者已登录受限，只读可见日期与导语，公开 checkpoint 和自家测量以作者原页核证。

Seed 2024 查询 type 1/2 各 offset 0、20、40。可读论文前页无数据，三页只回分页外壳；博客只有首段 2 条，其余壳。旧主题身份未重复探测访问停止。

## 实际终止与近版差分

- DataCite 两页各 1000 和 591，去重后仍 1591，与 CS 原公告范围不同。记录 BJT 半开区间内登记只作补检；官方原榜 693 个版位全部读取标题/身份并在主线题材下读题摘，不从全域命中扩全库任务。
- 精确相邻比：R473 FastServe v2→v3、R485 评委偏见 v2→v3、R622 JourneyBench v2→v3、R628 DilateQuant v1→v2、R640 Looped Transformers v1→v2、R650 CJEval v1→v2 的提取正文无新段落或训练对照。R639 Block-Attention v2 增训练超参数说明，核心 mask、同题与基线未变；R625 WebQuest 调整刊式、图标题与正文表述，核心轨迹/评估对象和主要实验此前已见；R515 两塔补语境与引用，主体机理和反侧不重记。R529 加 DeepSeek 的相关模型说明，模型/训练人口与实测表未证实新增。R504 Neuron-Level Attribution v4 的 Figs.4–7 重画原 Table 4/6，Fig.8 来自旧 Fig.4，Table 5 的实测与干预已有，仅修标题拼写和展示。R577 RagVL v2 的精确前后对照支持小模型、耗时成本及召回差额，保留。
- 范围抽检：N13 天气、N29 医疗、N54 金融域、N103 放射、N113 癌症域仅原榜身份层，不能据应用宣传适配主线。N46/N174 属综述。N222 的操作性攻击风险只保列表身份。N7 HyperAgent 的良性程序任务对读 exact v1 §§4–6 和 Table 4：报告用已知队列加四类职责，Full/Lite 同时改变底模、成本与执行条件，没有隔离这项工作流组合的实际贡献，未晋升为候选。普通排除用可确认的主题与证据区分保有边界。
- [Cog #362](https://github.com/zai-org/CogVideo/pull/362) 同日 public/merge；[#364](https://github.com/zai-org/CogVideo/pull/364)、[#365](https://github.com/zai-org/CogVideo/pull/365) 原在 09-26T06:15:27Z、14:07:44Z 提出，合并次日，精准补丁分别修改使用样例/依赖；不要把晚合入的文档署作新的协议。#358 首开 09-25，10 月才合入，不属此日。
- OpenAI 原 RSS 标 [Omni Moderation](https://openai.com/index/upgrading-the-moderation-api-with-our-new-multimodal-moderation-model/) 日期 09-26 10:00 GMT。同期 [官方论坛](https://community.openai.com/t/upgrading-the-moderation-api-with-a-new-multimodal-moderation-model/958187.json) 首段真实写入时间 09-26T23:41:12.617Z，CDX 可核首个产品页完整快照为 09-27T17:41:43Z。所核晚侧并不代表首次时点。未取得窗内官方原件证明 GMT 时刻，保 §5 精确重开条件。新闻内容及输出案例均不构成额外能力或在役覆盖。
