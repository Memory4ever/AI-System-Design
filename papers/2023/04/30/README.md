# Daily Research — 2023-04-30

**规范：** V3
**窗口：** 2023-04-29 ～ 2023-04-29
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-25T09:49:00+08:00

## 1. 结论

两份当窗 arXiv 原榜都仍是 04-28 批次。智谱主仓可核的新动作主要在更新项目索引和使用说明；其中“完整 RLHF”是所链接第三方项目的能力描述，不属于智谱模型的训练变更，也不足以确认第三方在当日发布了相应版本。本窗没有准入候选或 Books 改动。非作者复核已通过，机构档案和未定的代码发行日期仍按 §5 保留。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [News RSS](https://openai.com/news/rss.xml) 1,492 条转北京时间，本窗 0；同期 Research 精确 CDX 200/空。 | 受阻 | 资讯不代历史 Research 目录。 |
| SRC-ANTHROPIC | [同期 Research 05-27 捕获](https://web.archive.org/web/20230527043826id_/https://www.anthropic.com/research)有 03-16 和 05-04 近邻研究；当窗精确 CDX 200/空。 | 受阻 | 取得的研究目录切面不等同 04-29 完整技术发布。 |
| SRC-GOOGLE-AI | [Google Research 日期 Atom](https://www.blogger.com/feeds/8474926331452026626/posts/default?published-min=2023-04-28T16%3A00%3A00Z&published-max=2023-04-29T16%3A00%3A00Z&max-results=50)零条；Google Publications 和旧 DeepMind Publications 的精确 CDX 200/空。 | 受阻 | 博客范围可判断，缺同期出版目录。 |
| SRC-META-AI | [Newsroom 日期查询](https://about.fb.com/wp-json/wp/v2/posts?after=2023-04-28T00:00:00&before=2023-04-30T23:59:59&per_page=100&_fields=link,date_gmt,title)结果为空；旧 FAIR Publications 精确 CDX 200/空。 | 受阻 | Newsroom 不代 FAIR 研究发布。 |
| SRC-QWEN | 官方博客精确 CDX 200/空；[通义原发布](https://www.alibabacloud.com/en/press-room/alibaba-cloud-unveils-new-ai-model-to-support?_p_lc=1)仅证 04-11 已出现。 | 受阻 | 缺本日技术目录或具名原始发布。 |
| SRC-DEEPSEEK | [注册主页](https://www.deepseek.com/)精确 CDX 200/空；[Coder 仓](https://api.github.com/repos/deepseek-ai/DeepSeek-Coder)创建字段仅约束后续具名源。 | 受阻 | 无当窗技术原件，不用后出仓推组织无发布。 |
| SRC-MOONSHOT | [Kimi Platform Blog](https://platform.kimi.com/blog)精确 CDX 200/空。 | 受阻 | 缺历史研究目录或可核日期原件。 |
| SRC-TENCENT-HUNYUAN | 按用户要求暂停，没有访问主入口或替代渠道。 | 受阻 | 仅解除暂停后定点重开。 |
| SRC-ZAI | [ChatGLM-6B 主线历史](https://github.com/zai-org/ChatGLM-6B/commits/main/?since=2023-04-28&until=2023-04-30)北京时间四条，核文档、PR 首父归属与实际改动；Research 精确 CDX 200/空。 | 受阻 | 仓库活动不代同期研究档；具体排除见 §4。 |
| SRC-BYTEDANCE-SEED | [官方 2023 年档 API](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&page_token=0&count=20&order_desc=true)论文/博客及 US/CN 四切片为 11/0/0/0、均无续页；按 PublishDate 换算本窗零条。 | 已检查 | 仅现行年档切片，不等于同期公开全集。 |
| SRC-BAIDU-ERNIE | [官方仓 develop 历史](https://github.com/PaddlePaddle/ERNIE/commits/develop/?since=2023-04-28&until=2023-04-30)日期页面为空；技术博客精确 CDX 200/空。 | 受阻 | 单分支不代历史研究目录或其他发布。 |
| SRC-XIAOMI-MIMO | [正式公司披露](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/0527/2025052700616.pdf#page=3)首代开放 MiMo 模型线开始于 2025-04。 | 不适用 | 仅注册的 MiMo 研究来源。 |
| SRC-MINIMAX | [英文博客](https://www.minimax.io/blog)当窗精确 CDX 200/空，主题定日补检未找到本窗模型、推理或训练原件。 | 受阻 | 缺同期切片或具名官方原件。 |
| SRC-ARXIV | [04-29 00:01:07Z](https://web.archive.org/web/20230429000107id_/https://arxiv.org/list/cs/new)及[12:20:41Z](https://web.archive.org/web/20230429122041id_/https://arxiv.org/list/cs/new)都是 04-28 三段 517 条，结合当年日程与登记零条。 | 已检查 | 界定本窗官方 CS 常规公告，不否定其他首发或未留档的例外。 |
| 表外：[ChatGLM-Efficient-Tuning](https://github.com/hiyouga/LlamaFactory) | 因项目索引声称已支持 RLHF 而定点查看当前仓日期记录与[早期正式 tag](https://github.com/hiyouga/LlamaFactory/releases/tag/v0.1.0)。 | 受阻 | 当前主线与正式发布记录不能确定重命名前仓库的当窗版本；不作为既得候选。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |

没有独立确证属于当窗且符合贡献准入的材料。

## 4. 证据与知识整合

[具名排除及有界外部线索](../_sources/daily-20230430/DISCOVERY.md#仓库发布与范围)区分三种动作：PR 更新第三方项目介绍，README 说明如何固定现有模型 revision，评测链接指向已经公开的外部研究。没有模型、训练或 Serving 代码的变更被这些文件证明。没有对应 Books 差额，也不把未定的第三方版本当“仅报告”候选。

[ICLR 2023 活动日程](https://www.iclr.cc/Conferences/2023/Dates)不在本窗。[F-VLM 正式论文](https://openreview.net/pdf/7d9f5b2672aa5a14a75728dc195e5033b0f308aa.pdf)的冻结视觉语言 backbone 和检测头已见[早版正文](https://arxiv.org/abs/2209.15639v1)，不因会议关联重收。4 月 28 日代码提交仅是制品时间线索，不能断定本窗公开；详见[按需查证](../_sources/daily-20230430/DISCOVERY.md#iclr-与-f-vlm-制品线索)。

## 5. 缺口与下一步

- **本窗终态保留项：** §2 未恢复的机构历史档，要有可裁北京时间窗的原始目录或具名技术发布才定点重开；第三方 RLHF 线索仅在取得可定位 04-29 的公开推送/发行原件及训练流程差分时重开，不把现行仓快照或智谱目录文案当有效材料。F-VLM 只在日期可核的公开推送、作者发布或同期确版代码快照出现后重开制品事件，不重收论文。混元仅待授权。保留项不用于正面证据、Books 或无遗漏断言。

## 6. 复核

复核者：04-21～04-29 分片作者（非本日报作者）

结论：通过

[独立复核回执](../_sources/daily-20230430/FINAL_INDEPENDENT.md)实读两份原榜及前期同序 517 项，核对 PR 与第三方事件、日期去重、F-VLM 早版及代码线索隔离，并确认没有应纳入的证据或书稿写入。V3 结构校验通过。
