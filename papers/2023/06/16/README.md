# Daily Research — 2023-06-16

**规范：** V3
**窗口：** 2023-06-15 ～ 2023-06-15
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-21T19:17:43+08:00

## 1. 结论

窗内首、中、末的 arXiv 抓取均为此前的周三公告，窗后有可辨识的周五新榜；DataCite 当窗零登记仅作补检。Google 的端侧扩散博客重述同一家族的设计，智谱 WebGLM 属前窗。本窗独立验收一个表外家族：OpenLLaMA 13B 首个完整 PyTorch 制品与随后替换的 tokenizer 文件只差一个布尔字段，却改变空格与缩进的往返行为。Ch11 已覆盖该机制和发布验收要求，不改 Books，也不外推模型代码能力；外部缺档按 §5 保留。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 RSS](https://openai.com/news/rss.xml) 1,481 条，本窗为零；[18:00Z](https://web.archive.org/web/20230614180023id_/https://openai.com/research/)与[22:40Z](https://web.archive.org/web/20230614224007id_/https://openai.com/research/)两份旧 Research 档独立回读均有同序的 20 个旧研究链接。首条过程监督已归较早的 06-01 窗。 | 已检查 | 限实际目录和 RSS，不保证历史全集。 |
| SRC-ANTHROPIC | [同期 Research 精确 CDX](https://web.archive.org/cdx/search/cdx?url=www.anthropic.com%2Fresearch&from=20230614160000&to=20230615155959&output=json&filter=statuscode%3A200)为空；官方 News 在 [06-13 政策文](https://www.anthropic.com/news/charting-a-path-to-ai-accountability)和 [07-11 Claude 2](https://www.anthropic.com/news/claude-2)之间未见本窗技术条目。 | 受阻 | 缺同期可定日 Research 列表或具名研究原件。 |
| SRC-GOOGLE-AI | [六月 Research Blog](https://research.google/blog/2023/06/)的日期邻接为 06-14/15/18；06-15 [GPU 扩散博文](https://research.google/blog/speed-is-all-you-need-on-device-acceleration-of-large-diffusion-models-via-gpu-aware-optimizations/)与早期作者稿定点比较见原始记录；[DeepMind News 第 11 页](https://deepmind.google/blog/page/11/)核到 06-12、06-16 相邻作者页。 | 受阻 | 两家同窗 Publications 目录精确键均无捕获，不用精选博客代全量目录。 |
| SRC-META-AI | [FAIR 根页首末](../_sources/daily-20230616/DISCOVERY.md#机构边界与具名排除)均可读，同序六张出版卡；研究近邻为 06-13 I-JEPA、06-16 Voicebox 日期题录；不拿精选替 Release。 | 受阻 | 独立 Publications 精确键为空，需同期可定日目录或具名项目的独立原件。 |
| SRC-QWEN | Qwen Blog 本窗精确 CDX 空；Qwen 和 Qwen-VL main 同窗日期筛均无提交。 | 受阻 | 缺同期具日官方技术材料；现代仓库切片不代历史索引。 |
| SRC-DEEPSEEK | 官方域精确 CDX 空；DeepSeek-Coder main 日期筛无提交。 | 受阻 | 需同期具日发布目录或作者原件，不能从晚期仓库反推。 |
| SRC-MOONSHOT | Kimi Blog 精确 CDX 空；作者 `.github` main 与项目站 master 同窗无提交。 | 受阻 | 缺同期具日 Blog 或官方制品公告。 |
| SRC-TENCENT-HUNYUAN | 用户暂停，未访问。 | 受阻 | 仅获授权恢复才重开。 |
| SRC-ZAI | 官方 Research 精确 CDX 空；ChatGLM-6B main 返回的两条实际均是北京时间 06-14 的 WebGLM 宣传与配图，作者明确给了前窗的发布日。 | 受阻 | 不把 GitHub 查询返回或提交时间当作当窗新发布；缺同期官方目录。 |
| SRC-BYTEDANCE-SEED | 两个官方目录的同期精确 CDX 均为空；英语论文 API 年筛至 10+1 项、末页无 token，日期夹在 06-13/08-28；同年博客 API 返回零。 | 受阻 | API 是后来的年度目录，不证明当年首发，缺可按日验的同期入口。 |
| SRC-BAIDU-ERNIE | 中文博客精确 CDX 空；PaddlePaddle/ERNIE main 同窗无提交。 | 受阻 | 缺同期技术目录或具日作者发布。 |
| SRC-XIAOMI-MIMO | [发行人报告 p.3](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/0527/2025052700616.pdf#page=3)记录首个对应开放推理模型于 2025-04 发布。 | 不适用 | 仅 MiMo 清单范围。 |
| SRC-MINIMAX | 英文、中文与 Agent Tech Blog 三个精确 CDX 键空；MiniMax-01 main 同窗无提交。 | 受阻 | 缺同期可定日官方技术目录或原件。 |
| SRC-ARXIV | [同期 CS 榜](../_sources/daily-20230616/DISCOVERY.md#同期-arxiv-公告)按官方公告页头、窗前／内／后原排名以及登记补检验证，窗内三段仍是 291/36/193 条旧榜。 | 已检查 | 约定主题未见新批次；登记不能单独排除不触发 DOI 的单项修订，也不是全网首发保证。 |
| 表外：[OpenLLaMA 作者项目](https://github.com/openlm-research/open_llama#06152023) | 项目发布记录、PyTorch 与 EasyLM 制品历史，以及两份相邻 PyTorch tokenizer 的实际文件。 | 已检查 | 只验证本次 13B 制品及归一化行为；未下载或运行模型权重，未复现代码生成评价。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [OpenLLaMA 13B 正式制品](https://huggingface.co/openlm-research/open_llama_13b/tree/d7f6a12aef16bbd50515f895a849b78db04daf6a) | 2023-06-15 | 同一词表的归一化开关变化可改变可区分输入与往返行为，权重发布须验证实际 tokenizer 版本；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`MODEL-TOKENIZER` [Ch11「Normalization 与可逆性」](../../../../books/part-02-model/11-tokenizer.md#normalization-与可逆性)及 tokenizer/checkpoint 联合验收 |

## 4. 证据与知识整合

### [OpenLLaMA 13B 正式制品](https://huggingface.co/openlm-research/open_llama_13b/tree/d7f6a12aef16bbd50515f895a849b78db04daf6a)

作者的正式发布记录标 06-15；模型仓的上传记录显示，PyTorch 三个权重分片及其索引和 tokenizer 同见于 06-15 11:02:26 UTC 的确版，EasyLM 的确版上传记录为同日 11:11:38 UTC。以作者日期和两份具名制品互证归属，不把上传提交时间改写成首次公开秒。公告 README 的后续改动及 tokenizer 替换均在窗外，不能反作初始制品归属。

直接比较首版 `d7f6a12` 与随后 `416e0f5` 的 PyTorch `tokenizer.model`：文件等长，仅 `NormalizerSpec.remove_extra_whitespaces` 由 `false` 改为 `true`；不是新词表或权重差异。用 SentencePiece 0.2.1 作小规模回读：一空格和四空格缩进在首版产生不同 ID 并分别还原；后版二者 ID 完全相同，均解回一空格。两份都能保留样本中的换行。这个对照约束作者说明的适用版本，不能只读当前 README 标题或 `tokenizer_config.json` 推定历史行为。未执行实际权重、HF fast tokenizer 或 HumanEval，不声称重现代码能力变化；可复算样本和版本日期见[当日发现记录](../_sources/daily-20230616/DISCOVERY.md#openllama-13b-制品核验)。Ch11 已区分归一化造成的信息丢失与分词、原文可逆性，且要求 tokenizer revision 与 checkpoint 一起验收；本次只留确版复现证据，不加重复书稿段。

作为排除对照，Google 端侧扩散博客的部分 softmax 融合、受硬件约束的 FlashAttention、Winograd 和专用融合已见早稿；博客标 SD 1.5、早稿标 SD 1.4，内存数字重合不等独立复现或等质对照。WebGLM 按[前窗报告](../15/README.md)的确版归属，不移日期、不重复技术判断。

## 5. 缺口与下一步

- **本窗无尚可执行待办。** 窗口、14 个每日来源及原排除已独核；表外 [OpenLLaMA 13B](../_sources/daily-20230616/INDEPENDENT_REVIEW.md#openllama-13b-确版与整日收尾)的日期、确版差额和 Books 分流已实核。
- **本窗终态保留项，不支持正面证据、候选、Books 或无遗漏断言：** §2 各机构的历史目录缺口按[独立来源回执](../_sources/daily-20230616/INDEPENDENT_REVIEW.md#14-行来源的停止及隔离)限定实际边界。只有取得同窗可定日官方索引、原站可读捕获或带日期的具名作者原件，才定点重开受影响来源；现代仓提交时间和空目录不替代。
- 腾讯混元仍受用户暂停，不令其他日期停做，也不把未查写成无事件。

## 6. 复核

复核者：Dalton（非作者）
结论：通过

[独立回执](../_sources/daily-20230616/INDEPENDENT_REVIEW.md)记录原榜日期与停点、14 个每日来源、原排除，及 OpenLLaMA 13B 两份确版实测、发布日和 Ch11 已有覆盖。确认一个家族、无 Books 改动；外部保留不算覆盖通过。V3 结构检查通过。
