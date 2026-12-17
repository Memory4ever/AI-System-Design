# Daily Research — 2023-08-07

**规范：** V3
**窗口：** 2023-08-06 ～ 2023-08-06
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-12T11:00:22+08:00

## 1. 结论

本窗为北京时间 2023-08-06。arXiv 同期日历无常规批次，已查官方延期入口未见本窗例外；美东周日夜间的相邻常规批次对应北京 8 月 7 日，不能移入本窗。独立于 arXiv，1 个落窗发布家族通过标准审阅与独立复核：llama.cpp 为 CUDA K-quants 调整预填充矩阵路径，省掉部分反复执行的处理，但权重量化格式及共享内存容量限制可前移的工作。Ch49 已解释这类执行取舍，未为此版本另改 Books。GPTBot 日期和部分机构历史档案受限，不计作零命中。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/) 定点补检；[ChatGPT 历史更新](https://help.openai.com/en/articles/6825453-chatgpt-release-notes) 核 08-03 至 08-09；GPTBot 核旧路由、档案与现行文档 | 受阻 | GPTBot 缺能定首公开日的同期正文和发布记录，见 §5 |
| SRC-ANTHROPIC | [Alignment 历史索引](https://alignment.anthropic.com/) 2023-08 两项同家族原件均 08-08；[新闻原目录](https://www.anthropic.com/news?subjects=alignment) 邻接记录 07-26、08-09 | 已检查 | 未见落窗研究；限已查栏目与题目 |
| SRC-GOOGLE-AI | [DeepMind 日历交界](https://deepmind.google/blog/page/10/) 到 7、8 月；[Google Research 8 月归档第 2 页](https://research.google/blog/2023/08/?page=2) 为末页，最早 08-03；[论文入口](https://research.google/pubs/) 按本窗日期与模型/系统主题定点检索 | 已检查 | 未见落窗原件；论文检索非全目录归档 |
| SRC-META-AI | [FAIR Publications](https://ai.meta.com/research/publications/) 日期与主线主题定点检查；[AudioCraft 原件](https://about.fb.com/news/2023/08/audiocraft-generative-ai-for-music-and-audio/) 08-02，研究博客列 SeamlessM4T 08-22 | 已检查 | 未见落窗同系列事件；限定点范围 |
| SRC-QWEN | [初代发布日志](https://github.com/QwenLM/Qwen#news-and-updates) 08-03 至 08-21，按北京窗查主线 9 条；WebUI 包装与文档、模板更改不入选 | 已检查 | 现存 HF `main` 不含 8 月快照；不据此断言历史制品全覆盖 |
| SRC-DEEPSEEK | [现行模型目录](https://deepseek.com/en/transparency/) 与 [DeepSeek-Coder 早期 artifact](https://huggingface.co/api/models/deepseek-ai/deepseek-coder-33b-base) 和技术报告定点核实，artifact 仓库建于 2023-10-28 | 已检查 | 未见落窗公开材料；不由仓库日期推断公司成立日或所有早期内容 |
| SRC-MOONSHOT | [Kimi 平台博客](https://platform.kimi.com/blog) 可见末端为 2024 年，[公开研究索引](https://github.com/MoonshotAI) 与火山备案定位未恢复同期正文 | 受阻 | 欠 2023-08 公司公开研究/发布档案，见 §5 |
| SRC-TENCENT-HUNYUAN | 按本次授权保持暂停；未访问、未恢复 | 受阻 | 本次不覆盖，不作零命中 |
| SRC-ZAI | [中文 Research](https://www.zhipuai.cn/zh/research) 未提取历史榜；[ChatGLM2 官方更新](https://github.com/zai-org/ChatGLM2-6B#更新信息) 及代码/模型仓库查窗未见发布信号 | 受阻 | 已核 ChatGLM2 切片，未恢复机构同期公开研究目录，见 §5 |
| SRC-BYTEDANCE-SEED | [团队论文目录](https://seed.bytedance.com/en/public_papers) 加 `year=2023` 返回仍从 2026 开始；上游[火山方舟回顾](https://docs.volcengine.com/docs/in-depth-report/2023-the-yearof-volcano-engines-volcano-engines?lang=en) 证实已有 6 月云雀条目 | 受阻 | 不能将后来的研究目录或同期团队存在当作 08-06 发布记录，见 §5 |
| SRC-BAIDU-ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/)、[当期技术赛归档](https://cti.baidu.com/2023/index.html) 与公司报告；现行 ERNIE repo 查窗未返主线记录 | 受阻 | 当前入口不覆盖当期 ERNIE 3.5 研究/技术公告，见 §5 |
| SRC-XIAOMI-MIMO | [小米技术开源与里程碑](https://tech.mi.com/opensource) 标首个 MiMo 推理大模型于 2025 年开源 | 不适用 | 本窗早于 MiMo 来源适用期，不推断小米其他研究 |
| SRC-MINIMAX | 中英文博客、GitHub 与 Agent Tech Blog；[公司历史里程碑](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/1231/2025123100025.pdf) 夹住已知 2023 年 5、6、9、11 月发布 | 已检查 | 只覆盖可恢复的已知发布及定点检索，不等于历史日级目录 |
| SRC-ARXIV | [2023-08-03 同期日历](https://raw.githubusercontent.com/arXiv/arxiv-docs/5f9f48f0258fb8d961674381e3e532062b1c6ea4/source/help/availability.md)、[同期官方博客](https://blog.arxiv.org/2023/08/08/attention-submitters-mailing-deferred-august-17th-2023/)；定点核 2 个 v1 与 1 个 Replacement 日期碰撞，均无落窗公告依据 | 已检查 | 无常规批；未取得历史状态存档，不断言无临时批，见 §5 |
| SRC-LLAMA-CPP | [08-06 北京窗主线](https://api.github.com/repos/ggml-org/llama.cpp/commits?since=2023-08-05T16:00:00Z&until=2023-08-06T16:00:00Z&per_page=100) 3 条，交叉核两个确版 Release、PR、邻版差异 | 已检查 | 1 家族 1 个入选发布，另邻版转换器与交互修复不构成新的推理设计 |
| SRC-OPENREVIEW | 按需定点查 [KDD Cup 作者稿](https://openreview.net/pdf?id=K4h7LbK6SK#page=1)，读完整摘要后排除通用生成/系统增量 | 已检查 | 论坛/API 验证未通过；日期不影响范围排除，不冒用封面日 |
| 表外：[SIGGRAPH](https://s2023.siggraph.org/program/technical-papers/index.html) | 查 2023 Technical Papers 正式出版批，论文集 07-23 | 已检查 | 08-06 Fast Forward 和会议展示不重新计算首公开 |
| 表外：[KDD](https://www.kdd.org/kdd2023/) | 主会 Crossref `published` 08-04，08-05 官网已标论文集可用；另看 08-06 议程及具名 workshop | 已检查 | 会议开幕不代替正文上线；未扩扫全站 |
| 表外：[medRxiv 眼科预印本](https://www.medrxiv.org/content/10.1101/2023.07.31.23293474v1.full) | 只追公开日期疑似落窗的具名原件，审题摘后排除眼科应用 | 已检查 | 不进入临床结论或医疗细节 |

原始时间、查询停止点、筛选和恢复证据见[来源记录](../_sources/daily-20230807/DISCOVERY.md)。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [llama.cpp `master-f514d1b`](https://github.com/ggml-org/llama.cpp/releases/tag/master-f514d1b) | 2023-08-06 | 非 K-quants 已采用装载阶段摊销；本次把面向计算瓶颈的重排扩至 CUDA K-quants，并暴露 q3_K 的共享内存限制，值得比较低位格式如何改变 prefill 核的选择；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`INFER-TENSORRT-LLM` [Ch49 执行路径](../../../../books/part-05-inference-system/49-tensorrt-llm.md#从表示压缩到可执行路径) |

## 4. 证据与知识整合

### [llama.cpp `master-f514d1b`](https://github.com/ggml-org/llama.cpp/releases/tag/master-f514d1b)

[发布 API](https://api.github.com/repos/ggml-org/llama.cpp/releases/tags/master-f514d1b) 的 `published_at=2023-08-05T16:54:36Z`，即北京 08-06 00:54:36。[PR #2525](https://github.com/ggml-org/llama.cpp/pull/2525) 开帖在北京 08-05，合入和发布在 08-06；不把开帖搬入本窗，也不重复计数。审阅对象是[发布对应补丁](https://github.com/ggml-org/llama.cpp/commit/f514d1b306e1114c2884fcb25dd9bd48ae64ba32)，父提交 `332311234a0aa2974b2450710e22e09d90dd6b0b` 是代码前态，不等于作者计时的 `master` 已定位到该 SHA。

- **机制。** [CUDA 矩阵路径](https://github.com/ggml-org/llama.cpp/blob/f514d1b306e1114c2884fcb25dd9bd48ae64ba32/ggml-cuda.cu#L4660) 把激活另量化成 `q8_1`；[装载与计算](https://github.com/ggml-org/llama.cpp/blob/f514d1b306e1114c2884fcb25dd9bd48ae64ba32/ggml-cuda.cu#L3272) 将部分量化 scale 转换移到 tile 装载，在后续多个点积中复用；需要 block sum 时则保留成对数据。`q4_K` 在装载时拆 scale/min 元数据，`q3_K` 也提前处理 scale，但[低位与高位掩码的组装](https://github.com/ggml-org/llama.cpp/blob/f514d1b306e1114c2884fcb25dd9bd48ae64ba32/ggml-cuda.cu#L2631) 仍在内层，作者明确指出共享内存预算。不是增加一套新量化格式，也不等于全部解包消失。[分派](https://github.com/ggml-org/llama.cpp/blob/f514d1b306e1114c2884fcb25dd9bd48ae64ba32/ggml-cuda.cu#L5481) 对满足形状约束的单列走向量分支；矩阵低位路径还受开关及参与 GPU 的 DP4A 能力约束，不合则可走 cuBLAS。补丁也触及向量 helper，不推导 Decode 行为或输出逐位不变。
- **对照与边界。** [作者 PR `pp` 表](https://github.com/ggml-org/llama.cpp/pull/2525) 的同格式 7B `q4_k_s`，RTX 3090 为 960→1696 tok/s，P40 为 240→772 tok/s，只表示作者所报的 prompt-processing 对照。具体权重身份、基线 SHA、prompt 长度、batch、CUDA/运行配置和重复/不确定性 `Not Disclosed`；请求输出长度、并发与 SLO 不属于这项 `pp` 计量，不能从表中获得。如与同帖维护者的 3090 Ti / WSL2、`wiki.test.103` 前 103 行（6144 tokens）测试比较，GPU、部分格式及测法都不能假定相同，维护者也报告计时波动。cuBLAS 粗略数值不是配平对照；无数值等价、质量、Decode、TTFT 或服务结论。未运行或复现实验。

**Books 已有覆盖。** [`INFER-TENSORRT-LLM` Ch49「从表示压缩到可执行路径」](../../../../books/part-05-inference-system/49-tensorrt-llm.md#从表示压缩到可执行路径) 已区分存储压缩、热路径转换开销和真实执行收益，并要求按实际 kernel 与运行阶段验证；同章[融合范围与调度粒度都受真实资源约束](../../../../books/part-05-inference-system/49-tensorrt-llm.md#融合范围与调度粒度都受真实资源约束) 已解释把工作搬到片上仍受容量与调度限制。确版新增的具体例证是哪些 K-quant 字段能随 tile load 摊销，以及 q3_K 为什么保留部分内层组装。它为现有论点提供历史例子，但没有量出可复用的形状、共享内存或端到端交叉阈值，也不改变书稿的选择条件；保留在日报，不新增书段或当成 TensorRT-LLM 特性。

## 5. 缺口与下一步

外部缺口均为本窗**终态保留项**，不进入候选，不用于正面证据、Books 或无遗漏断言；以下为定点重开条件：

- **GPTBot**：[旧官方路由抓取](https://web.archive.org/web/20230807040031id_/https://platform.openai.com/docs/gptbot) 在北京 08-07 且只存渲染壳；[现行原文](https://developers.openai.com/api/docs/bots) 无 2023 年首发日，当期外部报道不能反推 08-06。得到含原始正文的同期快照、官方发布日志或能界定原文首次部署日的记录，再只重开 GPTBot 的日期和治理判断。
- **当期机构发布档案**：[Moonshot 平台博客](https://platform.kimi.com/blog)、[智谱 Research](https://www.zhipuai.cn/zh/research)、[Seed Publications](https://seed.bytedance.com/en/public_papers)、[ERNIE 技术博客](https://ernie.baidu.com/blog/zh/) 未恢复可核的目标日档。已有资料分别只支持较晚目录、ChatGLM2 切片、云雀 6 月背景和 ERNIE 3.5 邻近发布，不能替代当期原件。取得任一源 8 月 6 日带日期的官方目录、项目发布/技术原件或可核的存档后，仅重开该源的相应主线切片。
- **arXiv 例外路径**：同期日历和官方博客未见窗内例外；[实时状态页](https://status.arxiv.org/) 没有同期事故档案，不能据此绝对排除临时补发。取得落窗带时区的官方例外通知、邮件 New/Cross/Replacement 抬头或个案的当期公告原件后，只重开相应类别/事件。
- **本次暂停**：`SRC-TENCENT-HUNYUAN` 仅用户另行授权才重开；不抵作已覆盖。

## 6. 复核

复核者：主会话（非本报告作者）

结论：通过

核唯一候选、此前相似的非 K-quants 路径、#2491 纠错与邻版区别；从发布 HTML 和 PR 的原始 `datetime` 复算北京窗口，读精确补丁与原 PR 及维护者讨论，确认测量只支持 prompt processing、不能外推 Decode 或 serving。对读 Ch49 装载和片上预算两处，不改 Books。来源抽核为官方 arXiv 日程及延期告知、Qwen 当期工具包装样本、SIGGRAPH 的实际出版与会议区别、GPTBot 空壳记录；细分机构历史材料以 §2/§5 的实际具名证据及恢复范围验收，非重跑所有检索。校验器没有替代上述语义检查。
