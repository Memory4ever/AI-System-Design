# Daily Research — 2024-10-07

**规范：** V3
**窗口：** 2024-10-06 ～ 2024-10-06
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T21:55:45+08:00

## 1. 结论

本窗唯一候选是 GLM-4 推理演示的兼容修订。主干在两个调用点移除 vLLM 0.6.2 已不接受的参数。代码差分和公开推送已证，实际启动、模型结果和服务性能仍需各自验证。此项完成深入审阅，Books 为仅报告。

arXiv 本窗无普通批次。490 New、61 Cross、376 Replacement 属较早的星期五原榜，只作日界证据。CogVideoX 另有一份改变 I2V 读帧长宽处理的补丁，目标日公开身份尚未证实。候选已完成独立复核。[时间和证据记录](../_sources/daily-20241007/SOURCE_EVIDENCE.md)

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research 同期回放](https://web.archive.org/web/20241006172616id_/https://openai.com/research/)、[新闻 RSS](https://openai.com/news/rss.xml) 10-02～10-10 段、[API 历史](https://developers.openai.com/api/docs/changelog)、[SDK 工件历史](https://pypi.org/pypi/openai/json) 10-03～10-09。 | 受阻 | 回放为主题精选；RSS/PyPI 已证相邻更新，无同日新发布。原完整日级研究目录未取得。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)、[10-05 当时 News](https://web.archive.org/web/20241005154845id_/https://www.anthropic.com/news)、[10-07 当时 News](https://web.archive.org/web/20241007224848id_/https://www.anthropic.com/news)、[API release 史](https://platform.claude.com/docs/en/release-notes/overview)与 [SDK](https://pypi.org/pypi/anthropic/json)。 | 受阻 | 两侧 News 均以 09-19 Contextual Retrieval 为最新，SDK 相邻版本可核。同期 Research 独立日目录未得。 |
| SRC-GOOGLE-AI | [DeepMind Publications 第4页](https://deepmind.google/research/publications/page/4/)、[Blog 第9页](https://deepmind.google/blog/page/9/)、[Google Research 2024 论文](https://research.google/pubs/?category=2024)与[博客](https://research.google/blog/?category=2024)、[Vertex](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/release-notes)和 [Gemini](https://ai.google.dev/gemini-api/docs/changelog)的 10 月切片。 | 受阻 | 窗口邻近的产品日志为 10-04→10-09，Research 年筛无同期逐日索引。已停身份保持停止。 |
| SRC-META-AI | [Research](https://ai.meta.com/research/)、[新闻第9/10页](https://ai.meta.com/blog/?page=9)、[10 月工程目录](https://engineering.fb.com/2024/10/)、[Llama Models 主干](https://github.com/meta-llama/llama-models/commits/main/?since=2024-10-05&until=2024-10-07)和 [小版本工件](https://pypi.org/pypi/llama-models/json)。 | 受阻 | 工程记录 10-02、03、15、22；主干空，0.0.40 首件为 BJT 10-05。没有同期 FAIR Publications 日档。 |
| SRC-QWEN | [Blog 第6页](https://qwenlm.github.io/page/6/)与 [Qwen2-VL 原文](https://qwenlm.github.io/blog/qwen2-vl/)、[Qwen2.5](https://github.com/QwenLM/Qwen2.5/commits/main/?since=2024-10-05&until=2024-10-07)、[原 Qwen2-VL 更名主干](https://github.com/QwenLM/Qwen3-VL/commits/main/?since=2024-10-05&until=2024-10-07)与 [72B AWQ 工件](https://huggingface.co/api/models/Qwen/Qwen2-VL-72B-Instruct-AWQ/commits/main)。 | 已检查 | 主干过滤无记录，所核权重版本早于本窗。 |
| SRC-DEEPSEEK | [官方来源](https://www.deepseek.com/)、[API 历史](https://api-docs.deepseek.com/updates/) 09-05→12-10、[V2 主干过滤](https://github.com/deepseek-ai/DeepSeek-V2/commits/main/?since=2024-10-05&until=2024-10-07)与 [V2.5 工件历史](https://huggingface.co/api/models/deepseek-ai/DeepSeek-V2.5/commits/main)。 | 已检查 | 主干无事件，V2.5 在 10-08 的已见项只有元数据，窗内无独立工件。 |
| SRC-MOONSHOT | [Platform Blog](https://platform.kimi.com/blog)、[历史日志](https://platform.kimi.com/blog/posts/changelog) 09-30→11-04、[组织仓](https://github.com/orgs/MoonshotAI/repositories)。 | 已检查 | 09-30 联网搜索和文件管理均在前窗，本窗未见独立技术条目。 |
| SRC-TENCENT-HUNYUAN | 用户指定的全源及已识别同身份停止保持。 | 受阻 | 等用户解除停止、原入口可用后定点恢复。 |
| SRC-ZAI | [Research 首屏](https://www.zhipuai.cn/zh/research)与[第2页](https://www.zhipuai.cn/zh/research?page=2)、[新闻第3页](https://www.zhipuai.cn/zh/news?page=3) 09-12→10-28、[发布史](https://docs.z.ai/release-notes/new-released)、[GLM-4 主干](https://github.com/zai-org/GLM-4/commits/main/?since=2024-10-05&until=2024-10-07)与 [CogVideo 主干](https://github.com/zai-org/CogVideo/commits/main/?since=2024-10-05&until=2024-10-07)。 | 受阻 | GLM-4 已核本日公共推送。CogVideo 的确切先公开与同期旧 Research 目录保留。 |
| SRC-BYTEDANCE-SEED | [Research](https://seed.bytedance.com/en/research)、[论文目录](https://seed.bytedance.com/en/public_papers)、[组织仓](https://github.com/ByteDance-Seed)及 2024 两类目录分页 0/20/40/60。 | 受阻 | 论文 19/18/10/0、博客 2/0/0/0，接口声明总量 52/31；可见日期与缺额分别记。 |
| SRC-BAIDU-ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/)、[ERNIE 版本](https://github.com/PaddlePaddle/ERNIE/releases)、[主干过滤](https://github.com/PaddlePaddle/ERNIE/commits/main/?since=2024-10-05&until=2024-10-07)、[千帆历史](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj)。 | 受阻 | 主干过滤为空，原旧技术目录邻档为 2025-06。 |
| SRC-XIAOMI-MIMO | [官方站](https://mimo.xiaomi.com/)、[组织](https://github.com/XiaomiMiMo)、[首期技术原稿](https://arxiv.org/abs/2505.07608v1)。 | 不适用 | 系列可核初始技术材料是 2025 年。 |
| SRC-MINIMAX | [英文技术目录](https://www.minimax.io/blog)、[中文技术目录](https://www.minimaxi.com/blog)、[组织](https://github.com/MiniMax-AI)、[独立技术博客](https://code.minimax.io/docs/techblog)和双语 news 8/9/10 页。 | 受阻 | 双语实际均为 6/5/0；英文早到 2025-02，中文早到 2024-10-23，邻档仍在 2025-05。早期 Video-01 原记录不能补齐本窗。 |
| SRC-ARXIV | [10-06 00:21Z](https://web.archive.org/web/20241006002116id_/https://arxiv.org/list/cs/new)和[10:59Z](https://web.archive.org/web/20241006105944id_/https://arxiv.org/list/cs/new)原渲染相同，头部 Friday 4 October、490/61/376；[Monday 7 October 新榜](https://web.archive.org/web/20241007101613id_/https://arxiv.org/list/cs/new)457/72/391。DataCite 当窗 0、后窗 901。 | 已检查 | 官方历史日程和原件界定窗内无普通公告，不对旧 927 个条目重筛全文。 |
| 表外：[Inflection-Intel](https://newsroom.intel.com/artificial-intelligence/inflection-ai-intel-launch-enterprise-ai-system) | 只核 Inflection 3.0 与 Gaudi 联合发布的同期原材料。 | 已检查 | 联合公告标 10-07 美国当地日期，属后窗。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [GLM-4 推理演示适配新版 vLLM 的构造接口](https://github.com/zai-org/GLM-4/commit/3e7735d4f75a3bd5accab6d4970db409997ccf1b) | 2024-10-06 | 修正旧构造参数在目标依赖中消失后的演示入口，明确模型工件和后端接口分账。1 + 2 + 1 = 4 | 深入完成 | 仅报告：既有模型演示对特定后端版本的兼容范围 |

## 4. 证据与知识整合

### [GLM-4 推理演示适配新版 vLLM 的构造接口](https://github.com/zai-org/GLM-4/commit/3e7735d4f75a3bd5accab6d4970db409997ccf1b)

[UTC06 当期公共事件](https://data.gharchive.org/2024-10-06-6.json.gz)关联公开主支前后 SHA 和北京时间 14:09:11 的推送。[精确补丁](https://github.com/zai-org/GLM-4/commit/3e7735d4f75a3bd5accab6d4970db409997ccf1b.patch)四文件中，`glm_server.py`、`vllm_cli_demo.py` 均移除 `engine_use_ray=False`，保各自 `worker_use_ray` 值。固定 [vLLM 0.5.4](https://github.com/vllm-project/vllm/blob/v0.5.4/vllm/engine/arg_utils.py#L875-L890) 的 `AsyncEngineArgs` 有前一字段，[0.6.2](https://github.com/vllm-project/vllm/blob/v0.6.2/vllm/engine/arg_utils.py#L92-L108) 已无该构造字段。依赖文件把 vLLM 目标写在注释中，未固定环境或验证启动，不能由删除一个旧参数签发完整兼容。

Transformers 演示移去 tokenizer 加载的显式 `encode_special_tokens=True`。标题称改 tokenizer 文件，实际四文件未改独立 tokenizer 实现。未执行特殊 token 往返，也未量化 Ray 行为、权重能力或请求性能。此处是指定应用入口的版本变化，没有新长期论点入 Books。

## 5. 缺口与下一步

- **本窗终态保留项。** 下列具体外部限制不用于正面证据、Books 或无遗漏断言；取得[来源记录](../_sources/daily-20241007/SOURCE_EVIDENCE.md)对应的同期原件后只定点重开。
- CogVideoX 精确 `e169e7b0451ca27a7d92147475582b409ec9a0ee` 有 I2V 预处理差分，但目标日公开证据缺失。两个官方主页回放加当日公共仓事件均只给先前 HEAD。若取得能明确绑定精确 SHA 与目标日公开分支的事件或可读原代码快照，只重开该身份。它当前不支持候选、Books 或全面覆盖断言。
- §2 机构级保留需能恢复同期原目录、具日期的同源技术材料或 Seed 历史缺额。混元整源及已停 OpenReview 身份保持停止，取得允许与原件后才定点处理。
- **窗外移交。** Inflection 联合发布与 OpenAI SDK 1.51.1 按后窗实际归属。

## 6. 复核

复核者：/root（非作者）。

结论：通过

独立核对 arXiv 本窗与下一批原榜、原始注册计数、14 个每日行与 Inflection 触发边界。唯一候选回到 GitHub Archive 的公共主支事件、四文件补丁与两版 vLLM 构造定义。三个具名排除或保留分别抽检了晚一天的 SDK、前一天同文件 PR 和未确认公开时钟的 e169 修订；机构抽检覆盖效期、主干过滤、历史新闻及 Seed 分页停止，未把空响应推广到未见分支或不可得目录。V3、内部 Markdown 路径及 Git 空白检查通过。Books 无写入。
