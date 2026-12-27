# Daily Research — 2023-06-04

**规范：** V3
**窗口：** 2023-06-03 ～ 2023-06-03
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-21T14:16:39+08:00

## 1. 结论

本窗为星期六。周六的 arXiv 回放仍显示周五公告；Google AVFormer 的窗内原帖可证，但关键训练配方与评测已见 3 月原稿。机构补查未确认新增窗内候选；0 个入选家族，无 Books 写入。覆盖只及所列索引与主题切片；Seed 旧目录的未展示条目按 §5 隔离，整日复核见 §6。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [新闻 RSS](https://openai.com/news/rss.xml) 1,459 项按北京时区过滤近窗。检出 06-01 前后两条过程监督及资助公告，06-03 无条目。补看[旧 Research 索引](https://web.archive.org/web/20230627055419/https://openai.com/research)，过程监督是本窗前最近研究条目 | 已检查 | 覆盖公开索引和近窗事件 |
| SRC-ANTHROPIC | [完整旧 News 列表](https://web.archive.org/web/20240117110819/https://www.anthropic.com/news)的 `publishedOn` 在 05-24 两条解释研究后到 06-13 AI Accountability，覆盖本窗。对照[旧 Research](https://web.archive.org/web/20230527043826id_/https://www.anthropic.com/research) | 已检查 | 覆盖原目录列出的研究、模型和可靠性主题 |
| SRC-GOOGLE-AI | 复用[旧官方 Atom 当窗](../_sources/daily-20230604/GOOGLE_RESEARCH_BLOG_ATOM_20230603.xml.gz)及 [DeepMind 近窗博客](https://deepmind.google/blog/page/11/)；[Publications 2023](https://research.google/pubs/?category=2023)按 16 组主题查询翻至末页，回查近窗原件，见[账本](../_sources/daily-20230604/DISCOVERY.md#google-publications) | 已检查 | AVFormer 去重；主题索引年份不是首公开起止日，结果仅限所查入口和切片 |
| SRC-META-AI | [06-02](https://web.archive.org/web/20230602181007id_/https://ai.facebook.com/blog/)与 [06-04](https://web.archive.org/web/20230604203943id_/https://ai.facebook.com/blog/)旧 Blog 首页夹住窗口尾部，最新具日项均为 05-22 MMS；查窗内归档 URL 并回到官方原帖，又核 [MEGABYTE 原稿](https://arxiv.org/abs/2305.07185v1) | 已检查 | 博客回放及具名主题补检，不把抓取时刻视为发布日期，也不外推现行 FAIR 主页为同期完整论文目录 |
| SRC-QWEN | [04-11 通义发布](https://www.alibabacloud.com/en/press-room/alibaba-cloud-unveils-new-ai-model-to-support)、[06-01 听悟官方产品记录](https://help.aliyun.com/zh/tingwu/release-notes)和 [08-03 首批开源 Qwen 稿](https://qwenlm.github.io/blog/qwen/)均窗外；定点查通义千问、听悟的 06-02～03 技术发布 | 已检查 | 听悟是窗外产品公测，不能视为窗内基础模型技术稿 |
| SRC-DEEPSEEK | [当前研究入口](https://www.deepseek.com/)与 DeepSeek-Coder [仓库记录](https://api.github.com/repos/deepseek-ai/DeepSeek-Coder)和 [11-02 原始首提交](https://github.com/deepseek-ai/DeepSeek-Coder/commit/a4ba628dfdc2e56f1fd6cdd86df103ce4d3df73e)的公开线索均不支持当窗候选 | 已检查 | 仓库创建与提交时间不证明公司成立或首次公开；结论仅及可查官方模型资料 |
| SRC-MOONSHOT | [公司里程碑](https://www.moonshot.ai/about)、[平台 Blog](https://platform.kimi.com/blog)、[作者仓](https://github.com/MoonshotAI)及 2023-06 定点补查；春季成立，Kimi 10 月亮相，未确认当窗具时点的模型或系统稿 | 已检查 | 现行目录不覆盖同期所有论文，成立与产品里程碑不是首公开记录 |
| SRC-TENCENT-HUNYUAN | 用户暂停本次检查，保留此前[官方研究目录](https://hunyuan.tencent.com/research)及 [09-07 对客发布](https://www.tencent.com/tencent-unveils-hunyuan-its-proprietary-large-foundation-model-on-tencent-cloud/)的已有定位，不开启新扫描 | 受阻 | 按授权暂停，非访问故障；须明确解除暂停才重开，不作本窗覆盖或零命中断言 |
| SRC-ZAI | [研究目录](https://www.zhipuai.cn/zh/research)及 [ChatGLM-6B 提交 API](https://api.github.com/repos/zai-org/ChatGLM-6B/commits?since=2023-06-02T16%3A00%3A00Z&until=2023-06-03T16%3A00%3A00Z&per_page=100)；窗内响应为空，近邻为 05-28 / 06-05，独立 [ChatGLM2 仓](https://api.github.com/repos/zai-org/ChatGLM2-6B)创建于 06-24 | 已检查 | 保留 API 查询边界；提交时点或目录缺失不替代公开日期 |
| SRC-BYTEDANCE-SEED | 官方英文目录现行正反序均为同一 11 条；[旧官方索引回放](../_sources/daily-20230604/DISCOVERY.md#bytedance-seed)确认旧 `total=12` 但只提供同一 11 条。近窗两个原稿均窗外 | 受阻 | 旧目录第 12 条无可核身份；仅隔离该未知项，不用当前总数覆盖历史缺口 |
| SRC-BAIDU-ERNIE | [文心博客](https://ernie.baidu.com/blog/zh/)、[PaddlePaddle 主仓](https://github.com/PaddlePaddle/ERNIE)当窗以默认分支和可查历史分支查询提交；[公司当季报告](https://ir.baidu.com/news-releases/news-release-details/baidu-announces-second-quarter-2023-results)将文心 3.5 上线记为 5 月 | 已检查 | 分支和公告是有界证据；不是当年技术博客的完整逐日快照 |
| SRC-XIAOMI-MIMO | [公司一季报第 3 页](https://ir.mi.com/static-files/ad8fe815-6b9f-4ee5-bd3c-5a83c1c76f9a#page=3)记录 2025-04 首发 MiMo 开源推理模型 | 不适用 | 本判断限 MiMo 模型线 |
| SRC-MINIMAX | 对照[现行英文博客](https://www.minimax.io/blog)、[中文技术博客](https://www.minimaxi.com/blog)与 [MiniMax 招股书里程碑](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/1231/2025123100025.pdf#page=212)：abab5.5 为 5 月；Talkie 为 6 月产品上线，不是披露模型机制的技术原件 | 已检查 | Talkie 不推定具体日期；没有当窗具日的技术稿线索 |
| SRC-ARXIV | [2023 年公告规则](https://github.com/arXiv/arxiv-docs/blob/f5ae15ba6afd7151d45e950355595a2fc0875458/source/help/availability.md#L17-L40)、06-03 的 [01:13 UTC](https://web.archive.org/web/20230603011316id_/https://arxiv.org/list/cs/new)和 [11:18 UTC](https://web.archive.org/web/20230603111841id_/https://arxiv.org/list/cs/new)的原响应均仍显示 06-02 公告，共 817 条。OAI 与 DataCite 的实际响应见[发现记录](../_sources/daily-20230604/DISCOVERY.md) | 已检查 | 周五公告归前一窗，未发现本窗特殊公告信号 |

## 3. 候选与判断

当前无确认入选。原帖重复及归属依据见 §4；隔离的来源限制见 §5。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |

## 4. 证据与知识整合

### AVFormer 官方介绍

[作者介绍](https://research.google/blog/avformer-injecting-vision-into-frozen-speech-models-for-zero-shot-av-asr/)在 [旧官方 Atom](../_sources/daily-20230604/GOOGLE_RESEARCH_BLOG_ATOM_20230603.xml.gz)的 `published` 为 `2023-06-02T10:02:00.000-07:00`，北京时间 06-03 01:02。回到同一论文的 [03 月精确 v1](https://arxiv.org/html/2303.16501v1)，冻结语音识别骨干与视觉编码器、先适配音频域后训练视觉投影、视觉 token 数和 HowTo100M 训练比例对照已在 §3–4、图 2 和图 4，以及表 2–3。博客沿用该配方与对照，未给额外可独立归因的实验，按既有论文家族关闭本次博客事件。

## 5. 缺口与下一步

**本窗终态保留项，不支持正面证据、候选、Books 或无遗漏断言：**

- **Seed 旧目录第 12 条。** 旧接口总数与可见实体不一致，历史回放与现行双向查询只支持同一批 11 条，不能为未具名项判断范围、日期或版本。接受能显示旧第 12 条标识的官方缓存/原响应，或可将缺项与精确作者稿匹配的官方目录原件；仅重开[账本的 Seed 段](../_sources/daily-20230604/DISCOVERY.md#bytedance-seed)。
- Google、Meta 及其它机构只覆盖 §2 所列入口和主题；如果恢复到日期明确的同期技术发布、独立出版档或精确作者稿，仅重开受影响来源，不把年度索引和首页替代历史全覆盖。
- **执行边界：** 腾讯混元按指示暂停，不补扫；现行机构索引的历史覆盖只限 §2 及账本所列切片。范围外受限主题不进入审阅。

## 6. 复核

复核者：Codex 独立会话 `july_review`（arXiv 与 AVFormer），主协调会话（非本日报及来源底稿作者；补查和整日）
结论：通过

复用原独核：原公告规则、01:13:16 UTC 回放的 817 项、DataCite/OAI 辅助诊断，以及 AVFormer 旧 Atom、作者博客与 3 月 v1 的方法和评测；该 Atom 精确日期换算为北京 06-03 01:02。新增机构复核按发布索引、论文去重和 API 缺项分层，抽核 Google Publications 的 NLP 末页确为 16–23/23、LAIT v1 及登记界落北京 06-01，Meta 两旧首页均有 05-22 MMS，OpenAI RSS 复算窗内零条，Seed 正序当前 11 个 ID 与旧回放的 11 个完全相同但旧总数为 12。没有把抽核当全量机构任意历史目录审核；不存在已确认的新候选、因此无 Books 写入。未访问暂停源，§5 外部保留不参与通过覆盖或采用断言。
