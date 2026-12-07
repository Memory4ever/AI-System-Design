# Daily Research — 2024-10-10

**规范：** V3
**窗口：** 2024-10-09 ～ 2024-10-09
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T22:18:00+08:00

## 1. 结论

北京时间 10-09 是一个工作日，但 arXiv 的 cs/new 原站回放在全天及窗末以后均停在 Tuesday, 8 October。下一次实见是 Thursday, 10 October。对应当窗 arxiv.content 登记为零，前后窗正控有记录。未收本日普通榜论文，继续查固定机构、实际版本变化与具名出版线索。

两个候选完成作者侧核查。NVIDIA 的 Mistral-NeMo-Minitron 更新提供了单卡条件下宽度裁剪模型的服务对照，只收新的实验口径。Vertex AI Python SDK 的 preview corpus 更新入口补上已有对象的变更接口，后端迁移性质无实证，止于关闭判断。未发现需要改 Books 的独立证据。外部材料已隔离，整日独立复核已通过。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research 同日回放](https://web.archive.org/web/20241009004058id_/https://openai.com/news/research/)、[API](https://developers.openai.com/api/docs/changelog)、[RSS](https://openai.com/news/rss.xml)、[PyPI](https://pypi.org/pypi/openai/json)，限 10-08～10-10 日界。 | 受阻 | 1.51.2 属前日，MLE-bench 官网标次日。缺当期日级主题目录完整切片。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)、[当日 News 回放](https://web.archive.org/web/20241008204154id_/https://www.anthropic.com/news)、[API 历史](https://platform.claude.com/docs/en/release-notes/overview)及 [0.36.0 工件](https://pypi.org/pypi/anthropic/0.36.0/json)。 | 受阻 | Batches 版本已属前一窗，回放未覆盖本日后段的完整研究目录。 |
| SRC-GOOGLE-AI | [DeepMind 论文 p4](https://deepmind.google/research/publications/page/4/)、[新闻 p9](https://deepmind.google/blog/page/9/)、[Research 2024](https://research.google/pubs/?category=2024)、[Vertex 10-09](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/release-notes#October_09_2024)和 [SDK v1.70.0](https://github.com/googleapis/python-aiplatform/releases/tag/v1.70.0)。 | 受阻 | SDK 有局部变化。D-MPC 本日目录仅摘要，正文次日。Google Research 日级历史缺，已识别验证挑战停。 |
| SRC-META-AI | [Research](https://ai.meta.com/research/)、[AI News p10](https://ai.meta.com/blog/?page=10)及[工程月档](https://engineering.fb.com/2024/10/)，交叉 [Llama Models 日期工件](https://api.github.com/repos/meta-llama/llama-models/commits?since=2024-10-08T16:00:00Z&until=2024-10-09T15:59:59Z)。 | 受阻 | 当日提交只补安全报告入口，0.0.41 包尚属后窗。FAIR 日级历史切片未取到。 |
| SRC-QWEN | [Blog p5](https://qwenlm.github.io/page/5/) → [p6](https://qwenlm.github.io/page/6/) 和 [VL 72B 历史](https://huggingface.co/api/models/Qwen/Qwen2-VL-72B-Instruct/commits/main)、[AWQ](https://huggingface.co/api/models/Qwen/Qwen2-VL-72B-Instruct-AWQ/commits/main)与日期提交。 | 已检查 | 可查当期技术稿与模型工件未见本窗独立变化。 |
| SRC-DEEPSEEK | [主页](https://www.deepseek.com/)、[旧版日志](https://api-docs.deepseek.com/updates/)09-05→12-10、[V2.5](https://huggingface.co/api/models/deepseek-ai/DeepSeek-V2.5/commits/main)与 V2 主支时间窗。 | 已检查 | 当期可查工件无本窗独立机制。 |
| SRC-MOONSHOT | [日期日志](https://platform.kimi.com/blog/posts/changelog)09-30→11-04，定点[开发者组织](https://github.com/orgs/MoonshotAI/repositories)。 | 已检查 | 当期公开材料无新的本日工件。 |
| SRC-TENCENT-HUNYUAN | 整源及已识别同身份保用户停止。 | 受阻 | 仅用户解除相应停止且原始入口可用才重开。 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)、[p2](https://www.zhipuai.cn/zh/research?page=2)、[发布说明](https://docs.z.ai/release-notes/new-released)与 [#400 原补丁](https://github.com/zai-org/CogVideo/pull/400.patch)、[精确公共合并](https://data.gharchive.org/2024-10-09-11.json.gz)。 | 受阻 | CogVideoX 三语言 README 加指南链接，原飞书指南当前要求登录，缺历史研究目录。无本日 GLM-4 主支工件。 |
| SRC-BYTEDANCE-SEED | [Papers](https://seed.bytedance.com/en/public_papers)、[Research](https://seed.bytedance.com/en/research)、2024 过滤论文/博客各四页、[组织](https://github.com/ByteDance-Seed)。 | 受阻 | 论文 19/18/10/0 对报总 52，博客 2/0/0/0 对报总 31。KOR-Bench 仅后设目录落款，原文在次窗。未返行保留。 |
| SRC-BAIDU-ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/)、[历史日志](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj)的 2024-10 月段以及[官方 releases](https://github.com/PaddlePaddle/ERNIE/releases)与主支限日。 | 受阻 | 主支限日为空，旧博客完整日切片未恢复。 |
| SRC-XIAOMI-MIMO | [项目站](https://mimo.xiaomi.com/)与 [MiMo 首稿](https://arxiv.org/abs/2505.07608v1)。 | 不适用 | 该来源尚未出现。 |
| SRC-MINIMAX | [中](https://www.minimaxi.com/blog)、[英](https://www.minimax.io/blog)、[Agent 技术档](https://agent.minimax.io/docs/techblog)、[组织](https://github.com/MiniMax-AI)，双语 News API p8～p10。 | 受阻 | 中文最近旧新闻 10-23，英文列表到 2025。缺本窗原始日档。 |
| SRC-ARXIV | [本日 00:08 原站回放](https://web.archive.org/web/20241009000818id_/https://arxiv.org/list/cs/new)、[窗内 09:45](https://web.archive.org/web/20241009094526id_/https://arxiv.org/list/cs/new)、[窗末后 16:22](https://web.archive.org/web/20241009162228id_/https://arxiv.org/list/cs/new)、[下一原榜](https://web.archive.org/web/20241010041733id_/https://arxiv.org/list/cs/new)及前后 [DataCite](https://api.datacite.org/dois?client-id=arxiv.content&query=registered%3A%5B2024-10-08T16%3A00%3A00Z+TO+2024-10-09T16%3A00%3A00Z%7D&page%5Bsize%5D=10)。 | 已检查 | 本窗未见普通公告，不把旧榜和次日新榜计入。 |
| 表外：[NVIDIA](https://developer.nvidia.com/blog/mistral-nemo-minitron-8b-foundation-model-delivers-unparalleled-accuracy/) | 具名修订触发，实读 [10-01 原版](https://web.archive.org/web/20241001164822id_/https://developer.nvidia.com/blog/mistral-nemo-minitron-8b-foundation-model-delivers-unparalleled-accuracy/)和 [10-08T21:30Z 新版](https://web.archive.org/web/20241008213018id_/https://developer.nvidia.com/blog/mistral-nemo-minitron-8b-foundation-model-delivers-unparalleled-accuracy/)。 | 已检查 | 窗内已得精确新版证据。8 月首发和早期权重工件分开。 |

实际查询、回放、相邻日正控和关闭边界在 [原始证据](../_sources/daily-20241010/SOURCE_EVIDENCE.md)。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Mistral-NeMo-Minitron 文章修订：宽剪后的服务实测](https://web.archive.org/web/20241008213018id_/https://developer.nvidia.com/blog/mistral-nemo-minitron-8b-foundation-model-delivers-unparalleled-accuracy/) | 2024-10-09 | 对照旧文章增加单卡、固定 batch 多种 I/O 长度的 BF16 吞吐及 Instruct 训练说明，FP8 图例与正文冲突。重要修订，不重复评分 | 深入完成 | 仅报告 · 固定服务实验，不改已有硬件和层数边界 |
| [Vertex AI Python v1.70.0：更新已存在的 RAG corpus](https://github.com/googleapis/python-aiplatform/commit/09353cfa030325471524be62cd0d87d59b885c38) | 2024-10-09 | preview 从创建/读取扩到显式更新已有 corpus 的可选元数据与后端配置。1 + 2 + 1 = 4 | 已关闭 | 仅报告 · 客户端接口已查，未验证后端迁移或索引切换 |

## 4. 证据与知识整合

### [Mistral-NeMo-Minitron 文章修订：宽剪后的服务实测](https://web.archive.org/web/20241008213018id_/https://developer.nvidia.com/blog/mistral-nemo-minitron-8b-foundation-model-delivers-unparalleled-accuracy/)

[旧稿](https://web.archive.org/web/20241001164822id_/https://developer.nvidia.com/blog/mistral-nemo-minitron-8b-foundation-model-delivers-unparalleled-accuracy/)已解释 12B 教师适配、剪 hidden 与 MLP 中间宽度、保 40 层和原 attention heads，再由教师蒸馏恢复质量。新增 **Performance benchmarks** 的 [BF16 Fig.2](https://web.archive.org/web/20241008220148id_/https://developer-blogs.nvidia.com/wp-content/uploads/2024/08/performance-request-bf16-throughput-1024x633.png)对照 Minitron 8B Base 与未裁剪 NeMo 12B。在单张 H100 80GB、TensorRT-LLM、batch 32、ISL/OSL 256/300、512/300、2048/300 条件下分别为 9.6／7.6、8.4／6.7、4.8／3.9 请求/秒。两者有明确训练和模型差异，不能把吞吐变化单独归给隐藏宽度。原文未披露完整 TensorRT-LLM 版本、实际在线 arrival、并发分布及 SLO。

[FP8 Fig.3](https://web.archive.org/web/20241009000820id_/https://developer-blogs.nvidia.com/wp-content/uploads/2024/08/performance-request-fp8-throughput-1024x633.png)红组图例是 Llama-3.1 8B，网页该图替代文字却称 NeMo 12B，正文又给出与该图排序方向不合的 Llama-3.1 最快。按图例，三个长度红组均低于 Minitron。仅采用身份明确的 BF16 证据，FP8 相对 BF16 及 Llama 排名等待作者补修的图或原 benchmark 表。

新增 Instruct 段落只披露两轮指令调优及两轮偏好处理，以合成答案和奖励模型配合。Base 的 TensorRT-LLM 图不外推为 Instruct 的收益，亦不从文章日期推断权重发布日。公司旧版在 8 月已有原件，Hugging Face 的 [Base](https://huggingface.co/api/models/nvidia/Mistral-NeMo-Minitron-8B-Base/commits/main)与 [Instruct](https://huggingface.co/api/models/nvidia/Mistral-NeMo-Minitron-8B-Instruct/commits/main)提交字段各自记于附件。[Ch49 的联合深宽与运行时代价选择](../../../../books/part-05-inference-system/49-tensorrt-llm.md)已覆盖参数／FLOPs 排序失效的条件。这一差额只保历史配置证据。

### [Vertex AI Python v1.70.0：更新已存在的 RAG corpus](https://github.com/googleapis/python-aiplatform/commit/09353cfa030325471524be62cd0d87d59b885c38)

[发布页](https://github.com/googleapis/python-aiplatform/releases/tag/v1.70.0)原 datetime 为 10-09T04:20:28Z，[PyPI](https://pypi.org/pypi/google-cloud-aiplatform/1.70.0/json)首 wheel 04:28:09Z，都是本窗。精确补丁中的 `vertexai.preview.rag.update_corpus` 按现有 corpus 名称形成 `UpdateRagCorpusRequest`，新增可选显示名、描述和向量数据库配置，把实际执行交给 GAPIC 更新接口，等待长时操作结果，上限 600 秒。返回转换器没有携带 embedding-model config。preview 入口可用于区分控制面更新与重建客户端对象，但原件不证明底层向量在不停服条件下迁移、不间断读写或失败回滚。本次仅记录对 API 调用方的有限变化，不改书。

## 5. 缺口与下一步

**本窗终态保留项。** §2 的 OpenAI/Anthropic 日级历史目录、Google Research、Meta FAIR、智谱 Research、Seed 未返列表、ERNIE 与 MiniMax 历史档只接受同期官方切片或精确原文恢复。它们不用于正面证据、Books 或无遗漏结论。NVIDIA FP8 比较同样隔离，需原作者按模型、精度和 I/O 档重发实验表或更正图。混元整源及其已识别同身份仍按用户停止。对已触发验证挑战的来源不以其他路径重开。

**具名材料保留。** [CogVideoX 微调指南](https://zhipu-ai.feishu.cn/wiki/DHCjw1TrJiTyeukfc9RceoSRnCh)当窗公开 README 确认有指南链接，正文当前跳至登录页。候选所需的实现配置、原对照和运行边界均不能从 README 得到。取得可公开读取的同期作者材料、原 PDF 或同版实验工件才重开 SRC-ZAI 的 #400 差额。不追登录、验证或任意复刻。

**窗外移交。** [D-MPC](https://deepmind.google/research/publications/93097/)机构目录 10-09 仅有题摘，精确 [v1 原榜 #56](https://web.archive.org/web/20241010041733id_/https://arxiv.org/list/cs/new#item56)为北京时间 10-10，交 10-11 报告核模型证据。[MLE-bench](https://openai.com/index/mle-bench/)官网标 10-10，移交 10-11 按发布角色核正文、代码和论文。[KOR-Bench 序号与正文](https://web.archive.org/web/20241010072207id_/https://arxiv.org/list/cs/new)属下一榜。Seed 当前目录的 10-09 落款只是线索，没有证据证明该条或技术正文已在本日公开。[Llama Models](https://pypi.org/pypi/llama-models/json)与 [Llama Stack](https://pypi.org/pypi/llama-stack/json)0.0.41 首工件 10-10T17:27Z，路由北京时间 10-11。[千帆官方历史](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj) 2024-10-10 的 ERNIE-Tiny-128K-0929 调优入口也交 10-11。

## 6. 复核

复核者：/root（非作者）。

结论：通过

独立复算前／本／后窗登记为 1605／0／1907，读核四份回放同实体以及次日原榜；14 每日来源和 NVIDIA 具名技术补检的边界合乎目标。逐项对读 BF16 与 FP8 实际两张图、旧／新作者正文、Vertex 精确补丁与发行证据，隔离 FP8 身份冲突，保留后端迁移未知。抽检 KOR-Bench 后设索引时间、CountTokens 旧客户端、CogVideo README 的更新与原指南访问边界，以及次日千帆。无书稿改动。V3、内部 Markdown 链接与 Git 空白检查通过。
