# 2024-02-11 Daily：来源与筛选

窗口：北京时间 2024-02-10（UTC 02-09 16:00 至 02-10 16:00 前）；执行于 2026-12-03 +08:00。作者证据与首批校准对象，非独立验收。

## 周六 arXiv

[当窗周六回放](https://web.archive.org/web/20240210050251id_/https://arxiv.org/list/cs/new)实取 HTTP 200，H1 Computer Science，New/Cross/Replace 都仍标 Fri, 9 Feb 24，页首尾均显示 1–642；CDX digest `BR4WMAQJKUFIT5246ZNCIXGZZ4QG6AGD`，解压 SHA-256 `c796f488015c0363724856bb361a0a9ad6124d519fb71bd1e513d6e53196954c`，与[周五 05:08:10Z 榜](https://web.archive.org/web/20240209050810id_/https://arxiv.org/list/cs/new)同字节（369/55/218）。[同期日程](https://github.com/arXiv/arxiv-docs/blob/f5ae15ba6afd7151d45e950355595a2fc0875458/source/help/availability.md#L10-L51)无周六北京常规公开批次，不重用前窗条目，不用 Catchup。

[DataCite 原接口](https://api.datacite.org/dois)：`client-id=arxiv.content`，`query=registered:[2024-02-09T16:00:00Z TO 2024-02-10T15:59:59.999Z]`，页 1 每页 1 条，`meta.total=0`。前一日对照为 826，首条 `10.48550/arxiv.2402.05704` 登记 UTC 02-09 02:38:52。只支持本窗没有新增常规 CS 公告信号，不支持机构、全球首发或其他发布事件为零。

## 按需触发：llama.cpp

[官方主线查询](https://github.com/ggml-org/llama.cpp/commits/master/?since=2024-02-09&until=2024-02-11)按北京时间定界；GitHub API 为 403，改从原站 HTML 嵌入提交记录定位。当前窗 5 个：从前窗最后所见 02-09 13:00:59Z 的 #5428 后，到后窗第一条所见 02-11 10:16:22Z 的 #5425 前。用 PR 的 merged 事件时间，不把邻接变更计入当窗。

| 事件 | 证据及初判 |
| --- | --- |
| [Metal #5437](https://github.com/ggml-org/llama.cpp/pull/5437) | 合入 `2024-02-10T10:53:28Z`。[补丁](https://github.com/ggml-org/llama.cpp/commit/f026f8120f97090d34a52b3dc023c82e0ede3f7d.patch)只在 `ggml_metal_graph_compute` 加 `@autoreleasepool`，以局部临时对象引用生命周期应对作者报告的内存累积。不能外推 GPU tensor 泄漏全修或全后端通过。正确性变更拟深入，本次未复现。 |
| [CPU 可取消接口下游合入](https://github.com/ggml-org/llama.cpp/commit/4633d93af08d890ecd00fa6e4f61d76f21cded4c.patch) | llama.cpp 主线记录 `2024-02-10T07:29:21Z`，保存 callback 和 datum 于 CPU backend context，并在 cached plan 与 immediate compute 路径都填入 cplan。上游 [ggml #725](https://github.com/ggml-org/ggml/pull/725#event-11755822956)合入为 02-09 09:42:28Z，非本窗机制首发；仅当窗消费路径。不能由 setter 宣称 GPU 即时取消、抢占或回滚。不另计第二材料家族。 |
| [Vulkan #5427](https://github.com/ggml-org/llama.cpp/pull/5427) | 合入 `2024-02-09T18:30:19Z`。[补丁](https://github.com/ggml-org/llama.cpp/commit/4b7b38bef5addbd31f453871d79647fbae6bec8a.patch)给生成 SPIR-V 脚本加容量 64 的信号量。它改构建进程并发，不改变 shader 结果上线后的 GPU 图内并发，作为构建边界而非推理排程机制。 |
| [同步脚本](https://github.com/ggml-org/llama.cpp/commit/cd9aea63b577a83def84dbd6dcd90a6fa02af745)、[ggml 同步](https://github.com/ggml-org/llama.cpp/commit/43b65f5eb85e8741aba573a8f65bb8efad245d31) | 常规维护代表；帮助同步后端源或聚合已有变更，不替代具名上游证据，不为重复事件另计家族；本初判待独立抽检。 |

## 机构检索起点

用 `"February 10, 2024"`／`"2024-02-10"` 搭配模型、训练、多模态、推理、Agent 关键词与每日来源官方域名。OpenAI [Release Notes](https://help.openai.com/en/articles/6825453-chatgpt-release-notes)邻近的 Memory 为 02-13，不是本窗；社区帖子非官方技术正文，安全线索不展开攻击。检索未代替实际官方历史目录，当窗其余来源仍待核。混元未访问。小米 [Q1 公告](https://ir.mi.com/static-files/ad8fe815-6b9f-4ee5-bd3c-5a83c1c76f9a#page=3)把指定 MiMo 技术线首开源置于 2025 年。

恢复点：非作者校准 Metal 纠错、上游/下游日期及 Vulkan 构建代表排除；继续其他机构切片。Books 判断需比现文的对象与取消职责，实际运行或性能结论尚不存在。

## 续跑：源窗与证据

- 共享原件 `/private/tmp/asd240102-boards/20240210-20240210021807.html` 对应 [02:18:07Z 回放](https://web.archive.org/web/20240210021807id_/https://arxiv.org/list/cs/new?show=2000)，本地 SHA-256 `c42ce9cc4c2ec55804eaaaa7db6f035c38bf82d58b5e1e3d5f93764d981c4d38`，不是上面的 05:02:51Z 同字节件。H1 唯一，New/Cross-lists/Replacements 三段均为 Fri 02-09，页首/尾 1–642，各段条目 369/55/218。前一日遗留榜不送入本日逐项筛选。复查上述当窗 DataCite 原查询，HTTP 成功，`total=0,totalPages=0,page=1`。日程、快照与登记相互约束，结论只及本窗常规公告与登记。
- Metal #5437：复拉完整 commit patch，唯一修改是 `ggml-metal.m` 的 `ggml_metal_graph_compute` 函数入口和返回前各一行 pool 括号，旧调度顺序/计算未变。[原 issue #5436](https://github.com/ggml-org/llama.cpp/issues/5436) 在本窗 UTC 05:45:46 创建，报告者在 M1 上观察连续推理数百次时进程内存增长，加 pool 后自报千次请求用量稳定。未披露模型、精度、长度、batch、并发、具体内存指标和对照曲线；不支持定量收益、归因到具体 Metal 对象或设备内存保证。
- CPU 取消：完整 patch 中 callback/datum 初始化为空；cached plan 构造时从 backend context 取值，immediate compute 也在构造 cplan 时复制。setter 只改 context，不会改已生成计划中的旧值；本窗是上游能力的下游接入，不把 patch author date 当作下游公开日期。Vulkan 正版 patch 只改 `ggml_vk_generate_shaders.py`；辅助同步两项不单列。
- Books 对照：Ch42 `INFER-REQUEST-LIFECYCLE` 的“请求状态机”明确区分取消请求、执行停下与物理释放；本次 CPU 变更只接入其中的协作式停止能力，不提供请求级回收的新协议。Ch54 `INFER-GPU-MEMORY` 的“内存层次”及 workspace 峰值讨论的容量对象是 GPU backing/临时工作区；本次 Metal 的 host autorelease 修补不是新设备容量机制，也未证实独立的通用失败条件。保留精确实现与现象于日报，不新增 Books。

## 续跑：机构实际入口与停止边界

机构检索截至 2026-12-03 +08:00。主题只限模型、训练、推理、多模态和 Agent，日期查询优先当窗，其次两侧原始条目；不把目录未返回历史条目解释成零发布。

| ID | 实取范围、邻接与边界 |
| --- | --- |
| SRC-OPENAI | [Research index](https://openai.com/research/index/?page=15) 即使给定页码也仍返回 2026 卡片；[Release Notes](https://help.openai.com/en/articles/6825453-chatgpt-release-notes) 2024-01-10→02-13 Memory，[Sora 技术报告](https://openai.com/index/video-generation-models-as-world-simulators/) 02-15，不属本窗。DALL·E 3 C2PA 社区线索为 02-06，帮助页已改成[当前 provenance 合集](https://help.openai.com/en/articles/8912793-provenance-signals-in-content-processed-by-openai-tools)，未取得 02-10 Research 日期切片。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research) 当前页无 2024；[News 历史分页尝试](https://www.anthropic.com/news?page=16) 未取，定点核 [Alignment archive](https://alignment.anthropic.com/) 早期时段和 [01-14](https://www.anthropic.com/research/sleeper-agents-training-deceptive-llms-that-persist-through-safety-training)、[03-04 Claude 3](https://www.anthropic.com/news/claude-3-family) 原页。前者只作为窗外防御评估材料的日期对照。Archive 不是 Anthropic 全研究目录。 |
| SRC-GOOGLE-AI | [DeepMind publications 第 6 页](https://deepmind.google/research/publications/page/6/)目标附近按日从 02-12、02-11 到 02-08、02-06，无 02-10；[DeepMind Blog 第 9 页](https://deepmind.google/blog/page/9/)日期邻近的 Gemini 发布不属本窗。[Google Research Pubs](https://research.google/pubs/) 只有年份过滤和首批年份结果，02-10 原始公开日切片不可恢复；根据目标主题、官方站点及日期补检无正项。 |
| SRC-META-AI | [Research](https://ai.meta.com/research/) 现行入口与 [Blog 第 14](https://ai.meta.com/blog/?page=14)、[15](https://ai.meta.com/blog/?page=15) 页日期混排，不能视作按日穷尽。定点确认 [AI 内容标注](https://about.fb.com/news/2024/02/labeling-ai-generated-images-on-facebook-instagram-and-threads/) 公告 02-06，[Watermarking Makes Language Models Radioactive](https://ai.meta.com/research/publications/watermarking-makes-language-models-radioactive/) 页面 02-21，均非本窗。 |
| SRC-QWEN | [Blog 第 8 页](https://qwenlm.github.io/blog/page/8/)内当窗由 02-04 Qwen1.5 和 03-28 Qwen1.5-MoE 夹定；前者现页补入更晚型号，不能再造本日首发。第 9 页从 01-23 及更早开始，停止。 |
| SRC-DEEPSEEK | [DeepSeekMath v1](https://arxiv.org/abs/2402.03300v1)的 v1 提交 02-05，随后 v2 提交 02-06；均非 02-10 首次提交，本窗无此家族 arXiv 公告信号。再查 [官方仓主线](https://api.github.com/repos/deepseek-ai/DeepSeek-Math/commits?since=2024-02-07T16%3A00%3A00Z&until=2024-02-12T16%3A00%3A00Z&per_page=30)，第一页仅三条，无续页：UTC 02-09 07:23:28 `db877ab`、02-11 14:45:44 `32b2faf`、02-11 14:51:06 `555ba27`，皆窗外。源码库只覆盖这一主线，不代替历史官方网站全切片。 |
| SRC-MOONSHOT | [Kimi 平台 Blog](https://platform.kimi.com/blog)公开目录没有 2024 记录，[MoonshotAI 项目入口](https://github.com/MoonshotAI)与作者 [Mooncake v1](https://arxiv.org/abs/2407.00079v1)确认该线索提交不早于 06-24，不作为本窗候选，也不证明全站无记录。 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)和[现行发布说明](https://docs.z.ai/release-notes/new-released)未取得当窗原件。[ChatGLM3 主线当窗 API](https://api.github.com/repos/zai-org/ChatGLM3/commits?since=2024-02-09T16%3A00%3A00Z&until=2024-02-10T15%3A59%3A59Z&per_page=30)第一页无提交，[GLM-4 官方仓](https://github.com/zai-org/GLM-4)非当窗开源材料。 |
| SRC-BYTEDANCE-SEED | [官方论文目录](https://seed.bytedance.com/en/public_papers)页面正文未返回 2024 切片；[项目入口](https://github.com/ByteDance-Seed)与官方站点的日期主题补检未定位当窗原件。 |
| SRC-BAIDU-ERNIE | [旧技术博客](https://ernie.baidu.com/blog/zh/)目前回到新模型首页，[ERNIE 仓](https://github.com/PaddlePaddle/ERNIE)现入口指 4.5；早期一代的当窗正式技术正文或档案未定位。 |
| SRC-MINIMAX | [英博客](https://www.minimax.io/blog)、[中文博客](https://www.minimax.cn/blog)、[Agent Tech Blog](https://code.minimax.io/docs/techblog)当前页均未到本窗；[官方招股书「OUR KEY MILESTONES」](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/1231/2025123100025.pdf)印刷页 202 将 abab6 发布列为 2024 年 1 月，下一个所列 2024 里程碑是 4 月；月级目录不覆盖每日技术事件。 |

未见 MLCommons/HELM/会议、编译器或其他注册按需入口的具名当窗触发；已有 llama.cpp 触发单列，不能因 Vulkan 排除删去。原始发现说明保留在前；本节是对旧作者待办的追加处置。原站未暴露本窗档案的范围见报告 §5，不能以当窗零命中替代。
