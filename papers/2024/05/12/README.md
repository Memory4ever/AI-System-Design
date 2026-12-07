# Daily Research — 2024-05-12

**规范：** V3
**窗口：** 2024-05-11 ～ 2024-05-11
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T05:25:04+08:00

## 1. 结论

周六窗口没有本日 arXiv 批次。旧 Friday 原榜在窗首和窗末仍显示相同的 528 个 ID 和栏位，下一份是 Monday。Meta Llama Recipes #499 补上可选训练指标写文件的父目录准备，只确认单路径新目录下的故障修复。百度千帆模型管理 V2 的当日正式公告增加模型、具体版本、导入制品及对话模板的控制接口。Qwen1.5 另有一条前日公开的 SFT padding 修订合入，保实际交付日期且不重复计家族。Qwen-Max-0428 文章确认普通 Chat Completions 的受托管调用口径和两项作者成绩，原件没有可复用的模型机制、实验条件或完整兼容性约定，未入选。

本次 2 个候选，深入审阅 2 项，Books 仅报告 2 项。固定来源完成作者核查，缺同期目录的范围见 §5。已完成整日报独立复核。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/)、[RSS](https://openai.com/news/rss.xml)、[API](https://developers.openai.com/api/docs/changelog) 和 [05-12Z 原新闻](https://web.archive.org/web/20240512182100id_/https://openai.com/news/)；SDK [1.28.1](https://github.com/openai/openai-python/releases/tag/v1.28.1) 在窗核差分 | 已检查 | 包更新只加安全联络说明和版本文件，未变客户端契约；原目录限可见段。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research) 与 [News 原目录](https://web.archive.org/web/20240513032545id_/https://www.anthropic.com/news)；[使用政策原公告](https://web.archive.org/web/20240510192713id_/https://www.anthropic.com/news/updating-our-usage-policy) 实在本窗口，SDK 分发查首文件 | 已检查 | 政策文字没有提供新模型、代码或运行机制。公开时钟与现刊 date-only 分开。 |
| SRC-GOOGLE-AI | [DeepMind Blog](https://deepmind.google/blog/page/9/)、[Research 2024](https://research.google/blog/?category=2024)、[Gemini](https://ai.google.dev/gemini-api/docs/changelog) 05-10→05-14、[Vertex](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/release-notes) 04-18→05-14 | 已检查 | 原刊年份目录只作具名路由，目标日未见可确认的已达技术原件；未触发已停 OpenReview 身份。 |
| SRC-META-AI | [05-11 当窗 Blog](https://web.archive.org/web/20240511125703id_/https://ai.meta.com/blog/) 与 [工程 05 月](https://engineering.fb.com/2024/05/)，Llama3 主线 0、Llama Recipes 主线日界 9 对象后逐类核 PR | 已检查 | #499 本日公开局部修复，示例/前窗事件或日期对象不作独立核心发布。 |
| SRC-QWEN | [Blog p7](https://qwenlm.github.io/page/7/) 04-25→05-11；[05-11 Max 原文](https://qwenlm.github.io/blog/qwen-max-0428/) 确认文章角色，Qwen1.5 主线 2、Qwen-VL 主线 0 | 已检查 | #394 前日在外可读、此日 unchanged merge；另一为 quickstart 文档。 |
| SRC-DEEPSEEK | [Research](https://www.deepseek.com/)、[API 更新](https://api-docs.deepseek.com/updates/) 和 Coder/MoE/V2 三个主线日内 0 | 受阻 | 主线实查，API 现档早界 05-17，不确证目标日的所有接口。 |
| SRC-MOONSHOT | [Kimi Changelog](https://platform.kimi.com/blog/posts/changelog) 04-30→05-29、网站及 Cookbook 两个主线的日期查询 0 | 已检查 | 限原产品日志可见段与指定仓。 |
| SRC-TENCENT-HUNYUAN | 用户整源停止。本窗无请求 | 受阻 | 仅在解除停止或提供可用原件时重开。 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)、[Release Notes](https://docs.z.ai/release-notes/new-released) 和 ChatGLM3/CogVideo/GLM-4 主线各 0 | 受阻 | 现机构研究目录早界晚于本窗，仓库结果不能填补该段。 |
| SRC-BYTEDANCE-SEED | [研究目录](https://seed.bytedance.com/en/public_papers) 按 2024 两类页，实际论文 19/18/10/0、博客 2/0；47/52 与 2/31 | 受阻 | 已查的可见条目不含本日。缺余量同期原目录。 |
| SRC-BAIDU-ERNIE | [博客](https://ernie.baidu.com/blog/zh/) 与 [2024-05 服务变更](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj)，ERNIE release/v1.5 日期查询 0 | 已检查 | 05-11 正式日志明确列模型管理 V2 API 与导入支持 Transformers 4.40.2，接口发布和仓库主线分开。 |
| SRC-XIAOMI-MIMO | [官方项目](https://mimo.xiaomi.com/) 与 [初代记录](https://arxiv.org/abs/2505.07608v1) 后至 2025-05 | 不适用 | 目标窗早于已登记模型研究源。 |
| SRC-MINIMAX | [中文](https://www.minimaxi.com/blog) 与 [英文](https://www.minimax.io/blog) 各第 8–10 页的真实日历内容实见 6/5/0；最早中文 2024-10、英文 2025-02，Agent 技术入口更晚 | 受阻 | 缺可读 2024-05 同期原目录。 |
| SRC-ARXIV | [窗内末段 CS 原榜](https://web.archive.org/web/20240511154049id_/https://arxiv.org/list/cs/new)、[下一批](https://web.archive.org/web/20240513105709id_/https://arxiv.org/list/cs/new)；分科与注册/更新元数据的实际角色见[原件记录](../_sources/daily-20240512/SOURCE_EVIDENCE.md#arxiv-公告与周末窗口) | 已检查 | 周六零当日公告；旧 Friday 列表、OAI 时间字段不能当本日报候选。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Meta Llama Recipes #499](https://github.com/meta-llama/llama-cookbook/pull/499) | 2024-05-11 | 打开可选训练指标写入后，首次在新配置目录生成文件前先准备父目录，1+2+1=4 | 深入完成 | 仅报告 |

| [千帆模型管理 V2](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj) | 2024-05-11 | 模型身份和版本物料分别建档，给 Hugging Face 对话模型显式的模板及输入输出声明，2+2+2=6 | 深入完成 | 仅报告 |

## 4. 证据与知识整合

### [Meta Llama Recipes #499](https://github.com/meta-llama/llama-cookbook/pull/499)

公开提案创建 05-11T03:39:19Z，合入 05-14T04:54:56Z。原 [精确补丁](https://github.com/meta-llama/llama-cookbook/pull/499.patch) 的唯一执行变更处于 `save_metrics` 静态分支：先在 `output_dir` 缺失时创建，随后沿旧路径派生按 `local_rank` 和时间命名的 JSON，原保存消费路径没有另改。修复的是不存在目录导致的本地首写错误。目录权限、既存同名非目录、并行文件可见性、失效恢复与持久化仍需另验；没有本次运行结果。

仅报告。它不改变训练 checkpoint 恢复协议、跨 rank 指标聚合或数据一致性；当前系统运维与持久化的知识不引入一个单仓路径。

### [千帆模型管理 V2](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj)

正式发布说明 2024 年 5 月 11 日两行分别记录模型管理 V2 接口上线、导入支持 Transformers 4.40.2 及部分 ERNIE 型号。现行[新建模型](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Jlw02gbpo)和[新建模型版本](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Ylw02ns4o)文档核接口实际角色。modelSetId 是父模型识别，返回的 modelId 是具体版本。训练发布由训练任务/检查点指向来源，外部导入则记录对象、格式及 modelApplicationType。对话型 HF 导入可以选择平台预置或自定义模板；[模板上传原页](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/4lw02obpp)与版本引用是独立动作。选定 Transformers 范围是一条公开兼容边界，当前参考页还列后续取值，不能回投 05-11。现证据没有部署、运行兼容、权限或模型推理实测。

仅报告。Ch59 已写资产身份、版本/模板绑定及发布使用验证；本日保存一条有日期的工程接口边界，不改章。

## 5. 缺口与下一步

**本窗终态保留项。** 以下范围不用于正面证据、Books 或无遗漏断言。

- 腾讯混元整源保持用户停止，等待明确授权重开或获授权原件。
- Seed 47/52 和 2/31 之外的同期目录、MiniMax 与 Z.ai 现目录起点之前的 2024-05 资料、DeepSeek 现 API 更新记录在 05-17 之前的缺档，只在取得正式日期目录或同身份版本原件后定点重开。
- 各 GitHub 主线查询实际成功。后续按 PR 查详情的一组 REST 请求用尽当前额度。#394 的时间以原官方 PR 页面与主线实际事件独立关闭，#499 使用先前成功的官方 commit 关联 PR 原件；这两个身份已经有足够公开原证，因此不保留重复请求。

窗外交接：#394 的 05-10 BJT 首次公开是前一份日报，05-11 的确切合入不再评分。#493/494 前日公开，当前同补丁合入仅在来源记录。#499 合入 BJT 05-14 另作发布角色。周日 20:00 ET 后的 Monday arXiv 批次属于后窗。

## 6. 复核

复核者：/root（非本报告作者）

结论：通过

独立核对了 14 个每日源、窗内旧榜首尾和下一批对照、DataCite 与 OAI 的不同日期角色。本窗两个候选分别核到 #499 的可选本地输出目录补建和千帆原公告的父模型/具体版本、导入与对话模板契约。复核确切的 PR 公开与主分支采用、原文档和现行 API 的角色差异。检查 Anthropic 政策、OpenAI SDK 包、Qwen 托管公告及 #394 前日补丁的排除。其余旧日宽榜未重新作为审阅队列。Books 未写入。V3、Markdown 相对链接和 Git 空白检查通过。
