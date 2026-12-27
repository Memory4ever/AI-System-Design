# Daily Research — 2023-06-21

**规范：** V3
**窗口：** 2023-06-20 ～ 2023-06-20
**窗口说明：** 补查遗漏的具名发布沿用原北京时间窗口；保留 RoboCat 的既有归属。
**补充窗口：** 2023-06-20 ～ 2023-06-20
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-22T11:28:46+08:00

## 1. 结论

本窗 2 个候选家族均已审阅并通过独立复核。DeepMind 的 RoboCat 对照区分「先用演示适配采集策略、再用实际执行的自产轨迹回训通用策略」与「直接使用同一批演示」；不证明免人工标注、在线更新或所有任务都改善。仍采用 06-20 作者公告的归属。新增的 vLLM v0.1.0 首个正式版本表明，按需分配和共享 KV 页需要与逐轮准入、抢占及实际复制协同；首发整机吞吐对照不能单独归因于分页。两项长期机制已有 Books 覆盖，不改书。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 News RSS](https://openai.com/news/rss.xml) 1,481 个带日期条目转北京时间，无 06-20 命中；相邻 06-13 函数调用与 06-28 伦敦公告。 | 已检查 | 只限 RSS 可见的公开记录。 |
| SRC-ANTHROPIC | [旧 News 存档](https://web.archive.org/web/20240117110819id_/https://www.anthropic.com/news)实际读到 06-13 与 06-29 相邻两卡；后者由[官方 Research 正文](https://www.anthropic.com/research/towards-measuring-the-representation-of-subjective-global-opinions-in-language-models)确认。 | 已检查 | 不以较晚捕获页证明当日页面内容。 |
| SRC-GOOGLE-AI | [Google Research 六月档](https://research.google/blog/2023/06/)两页夹界，补查 3 个 Publications 具名结果及其早期稿；[DeepMind RoboCat](https://deepmind.google/blog/robocat-a-self-improving-robotic-agent/)标 06-20，已读机构托管技术稿。独立复取得 [旧 Publications 06-28 正文](https://web.archive.org/web/20230628063015id_/https://www.deepmind.com/research/publications)，首 25 条夹到 05-29 至 01-25。 | 受阻 | 旧目录并非按当时公开事件完整收录，不能替代当窗论文目录。 |
| SRC-META-AI | [CVPR 官方筛选入口](https://ai.meta.com/results/?content_types%5B0%5D=publication&filter_locations%5B0%5D=CVPR&sort_by=most_recent)及两个机构单篇原页定位 Omni3D/CITADEL 的 06-20 标签，均有更早作者稿。[定点排除](../_sources/daily-20230621/DISCOVERY.md#机构原件与定点排除) | 受阻 | 旧 Blog/FAIR Research 与当前窄筛范围不同，新增三个旧目录替代入口未可用。 |
| SRC-QWEN | 旧 Qwen 官方首页的当窗精确 CDX 返回空；[作者仓发布表](https://github.com/QwenLM/Qwen)将这条开放模型线的 Qwen-7B 记为 08-03。 | 受阻 | 有界排除已知 Qwen-7B；缺 6 月原目录或具名早期技术事件。 |
| SRC-DEEPSEEK | 官网当窗 CDX 实取无记录，官方 DeepSeek-Coder main 的日期查询返回空数组。 | 受阻 | 现代仓查询不代同期早期发布目录。 |
| SRC-MOONSHOT | 平台博客当窗 CDX 无记录，官方 Kimi-K2 main 的日期查询返回空数组。 | 受阻 | 缺同期目录或具名作者材料，不从年代较晚的仓库排除历史事件。 |
| SRC-TENCENT-HUNYUAN | 按用户要求暂停，未访问官方或备用入口。 | 受阻 | 仅解除暂停后重开。 |
| SRC-ZAI | Research 当窗精确 CDX 无捕获；官方 ChatGLM-6B main 同窗查询为空。 | 受阻 | 缺旧 Research 日级原件，非零遗漏结论。 |
| SRC-BYTEDANCE-SEED | [英文年筛接口](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&query=&page_token=0&count=10&order_desc=true&publish_year=2023&research_area_id=&work_team_id=)偏移 0/10 实得 11 项；主动查 11 为空。恢复的旧响应声明 12、实返同 11 个 ID；中文论文及中英文博客年筛为空。 | 受阻 | 第 12 个实体仍不可识别；空查询不证明其不在本窗。 |
| SRC-BAIDU-ERNIE | 技术博客当窗 CDX 无捕获；作者仓 main 404，改以实际默认分支 `release/v1.5` 查得空数组。ERNIE-M 已包含在 3 月发布的 Transformers 4.27.0。 | 受阻 | 仍缺同期技术档；已关闭 06-20 模型/支持首发说法。 |
| SRC-XIAOMI-MIMO | [公司 2025 一季度披露](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/0527/2025052700616.pdf#page=3)将首个开放推理 MiMo 记为 2025-04。 | 不适用 | 只限注册的 MiMo 模型线。 |
| SRC-MINIMAX | 英文博客当窗 CDX 无捕获；中文入口跳到新域，只见 2025～2026 日期。公司披露仅把 Talkie 海外 App 定到 2023-06。 | 受阻 | 缺旧中英文技术档或能把具名技术事件定到 06-20 的作者原件。 |
| SRC-ARXIV | [同期日历与综合榜原件](../_sources/daily-20230621/DISCOVERY.md#arxiv-停发与正反边界)：美东 06-19 停发，本窗两份回放仍显示 06-19 期（492 ID 同序）；下一期本窗外，含 RoboCat。另查注册 12 分类精确回放索引，均无本窗记录。 | 已检查 | 12 类空索引不证明分类无事件；3 个综合榜响应组仍无可读样本。 |
| 表外：[vLLM 作者发布](https://vllm-project.github.io/2023/06/20/vllm.html) | [06-20 日报 §5](../20/README.md#5-缺口与下一步)已单独记录 06-20 官方首版 v0.1.0 为窗外具名线索。本日按[来源清单的表外规则](../../../../docs/RESEARCH_SOURCES.md#怎么使用)一次性核对公告、[GitHub 精确 release](https://github.com/vllm-project/vllm/releases/tag/v0.1.0)、[PyPI 0.1.0](https://pypi.org/project/vllm/0.1.0/)与该版源码，归并为同一正式发布家族。[原始字段与停止点](../_sources/daily-20230621/DISCOVERY.md#定点补核vllm-v010-正式公开) | 已检查 | SRC-VLLM 属于每周来源，Daily 不扫描该组；本项不是从周度 release 列表发现，未扫描该列表，也未复跑首发实验。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [RoboCat 作者发布](https://deepmind.google/blog/robocat-a-self-improving-robotic-agent/) | 2023-06-20 | 由少量人类演示适配专用采集策略，真实执行生成轨迹并筛选，随后离线回训通用策略；2 + 2 + 3 = 7 | 深入完成 | 已有覆盖：`MULTIMODAL-EMBODIED-VLA` [Ch26 数据演进](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#数据演进从专用演示到多来源对齐)已拆采集、筛选、训练与控制验收；保留历史实机对照，不另写 Books。 |
| [vLLM: Easy, Fast, and Cheap LLM Serving with PagedAttention](https://vllm-project.github.io/2023/06/20/vllm.html) | 2023-06-20 | 不必为每条变长序列预留连续的最长 KV；按需分配、分支共享的物理页参与逐轮合批和抢占决策，改变并发预算的依据；3 + 2 + 3 = 8 | 深入完成 | 已有覆盖：`INFER-PAGED-ATTENTION` [Ch47 块表](../../../../books/part-05-inference-system/47-pagedattention.md#逻辑连续物理离散)、`INFER-CONTINUOUS-BATCHING` [Ch46 抢占](../../../../books/part-05-inference-system/46-continuous-batching.md#preemption-不是删除队列元素)、`INFER-VLLM` [Ch50 引擎职责](../../../../books/part-05-inference-system/50-vllm.md#pagedattention-在-vllm-中的位置)；v0.1.0 的具体策略留在日报。 |

## 4. 证据与知识整合

### [RoboCat 作者发布](https://deepmind.google/blog/robocat-a-self-improving-robotic-agent/)

作者日期为 06-20。实读 [DeepMind 托管的 50 页技术稿](https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/robocat-a-self-improving-robotic-agent/robocat-a-self-improving-foundation-agent-for-robotic-manipulation.pdf#page=14)，不是以次日 arXiv 版倒推当窗公告。§2.1.2／§2.2 区分人类示教适配、专用策略采集、按目标规则事后重标记和通用策略离线训练。人工标注训练的成功分类器用于语义等价目标的事后重标记，也可辅助判断何时复位；不是每条轨迹都必须通过同一个分类器。最终评价单独人工计数。§5.3 Figure 10 固定 364M 量级和每任务 500 条人工演示，比较只用演示与再加入自产轨迹；实际图示的 Sawyer 叠块为 27%→46%，Panda 水果拿起为 1%→13%。这是本体/任务相关的采集数据对照，未匹配总轨迹数或全部采集费用。

Figure 11 有反侧：Sawyer 搭塔的通用策略为 23%，采集策略自身为 37%，其自产轨迹与演示合并后的记录成功率为 42%，三者不是同一个测量对象。博客 36%→74% 来自早期与更大、更丰富训练混合的最终策略，双方各适配 500 条演示，不能把差额全给自产数据。演示、机器人采集与复位、判据、重新训练及人工评价都计成本；不说每个任务从 100 条起即可学成，也不授线上自主改权重或物理安全。Ch26 已将确实执行、是否保留轨迹与训练资格分开；本次用早期实机反例支持该边界，不改书。

### [vLLM: Easy, Fast, and Cheap LLM Serving with PagedAttention](https://vllm-project.github.io/2023/06/20/vllm.html)

**发布归属。** 作者公告标 06-20；[GitHub 正式 release](https://api.github.com/repos/vllm-project/vllm/releases/tags/v0.1.0) 的 `published_at` 为 `2023-06-20T06:28:07Z`，[PyPI 源码包](https://pypi.org/pypi/vllm/0.1.0/json)上传为 `2023-06-20T06:21:43.967463Z`，均落在北京 06-20。这里只记同版正式公开，不把早期 LMSYS 服务部署当成包发布，也不把 9 月的 [arXiv v1](https://arxiv.org/abs/2309.06180v1)及其评测倒填为六月论文事件。两份核心代码和 worker 已与 PyPI 源码包逐文件核对，未安装运行。

**关键机制。** 连续预留便于直接寻址，但生成长度未知，按最大长度预留会挤占可合批容量。v0.1.0 [块管理器](https://github.com/vllm-project/vllm/blob/67d96c29fba9b72cb4c4edbc26211c208a00ebdd/vllm/core/block_manager.py#L80-L156)以序列块表关联任意物理块，prompt 先分其已需页；组内采样分支可同指这些页。增长跨页则分新页，续写私有尾页不用复制，续写共享尾页才分私有页并返回复制映射；引用归零才回池。这里是同一 sequence group 内共享，不据此声称已有现代跨请求自动前缀缓存。页内末尾仍有碎片，引用管理、间接寻址及复制也不是免费。

**调度及反侧。** 精确版 [调度器](https://github.com/vllm-project/vllm/blob/67d96c29fba9b72cb4c4edbc26211c208a00ebdd/vllm/core/scheduler.py#L105-L215)先给 running 组保留下一位置，内存不足时抢占，再处理可恢复的 swapped 组；只有 swapped 队列清空才尝试接纳 waiting，受余页、水位和批预算约束。本轮可同时给出新 prompt 与已有 decode 的元数据，不是现代 chunked prefill，也不是 Ch46 的 nano-vLLM prefill-first 对照。[抢占路径](https://github.com/vllm-project/vllm/blob/67d96c29fba9b72cb4c4edbc26211c208a00ebdd/vllm/core/scheduler.py#L343-L421)默认按仍在 RUNNING 的序列数分流：单序列丢 GPU 页回等待队列，恢复时重算；多序列用 CPU swap。换出受 CPU 可用页约束，空间不足的代码路径抛错；迁移成本和重算成本都不能从「支持合批」省略。调度输出的 block table 与 copy/swap 映射由 [worker](https://github.com/vllm-project/vllm/blob/67d96c29fba9b72cb4c4edbc26211c208a00ebdd/vllm/worker/worker.py#L243-L285)用于发起缓存操作及组织执行，不是调度器自身完成了 GPU 复制。

**评价边界与 Books。** 首发作者比较 LLaMA-7B/A10G 和 LLaMA-13B/A100 40GB，输入/输出长度采自 ShareGPT。单 completion 对 HF 为 14–24×、对 TGI 为 2.2–2.5×；三路并行 completion 分别为 8.5–15×、3.3–3.5×。这是不同引擎的工作负载吞吐对照，不是仅开关分页或 CoW 的消融；精度、完整长度分布、基线确版、batch/concurrency、SLO 与完整计量协议见[证据限制](../_sources/daily-20230621/DISCOVERY.md#首发评测的适用边界)，不从最大值推尾延迟或现代版本收益。Ch47 的[尾页 CoW](../../../../books/part-05-inference-system/47-pagedattention.md#prefix-sharing-与-copy-on-write)已解释私有写入与最后引用回收；Ch46 已分开合批机制、调度次序与抢占后的 KV 处置；Ch50 已解释调度计划如何与块管理和执行交接。首版将这些机制组合的证据值得保留，但其确版队列策略不作为通用规则写回 Books。

## 5. 缺口与下一步

- **本窗终态保留项，不支持正面证据、候选、Books 或无遗漏断言。** Google/DeepMind 与 Meta 可定日的旧 Publications/分页目录、Seed 第 12 项的作者原件与日期、MiniMax 同期技术原稿、以及作者 PDF 当时的匿名可见性未恢复。其他旧档与可接受的替代材料见[定点重开条件](../_sources/daily-20230621/DISCOVERY.md#恢复停点)。两个 492-ID 旧榜样本与当时停发日历只支撑常规公告边界，不代其余三个未回放的响应摘要或独立分类档。腾讯在用户解除暂停前不重开。

## 6. 复核

复核者：本轮主协调（非日报正文作者）；Wegener 仅首批
结论：通过

[首批独核](../_sources/daily-20230621/INDEPENDENT_FIRST_BATCH.md)覆盖 RoboCat 与初始来源样本。[最终读回](../_sources/daily-20230621/INDEPENDENT_CLOSURE.md)确认正文已收窄分类器用途，补核 vLLM 的发布日、代码与测试条件、Ch46/47/50 既有覆盖，以及补查覆盖和历史外部保留项。无 Books 新写入。
