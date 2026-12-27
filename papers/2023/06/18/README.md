# Daily Research — 2023-06-18

**规范：** V3
**窗口：** 2023-06-17 ～ 2023-06-17
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-21T18:46:02+08:00

## 1. 结论

在实际可查的公告和作者原件中，没有确定归入本窗的新机制或重要修订。arXiv 有当窗 DOI 登记，但同时段回放仍显示前一批公告；登记数不等于当日首公开数。候选 0、需证据审阅 0、Books 改动 0，已独立复核。机构旧目录缺口留 §5，不作为零新增断言。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 RSS](https://openai.com/news/rss.xml) 1,481 项按北京 06-17 过滤为 0；06-13 API 更新与 06-28 London 是相邻日期；Research 两种精确路径的同窗 CDX 返回空。 | 已检查 | 限公开 RSS 和恢复入口，不推出已覆盖失存页面。 |
| SRC-ANTHROPIC | [旧 News](https://web.archive.org/web/20240117110819id_/https://www.anthropic.com/news) 相邻日期为 06-13 和 06-29，无 06-17 记录；官方 Research 精确 CDX 返回空。 | 受阻 | 旧 News 不替代历史 Research 的独立目录。 |
| SRC-GOOGLE-AI | [Google Research June](https://research.google/blog/2023/06/) 两页 12+4，目标日夹在 06-15 与 06-18 CVPR 导读之间；[DeepMind News](https://deepmind.google/blog/page/11/) 查相邻 YouTube 与 RoboCat 官方原帖；现行/旧 Research 公开入口的精确 CDX 未找到本窗独立论文目录。 | 受阻 | Blog 已检查；缺可按日裁切的旧 Publications 或具名作者原件。 |
| SRC-META-AI | [当窗 FAIR 根页](https://web.archive.org/web/20230616224837id_/https://research.facebook.com/)与[第二种官方 Research 选编](https://web.archive.org/web/20230617003622id_/https://ai.facebook.com/research)分开核，不把页面捕获当发布时间；具体卡片身份、日期和旧目录试取见[来源记录](../_sources/daily-20230618/DISCOVERY.md#机构和具名排除)。 | 受阻 | 缺同期完整技术出版目录。BinDC 会程、原稿与根页捕获仍不足以定首公开日。 |
| SRC-QWEN | Qwen 博客精确 CDX 无同窗记录；QwenLM/Qwen、QwenLM/Qwen-VL 两仓 main 过滤明确无提交。 | 受阻 | 只排除两仓默认分支切片；缺同期官方目录或具名作者原件。 |
| SRC-DEEPSEEK | Research 官方入口精确 CDX 无同窗记录，DeepSeek-Coder main 指定窗口返回空。 | 受阻 | 不能用后续公开仓库排除早期发布。 |
| SRC-MOONSHOT | Kimi Platform Blog 精确 CDX 无同窗记录；[官方 GitHub](https://github.com/MoonshotAI)中两个当时已建立的可见仓库均实查对应分支指定日期，无提交。 | 受阻 | 缺同期技术目录或可定日作者发布。 |
| SRC-TENCENT-HUNYUAN | 暂停槽；未查主入口或备用入口。 | 受阻 | 用户明确授权恢复后才重开。 |
| SRC-ZAI | 官方 Research 当窗 CDX 无捕获；ChatGLM-6B main 过滤无提交。 | 受阻 | 缺具日 Research 旧目录或作者原件，主分支不是完整发布史。 |
| SRC-BYTEDANCE-SEED | Research 与 Public Papers 的本窗精确 CDX 无捕获；官方 2023 英文论文 API 返回 10+1 到末页，本窗无公开目录日期，两个相邻字段为 06-13、08-28。 | 受阻 | 现行回填接口不代同期机构发布目录；需具名原件加可定日依据。 |
| SRC-BAIDU-ERNIE | 技术博客入口精确 CDX 无当窗记录；PaddlePaddle/ERNIE main 日过滤无提交。 | 受阻 | 仅主分支和技术博客已查范围，需带日期旧目录或原件。 |
| SRC-XIAOMI-MIMO | [官方披露](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/0527/2025052700616.pdf#page=3)定首个开源 MiMo 推理模型在 2025 年 4 月。 | 不适用 | 仅指注册表 MiMo 模型线。 |
| SRC-MINIMAX | 英文/中文 Blog 和 Agent Tech Blog 精确 CDX 无本窗记录；MiniMax-01 main 日期筛选无结果。 | 受阻 | 月级产品里程碑不作首公开或本日技术发布；需当期官方目录或具名原件。 |
| SRC-ARXIV | [窗前原榜、同窗三次回放和窗后新榜](../_sources/daily-20230618/DISCOVERY.md#同期公告与注册补检)；DataCite 读完 2 页，注册元数据按约定 12 类取主/副类，534 项已在窗前旧榜，惟一未匹配项按题摘排除。 | 已检查 | 限实际取回的 CS 公告状态与 DOI 补检；不宣称全球首公开或所有无 DOI 事件均已覆盖。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |

本窗未确认候选。归属错误可能把大批旧上榜材料算成新事件；按[同期清单与具名排除](../_sources/daily-20230618/DISCOVERY.md)处理。

## 4. 证据与知识整合

无经证据支持的窗内候选，不改 Books。具名未定日项不在候选、评分或 Books 队列内。

## 5. 缺口与下一步

**本窗终态保留项：** 以下外部缺口不支持正面证据、候选、Books 或无遗漏断言；只在对应原件到达时定点重开。

- **外部保留：** [BinDC 的 Meta 具名页](https://research.facebook.com/publications/fully-binarized-distance-computation-based-on-device-few-shot-learning-for-xr-applications/)的现行页面标记为 UTC 05-26 20:10:01（北京 05-27）并链接作者稿。该字段未证明同版全文当时已公开；[CVF 原稿](https://openaccess.thecvf.com/content/CVPR2023W/EVW/papers/Parmar_Fully-Binarized_Distance_Computation_Based_On-Device_Few-Shot_Learning_for_XR_Applications_CVPRW_2023_paper.pdf#page=1)与会程也不定论文首公开日。保留端侧小样本原型分类的局部边界；不计本窗候选或 Books，只在取得足以定日的同版作者或 CVF 发布时重开。
- **外部保留：** Anthropic Research、Google/DeepMind Publications、Meta FAIR 以及 Qwen、DeepSeek、Moonshot、智谱、Seed、百度、MiniMax 的同期原始目录缺口，重开只需可按日定界的当期目录或具名原始技术稿及公开证据。只重开 §2 对应行，不把旧档无捕获或 GitHub 零提交当零新增。腾讯混元仅在用户授权后恢复，不另走备用入口。

## 6. 复核

复核者：Wegener（非作者）
结论：通过

[独立回执](../_sources/daily-20230618/INDEPENDENT_REVIEW.md)复算旧榜/换榜、两页 1,378 条 DOI 登记及 535→534+1 的分类匹配；实核 §2 各来源停止范围、FAIR 两类页面与 BinDC 隔离。候选 0、Books 不变；§5 外部缺口不支持「无遗漏」。结构校验不代替本次语义复核。
