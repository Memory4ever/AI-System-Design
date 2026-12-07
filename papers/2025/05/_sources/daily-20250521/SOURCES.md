# 2025-05-21 Daily：来源与首公开证据

北京时间窗口 **2025-05-20**，UTC 半开区间 `[2025-05-19T16:00Z, 2025-05-20T16:00Z)`。检查 2026-11-23 12:36–12:59（+08:00，续核见报告）。本日从原始来源重建；旧 Weekly 未作入口，前后日期仅具名检查同家族，未重跑。

## arXiv 主题检索及停止位置

1. 官方 Export API 探针：`(cat:cs.CL) AND submittedDate:[202505161800 TO 202505191959]`，`max_results=2` 得 `Rate exceeded.`，主站 `/api/query` 重定向后超时。submitted slice 本身不证明公开日，此处不由失败推零命中。
2. DataCite DOI 发现辅助：`https://api.datacite.org/dois`，`client-id=arxiv.content`、`page[size]=250`，三个查询均带 `registered:[2025-05-20T00:00:00Z TO 2025-05-20T15:59:59Z]`。这是按工作日公告形成的发现切片，不把注册等同公开，更不以该索引排除延期、未登记、旧稿修订或已撤回材料。选择的是专题相关内容，并非整窗/全分类 abstract 队列。
   - CL/LG/AI：`(subjects.subject:"Computation and Language" OR subjects.subject:"Artificial Intelligence" OR subjects.subject:"Machine Learning") AND titles.title:("language model" OR transformer OR reinforcement OR decoding OR attention OR reasoning OR agent)`，158 个元数据提示，1/1 页。关注注意力/位置、权重更新、RL 样本与 rollout 成本、长度/推理预算、解码与 Agent 信息流。
   - CV/RO：`(subjects.subject:"Computer Vision and Pattern Recognition" OR subjects.subject:Robotics) AND titles.title:("world model" OR vision-language OR multimodal OR diffusion OR "video generation" OR "foundation model" OR "visual token")`，72 个提示，1/1 页。关注基础生成、可执行状态、VLA 与多模态表征/安全，非临床或一般视觉。
   - DC/AR/PL/OS/PF/IR/MA：`(subjects.subject:"Distributed, Parallel, and Cluster Computing" OR subjects.subject:"Hardware Architecture" OR subjects.subject:"Programming Languages" OR subjects.subject:"Operating Systems" OR subjects.subject:"Performance" OR subjects.subject:"Information Retrieval" OR subjects.subject:"Multiagent Systems") AND titles.title:(LLM OR inference OR "language model" OR transformer OR GPU OR accelerator OR kernel OR attention OR schedul* OR agent OR retrieval)`，42 个提示，1/1 页。关注 LLM 运行时内存、训练通信、阶段性服务、检索的延迟/质量条件、Agent 协作。三组有重叠，不能相加为唯一当窗数。
3. 官方月目录 `https://arxiv.org/list/cs.{CLASS}/2025-05?skip={SKIP}&show=2000` 补标题线索：限定 `2505.11520–2505.13455` 的公告批次近邻 ID 切片（不是精确日期证明），CL/CV 取 skip 0、2000，LG/AI 取 0、2000、4000（末页该 ID 切片为空）；DC/RO/AR/PL/OS/PF/IR/MA 取 skip 0（全部在一页）。仅用主题标题查漏（例如目录恢复 FreeKV、DreamGen、Pel 的具名线索），不将月目录数量当当日数。ID 切片会误纳旧提交、漏收非连续/延迟事件；具体拟入选或纠错逐条确证。
4. 单篇 `https://arxiv.org/abs/{id}v1` 确定精确版本和提交身份；当前 abs 页轻查 withdraw、comments、修订信号。作者页面只在有具名的前置正文、源码发布、重要版本提示时补查；可选代码未当作已核实现。正式结论只取精确 HTML 对应段落。
5. 报告只写被证据约束的贡献。相关但宽泛的元数据提示不是待执行的逐项清单；已经定点进入贡献判断的材料，处置按下表/正文，不按题名关键词作准入。

## arXiv 公开日期组合原字段

