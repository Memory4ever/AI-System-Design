# Daily Research — 2023-08-27

**规范：** V3
**窗口：** 2023-08-26 ～ 2023-08-26
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-16T10:52:49+08:00

## 1. 结论

独立复核了 2 个代码模型发布家族：WizardCoder-Python-34B-V1.0 和 Phind 的两个 v1 制品。两者均把 Code Llama 衍生版本分发给本地使用者，但模型卡里的 HumanEval 分数不能直接组成排行榜。WizardCoder 同日卡片列出的不同 GPT-4 比较值会改变“超过”的方向；Phind 的 Python 版复现示例指向通用版模型。两处证据边界不改变现有 Books 论证，无需写入。

arXiv 的 08-25 原榜和同期公告规则支持本窗没有常规公告时隙；该榜的 504 个原始榜位不算 08-26 覆盖或候选数量。不据此否定机构或作者的周末发布。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 RSS](https://openai.com/news/rss.xml)按北京时间筛，邻项是 08-24 Scale 合作和 08-28 ChatGPT Enterprise | 已检查 | 限 RSS 公开栏目 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)、[News](https://www.anthropic.com/news)与 [Alignment](https://alignment.anthropic.com/)的 2023 年 8 月可见研究项，只见 08-08 influence functions 的近月原说明 | 受阻 | 现代列表不能替代当期研究日档 |
| SRC-GOOGLE-AI | [Google 8 月博客第一页](https://research.google/blog/2023/08/)的 08-25 与 08-28 夹住 08-26；[DeepMind 新闻第 10 页](https://deepmind.google/blog/page/10/)用 RT-2 与 SynthID 定边界 | 受阻 | 论文和研究条目不等于新闻切片；缺同期可日期化论文档 |
| SRC-META-AI | [正式出版第 24 页](https://ai.meta.com/results/?content_types%5B0%5D=publication&page=24)邻项 08-25/08-30；[Code Llama 作者发布](https://ai.meta.com/blog/code-llama-large-language-model-coding/)及具名 arXiv v1 不在本窗 | 已检查 | 仅限这组日期切片和具名发布，不主张全部 FAIR 原档 |
| SRC-QWEN | [Qwen-VL README](https://github.com/QwenLM/Qwen-VL#news)的发布为 08-22，分别查基座与 Chat 的冻结制品提交时间 | 已检查 | 两条 main 历史均由 08-25 跳到 08-28；不外推其他分发平台 |
| SRC-DEEPSEEK | [官方研究入口](https://www.deepseek.com/)和[作者制品列表](https://huggingface.co/api/models?author=deepseek-ai&sort=createdAt&direction=1&limit=2)，可见的最早 DeepSeek-Coder 制品创建于 10 月 | 受阻 | 需要同期带日期研究原件；制品创建不替代发布 |
| SRC-MOONSHOT | [Kimi 平台 Blog](https://platform.kimi.com/blog)可见末项 2024-05-29，另查[作者组织](https://github.com/MoonshotAI)旧项目入口 | 受阻 | 未恢复 2023-08-26 可归日的旧站或发布 |
| SRC-TENCENT-HUNYUAN | 按授权保持暂停 | 受阻 | 未访问，不计入覆盖 |
| SRC-ZAI | [研究目录](https://www.zhipuai.cn/zh/research)、[ChatGLM2 作者记录](https://github.com/zai-org/ChatGLM2-6B#更新信息)及 [公开发布日志](https://docs.z.ai/release-notes/new-released)的历史范围核对 | 受阻 | 可见日志不能代替当期机构发布原件 |
| SRC-BYTEDANCE-SEED | [官方论文接口](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&count=20&page_token=0&order_desc=true)核到 2023 共 11 项，MagicEdit 08-28、PolyVoice 06-13；同接口博客类型 0 项 | 已检查 | 限当前出版 / 博客目录，不推断未被整理的 2023 发布 |
| SRC-BAIDU-ERNIE | [平台日志 2023 年 8 月专表](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2023%E5%B9%B48%E6%9C%88)末条为 08-25 的 8K LoRA 私有资源池，现行[技术博客](https://ernie.baidu.com/blog/zh/)不含同期目录 | 受阻 | 平台配置不是模型研究档；只在有同期原件时重开研究切片 |
| SRC-XIAOMI-MIMO | [作者开源项目](https://github.com/XiaomiMiMo/MiMo)的 MiMo 发布线始于 2025 | 不适用 | 仅指注册来源 MiMo |
| SRC-MINIMAX | [公开技术目录](https://www.minimax.io/blog)和[公司历史披露](https://www1.hkexnews.hk/listedco/listconews/sehk/2026/0109/sehk25122100270.pdf)只约束宽历史范围 | 受阻 | 缺当日带日期技术原件，不据现代目录判零 |
| SRC-ARXIV | [2023 同期规则](https://raw.githubusercontent.com/arXiv/arxiv-docs/5f9f48f0258fb8d961674381e3e532062b1c6ea4/source/help/availability.md)、[08-25 CS 原榜](https://web.archive.org/web/20230825111559id_/https://arxiv.org/list/cs/new)、CL/CV 原首屏和具名 DOI | 已检查 | 常规时隙结论，不支持隐含全站零事件；[分类回放与停点](../_sources/daily-20230827/DISCOVERY.md#arxiv-公告和邻榜) |
| SRC-LLAMA-CPP | 定点核 [GGUF #2398](https://github.com/ggml-org/llama.cpp/pull/2398)与 [#2812](https://github.com/ggml-org/llama.cpp/issues/2812)的当窗转换问题线索 | 已检查 | 首次格式合并是 08-21，问题贴不是发布或新机制；未执行转换 |

按需补证的表外作者发布见 [WizardCoder 项目](https://github.com/nlpxucan/WizardLM/blob/main/WizardCoder/README.md#news)及 [Phind v1](https://huggingface.co/Phind/Phind-CodeLlama-34B-v1)，确版与筛选详见 §4。不由这两个具名发现扩扫作者全档。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [WizardCoder-Python-34B-V1.0](https://huggingface.co/WizardLMTeam/WizardCoder-Python-34B-V1.0/blob/673525f6742b91b0c986d1b70840b761596e689b/README.md) | 2023-08-26 | 同家族从六月 StarCoder 上的制品，到独立 CodeLlama-Python 基座与配套可定位模型资产；区分版本发布和评测排名；1 + 2 + 2 = 5 | 深入完成 | 已有覆盖：`PLATFORM-MODEL-REGISTRY` [Ch59 可执行组成](../../../../books/part-06-ai-infrastructure/59-model-registry.md#模型-artifact-的身份必须覆盖可执行架构而不只覆盖权重)，此发布不改登记原则 |
| [Phind-CodeLlama-34B v1 双制品](https://huggingface.co/Phind/Phind-CodeLlama-34B-Python-v1/blob/b6c254180307b532b3e9abce45c8fecf5b986e73/README.md) | 2023-08-26 | 同项目一次发布区分通用／Python 基座的 completion 工件；复现说明与被测资产 ID 不一致，影响评测采用；1 + 2 + 2 = 5 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 执行身份条件](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#数值可复算不等于复现了同一个实验)；不以复现脚本授权 Python 版自报排名 |

## 4. 证据与知识整合

### [WizardCoder-Python-34B-V1.0](https://huggingface.co/WizardLMTeam/WizardCoder-Python-34B-V1.0/blob/673525f6742b91b0c986d1b70840b761596e689b/README.md)

项目 08-26 公告与[同日公开讨论](https://huggingface.co/WizardLMTeam/WizardCoder-Python-34B-V1.0/discussions/2)给公开日期上界（讨论开启 11:29:17Z）；同日 [config](https://huggingface.co/WizardLMTeam/WizardCoder-Python-34B-V1.0/blob/42d8085fe4dfc38346f26788aa91a21135fc5809/config.json)明确基座为 `codellama/CodeLlama-34b-Python-hf`，架构为 `LlamaForCausalLM`，`torch_dtype` 为 `float16`。[索引](https://huggingface.co/WizardLMTeam/WizardCoder-Python-34B-V1.0/blob/42d8085fe4dfc38346f26788aa91a21135fc5809/pytorch_model.bin.index.json)483 个映射覆盖七个分片，同日两份版本树的七个 LFS OID 一致；这不是对文件实字节、加载成功或实测上下文的证明。六月 [WizardCoder v1](https://arxiv.org/abs/2306.08568v1)已提出代码 Evol-Instruct，八月是另一基座上的制品发布，不重算论文机制，也不用 2025 的 arXiv v2 倒填训练细节。

卡片自报 HumanEval pass@1 73.2，所引 3 月 GPT-4 报告和团队自己 08-26 API 结果分别为 67.0 与 82.0；不是等模型身份、等调用口径的对照。后来的 README 中的 HumanEval+/MBPP 条目也不倒填。因此只保留当日分发与带协议边界的自报，不能说超过当时的 GPT-4 或生产质量更好。

### [Phind-CodeLlama-34B v1 双制品](https://huggingface.co/Phind/Phind-CodeLlama-34B-Python-v1/blob/b6c254180307b532b3e9abce45c8fecf5b986e73/README.md)

[通用](https://huggingface.co/Phind/Phind-CodeLlama-34B-v1/blob/5628b57f5f8f1acddcf4823a9d035058d04a3275/README.md)及 Python 两张固定卡片列两个 base 的全量微调资产，属于同一 Phind 发布家族。公共讨论在北京时间 08-26 已可访问；作者当日说明是 completion 而非 chat。固定卡片的训练数据是私有指令—答案对，对外只给聚合描述及作者去污染声明，不能独立验去污染或用训练建议复现结果。

两张卡自报同名 HumanEval 指标 67.6/69.5，复现示例用采样、每题取一个 completion、生成后截断。但 [Python 固定卡的示例](https://huggingface.co/Phind/Phind-CodeLlama-34B-Python-v1/blob/b6c254180307b532b3e9abce45c8fecf5b986e73/README.md)硬写的是通用 v1 路径，不是 Python v1；不能把示例当 69.5 的可复现原协议，也不能与 WizardCoder 或 3 月 GPT-4 自报作等条件排序。后续 Phind v2 的工件与分数不属于本窗。

## 5. 缺口与下一步

- **本窗终态保留项：** 对 §2 受阻机构，仅在恢复同期带日期研究条目或原档时重开；原件和替代查询边界见[来源记录](../_sources/daily-20230827/DISCOVERY.md)。若取得 08-26 例外公告的官方记录、当期邮件或对应清单，按具名事件重开 arXiv，不回扫周五宽榜。需要 Phind 当日匹配 Python v1 的实际运行收据或逐题结果才可校准复现。缺口及未核验分数不用于正面证据、Books 或无遗漏断言。
- **授权限制：** 混元保持暂停；未访问、未用 Catchup。

## 6. 复核

复核者：主线程（非作者，2026-12-16 北京时间）。

复取 WizardCoder 固定模型卡、配置、索引与可见讨论，确认分片索引的 483 个张量映射至七分片，不签权重实读或加载；三个 HumanEval 数字没有建立匹配对照。直接取 Phind 两版固定卡和对应公开讨论的原时间，确认 Python 卡引用通用模型 ID；不采用自报排名、去污染或旧代码的复现承诺。核 Ch59 制品组成与 Ch66 实验执行身份，两项均已有覆盖，无需改书。抽查同期周末规则、08-25 邻榜三栏与原仓 Qwen-VL 的前后时钟作为限定，不把宽榜或近邻代本窗。§5 的受阻机构独立保留。

结论：通过
