# 2024-12-24 Daily｜来源与窗口证据

本次只重建北京时间 2024-12-23，自然日 `00:00–24:00+08:00`；查验于 `2026-12-02T22:53+08:00`，日期不是筛选时刻。固定入口、原档停止点和缺口见[正文 §2](../../24/README.md#2-来源覆盖)。未用 Catchup、周报候选、每周来源或暂停源的替代入口。

## arXiv 直接公告与主题截面

[当时的官方公告规则](https://raw.githubusercontent.com/arXiv/arxiv-docs/20e652c581c6248077c25b80bcc54fadbb30c09b/source/help/availability.md)列周日美东 20:00 公告，2024-12 为 EST、对应北京周一 09:00；[原站 Computer Science 榜回放](https://web.archive.org/web/20241223030844id_/https://arxiv.org/list/cs/new)标题为 `Showing new listings for Monday, 23 December 2024`，不是按 abs 页提交时间筛选。该原榜 New 428、Cross 51、Replacement 288，均为宽榜原始条目数，**不是**独立主题命中、题摘完成或候选数。原页显示 up to 2000，无下一页；停止于该日 New/Cross 的相关主题和 Replacement 的具名修订/纠错，不继承后一批。

- 检索截面：`cs.CL/LG/AI` 的预训练配比/课程、偏好与过程奖励、offline policy/value、候选采样与评审、互操作工具/人机协作；`cs.DC/AR/PL/OS/PF` 的分布式保存与恢复、故障域、异步 IO、算子/浏览器执行；`cs.IR/MA` 的稠密/图索引、精确与近似检索、上下文与跨组件成本；`cs.CV/RO` 的多模态表示、跨模态生成、DiT 序列执行、视觉 token 预算与 VLA。主题同义词和分类用于发现；复看相应 New/Cross 标题与具名小批，保留能改变设计判断的题摘，不逐篇关闭宽榜。跨类按 arXiv ID 和项目名归并。明确的领域应用及暂缓主题停在范围筛选。
- 具名补检的 [12-23 发现页](https://huggingface.co/papers?date=2024-12-23)只用来核对当页列出的本项目标题是否为漏项。SCOPE 的 [v1](https://arxiv.org/html/2412.13649v1)已归于[12-20 日报](../../20/README.md)；视觉并行 AR 的 [v1](https://arxiv.org/html/2412.15119v1)已归于[12-21 日报](../../21/README.md)，二者不随推荐改窗。
- 排除样本：[AgentPS](https://arxiv.org/abs/2412.15251v1)的多轮步骤监督只验证专有内容审核分类流程，未拆出可区分于既有监督方式的系统边界；[TinyLLM](https://arxiv.org/abs/2412.15304v1)阐述传感器任务的数据定制及端侧执行，未在该比较中把数据预算、任务范围与模型缩小分离成可迁移边界；[黑箱持续学习](https://arxiv.org/abs/2412.15479v1)主要由增量摘要承担历史上下文状态，不支持闭源模型获得新的参数级持续学习机制；[MPPO](https://arxiv.org/abs/2412.15244v1)将多回答改写为扩增配对及平均对数似然，题摘的榜单比较不能判定重复利用同 prompt 对已有无参照目标的增量，有限补读 §3.3、§5 仍不能把数据利用和目标差异分开。上述范围/贡献判断不为不影响处置的日期搜寻另建待办。
- 已公开的 WebLLM 从 [MLC 06-13 作者原文](https://blog.mlc.ai/2024/06/13/webllm-a-high-performance-in-browser-llm-inference-engine)即有本地 WebGPU/TVM 架构、worker 分离和 M3 Max 上编至 Metal/WebGPU 的同机条件；本窗[论文 v1 §2–3](https://arxiv.org/html/2412.15803v1)扩为更多端侧配置，未改变该机制或给出足以迁移为一般浏览器线速、跨设备保证的比较，不能重算引擎首发。
- CLEAR [作者仓](https://github.com/Huage001/CLEAR)标识代码于 12-20 释放；保留 artifact 与论文为两个事件，采用本窗正文新提供的对照而非宣称代码本窗首发。Co-Gym [作者仓提交切片](https://api.github.com/repos/SALT-NLP/collaborative-gym/commits?since=2024-12-17T16:00:00Z&until=2024-12-24T16:00:00Z&per_page=25)中 `d27ebccaf5` 提交为 12-23 08:24 UTC；仓库创建时间更早不能证明正文早已公开。HREF、MMAudio、Align Anything 和 OREO 出现更早仓库创建/开发踪迹时，同样以具体公开正文及新增证据划分，不把提交字段当 publication。
- 诊断分支：[Positional Biases](https://arxiv.org/html/2412.15241v1)的固定扰动位次对照能约束检索表示验收而不外推问答；[Data Laundering](https://arxiv.org/html/2412.15255v1)的受控同学生对照可收为数据来源审计的反例，不复述污染操作。[Reliability Paradox](https://arxiv.org/html/2412.15269v1) §2–4 依赖任务分类、词级归因与训练集统计的 shortcut proxy，ECE 下降与该 proxy 同现不足以独立识别决策规则或新增可迁移系统验收机制；以贡献排除。

### 替换分支定点复核

| 原件 | 与此前精确版本的变化 | 判断 |
| --- | --- | --- |
| [DroidSpeak v3](https://arxiv.org/html/2411.02820v3) | 对照 [v2](https://arxiv.org/html/2411.02820v2)，正文段落、表格及图注未见变化；标题加跨模型通信表述。 | 非重要修订；复用[12-17 日报](../../17/README.md)的实证边界。 |
| [FrontierMath v5](https://arxiv.org/html/2411.04872v5) | 对照 [v4](https://arxiv.org/html/2411.04872v4)，规范化正文标题、段落、表格及图注相同。 | 不重收，亦不与 Day 12 模型预览混算。 |
| [Alignment Faking v2](https://arxiv.org/html/2412.14093v2) | 对照 [v1](https://arxiv.org/html/2412.14093v1)核对标题/正文措辞：从绝对比较改为较强的条件比较，另有引用、措辞澄清；未形成新安全评估协议。 | 12-19 日报已按受控证据处置；不抄录协议操作，不作为本窗贡献。 |
| [Video Diffusion Transformers are In-Context Learners v2](https://arxiv.org/html/2412.10783v2) | 对照 [v1](https://arxiv.org/html/2412.10783v1)，规范化标题、图注、表格不变，叙述改写未改变具名视觉适配机制或比较。 | 非重要修订。 |
| [HippoRAG v2](https://arxiv.org/html/2405.14831v2)、[MLE-bench v5](https://arxiv.org/html/2410.07095v5)、[MDM v2](https://arxiv.org/html/2410.18514v2) | 分别新增 OpenIE 小样本诊断与索引成本、competition cohort 分层、非等条件 GSM8K 比较；不是摘要措辞替换。 | 纳入修订审阅，不重复计分；方法与限制见正文 §4。 |

## 相邻日期、机构与恢复边界

- OpenAI RSS [同源目录](https://openai.com/news/rss.xml)仅扫描 12-20 至 12-27 夹窗。Deliberative Alignment 原始 RSS `Fri, 20 Dec 2024 10:00:00 GMT` 属北京 12-20；[Day 12 回放](https://www.youtube.com/watch?v=SKBG1sqdyIU)首播属北京 12-21，ARC 一手发布与其原报告的审阅边界不移入本日。Deliberative Alignment arXiv v1 本身在[下一榜](https://web.archive.org/web/20241224040341id_/https://arxiv.org/list/cs/new)而非本窗；早已公开的核心不因 arXiv 挂载重复。
- DeepMind [目录条目](https://deepmind.google/research/publications/141788/)标当地 12-23、只有摘要及两个 arXiv 链接，没有本站可证的同核心正文早发。其 [arXiv v1](https://arxiv.org/abs/2412.17747v1)在下一榜，属于北京 12-24；只在取得更早可定位北京时间的作者同核心正文时校正归属。Google Research [12 月博客档](https://research.google/blog/2024/12/)的可见末条在 12-20，非本窗。Meta [Llama 年度回顾](https://ai.meta.com/blog/future-of-ai-built-with-llama/)在 12-19 仅总结原发布；Large Concept Models 已处理于[12-14 日报](../../14/README.md)，不将其他入口重刊计数。
- [Anthropic Alignment Faking 作者页](https://www.anthropic.com/research/alignment-faking)与最初技术正文在北京 12-18，参见[12-19 原日报](../../19/README.md)；本窗仅定点核早稿、同核心挂载及措辞修订，不复写场景内容。Qwen [RSS](https://qwenlm.github.io/blog/index.xml) 的 QVQ 时间为 `Wed, 25 Dec 2024 00:00:03 +0800`，不入本窗。Seed 双栏只需第 0 页；响应 `ArticleMeta.PublishDate` 论文首项 `1734537600000`（北京时间 12-19）、英文博客 `1733932800000`（北京时间 12-12），不翻更早页；日期列供目录夹窗，不代替文章首发。
- 智谱、MiniMax 定点源的现存页、发布档和具名条目不足以恢复 2024-12-23 研究目录；与 Moonshot 组织切片相同，[MiniMax 官方组织 API](https://api.github.com/search/repositories?q=org%3AMiniMax-AI+created%3A2024-12-23..2024-12-24)该 UTC 日期两天的 `total_count=0` 只约束新建仓库，不覆盖整个北京窗口、不排除已有仓扩展或其他正式发布。修复必须取得同期官方历史目录/带日期的具名发布。用户暂停项不访问、不绕查。
