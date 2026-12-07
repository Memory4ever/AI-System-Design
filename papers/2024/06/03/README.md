# Daily Research — 2024-06-03

**规范：** V3
**窗口：** 2024-06-02 ～ 2024-06-02
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T08:42:28+08:00

## 1. 结论

- NVIDIA 开放 NIM 容器部署，按 1.0.0 留出模型、硬件、LoRA 和监控边界。ACE 云端上线的是分开的语音、语言、面部动画与渲染服务；RTX PC 的新模型及其他端侧组件仍处不同发布阶段。
- arXiv 没有本窗的新公告批次。日内原档仍为 5 月 31 日批，下一批在北京时间 6 月 3 日。当天 DOI 登记为零。项目候选共 3 个，1 深入、2 标准，均仅报告。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [本窗 News 原档](https://web.archive.org/web/20240602135242id_/https://openai.com/news/) 与 [RSS](https://openai.com/news/rss.xml)、[API 日期日志](https://developers.openai.com/api/docs/changelog)、Python 包首文件 | 已检查 | 可见发布止于此前角色，覆盖原档与对应版本，不推未捕获页面。 |
| SRC-ANTHROPIC | [News 前邻档](https://web.archive.org/web/20240601091800id_/https://www.anthropic.com/news) 至日内 CDX，平台日志 05-30→06-20，Python 首文件 | 受阻 | 目标日原 News 目录未留档，前邻可见最新 Tool Use GA 属早期。 |
| SRC-GOOGLE-AI | [Research 6 月](https://research.google/blog/2024/06) 与 5 月目录、DeepMind [论文 p4](https://deepmind.google/research/publications/page/4/) 和 [Blog p9](https://deepmind.google/blog/page/9/)，Gemini/Vertex 两通道 | 已检查 | Research 6 月可见最早 06-04，Vertex 05-31 角色在窗外；只覆盖可见段。 |
| SRC-META-AI | [News 前档](https://web.archive.org/web/20240527150326id_/https://ai.meta.com/blog/) 与 [后档](https://web.archive.org/web/20240602200026id_/https://ai.meta.com/blog/)、6 月 Engineering、Llama 3 与 Recipes main | 受阻 | 目标日目录未恢复，后档对应 BJT 06-03 04:00。所查分支日内返回空。 |
| SRC-QWEN | [博客 p7](https://qwenlm.github.io/page/7/) 06-06→05-11，p8 更早，Qwen 历史仓 main 与 Qwen-VL master | 已检查 | 两分支有界返回空。06-06 角色不提前。 |
| SRC-DEEPSEEK | [API 更新](https://api-docs.deepseek.com/updates/) 05-17→06-14，V2、Coder、MoE 官方 main | 已检查 | 三分支当窗空，只覆盖所列渠道。 |
| SRC-MOONSHOT | [平台 Changelog](https://platform.kimi.com/blog/posts/changelog) 05-29→06-28，网站与 Cookbook master 日界 | 已检查 | 两分支返回空，原博客历史辅助查询不可用，平台字段与博客发布范围分别限。 |
| SRC-TENCENT-HUNYUAN | 已明确停止的全来源 | 受阻 | 未访问；用户明确恢复或补可信原件及授权后定点处理。 |
| SRC-ZAI | [研究](https://www.zhipuai.cn/zh/research)、[发布日志](https://docs.z.ai/release-notes/new-released) 现有覆盖，ChatGLM3、GLM-4、CogVideo、CogVLM2 main 日界 | 受阻 | 四分支均空；2024-06 旧研究目录不可恢复。 |
| SRC-BYTEDANCE-SEED | [2024 论文目录实页](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&page_token=20&count=20&order_desc=true) 偏移 0/20/40/60，博客同范围，decoupleQ main | 受阻 | 论文 47/52、技术博客 2/31，缺目录尾部。Seed-TTS 06-04 目录角色在窗外。 |
| SRC-BAIDU-ERNIE | [版本史](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj)、[技术博客](https://ernie.baidu.com/blog/zh/) 和默认 release/v1.5，qianfan 首发文件 | 已检查 | 0.3.14 之前已分发，本窗无新首发文件。当前目录不等于该日全量。 |
| SRC-XIAOMI-MIMO | [官方机构首页](https://mimo.xiaomi.com/) 可见资料始于 2025 年 | 不适用 | 当日没有可适用的机构技术发布入口。 |
| SRC-MINIMAX | [中文旧目录](https://www.minimaxi.com/api/news?page=9&locale=zh) 及 [英文旧目录](https://www.minimax.io/api/news?page=9&locale=en)，各到 p10 空页 | 受阻 | 中文最早 2024-10、英文最早 2025-02，本日旧原目录未恢复。 |
| SRC-ARXIV | 官方 [本窗前部原榜](https://web.archive.org/web/20240601160251id_/https://arxiv.org/list/cs/new)、[窗末原榜](https://web.archive.org/web/20240602155816id_/https://arxiv.org/list/cs/new) 同一 Friday，DataCite 日界零、官方 OAI noRecordsMatch、历史公告时区 | 已检查 | 无新批，周内仍在读的旧榜数量与本日新候选分开。分区回放另有 TLS 限制，不影响已证的公告日程边界。 |
| 表外：[NVIDIA COMPUTEX 原发布包](https://nvidianews.nvidia.com/online-press-kit/computex-2024-news) | 北京时区同日 keynote、NIM/ACE 精确正文与对应版本文档，另外定位 Spectrum-X、RTX AI PC、KServe 及厂商公告 | 已检查 | 限本场证据，路线图、demo 和广泛可用分别计。 |
| 表外：[PyPI 发布索引](https://pypi.org/) | OpenAI、Anthropic、Google Generative AI、Qianfan 四个发行文件记录在北京时间日界内查首件 | 已检查 | 四包均无当窗首件；不替 API 发布证据。 |
| SRC-KSERVE | [当日厂商集成说明](https://web.archive.org/web/20240602132109id_/https://blogs.nvidia.com/blog/kserve-nim-inference/)、[当日 NVIDIA 示例变更](https://github.com/NVIDIA/nim-deploy/commit/ed6603b04469b5ae62a6beabc0d192db60721656)及 KServe master 与正式版本 | 已检查 | 当日公开的是带初版镜像与缓存路径的部署样例；项目控制器 v0.13.0 于 06-05 正式发布。 |
| SRC-OPENREVIEW | 当前仅处理明确有当日原件的主题线索 | 未触发 | 已有 Google OpenReview 停点继续生效，未访问。 |

[原始日期、来源和停止位置](../_sources/daily-20240603/SOURCE_EVIDENCE.md)

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [NVIDIA NIM：首批正式可部署版本](https://nvidianews.nvidia.com/news/nvidia-nim-model-deployment-generative-ai-developers) | 2024-06-02 | 可下载容器的受支持模型、引擎与监控边界独立于云端体验目录。2 + 2 + 2 = 6 | 深入完成 | 仅报告 |
| [NVIDIA ACE：云端与端侧组件的发布阶段](https://nvidianews.nvidia.com/news/digital-humans-ace-generative-ai-microservices) | 2024-06-02 | 将语音、语言模型、语音驱动动画与渲染分开，云端服务与本机组件按各自发布状态验。2 + 2 + 1 = 5 | 标准完成 | 仅报告 |
| [GB200 NVL2：面向单节点扩展的参考设计](https://nvidianews.nvidia.com/news/computer-industry-ai-factories-data-centers) | 2024-06-02 | Blackwell 加入 MGX 的单节点规模，保机内互连和集群节点间选择的边界。2 + 2 + 1 = 5 | 标准完成 | 仅报告 |

## 4. 证据与知识整合

### [NVIDIA NIM：首批正式可部署版本](https://nvidianews.nvidia.com/news/nvidia-nim-model-deployment-generative-ai-developers)

3 月一方技术说明已公开 API 服务、容器、Helm 及各模型所选推理引擎，[本日准确公告](https://web.archive.org/web/20240602122013id_/https://nvidianews.nvidia.com/news/nvidia-nim-model-deployment-generative-ai-developers) 的差额是可下载的正式渠道。1.0.0 段把首版范围明列为 Llama 3 8B/70B Instruct、Mistral 7B Instruct v0.3、Mixtral 8x7B v0.1 与 8x22B v0.1；云端 40+ 可试端点另计。生产部署走 AI Enterprise，开发者计划内研究开发免费通道公告是次月。实际所用 CUDA、Triton 或 TensorRT-LLM 随容器配置。

精确初版记录 P-Tuning 不支持，Llama 3 70B 的非优化八卡配置不支持 LoRA。多 GPU TensorRT-LLM 编排模式未暴露部分迭代统计，某些缓存使用率、运行中/排队请求指标因此缺报。该版具体兼容界限支持容器模型身份、设备和可观测性依次验收；发布稿的性能与部署时间宣传没有独立控制组。KServe 的 canary 和 GPU autoscaling 早已存在。[同日 NVIDIA 部署样例 PR #5](https://github.com/NVIDIA/nim-deploy/pull/5) 的公开 main push 记录带精确改动：两种 Llama 3 样例镜像由 `24.05.rc11` 指向 `1.0.0`，缓存从 `/tmp` 移到 `/mnt/models/cache`。这只落实已具备 KServe、设备和镜像访问的模板配置，没有当日 KServe 控制器新行为或已运行验证。按既有推理部署/监控 owner 归类，仅报告此版本约束。 [3 月技术基线](https://developer.nvidia.com/blog/nvidia-nim-offers-optimized-inference-microservices-for-deploying-ai-models-at-scale/) · [1.0.0 版本说明](https://archive.docs.nvidia.com/nim/large-language-models/1.0.0/release-notes.html#release-1-0-0) · [KServe 厂商说明](https://blogs.nvidia.com/blog/kserve-nim-inference/)

### [NVIDIA ACE：云端与端侧组件的发布阶段](https://nvidianews.nvidia.com/news/digital-humans-ace-generative-ai-microservices)

云端 GA 逐项列 Riva 的 ASR/TTS/NMT、Nemotron LLM、Audio2Face 和 Omniverse RTX，分别覆盖语音文本、语言、语音驱动面部动画和渲染。Nemotron-3 4.5B 本机服务只有 early access；本机版 Audio2Face 与 Riva ASR 公布为之后进入 early access，Audio2Gesture 也是预告。原台架所示两个本机组件不等于两者作为同日通用制品。保留接口及用户可见发布差额，不把宣称的实时性、云端质量类比或设备规模用作新机制证据。 [当日原发布完整回放](https://web.archive.org/web/20240602125312id_/https://nvidianews.nvidia.com/news/digital-humans-ace-generative-ai-microservices)

### [GB200 NVL2：面向单节点扩展的参考设计](https://nvidianews.nvidia.com/news/computer-industry-ai-factories-data-centers)

3 月 Blackwell 已公布 GB200 Superchip 和机架尺度的 NVL72。本场发布把 GB200 NVL2 明确列为 MGX 参考设计里以单节点为单位向外扩展的选项，对现有数据中心集群保留网络配置选择，实机适用的 CPU、DPU 与形态按配套物料核对。NVLink-C2C 高带宽路径及 Blackwell 解压引擎是平台采用的组件；它们各异的内存／主机路径和跨节点扩展不能在性能账中混为一项。只记本日工程布置角色，不把供应商路线、数据分析营销倍率或稍后公开的精确配置当作同日 LLM 基准和可购买系统。 [3 月 Blackwell 原件](https://nvidianews.nvidia.com/news/nvidia-blackwell-platform-arrives-to-power-a-new-era-of-computing) · [当日 12:43:21Z 作者正文](https://web.archive.org/web/20240602124321id_/https://nvidianews.nvidia.com/news/computer-industry-ai-factories-data-centers)

## 5. 缺口与下一步

- Anthropic News、Meta News、Z.ai Research、MiniMax 旧技术目录及 Seed 未返回尾页是本窗终态保留项。它们不用于正面证据、Books 或无遗漏断言。有当窗页、带日期精确原件或有效源列表尾段时仅重开相应来源。
- 腾讯混元延续用户全来源停止。OpenReview 的已停止入口没有接触。
- RTX Video SDK 的 06-02 公告状态和 06-04 模型目录分发日期分开；当窗精确可下载工件或其历史证据仍未恢复，具体见来源记录。NVIDIA 其他本场具名材料在 [来源记录](../_sources/daily-20240603/SOURCE_EVIDENCE.md#nvidia-本场发布的不同角色) 处按实际证据收口。1.0.0 文档中的后续补丁不计成本日能力。具名 KServe 工件复查已结束：当日 NVIDIA 样例与 v0.13.0 稳定控制器分别按真实事件归档，样例并入 NIM 同一候选。

## 6. 复核

复核者：/root（非本日作者）

结论：通过

独立比对当窗两份 Friday 原榜为同一实际正文（808 个唯一 ID），下一 Monday 原榜另有 654 项，核日内零登记和 OAI 请求响应。逐项复核 NIM 可下载制品/初版限制、ACE 云与端工件边界、NVL2 单节点参考设计。另核 NVIDIA KServe 样例公开推送与精确 manifest 差异，和后到的 KServe 正式控制器版本分开。对可见目录、宣传对照、RTX 日期/制品冲突及周末旧榜作有界抽核。三项仅报告，0 Books 改动。V3、本地链接、工作树和暂存区空白检查通过。