[当时适用的 arXiv 规则](https://github.com/arXiv/arxiv-docs/blob/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md) 与[现行说明](https://info.arxiv.org/help/availability.html)均说明美国东部 20:00 公告与公告前不提供最终 ID/DOI；[DataCite](https://support.datacite.org/docs/what-is-the-difference-between-the-created-and-registered-date-in-the-datacite-rest-api) 区分创建和登记。用 `curl -LsS https://api.datacite.org/dois/10.48550/arXiv.{id} | python3 scripts/arxiv_publication_date.py - --arxiv-id {id}` 逐条复算。登记方 `arxiv.content`、状态 `findable`，UTC，精确 DOI 对应 abs ID。下界为公告日程允许的最早时点，不是实际公开时刻；registered 为上界，不用 created 替代，也不证明全球最早正文。日期窗口不明者不得纳入结论。表含定点排除及前置事件需要比对的条目，不是候选清单。

| 精确原件 | DataCite Submitted v1 (UTC) | DataCite registered (UTC) | 最早可能公告 (UTC) | 界定公告日 (BJT) |
| --- | --- | --- | --- | --- |
| [2505.11528v1](https://arxiv.org/abs/2505.11528v1) | 2025-05-13T04:42:14Z | 2025-05-20T02:49:59.000Z | 2025-05-14T00:00:00Z | 跨日 |
| [2505.11556v1](https://arxiv.org/abs/2505.11556v1) | 2025-05-15T19:22:54Z | 2025-05-20T02:50:40.000Z | 2025-05-19T00:00:00Z | 跨日 |
| [2505.11574v1](https://arxiv.org/abs/2505.11574v1) | 2025-05-16T12:11:40Z | 2025-05-20T02:51:06.000Z | 2025-05-19T00:00:00Z | 跨日 |
| [2505.11594v1](https://arxiv.org/abs/2505.11594v1) | 2025-05-16T18:01:54Z | 2025-05-20T02:51:34.000Z | 2025-05-20T00:00:00Z | 2025-05-20 |
| [2505.11628v1](https://arxiv.org/abs/2505.11628v1) | 2025-05-16T18:45:59Z | 2025-05-20T02:52:24.000Z | 2025-05-20T00:00:00Z | 2025-05-20 |
| [2505.11642v1](https://arxiv.org/abs/2505.11642v1) | 2025-05-16T19:08:29Z | 2025-05-20T02:52:43.000Z | 2025-05-20T00:00:00Z | 2025-05-20 |
| [2505.11711v1](https://arxiv.org/abs/2505.11711v1) | 2025-05-16T21:42:28Z | 2025-05-20T02:54:21.000Z | 2025-05-20T00:00:00Z | 2025-05-20 |
| [2505.11788v1](https://arxiv.org/abs/2505.11788v1) | 2025-05-17T02:10:34Z | 2025-05-20T02:56:07.000Z | 2025-05-20T00:00:00Z | 2025-05-20 |
| [2505.11804v1](https://arxiv.org/abs/2505.11804v1) | 2025-05-17T03:16:49Z | 2025-05-20T02:56:29.000Z | 2025-05-20T00:00:00Z | 2025-05-20 |
| [2505.11821v1](https://arxiv.org/abs/2505.11821v1) | 2025-05-17T04:09:46Z | 2025-05-20T02:56:52.000Z | 2025-05-20T00:00:00Z | 2025-05-20 |
| [2505.11825v1](https://arxiv.org/abs/2505.11825v1) | 2025-05-17T04:17:48Z | 2025-05-20T02:56:57.000Z | 2025-05-20T00:00:00Z | 2025-05-20 |
| [2505.11827v1](https://arxiv.org/abs/2505.11827v1) | 2025-05-17T04:26:39Z | 2025-05-20T02:57:00.000Z | 2025-05-20T00:00:00Z | 2025-05-20 |
| [2505.11831v1](https://arxiv.org/abs/2505.11831v1) | 2025-05-17T04:34:48Z | 2025-05-20T02:57:06.000Z | 2025-05-20T00:00:00Z | 2025-05-20 |
| [2505.11892v1](https://arxiv.org/abs/2505.11892v1) | 2025-05-17T08:03:50Z | 2025-05-20T02:58:33.000Z | 2025-05-20T00:00:00Z | 2025-05-20 |
| [2505.11896v1](https://arxiv.org/abs/2505.11896v1) | 2025-05-17T08:27:00Z | 2025-05-20T02:58:39.000Z | 2025-05-20T00:00:00Z | 2025-05-20 |
| [2505.11916v1](https://arxiv.org/abs/2505.11916v1) | 2025-05-17T09:00:09Z | 2025-05-20T02:59:08.000Z | 2025-05-20T00:00:00Z | 2025-05-20 |
| [2505.11917v1](https://arxiv.org/abs/2505.11917v1) | 2025-05-17T09:00:43Z | 2025-05-20T02:59:09.000Z | 2025-05-20T00:00:00Z | 2025-05-20 |
| [2505.11926v1](https://arxiv.org/abs/2505.11926v1) | 2025-05-17T09:21:33Z | 2025-05-20T02:59:22.000Z | 2025-05-20T00:00:00Z | 2025-05-20 |
| [2505.11992v1](https://arxiv.org/abs/2505.11992v1) | 2025-05-17T13:05:13Z | 2025-05-20T03:01:02.000Z | 2025-05-20T00:00:00Z | 2025-05-20 |
| [2505.12044v1](https://arxiv.org/abs/2505.12044v1) | 2025-05-17T15:12:50Z | 2025-05-20T03:02:18.000Z | 2025-05-20T00:00:00Z | 2025-05-20 |
| [2505.12065v1](https://arxiv.org/abs/2505.12065v1) | 2025-05-17T16:07:01Z | 2025-05-20T03:02:48.000Z | 2025-05-20T00:00:00Z | 2025-05-20 |
| [2505.12242v1](https://arxiv.org/abs/2505.12242v1) | 2025-05-18T05:38:49Z | 2025-05-20T03:07:00.000Z | 2025-05-20T00:00:00Z | 2025-05-20 |
| [2505.12260v1](https://arxiv.org/abs/2505.12260v1) | 2025-05-18T06:51:21Z | 2025-05-20T03:07:26.000Z | 2025-05-20T00:00:00Z | 2025-05-20 |
| [2505.12284v1](https://arxiv.org/abs/2505.12284v1) | 2025-05-18T07:46:43Z | 2025-05-20T03:08:04.000Z | 2025-05-20T00:00:00Z | 2025-05-20 |
| [2505.12359v1](https://arxiv.org/abs/2505.12359v1) | 2025-05-18T10:44:45Z | 2025-05-20T03:09:57.000Z | 2025-05-20T00:00:00Z | 2025-05-20 |
| [2505.12366v1](https://arxiv.org/abs/2505.12366v1) | 2025-05-18T11:08:32Z | 2025-05-20T03:10:08.000Z | 2025-05-20T00:00:00Z | 2025-05-20 |
| [2505.12398v1](https://arxiv.org/abs/2505.12398v1) | 2025-05-18T12:51:55Z | 2025-05-20T03:10:55.000Z | 2025-05-20T00:00:00Z | 2025-05-20 |
| [2505.12457v1](https://arxiv.org/abs/2505.12457v1) | 2025-05-18T15:14:58Z | 2025-05-20T03:12:20.000Z | 2025-05-20T00:00:00Z | 2025-05-20 |
| [2505.12467v1](https://arxiv.org/abs/2505.12467v1) | 2025-05-18T15:46:14Z | 2025-05-20T03:12:33.000Z | 2025-05-20T00:00:00Z | 2025-05-20 |
| [2505.12489v1](https://arxiv.org/abs/2505.12489v1) | 2025-05-18T16:22:58Z | 2025-05-20T03:13:05.000Z | 2025-05-20T00:00:00Z | 2025-05-20 |
| [2505.12504v1](https://arxiv.org/abs/2505.12504v1) | 2025-05-18T17:44:53Z | 2025-05-20T03:13:27.000Z | 2025-05-20T00:00:00Z | 2025-05-20 |
| [2505.12621v1](https://arxiv.org/abs/2505.12621v1) | 2025-05-19T02:08:20Z | 2025-05-20T03:16:22.000Z | 2025-05-20T00:00:00Z | 2025-05-20 |
| [2505.12658v1](https://arxiv.org/abs/2505.12658v1) | 2025-05-19T03:16:22Z | 2025-05-20T03:17:14.000Z | 2025-05-20T00:00:00Z | 2025-05-20 |
| [2505.12674v1](https://arxiv.org/abs/2505.12674v1) | 2025-05-19T03:45:16Z | 2025-05-20T03:17:37.000Z | 2025-05-20T00:00:00Z | 2025-05-20 |
| [2505.12694v1](https://arxiv.org/abs/2505.12694v1) | 2025-05-19T04:33:09Z | 2025-05-20T03:18:04.000Z | 2025-05-20T00:00:00Z | 2025-05-20 |
| [2505.12728v1](https://arxiv.org/abs/2505.12728v1) | 2025-05-19T05:35:30Z | 2025-05-20T03:18:52.000Z | 2025-05-20T00:00:00Z | 2025-05-20 |
| [2505.12741v1](https://arxiv.org/abs/2505.12741v1) | 2025-05-19T05:56:06Z | 2025-05-20T03:19:12.000Z | 2025-05-20T00:00:00Z | 2025-05-20 |
| [2505.12744v1](https://arxiv.org/abs/2505.12744v1) | 2025-05-19T06:00:14Z | 2025-05-20T03:19:16.000Z | 2025-05-20T00:00:00Z | 2025-05-20 |
| [2505.12942v1](https://arxiv.org/abs/2505.12942v1) | 2025-05-19T10:29:32Z | 2025-05-20T03:24:40.000Z | 2025-05-20T00:00:00Z | 2025-05-20 |
| [2505.13027v1](https://arxiv.org/abs/2505.13027v1) | 2025-05-19T12:11:13Z | 2025-05-20T03:26:42.000Z | 2025-05-20T00:00:00Z | 2025-05-20 |
| [2505.13204v1](https://arxiv.org/abs/2505.13204v1) | 2025-05-19T14:55:41Z | 2025-05-20T03:30:53.000Z | 2025-05-20T00:00:00Z | 2025-05-20 |
| [2505.13211v1](https://arxiv.org/abs/2505.13211v1) | 2025-05-19T14:58:50Z | 2025-05-20T03:31:03.000Z | 2025-05-20T00:00:00Z | 2025-05-20 |
| [2505.13219v1](https://arxiv.org/abs/2505.13219v1) | 2025-05-19T15:02:33Z | 2025-05-20T03:31:15.000Z | 2025-05-20T00:00:00Z | 2025-05-20 |
| [2505.13254v1](https://arxiv.org/abs/2505.13254v1) | 2025-05-19T15:38:40Z | 2025-05-20T03:32:06.000Z | 2025-05-20T00:00:00Z | 2025-05-20 |
| [2505.13326v1](https://arxiv.org/abs/2505.13326v1) | 2025-05-19T16:34:56Z | 2025-05-20T03:33:51.000Z | 2025-05-20T00:00:00Z | 2025-05-20 |
| [2505.13345v1](https://arxiv.org/abs/2505.13345v1) | 2025-05-19T16:50:27Z | 2025-05-20T03:34:18.000Z | 2025-05-20T00:00:00Z | 2025-05-20 |
| [2505.13389v1](https://arxiv.org/abs/2505.13389v1) | 2025-05-19T17:30:13Z | 2025-05-20T03:35:23.000Z | 2025-05-20T00:00:00Z | 2025-05-20 |
| [2505.13417v1](https://arxiv.org/abs/2505.13417v1) | 2025-05-19T17:50:52Z | 2025-05-20T03:36:03.000Z | 2025-05-20T00:00:00Z | 2025-05-20 |
| [2505.13438v1](https://arxiv.org/abs/2505.13438v1) | 2025-05-19T17:58:44Z | 2025-05-20T03:36:32.000Z | 2025-05-20T00:00:00Z | 2025-05-20 |
| [2505.13445v1](https://arxiv.org/abs/2505.13445v1) | 2025-05-19T17:59:31Z | 2025-05-20T03:36:41.000Z | 2025-05-20T00:00:00Z | 2025-05-20 |

## 代表性排除及补查

月目录定点补充原字段（同一组合规则，非新增入口）：

| 精确原件 | DataCite Submitted v1 (UTC) | DataCite registered (UTC) | 最早可能公告 (UTC) | 界定公告日 (BJT) |
| --- | --- | --- | --- | --- |
| [2505.12038v1](https://arxiv.org/abs/2505.12038v1) | 2025-05-17T15:01:07Z | 2025-05-20T03:02:09.000Z | 2025-05-20T00:00:00Z | 2025-05-20 |
| [2505.12566v1](https://arxiv.org/abs/2505.12566v1) | 2025-05-18T22:54:16Z | 2025-05-20T03:15:05.000Z | 2025-05-20T00:00:00Z | 2025-05-20 |
| [2505.12705v1](https://arxiv.org/abs/2505.12705v1) | 2025-05-19T04:55:39Z | 2025-05-20T03:18:19.000Z | 2025-05-20T00:00:00Z | 2025-05-20 |
| [2505.13109v1](https://arxiv.org/abs/2505.13109v1) | 2025-05-19T13:36:45Z | 2025-05-20T03:28:37.000Z | 2025-05-20T00:00:00Z | 2025-05-20 |
| [2505.13159v1](https://arxiv.org/abs/2505.13159v1) | 2025-05-19T14:18:34Z | 2025-05-20T03:29:48.000Z | 2025-05-20T00:00:00Z | 2025-05-20 |

**llm-d 原字段。** [Red Hat 技术原件](https://developers.redhat.com/articles/2025/05/20/llm-d-kubernetes-native-distributed-inferencing) `article:published_time=2025-05-20T12:00:00+0000`、[发布稿](https://www.redhat.com/en/about/press-releases/red-hat-launches-llm-d-community-powering-distributed-gen-ai-inference-scale) `time datetime=2025-05-20T12:00:00Z`。[项目页](https://llm-d.ai/blog/llm-d-announce) `datePublished=2025-05-20T08:00:00.000Z`，三个均落北京 05-20。项目页、Red Hat 及次日 Google 为同家族公开，而不是三次独立证据；仓库快照只约束当时文本/文件身份。Gateway 引用 v0.3.0 release 的 `datetime=2025-04-02T23:01:35Z`，后序 v0.4.0 `2025-06-23T04:32:12Z`；不把 API 引用当新发版。

**OpenAI API 时间分层。** [Changelog](https://developers.openai.com/api/docs/changelog) 2025 年 5 月段两条日期级 May 20 线索：新增远端工具，以及非微调模型 strict+parallel 用法。[公开博文](https://openai.com/index/new-tools-and-features-in-the-responses-api/) 写 05-21；[官方员工公告](https://community.openai.com/t/1266973.json) topic `created_at=2025-05-21T16:29:40.843Z`，员工首帖 `created_at=2025-05-21T16:29:40.916Z`；[SDK v1.79.0](https://github.com/openai/openai-python/releases/tag/v1.79.0) release `2025-05-16T19:49:23Z`，[v1.80.0](https://github.com/openai/openai-python/releases/tag/v1.80.0) `2025-05-21T16:40:09Z`，[v1.81.0](https://github.com/openai/openai-python/releases/tag/v1.81.0) `2025-05-21T18:39:42Z`。没有可将部署或 changelog 当时发布界定为窗口内的同原件，不据后发记录否定曾提前开放。

| 类别 | 原件及停止理由 |
| --- | --- |
| 固定机构／窗外 | [Google I/O 主公告](https://blog.google/innovation-and-ai/technology/ai/io-2025-keynote/) 页面日期 May 20，JSON-LD `2025-05-20T17:45:00+00:00` → 北京 05-21 01:45。具名 [Gemini Diffusion](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/gemini-diffusion/)、[生成媒体](https://blog.google/innovation-and-ai/products/generative-media-models-io-2025/)、[Mariner/助手](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/gemini-universal-ai-assistant/) 原页同一 datePublished；不把演示快率当可比服务证据。Google Cloud [llm-d 联合报道](https://cloud.google.com/blog/products/ai-machine-learning/enhancing-vllm-for-distributed-inference-with-llm-d) meta `2025-05-20T11:50:32-0700` → 05-21 北京，同家族先用 Red Hat/项目窗内原件。 |
| 中国机构／窗外 | Seed [Seed-Coder 原文](https://seed.bytedance.com/en/blog/seed-coder-open-sourced-llm-based-code-data-building-method-validated) 标注 05-19；作为具名已有作者披露线索，不借后来的 arXiv 登记重算发布。MiMo [作者库](https://github.com/XiaomiMiMo/MiMo) 先有四月底研发版本，05-30 条目是后续扩大 SFT/rollout 窗改动，不在本窗。 |
| 范围外：系统 / VLA | [2505.11856](https://arxiv.org/abs/2505.11856v1) 读题摘，全套针对 3GPP 系列、术语表及通信标准问答，未明确给出跨域检索取舍。[2505.11763](https://arxiv.org/abs/2505.11763v1) 读题摘，条件扩散拟合 IMU 偏置分布，非环境交互状态或基础机器人策略。[2505.11970](https://arxiv.org/abs/2505.11970v1) 属一般实时异构任务调度综述，非推理请求成本与状态契约。 |
| 范围外：科学、垂直任务 | [2505.12565](https://arxiv.org/abs/2505.12565v1) 化学分子设计、[2505.12251](https://arxiv.org/abs/2505.12251v1) 医学图像融合、[2505.13102](https://arxiv.org/abs/2505.13102v1) 交通预测。标题已足够明确，不深入范围外机制，不作为通用主线设计证据。 |
| 早发布，同家族 | [MAGI-1](https://github.com/SandAI-org/MAGI-1) 04-21 已有模型和推理代码；[作者静态技术报告](https://static.magi.world/static/files/MAGI_1.pdf) HTTP Last-Modified `2025-04-25T09:39:45Z` 只作版本线索。定点比对该 PDF 23–26、47–59 页与 [2505.13211v1](https://arxiv.org/abs/2505.13211v1)，AttnSlice、dispatch solver、group-cast/reduce、stage 及对应实验均为同核心披露；不声称两文件逐字同版，登记不重计。[Video-GPT 作者库](https://github.com/zhuangshaobin/Video-GPT) 05-16 已有模型、训练及推理发布，正文仅认领 v1 精确协议；[ARC-AGI-2](https://arcprize.org/blog/announcing-arc-agi-2-and-arc-prize-2025) 3 月已有 benchmark 与校准摘要，正文只认领本窗技术稿的人类分层/模型对照。 |
| 明确后窗 | [General-Reasoner](https://arxiv.org/abs/2505.14652v1) Submitted `2025-05-20T17:41:33Z`，精确 DOI registered `2025-05-21T02:16:50Z`；最早界 `2025-05-21T00:00:00Z`，公告限制于北京 05-21，不留本窗。 |
| 公开日跨界 | [11556](https://arxiv.org/abs/2505.11556v1) 当时题名 *Assessing Collective Reasoning in Multi-Agent LLMs via Hidden Profile Tasks*，后题名不可代入；窗口裁定跨 05-19/20。[11528](https://arxiv.org/abs/2505.11528v1) 05-14–20，[11574](https://arxiv.org/abs/2505.11574v1) 05-19–20。定点查询原题名、DOI、作者原页 / 原稿入口；检索结果仅提交、后版或第三方索引，未得能关闭跨界的首公开日期。只用此表作身份与恢复线索。 |
| 安全信号 | [PeerGuard](https://arxiv.org/abs/2505.11642v1) 仅审防护结论与评价边界，[SafeVid](https://arxiv.org/abs/2505.11926v1) 仅审对齐、拒答和效用验证。2505.12443（导航）、2505.12574（检索）、2505.12442（多 Agent）属攻击导向信号；记录身份和防护/评估边界，不复现或归档攻击步骤，也不由该限制推生产安全。 |
| 用户停止 | 腾讯混元固定源、指定 Google/OpenReview 原件均按用户范围停止，不重新访问、搜索或寻找替代；停止不是零命中。 |
| 月目录具名查漏，非盲筛 | [Pel](https://arxiv.org/abs/2505.13453v1) 是 Agent orchestration DSL 设计草案；流程与依赖表达有概念价值，但把语法限制/静态依赖当隔离替代的 claim 无等价实验证据，不能批准新增安全机制；登记 `2025-05-21T01:48:28Z` 与最早可能公告 `2025-04-07T00:00:00Z` 跨日。不将仅由目录近邻检出的题摘称为本窗证明。 |

## 首批准入校准

独立复核者 root 对 A 批六篇与 llm-d / 分层排除进行了校准：Sage 的 FP4 与 INT8 需分别核；ZenFlow、Hydra、Arrow、Occult 需把对照及本书独有差额拆开；Hidden Profile 使用当时题名，且须关闭公开日才可入选；已述范围外/窗外排除可保留。B 批 A3、BRPO、QE、Traversal、FlashBias、OneTwoVLA、VSA、SearchAgent-X 准入方向通过；12284 限实际控制可证的过度短答反侧；不以任务名称代替贡献，也不靠实验不足日期证据扩窗。此处只记 PRE，不等于日级 DAY 复核。
