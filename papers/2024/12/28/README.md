# Daily Research — 2024-12-28

**规范：** V3
**窗口：** 2024-12-27 ～ 2024-12-27
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T22:51+08:00

## 1. 结论

本窗有 1 个家族、两个不同事件：DeepSeek-V3 的 FP8 转 BF16 工具改为按索引跨分片读反缩放量；vLLM v0.6.6 则增加该模型的原生兼容。两项分别核查，不把转换器修复写成新量化算法，也不从版本支持推出全配置可运行。**不重评首发**；不改 Books。arXiv 假日无常规公告。[日期与发现记录](../_sources/daily-20241228/DISCOVERY.md)

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 RSS](https://openai.com/news/rss.xml)最近两项为 12-20 Deliberative Alignment 和[原生 12-27 公司结构说明](https://openai.com/index/why-our-structure-must-evolve-to-advance-our-mission/)；[年终节目](https://openai.com/12-days/)无同主题后场。 | 已检查 | 结构提案不改变本项目机制；不追取不影响去留的钟点。 |
| SRC-ANTHROPIC | [12-26 新闻原回放](https://web.archive.org/web/20241226114908/https://www.anthropic.com/news)和 [12-27 研究回放](https://web.archive.org/web/20241227050711/https://www.anthropic.com/research)，核同期可见文章及早发的 Alignment Faking/Building effective agents。 | 已检查 | 只覆盖恢复的研究切片。 |
| SRC-GOOGLE-AI | [Google Research 年末目录](https://research.google/blog/2024/12/)、[DeepMind 出版选列](https://deepmind.google/research/publications/page/3/) 12-26→12-31，按模型/推理与 Agent 机制核。 | 已检查 | 不拿目录挂载替代原作者公开。 |
| SRC-META-AI | [Publication p9](https://ai.meta.com/global_search/?page=9)、[p10](https://ai.meta.com/global_search/?page=10)、[Blog p13](https://ai.meta.com/blog/?page=13)的目标日夹段；不追全刊。 | 已检查 | 只覆盖可见公开目录。 |
| SRC-QWEN | [有时区的官方 RSS](https://qwenlm.github.io/blog/index.xml)以 12-25 QVQ→次年 01-14 PRM 定位，截至开源模型/训练技术切片。 | 已检查 | 不重计早期 QVQ。 |
| SRC-DEEPSEEK | [GitHub 精确修复差异](https://github.com/deepseek-ai/DeepSeek-V3/commit/8f1c9488b53068992f9525fab03b1868e6f7c8c1)和[作者权重仓同日脚本镜像提交](https://huggingface.co/deepseek-ai/DeepSeek-V3/commit/9672b384bf8a07c8968cf874cde35020f146fc64)，另核[部署文档变更](https://huggingface.co/deepseek-ai/DeepSeek-V3/commit/9ffbf9ca8280abdeb218ff19fccee45178278bbb)。 | 已检查 | 代码与文档是不同改动；未运行脚本或模型。 |
| SRC-MOONSHOT | [官方 Kimi 更新](https://platform.kimi.com/blog/posts/changelog)12-02→2025-01-13，定点查组织原件和长上下文/Agent。 | 已检查 | 仅可见公开切片，不拿历史列表空段判断未公开更改。 |
| SRC-TENCENT-HUNYUAN | 用户暂停整源及不可分材料，未访问或换入口。 | 受阻 | 等对应恢复授权。 |
| SRC-ZAI | [研究](https://www.zhipuai.cn/zh/research)与[发布档](https://docs.z.ai/release-notes/new-released)目标年/日定点；[CogAgent 作者说明](https://www.zhipuai.cn/zh/news/76)页标 12-30。 | 受阻 | 无对应当日研究目录，旧仓提交不当发布日期。 |
| SRC-BYTEDANCE-SEED | [2024 英文论文](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&count=20&page_token=0&order_desc=true)重放使用官网请求头 `x-tt-locale: US`，最新 12-19；[博客](https://seed.bytedance.com/api/get_article_list_v2?article_type=2&publish_year=2024&count=20&page_token=0&order_desc=true)最新 12-12，首屏已过目标日。 | 已检查 | 无论文请求头只有计数和分页信息，不能作覆盖依据。 |
| SRC-BAIDU-ERNIE | [文心技术](https://ernie.baidu.com/blog/zh/)和[千帆 2024 更新](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj) 12-26→12-30。 | 已检查 | 只是可见相关档；不反推训练方式。 |
| SRC-XIAOMI-MIMO | [小米 2025 半年报](https://ir.mi.com/static-files/29a59068-f19f-4199-9114-4450211c9461#page=11)首发 2025 年 4 月。 | 不适用 | 指清单所列 MiMo。 |
| SRC-MINIMAX | [英文](https://www.minimax.io/blog)、[中文](https://www.minimaxi.com/blog)、[Agent Tech](https://agent.minimax.io/docs/techblog)、[仓库目标日切片](https://api.github.com/search/repositories?q=org%3AMiniMax-AI+created%3A2024-12-27..2024-12-28)。 | 受阻 | 没有 12-27 对应可核原始目录。 |
| SRC-ARXIV | [当年圣诞官方通知](https://blog.arxiv.org/2024/11/21/attention-authors-temporary-changes-to-announcement-schedule-due-to-end-of-year-holidays/)明列 12-26 ET 不公告，向前核[12-25 北京原榜](https://web.archive.org/web/20241225023302id_/https://arxiv.org/list/cs/new)。 | 已检查 | 12-27 北京无规律公告，不代其他作者站。 |
| SRC-VLLM | [具名 v0.6.6 原发布](https://github.com/vllm-project/vllm/releases/tag/v0.6.6)只供核当日 DeepSeek 模型卡所引兼容性，未扫描每周 release。 | 已检查 | 只用原支持记录区分文档披露与代码支持；不推各硬件的完整运行覆盖。 |
| SRC-OPENREVIEW | [NeurIPS 官方日期](https://neurips.cc/Conferences/2024/Dates)结束于本窗之前，未发现本日具名新会议批次。 | 未触发 | 用户暂停单项不查询。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [DeepSeek-V3 转换工具：跨分片的 scale 读取修复](https://github.com/deepseek-ai/DeepSeek-V3/commit/8f1c9488b53068992f9525fab03b1868e6f7c8c1) | 2024-12-27 | 重要修订（纠错）：用索引读取跨分片 scale 及处理缺量；同家族另有 vLLM 版本支持，区分转换和原生执行资格；不重复评分 | 深入完成 | 仅报告：修复语义与版本兼容，不把历史脚本当通用格式规则。 |

## 4. 证据与知识整合

### [DeepSeek-V3 转换工具：跨分片的 scale 读取修复](https://github.com/deepseek-ai/DeepSeek-V3/commit/8f1c9488b53068992f9525fab03b1868e6f7c8c1)

[12-26 初版脚本](https://github.com/deepseek-ai/DeepSeek-V3/blob/4c2fdb8f55e049553b9f4f1a3241f86d739c8cf8/inference/fp8_cast_bf16.py)要求一个权重及对应 `scale_inv` 同分片；重分片可能破坏这一假设。12-27 的 `get_tensor` 按 `weight_map` 找 scale 所在文件；成功读出后、调用反量化前，将该权重对应的 scale 标记为从输出索引移除。若取 scale 发生 `KeyError`，它告警并把 FP8 原权重留下。不能把“目录写成功”当成全部 dtype 已符合目标，也不能把文件缓存和 CUDA cache 清理当成内存上界保证。[权重仓同日脚本提交](https://huggingface.co/deepseek-ai/DeepSeek-V3/commit/9672b384bf8a07c8968cf874cde35020f146fc64)的提交说明指回 GitHub；并非模型卡修改。以上都是静态证据，没有实际转换全量权重。

[vLLM v0.6.6 原发布](https://github.com/vllm-project/vllm/releases/tag/v0.6.6)在北京 08:12 发布，新增 V3 及 blockwise FP8 W8A8 路径（#11502、#11523）；[权重仓 README](https://huggingface.co/deepseek-ai/DeepSeek-V3/commit/9ffbf9ca8280abdeb218ff19fccee45178278bbb)10:10 才补入口，不能算另一次代码发布。该版本兼容不等于所有配置均能原生执行，也不证明转换后全部 BF16 或原精度等价。转换输出要分开验权重 dtype、缩放元数据、索引及实际加载；原生路径要按版本和设备验证。现有 Ch35、Ch28 已分别讨论 checkpoint 数据合同和精度构成；本窗只保留历史版本事实及回归边界，不改 Books。

## 5. 缺口与下一步

以下为本窗终态保留项，不用于正面证据、Books 或无遗漏断言；只在取得对应原件或获恢复授权时定点重开。

- 智谱和 MiniMax 的窗口官方研究目录不可恢复，仅凭确切旧目录、日期明确的具名原件或当日回放重开对应源。
- 用户暂停的腾讯混元整源和不可分材料、指定 OpenReview 单项未查询或使用替代入口；仅在取得对应恢复授权时重开。AI for Science 暂不纳入。

## 6. 复核

复核者：`audit20241228`（独立、非作者）。

结论：通过

核唯一家族内 GitHub 原修复、权重仓脚本镜像、vLLM 原 release 与后续 README；修正来源权限、反量化索引处理顺序和版本兼容边界。核 arXiv 假日日界，并按来源、机构更新及重复理由抽查 OpenAI、Qwen、Google、Kimi、智谱和带官网请求头的 Seed 切片；其余为覆盖记录复核，未重扫全档。Ch35/Ch49 已覆盖长期原则，不重复写入。V3 和空白检查通过。
