# Daily Research — 2023-04-03

**规范：** V3
**窗口：** 2023-04-02 ～ 2023-04-02
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-25T09:34:00+08:00

## 1. 结论

两份当窗 arXiv 原榜仍是 03-31 批次，下一批在 04-03 北京时间。ChatGLM-6B 有一条落窗的公开修正：P-Tuning 的生成评测过去会丢弃批输入显式给出的位置信息，修正后把它传入模型生成入口。共 1 项候选，经深入审阅，评估执行链的长期约束已有 Books 覆盖，无书稿写入。非作者复核已通过；机构目录缺口不作零发布断言。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [News RSS](https://openai.com/news/rss.xml)解析 1,492 条、转北京日，窗内 0，邻 03-24/04-05；Research 精确 CDX 为空。 | 受阻 | News 不代同期 Research 题录。 |
| SRC-ANTHROPIC | [同期 Research 捕获](https://web.archive.org/web/20230527043826id_/https://www.anthropic.com/research)可见相关题录邻 03-16/05-04；当窗精确 CDX 无。 | 受阻 | 仅保存实际可见题录，不以晚捕获断言全站或历史分页。 |
| SRC-GOOGLE-AI | [研究博客 Atom](https://blog.research.google/feeds/posts/default?published-min=2023-04-01T16%3A00%3A00Z&published-max=2023-04-02T16%3A00%3A00Z&max-results=50)为 0；Google Pubs 精确 CDX 无，DeepMind 官方入口按同日模型/训练/多模态补检。 | 受阻 | 博客可证，仍缺两家按日可裁的同期论文目录。 |
| SRC-META-AI | [Newsroom 定日查询](https://about.fb.com/wp-json/wp/v2/posts?after=2023-04-01T00:00:00&before=2023-04-03T23:59:59&per_page=100&_fields=link,date_gmt,title)返回空数组；FAIR 旧页当窗 CDX 无；[SA-1B 卡](https://ai.meta.com/datasets/segment-anything)日期为 04-05。 | 受阻 | Newsroom、FAIR Research 与其他作者入口不是同一集合。 |
| SRC-QWEN | 官方博客精确 CDX 无；[04-11 通义公开活动](https://www.alibabacloud.com/en/press-room/alibaba-cloud-unveils-new-ai-model-to-support?_p_lc=1) 仅作近窗边界。 | 受阻 | 04-11 不能否定本日有其他原件；需同期技术目录或可核日期原页。 |
| SRC-DEEPSEEK | 现主页精确历史 CDX 无；[DeepSeek-Coder 公开仓资料](https://api.github.com/repos/deepseek-ai/DeepSeek-Coder)的创建字段是 10-20，不代组织首发。 | 受阻 | 缺 04-02 同窗技术目录或具名原件。 |
| SRC-MOONSHOT | [Kimi 平台博客](https://platform.kimi.com/blog)精确 CDX 无。 | 受阻 | 缺同期技术原件，不能由现站时间线推出研究起点。 |
| SRC-TENCENT-HUNYUAN | 用户暂停，未访问原站及替代入口。 | 受阻 | 明确解除暂停后才重开。 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)精确 CDX 无；[ChatGLM-6B](https://api.github.com/repos/THUDM/ChatGLM-6B/commits?since=2023-04-01T16:00:00Z&until=2023-04-02T15:59:59Z&per_page=100)本窗 Git 历史五项，两处实读补丁及同期公开推送。 | 受阻 | 主仓具名修正已核，不能代完整 Research 目录。 |
| SRC-BYTEDANCE-SEED | [年档 API](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&page_token=0&count=20&order_desc=true)论文/博客及 US/CN 四组共 11/0/0/0，无下一页。用 PublishDate 查本窗 0。 | 已检查 | 只限现行年档返回，不保证同期作者发布全集。 |
| SRC-BAIDU-ERNIE | [ERNIE 官方仓本窗](https://api.github.com/repos/PaddlePaddle/ERNIE/commits?since=2023-04-01T16:00:00Z&until=2023-04-02T15:59:59Z&per_page=100)为空；旧技术博客同期 CDX 无。 | 受阻 | 主分支不代历史技术目录或发布。 |
| SRC-XIAOMI-MIMO | [仓资料](https://api.github.com/repos/XiaomiMiMo/MiMo)及[小米公司披露](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/0527/2025052700616.pdf#page=3)把该模型线的公开起点放于 2025 年 4 月。 | 不适用 | 不涉及其他小米 2023 年研究。 |
| SRC-MINIMAX | [发行人官网](https://ir.minimax.io/en/corporate-information/company-profile)确认机构已成立，双语博客当窗 CDX 无。 | 受阻 | 成立时间不推出本日技术公开与否；缺同期原件。 |
| SRC-ARXIV | [当窗两份及窗后榜](../_sources/daily-20230403/DISCOVERY.md#arxiv-与机构可判断范围)三栏日界对照，历史日程及注册零记录只作旁证。 | 已检查 | 未见本窗新常规批次；不读邻日榜作为当日候选，不推互联网无任何额外首发。 |

未触发按需技术发布来源，不扫描每周来源。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [ChatGLM-6B：P-Tuning 生成评测传递 position_ids](https://github.com/zai-org/ChatGLM-6B/commit/c508f62b7009a5d5c0b390fb0e67f297dbcd014e) | 2023-04-02 | 防止已显式给出的位置信息在生成评测接口丢失；2 + 1 + 2 = 5 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [评估声明绑定完整对象](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#第一个不变量评估声明必须绑定完整对象) |

## 4. 证据与知识整合

### [ChatGLM-6B：P-Tuning 生成评测传递 position_ids](https://github.com/zai-org/ChatGLM-6B/commit/c508f62b7009a5d5c0b390fb0e67f297dbcd014e)

[公开推送与代码调用链](../_sources/daily-20230403/DISCOVERY.md#chatglm-生成评测的定点证据)表明改动位于生成评测分支，而非训练更新或位置编码算法。批次缺少该字段时行为不变；字段存在时，模型侧对应版本在首步使用给定值而不是自行计算，有缓存时会从给定值切出最后一列。实际运行未被复现，结果正确性与性能差异未披露。Ch66 已要求把会改变实际交付输入的适配层与版本纳入评估对象，并验证语义等价；不把局部补丁追加为通用位置编码知识。相邻 `padding=False` 补丁不用于证明本修正输出效应。

## 5. 缺口与下一步

- 本窗终态保留项：§2 未恢复的同期目录只在取得可按北京时间窗裁切的第一方原始记录时定点重开；混元仅在授权恢复后处理。保留项不用于正面证据、Books 或无遗漏断言。

## 6. 复核

复核者：04-01～04-10 分片作者（非本日报作者）

结论：通过

[非作者来源、准入与整日复核](../_sources/daily-20230403/FINAL_INDEPENDENT.md)复算公开时间，读回精确实现和 Books 位置，核查同日关联补丁与代表性窗外排除；机构保留范围没有被算成已证明无发布。V3 结构校验通过。
