# Daily Research — 2023-09-25

**规范：** V3
**窗口：** 2023-09-24 ～ 2023-09-24
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-16T11:03:29+08:00

## 1. 结论

在已完成的来源检查中，未确认本窗可列的首发或重要修订。北京时间周日没有名义 arXiv 公告，具名的 Embers 提交不等于首公开。Qwen 同日上传工件与次日官方公告之间存在公开可见性缺口；已核初始版本配置但不提前归档。机构来源保留范围见 §2、§5，不作无遗漏断言。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research 索引入口](https://openai.com/research/)与 [News RSS](https://openai.com/news/rss.xml) 九月近邻，图像语音与 [GPT-4V 系统卡](https://openai.com/index/gpt-4v-system-card/)均标 09-25 | 已检查 | 只限可按日期核的公开渠道，不把 RSS 当整站存档 |
| SRC-ANTHROPIC | [Newsroom 历史段](https://www.anthropic.com/news?subjects=alignment)夹在 [09-23 长文实验](https://www.anthropic.com/news/prompting-long-context)与 [09-25 Amazon](https://www.anthropic.com/news/anthropic-amazon) 之间；Cookbook 主线本窗无提交 | 已检查 | 作者两篇正文均在窗外，不由当前索引证明其它早期渠道完备 |
| SRC-GOOGLE-AI | [Research 9 月博客](https://research.google/blog/2023/09/)列 09-21、09-26；[DeepMind 出版第 9 页](https://deepmind.google/research/publications/page/9/)近邻核对；[Google Publications 回放](https://web.archive.org/web/20230923200806id_/https://research.google/pubs/)已恢复所引目录 JSON，2023 年 413 条，相关标题切片 35 条，定点回原件 | 受阻 | 目录只到年，不能证明按日覆盖；保留缺首公开日的目录层，已知材料不重复归档 |
| SRC-META-AI | [FAIR 出版入口](https://ai.meta.com/research/publications/) exact CDX 无返回；Llama 主线本窗无提交。定点核 [编译优化论文](https://arxiv.org/abs/2309.07062)与 09-24 媒体转述的同族 | 受阻 | 能恢复的具名论文不属本窗；同窗作者新稿不能由媒体日期替代 |
| SRC-QWEN | [Qwen 官方 News](https://github.com/QwenLM/Qwen#news-and-updates)标 09-25；对读 HF 14B/Chat/Int4 与已公开 7B/Chat、VL 的提交和公开讨论 [确版及日期证据](../_sources/daily-20230925/DISCOVERY.md#qwen-的工件日期不是可见性) | 受阻 | 需本窗可验证的匿名可访问、服务器可见性事件或作者正文以证明提前公开 |
| SRC-DEEPSEEK | [DeepSeek 首页](https://www.deepseek.com/en/)、[Coder 作者仓](https://api.github.com/repos/deepseek-ai/DeepSeek-Coder)创建于 10-20，6.7B 分发记录也晚于本窗 | 受阻 | 需要 2023-09 当期研究目录或具名原件；不能用 Coder 替全部同期研究 |
| SRC-MOONSHOT | [Kimi Platform Blog](https://platform.kimi.com/blog)可见条目晚于本窗，exact CDX 无回放；从[作者仓组](https://api.github.com/orgs/MoonshotAI/repos?type=public&sort=created&direction=asc&per_page=5)最早 5 仓定位当时已存在的两仓，本窗主线均空 | 受阻 | 需要同期作者正文或可定日早期工件；不以仓库空响应排除其它渠道 |
| SRC-TENCENT-HUNYUAN | 按授权暂停，不访问 | 受阻 | 用户授权后定点重开，不计零命中 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)首屏为后年；核 ChatGLM 主线和四个具名作者 Hub 分支，均无窗内工件，见[来源记录](../_sources/daily-20230925/DISCOVERY.md#机构目录与工件) | 受阻 | 需本窗作者研究目录或具名原件，不以几个模型分支代机构全部 |
| SRC-BYTEDANCE-SEED | [Public Papers](https://seed.bytedance.com/en/public_papers) EN 2023 论文页 API 实得 11/11，无下一页，按目录日期无 09-24；EN 技术博客 API 无条目 | 受阻 | 论文目录切片已核；缺可读的同窗技术博客或具名原件，不能从空 API 报零 |
| SRC-BAIDU-ERNIE | [千帆更新 2023 年 9 月段](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj)夹于 09-22 训练/部署模块及 09-25 检索增强插件 API；Paddle ERNIE 主线本窗无提交 | 已检查 | 所核原始渠道内无同日项，2024-09-24 的 LoRA 更新不混入 |
| SRC-XIAOMI-MIMO | [系列官方仓](https://github.com/XiaomiMiMo/MiMo#updates)早期发布起于 2025，非本历史窗 | 不适用 | 限 MiMo 系列 |
| SRC-MINIMAX | [中文博客](https://www.minimaxi.com/blog)迁移；[作者 Speech-01 回顾](https://www.minimax.io/news/served-over-2000-enterprise)仅给 2023-11 起的服务痕迹；GitHub 作者组最早可见仓 2025-01，未恢复 09-24 博客回放 | 受阻 | 需本窗模型/语音技术原件或有条目的历史目录；不由后来的服务时间排除其它项目 |
| SRC-ARXIV | [同期规则、原榜恢复与登记对照](../_sources/daily-20230925/DISCOVERY.md#arxiv)；本窗无常规批，最近直接回放在窗外 | 已检查 | 不能由登记推断 Cross、Replace 或未归档例外，若有具名异常再定点重开 |
| 补检：[PyPI](https://pypi.org/) | 15 个推理、训练与 Agent 包按版本实际上传字段过滤，查 [范围](../_sources/daily-20230925/DISCOVERY.md#表外发布) | 已检查 | 本次包白名单无窗内上传；不代表项目的公开提交和全生态 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |

暂无已证当窗并达到准入的候选。Qwen 权重证据先留 §4 日期分析与 §5 限制，不将提交当公开发布。

## 4. 证据与知识整合

- [Qwen-14B 初始权重提交](https://huggingface.co/Qwen/Qwen-14B/commit/5cde1bbdacefd975895cfa0f1b3b4a8819f2b049)和 [Chat 初始配置](https://huggingface.co/Qwen/Qwen-14B-Chat/raw/8291d90e1e09b208e6f2eba3ec0e7d584d042a40/config.json)显示同为 40 层、40 heads、5120 hidden，配置的 `seq_length=2048` 与 `max_position_embeddings=8192` 是不同字段；[7B 更新工件](https://huggingface.co/Qwen/Qwen-7B/raw/abcb6d6d8ec63ce606f816e2d08072da6309f965/config.json)则把 `seq_length` 也列为 8192。配置不证明可用上下文、训练窗口或实际延迟，更不证明提交当日已匿名可下载。作者公开公告为 09-25，早期分发证据留后窗处置，不做 Books 正面结论。
- [Embers v1](https://arxiv.org/abs/2309.13638v1)的 09-24 13:35:28Z 是提交时钟；它已越过美东周五 14:00 截止，最早名义批为北京 09-26 08:00，[DataCite](https://api.datacite.org/dois/10.48550/arXiv.2309.13638)登记 09-26 02:20:38Z 同落北京 09-26。本窗按日期排除，不以日期排除替贡献筛选。

## 5. 缺口与下一步

- 本窗终态保留项：Qwen-14B/Chat/Int4 若获得 09-24 匿名原件回放、Hub 可见性时钟或作者同日发布，只重开该家族；现有工件只能证提交，不用于正面证据、Books 或无遗漏断言。09-25 官方公告属窗外。arXiv 若恢复可证明本窗异常的原榜或公告，只重开受影响栏或 ID。
- 本窗终态保留项：Google Publications、Meta FAIR、DeepSeek、Moonshot、智谱、Seed 技术博客、MiniMax 的可定日目录或本窗原件缺失，以 §2 和 [来源记录](../_sources/daily-20230925/DISCOVERY.md#机构目录与工件)所列分支为限；取得对应目录、同期正文或具名工件后只重开该项。不用于正面证据、Books 或无遗漏断言。腾讯混元维持原暂停。

## 6. 复核

复核者：主线程（非作者，2026-12-16 北京时间）。

核北京窗口及同期 arXiv 公告规则、窗内登记查询和 Embers 原版及登记时刻。按历史配置、作者明确日期、Hub #1 与 CDX 复核 Qwen 上传不可定公开，不能将配置字段当能力实测；抽查 Anthropic 原件边界、Google 档的年份粒度、百度明示年份及缺档来源的 MiniMax CDX 重试。范围限具名线索、日窗切片和所列补检包，不逐读全月目录或其它分支。无可纳入的候选或 Books 改动。

结论：通过
