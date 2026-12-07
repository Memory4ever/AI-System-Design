# Daily Research — 2024-07-07

**规范：** V3
**窗口：** 2024-07-06 ～ 2024-07-06
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T00:24:00+08:00

## 1. 结论

本窗可核并入选 1 个材料家族，标准审阅 1 个，Books 改动 0。WAIC 的快手可图（Kolors）首次模型工件发布展示了一条独立于去噪骨干换代的改进路径：保留 SDXL 式 U-Net，以双语 LLM 提供文本条件，并用更细的图像描述和文字图像数据改善监督。首版报告有定性的 GLM/CLIP 对照，但整模评价没有把编码器、数据和高分辨率训练的收益隔离，不能据此断言双语 LLM 条件普遍优于 CLIP。

本窗 arXiv 没有常规 CS 公告批次；7 月 6 日的原站回放仍显示上一批。机构档案缺口单列，不转写为零命中，也不影响已定日的快手发行事件。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/)与[官方 RSS](https://openai.com/news/rss.xml)共 1435 条订阅记录；转北京时间后，相邻 06-27 CriticGPT → 07-10 合作公告之间无本窗项，日期切片在下一条停止。 | 已检查 | 限公开订阅面。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)与 Anthropic 官方域临近 07-06 的模型、Agent、训练、系统/评估窄查；[评估资助公告](https://www.anthropic.com/news/a-new-initiative-for-developing-third-party-model-evaluations)原页为 07-01，且对象为项目资助，不是评估实证。 | 受阻 | 现存可检索原文不能还原完整的 07-06 Research 日期段。 |
| SRC-GOOGLE-AI | [DeepMind News 第 9 页](https://deepmind.google/blog/page/9/)、[DeepMind Publications](https://deepmind.google/research/publications/?page=4)、[Google Research July Blog](https://research.google/blog/2024/07/)及[论文年入口](https://research.google/pubs/?category=2024)。月 Blog 从 07-09 才有条目；双域对 07-06 的语言模型、多模态、训练与推理查找未定位窗内原文。 | 受阻 | Blog 月份切片不代替两边的论文首公开日期档。 |
| SRC-META-AI | [Research](https://ai.meta.com/research/)、[FAIR Blog 第 9 页](https://ai.meta.com/blog/?page=9)的 06-20 → 07-23 段及官方域同窗模型/系统补查；相关的[3D Gen 技术条目](https://ai.meta.com/research/publications/meta-3d-gen/)为 07-02。 | 受阻 | Blog 及域搜索未恢复 07-06 的 FAIR 论文目录。 |
| SRC-QWEN | [官方 RSS](https://qwenlm.github.io/blog/index.xml)共 44 条；北京时间 06-07 Qwen2 → 08-08 Qwen2-Math 是最近相邻条目，之间无本窗帖。 | 已检查 | 限公开订阅面。 |
| SRC-DEEPSEEK | [API 版本日志](https://api-docs.deepseek.com/updates/) 06-28 → 07-24，核对 [DeepSeek-V2](https://github.com/deepseek-ai/DeepSeek-V2) 与 [Coder-V2](https://github.com/deepseek-ai/DeepSeek-Coder-V2)具名发布，没有找到 07-06 的新版本或机制披露。 | 已检查 | 限作者日志与具名发行，不能替代未刊研究目录。 |
| SRC-MOONSHOT | [平台日志](https://platform.kimi.com/blog/posts/changelog) 07-01 缓存公测 → 07-10 扩大可用层级；核 [MoonshotAI](https://github.com/MoonshotAI) 与 [Mooncake](https://github.com/kvcache-ai/Mooncake)具名项目，没有找到 07-06 的模型或系统机制首发。 | 已检查 | 限可见 changelog 和相关项目发行。 |
| SRC-TENCENT-HUNYUAN | 按用户指示暂停整源及不可分材料，不查询其替代入口。 | 受阻 | 仅在用户明确恢复后重开，不计零。 |
| SRC-ZAI | 首查[官方 Research](https://www.zhipuai.cn/zh/research)，补[发行说明](https://docs.z.ai/release-notes/new-released)及 WAIC 具名公告。CodeGeeX4 在[作者复盘](https://www.zhipuai.cn/en/news/108)中明确为 07-05 发布，不把 07-10 报道日期或后续权重事件移入本窗。 | 受阻 | 未找回 07-06 的官方研究日期档；Kolors 对已有 ChatGLM3 的复用不算 Z.ai 新发行。 |
| SRC-BYTEDANCE-SEED | [论文目录](https://seed.bytedance.com/en/public_papers)与 2024 年 [Paper 分页](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&count=20&page_token=0&order_desc=true) / [Blog 分页](https://seed.bytedance.com/api/get_article_list_v2?article_type=2&publish_year=2024&count=20&page_token=0&order_desc=true)按时间戳转北京时间，四个队列均到 `has_more=false`，返回项无本窗；[火山方舟年度版本表](https://docs.volcengine.com/docs/ark/model-release-announcement-2024?lang=zh)邻界 06-28 → 08-06，无 07-06 台账行。 | 受阻 | Paper、Blog API 返回数与声明总数不合，产品版本表不补齐研究档。 |
| SRC-BAIDU-ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/)、[ERNIE 项目](https://github.com/PaddlePaddle/ERNIE)、[千帆日志](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj)之 07-04 KTO/数据导入 → 07-08 数据增强 API，及[WAIC 官方复盘](https://cloud.baidu.com/news/news_bcd448b8-4739-47a4-8429-ab06eb40ba53)注明 07-05 企业开放/工具升级。 | 已检查 | 已取证产品和具名技术线索，不以产品日志代表全部论文。 |
| SRC-XIAOMI-MIMO | [MiMo 原仓](https://github.com/XiaomiMiMo/MiMo)和[官方披露第 3 页](https://ir.mi.com/static-files/ad8fe815-6b9f-4ee5-bd3c-5a83c1c76f9a#page=3)指向首个 MiMo 推理模型 2025 年 4 月发布。 | 不适用 | 只限 MiMo 源，不泛指小米研究。 |
| SRC-MINIMAX | [英文 Blog](https://www.minimax.io/blog)、[中文 Blog](https://www.minimaxi.com/blog)、[Agent Tech](https://agent.minimax.io/docs/techblog)与[中文 News 末页](https://www.minimax.cn/api/news?page=9&locale=zh)回溯展台公告。公告只列 07-04～07-07 产品展示，07-04 的论坛及 04/05 团队交流，并无 07-06 可核机制发布。 | 受阻 | 末页历史字段最早为 2024-10-23；被迁入的展台预告不等于 07-06 原始技术日期档。 |
| SRC-ARXIV | [当年公告规则](https://raw.githubusercontent.com/arXiv/arxiv-docs/b9ecc5e9cce6a2e1c4ad0044dc0384422b284ef5/source/help/availability.md)美东周五无常规公告；[07-06 本窗原榜回放](https://web.archive.org/web/20240706120938id_/https://arxiv.org/list/cs/new)页眉仍为 07-04，与[07-04 原榜](https://web.archive.org/web/20240704015357id_/https://arxiv.org/list/cs/new)相符，下一原榜为 [07-08](https://web.archive.org/web/20240708042014id_/https://arxiv.org/list/cs/new)。 | 已检查 | 只覆盖该窗口常规公开事件，不排除作者另行公开。 |
| 补检：[DataCite](https://api.datacite.org/dois) | arXiv 登记方 `arxiv.content` 的[本窗 UTC 半开区间](https://api.datacite.org/dois?client-id=arxiv.content&query=registered%3A%5B2024-07-05T16%3A00%3A00Z+TO+2024-07-06T16%3A00%3A00Z%7D&page%5Bsize%5D=1)计数 0；07-08 当批相应 00Z–16Z 对照为 1378。 | 已检查 | 只是 v1 登记旁证，不替代原榜，也不涵盖版本修订。 |
| 表外：[快手 Kolors](https://github.com/Kwai-Kolors/Kolors) | [快手 WAIC 复盘](https://ir.kuaishou.com/zh-hans/news-releases/news-release-details/kuaishoudamoxingshoucijitiliangxiang)与 [Kolors 初期发行记录](https://github.com/Kwai-Kolors/Kolors/blob/b01bb18aad098edb77ba73062da7ba8963e167b3/README.md)、[作者权重历史](https://huggingface.co/Kwai-Kolors/Kolors/commits/main)相互定位；同场可灵仅公开可用性、时长和控制功能，未公开足以判明变化的实现或对照。 | 已检查 | 限 07-06 具名发行，同一论坛不扩大为大会全量扫描。 |

[来源停点、时间和排除样本](../_sources/daily-20240707/DISCOVERY.md)。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Kolors: Effective Training of Diffusion Model for Photorealistic Text-to-Image Synthesis（首版工件发行）](https://github.com/Kwai-Kolors/Kolors/blob/b01bb18aad098edb77ba73062da7ba8963e167b3/README.md) | 2024-07-06 | 英文导向的图文条件难覆盖复杂中文描述；在 SDXL 式去噪骨干上使用双语 LLM 条件与重新描述的配对数据，使更换文本条件成为独立于换去噪骨干的可验证选择；2 + 2 + 2 = 6 | 标准完成 | 仅报告：可核的是一套联合设计，缺同预算的分项证据，不把单一组件写成通用改进。 |

## 4. 证据与知识整合

### [Kolors: Effective Training of Diffusion Model for Photorealistic Text-to-Image Synthesis（首版工件发行）](https://github.com/Kwai-Kolors/Kolors/blob/b01bb18aad098edb77ba73062da7ba8963e167b3/README.md)

- **哪个事件：** 团队发行日志和快手复盘都确认 07-06 发行。作者权重仓 [首个文件树](https://huggingface.co/Kwai-Kolors/Kolors/tree/f681f00c1b9c92cc16a57389acf28eb5ef55aa75)的记录为 `2024-07-06T13:48:23Z`，当窗的 [FP16/FP32 文件更新后版本](https://huggingface.co/Kwai-Kolors/Kolors/tree/18c8677267b5824133000366295d74b54bd5687a)是 `15:57:57Z`。不把文件修补写成独立机制，也未下载权重验证运行。权重有[单独的模型许可](https://huggingface.co/Kwai-Kolors/Kolors/blob/18c8677267b5824133000366295d74b54bd5687a/MODEL_LICENSE)，不由代码许可推断其使用条件。07-03 榜单是既有曝光，[技术 PDF](https://raw.githubusercontent.com/Kwai-Kolors/Kolors/bd9bfffab28b51baa2c236daf663524e98152f74/imgs/Kolors_paper.pdf)的作者 Git 提交时刻又早于模型发行；PDF 是该发行公告链接的机制证据，不据提交日期裁定论文首次公开。
- **机制与代价：** PDF §2.1.1–2.1.3、表 1–2 和图 2–3 描述 SDXL 式 latent U-Net，条件改用 ChatGLM3-6B-Base；[首版实现 L318–335](https://github.com/Kwai-Kolors/Kolors/blob/b01bb18aad098edb77ba73062da7ba8963e167b3/kolors/pipelines/pipeline_stable_diffusion_xl_chatglm_256.py#L318-L335)将提示截断到 256 token，再以倒数第二层输出作为逐 token 条件，并取末层最后位置作为 pooled 条件。详细重描述与原始 caption 混用；中文视觉文字训练还包含合成文字图像与真实场景文字，不把“理解中文提示”和“准确画出中文字”当成同一项能力。额外文本编码体量和重标注开销是设计代价，文中没有可比端到端时延或成本。
- **高分辨率的另一项变化：** PDF §2.2.2 图 4–6 说明同一噪声日程在较高分辨率下可能残留低频结构；作者把高分辨率训练日程从 1000 步延至 1100 步，并调整噪声参数以降低终点 SNR、接续早期训练日程。这里是训练日程而非声称推理需要 1100 次去噪；图 6 同时改变高质量数据与高分辨率训练，不足以归因给日程本身。
- **评价边界：** 图 2 的 GLM/CLIP 对照只显示少数复杂条件样例，支持假设与可行性，不能估计总体因果效应。PDF §3.1–3.2、图 8 的作者评测用 KolorsPrompts，四图/提示，约 50 位专业评审、每图五次评价，图像 1024×1024；Kolors 用中文提示，其他模型用英文，并非同语种、只替换编码器的对照。发行页的人评表中 Kolors 和 Midjourney-v6 整体评分相近，Kolors 的提示忠实度也没有胜出。模型版本口径为 2024 年 4 月对照；评测推理硬件、精度、batch、并发及端到端时延未披露，未作生产性能判断。
- **Books：** 相关长期问题属 `MULTIMODAL-REPRESENTATION`，即文本到生成网络的条件接口。这里有一套可查的具体实现，但没有支持独立改写该机制的对照，选择仅报告，不把该组合写成新生成范式或与 CLIP 的普遍优劣结论。

## 5. 缺口与下一步

以下为本窗终态保留项，不用于正面证据、Books 或无遗漏断言；只在取得对应原件或获恢复授权时定点重开。

- 历史目录保留项：Anthropic Research、Google/DeepMind 论文、Meta/FAIR 论文、Z.ai Research、Seed Paper/Blog、MiniMax 技术档。§2 保留各自已查原页及停止边界。各缺覆盖 07-06 的带日期原机构研究切片（Seed 补足实际未返回条目）或可直接归日的具名原始发布。不用于支持无遗漏、空日或 Books 断言；取得任一原件只重开相应来源与受影响事件。
- 腾讯混元及不可分材料、指定 OpenReview `FDruZlKWUb` 维持暂停，不查替代入口、不计零；AI for Science 按 ROADMAP 暂缓。

窗外线索，不阻塞本窗：07-05 的 [CodeGeeX4 公告](https://www.zhipuai.cn/en/news/108)、[ERNIE 论坛开放与工具链变更](https://cloud.baidu.com/news/news_bcd448b8-4739-47a4-8429-ab06eb40ba53)、[MiniCPM-S-1B 发布](https://github.com/OpenBMB/MiniCPM#-changelog)只在对应日报核其贡献与重复关系；未在本日报重新评分。

## 6. 复核

复核者：主智能体（非本日报作者）

结论：通过

独立核对北京时间 07-06 窗口、14 个每日源与外部保留、假期/周末前后原始榜及登记口径。1/1 候选重开同日发行证据及固定提交的技术 PDF、实现，核对 256-token 路径、文本特征的读出、表/图的受限对照与训练日程不等推理步数；未下载模型或复现实验。抽核快手同场可灵的功能事实以及前一日的智谱、百度记录，均按其日期、证据角色处理，不因厂商发布而额外收录。`MULTIMODAL-REPRESENTATION` 对应条件接口，现有材料不足支持独立重写，不改 Books。V3、链接与变更范围检查通过，不为不可得档案背书。
