# Daily Research — 2025-01-13

**规范：** V3
**窗口：** 2025-01-12 ～ 2025-01-12
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T10:52:23+08:00

## 1. 结论

在本次已查来源与题域内，没有核验到应纳入的本窗研究增量：候选 0 个，候选审阅及 Books 写入均为 0。[MiniMax I2V-01-Live](https://www.minimax.io/news/i2v-01-live-release) 是已核验的本窗产品发布，原文不足以改变视频生成或执行系统的设计判断。两条与 KV cache 直接相关的 arXiv 线索是将提交日当作公开日；其 v1 公告均限定在北京时间 1 月 14 日。

北京时间 1 月 12 日没有 arXiv 常规公告批次。在已查的状态和具名原件中未发现本窗例外证据；历史即时列表受 90 天限制，DOI 登记只能交叉检查首登，不能排尽旧 DOI 的修订/纠错。指定停查范围也不包含在来源覆盖结论中。

## 2. 来源覆盖

查询、失败响应、日期边界及筛选理由见[原始记录](../_sources/daily-20250113/DISCOVERY.md)。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/) 与限日原站补检；[官方发布日志](https://help.openai.com/en/articles/6825453-chatgpt-release-notes) 定位 1 月 14 日 Tasks，[Operator System Card](https://openai.com/index/operator-system-card/) 日期 1 月 23 日。 | 已检查 | 当前 Research 首页不是全量历史目录。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research) 配合 [Alignment Science 2025 年 1 月切片](https://alignment.anthropic.com/)；查两篇原页 `data-published`，分别为 1 月 10 日与 1 月 21 日。 | 已检查 | 无。 |
| SRC-GOOGLE-AI | [DeepMind Publications](https://deepmind.google/research/publications/page/3/) 1 月 8 日至 17 日间隙；[DeepMind Blog](https://deepmind.google/blog/page/8/) 2024 年 12 月到 2025 年 2 月边界；[Google Research January Blog](https://research.google/blog/2025/01/) 最早至 1 月 16 日，[Google Research Publications](https://research.google/pubs/) 补官方域限日主题检索。 | 已检查 | Google Research Publications 实际覆盖按日期/主题检索，非全量目录；指定停查家族不计覆盖，见 §5。 |
| SRC-META-AI | [Meta Research](https://ai.meta.com/research/) 与 [Meta AI Blog 第 12 页](https://ai.meta.com/blog/?page=12)；博客主栏核到 1 月 8 日 → 14 日，主题补检无具名入选项。 | 受阻 | [Publications 第 10 页](https://ai.meta.com/results/?content_types%5B0%5D=publication&page=10&sort_by=most_recent)有跨窗线索，本日独立回查未恢复日期列表；不把博客记录当论文目录。 |
| SRC-QWEN | [官方 Blog 第 4 页](https://qwenlm.github.io/blog/page/4/) 尾部 1 月 14 日 Math-PRM → [第 5 页](https://qwenlm.github.io/blog/page/5/) 首项 2024 年 12 月 25 日；辅以目标日原站定点检索。 | 已检查 | 无。 |
| SRC-DEEPSEEK | [官方 API Changelog](https://api-docs.deepseek.com/updates/) V3（12 月 26 日）→ R1（1 月 20 日）；[App 发布报道](https://www.deepseek.com/news/deepseek-app/) 官方公告 1 月 15 日，非模型机制变化，也不是应用商店上架日证据。 | 已检查 | 无。 |
| SRC-MOONSHOT | [Kimi 平台 Changelog](https://platform.kimi.com/blog/posts/changelog) 2024 年 12 月 2 日 → 2025 年 1 月 13 日，结合[研究仓库入口](https://github.com/MoonshotAI) 与目标日期索引补检。 | 已检查 | 无。 |
| SRC-TENCENT-HUNYUAN | 整源按范围排除，未访问 Research、GitHub 或镜像。 | 受阻 | 用户停查，不作为空命中；见 §5。 |
| SRC-ZAI | [官方 Research](https://www.zhipuai.cn/zh/research) 及[机构历程](https://www.zhipuai.cn/zh/about)、[发布说明](https://docs.z.ai/release-notes/new-released)、zai-org 目标日仓库索引，补官方域 GLM/Agent/推理日期查询。 | 受阻 | 本窗原始研究目录日切片未恢复；辅助入口不补足历史缺口，见 §5。 |
| SRC-BYTEDANCE-SEED | [Seed Blog 正序](https://seed.bytedance.com/api/get_article_list_v2?article_type=2&publish_year=2025&count=20&page_token=0&order_desc=false) 2025 年第 1 页 1 月 6 日 → 1 月 20 日；[论文正序](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2025&count=20&page_token=0&order_desc=false) 同机构有效响应第 1 页首条 1 月 14 日，辅以目标日仓库索引。 | 已检查 | 论文端点有空壳变体，已用同参数有效响应核对，而非将空壳视为无命中。 |
| SRC-BAIDU-ERNIE | [中文技术博客](https://ernie.baidu.com/blog/zh/) / [研究目录](https://ernie.baidu.com/zh/research/) 可见记录向早停于 6 月 30 日 4.5 开源；[千帆产品更新历史](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2025年1月) 1 月 10 日 → 13 日。并查 [ERNIE 仓库](https://github.com/PaddlePaddle/ERNIE) 与官方域目标日题域。 | 已检查 | 千帆记录只可约束产品更新，不是研究论文历史全集。 |
| SRC-XIAOMI-MIMO | [MiMo 初代仓库](https://github.com/XiaomiMiMo/MiMo)、[作者模型记录](https://huggingface.co/api/models/XiaomiMiMo/MiMo-7B-Base) 4 月 30 日北京时间创建、[初代报告 v1](https://arxiv.org/abs/2505.07608v1) 5 月提交，均晚于本窗。 | 不适用 | 本窗早于该研究源体系；模型记录的创建不是其首公开精确时刻。 |
| SRC-MINIMAX | [官方 Research](https://www.minimax.io/blog) / [中文技术站](https://www.minimax.cn/blog) 与限日同域补检：打开 [I2V-01-Live](https://www.minimax.io/news/i2v-01-live-release) 1 月 12 日官方全文；[MiniMax-01](https://www.minimax.io/news/minimax-01-series-2) 1 月 15 日，晚于本窗。 | 已检查 | 窗内产品公告未披露设计机制、可比对照或执行约束，不记研究候选。 |
| SRC-ARXIV | [同期公告规则](https://github.com/arXiv/arxiv-docs/blob/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md) 无本窗常规批次；[DataCite](https://api.datacite.org/dois) 本窗 DOI 登记为 0，下一批正控为 735；状态/例外主题补检及 [Mell v1](https://arxiv.org/abs/2501.06709v1)、[MPCache v1](https://arxiv.org/abs/2501.06807v1) 精确日期已核。 | 受阻 | 直接历史公告日档超出 Catchup 90 天限期；未用间接元数据断言没有特殊事件，见 §5。 |

按需来源：未见本窗相关会议公开批次或改变系统语义的具体 release/RFC 信号。定点核对 [ICLR 2025 官方日程](https://iclr.cc/Conferences/2025/CallForPapers)，会议日程不作为逐篇论文的首公开证据，未因此启动全会 OpenReview。未扫描每周源。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |

没有符合本窗日期和贡献门槛的候选。窗内产品公告和窗外日期线索留在[原始筛选记录](../_sources/daily-20250113/DISCOVERY.md)，不占候选和评分。

## 4. 证据与知识整合

本窗不采用研究主张，不改 Books。MiniMax 原文只支持发布面向 2D 插画的模型和产品/API 入口，演示样片无同协议对照，不支持对条件表示、时序一致性、训练采样或服务执行机制的归因。两条 KV cache 论文并未因贡献不足被排除；本报告不跨窗做其证据和 Books 判断。

## 5. 缺口与下一步

无当窗可执行待办。以下是终态保留项，不支持正面证据、Books 或无遗漏断言，只满足各自条件时定点重开。

- 腾讯混元整源、Google/OpenReview `FDruZlKWUb` 家族按用户要求停查；没有抓取或镜像，不支持本窗内容、Books 和无遗漏判断。只有恢复授权才能针对本窗重开。
- 智谱 [Research 历史日切片](https://www.zhipuai.cn/zh/research)：当前目录只返回晚期资料；机构历程、模型更新文档、GitHub 目标日期索引和原站主题补检未恢复本窗研究列表，不能由它们宣称无事件。保留所缺的 2025-01-12 官方研究目录快照/数据响应，或能以公开日期、版本和技术正文确认本窗发布的官方原件；到件只核该源本日。
- Meta/FAIR 论文目录：博客档案已核，回查 Publications 未得到可见目标日边界。取得可验证的 1 月 12 日论文目录切片或同日具名官方论文原件后，仅重开该来源相关条目。
- arXiv [历史逐日公告目录](https://arxiv.org/catchup?subject=cs.CL&date=2025-01-12) 不在 Catchup 90 天范围；本窗结论限于常规公告排期、DataCite 首登记和已查例外线索。如获得明确指向本窗主题的历史公告、具名修订/撤回通知或带日期的作者同核心稿，仅重开受影响事件。

窗外线索：[Mell](https://arxiv.org/abs/2501.06709v1) 与 [MPCache](https://arxiv.org/abs/2501.06807v1) 的 arXiv v1 归属北京时间 1 月 14 日（报告日 1 月 15 日）；交给对应日期定点核对，不阻塞本窗。

## 6. 复核

复核者：`/root`（非报告作者）

结论：通过

核对 14 个日源及按需停止范围，独立复算 arXiv 常规周末边界及当日/正控登记，定点核两篇 arXiv 原件日期、MiniMax 发布全文及 Stanford 教材和多模态课程报告的代表性排除。复验 Seed 相邻出版列表、百度 1 月日志与 Meta 博客日期；Meta 论文目录复验未返回日级原证，已由 `已检查` 改为 `受阻` 并单列。无具名候选、无应写入的 Books 命题；未扫描每周组或访问停查范围。结论不外推为没有当期研究，V3 校验及 Git 差异检查通过。
