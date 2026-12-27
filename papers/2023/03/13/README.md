# Daily Research — 2023-03-13

**规范：** V3
**窗口：** 2023-03-12 ～ 2023-03-12
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-26T09:23:00+08:00

## 1. 结论

本窗没有确认达到贡献准入的材料，候选与证据审阅各 0，未触发 Books 写入。arXiv 的在窗原榜是此前的 03-10 公告，时区换算和两端回放证实 03-12 北京窗没有可确认的例行新批次；DataCite 的零条登记不是对其他公开渠道的推断。研究目录有界核查能排除若干具名线索，不能据此称全源无遗漏；隔离项和条件见 §5。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [News RSS](https://openai.com/news/rss.xml) 1,492 项取完整 pubDate 后按 UTC 裁窗，0 条；Research 近邻原件及 GPT-4 作者日期定点 | 已检查 | RSS 可见切片，不是完整历史题录 |
| SRC-ANTHROPIC | [同期附近 Research](https://web.archive.org/web/20230315041757id_/https://www.anthropic.com/research) 可见切片及 Claude 原发 03-14 | 受阻 | 缺精确窗内新闻/论文题录，具名 Claude 为窗外 |
| SRC-GOOGLE-AI | [DeepMind 当窗 Blog](https://web.archive.org/web/20230312053803id_/https://www.deepmind.com/blog) 所见首组日期止于 2022-12；Google Pubs 边界快照只回放目录壳、索引载荷 404 | 受阻 | 无法按原目录复核窗内发布；Blog 切片不覆盖 Pubs |
| SRC-META-AI | Meta Newsroom 同窗查询 HTTP 200 0、FAIR 近邻 Research 存档补定位 | 受阻 | 公共新闻不能替代同窗 FAIR 题录 |
| SRC-QWEN | [通义千问官方发布](https://www.alibabacloud.com/en/press-room/alibaba-cloud-unveils-new-ai-model-to-support?_p_lc=1) 日期 2023-04-11，目标产品路线未到 | 不适用 | 不含阿里其他研究 |
| SRC-DEEPSEEK | [现名公开组织](https://api.github.com/orgs/deepseek-ai)创建 2023-10-18；[最接近窗的域名回放](https://web.archive.org/web/20230201222427id_/http://deepseek.com/)仅存要求 JS/Cookies 的中间页 | 受阻 | 两者均不能判定官网 Research 的历史状态；缺同期可读目录或具名发布 |
| SRC-MOONSHOT | [发行人披露](https://www1.hkexnews.hk/listedco/listconews/gem/2024/1101/2024110102491.pdf#page=2) Moonshot 2023 年 4 月成立 | 不适用 | 不外推其他机构的研究 |
| SRC-TENCENT-HUNYUAN | 用户暂停；没有打开或查询任何入口 | 受阻 | 仅由用户解除暂停重开 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)现页可达但无同期捕获；ChatGLM-6B 仓精确定点查询 0 | 受阻 | 缺同期智谱题录或具名原发，提交查询不证明没有其他发布 |
| SRC-BYTEDANCE-SEED | [官方年档](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&page_token=0&count=20&order_desc=true)分类 1–4 一页各 0、均无下一页 | 已检查 | 仅当前入口可见回填；双语现行页不证历史覆盖，不外推其他语言、地区或字节其他组 |
| SRC-BAIDU-ERNIE | Blog 同期快照不可得；[仓库提交有界查询](https://api.github.com/repos/PaddlePaddle/ERNIE/commits?since=2023-03-11T16%3A00%3A00Z&until=2023-03-12T15%3A59%3A59Z&per_page=100) HTTP 200 0 条 | 受阻 | 缺同期技术发布列表，仓最晚图节点不等公开时间 |
| SRC-XIAOMI-MIMO | [MiMo 项目公开入口](https://github.com/XiaomiMiMo/MiMo)和组织定位至 2025 年 | 不适用 | 不覆盖小米其他研究 |
| SRC-MINIMAX | 英中文现行 Blog 正常，但没有同期目录；具名官方组织元数据为 2025 年 | 受阻 | 组织创建字段不能否定更早公开研究 |
| SRC-ARXIV | [首次回放](https://web.archive.org/web/20230311161556id_/https://arxiv.org/list/cs/new)和[窗末附近回放](https://web.archive.org/web/20230312160538id_/https://arxiv.org/list/cs/new)字节相同，New/Cross/Replace 头均 Fri 10 Mar；后一榜只看 Mon 13 Mar 头。历史公告日程、北京时间和查询停止点见[当日发现记录](../_sources/daily-20230313/DISCOVERY.md) | 已检查 | 只关闭例行时段与已见原件，非例行具名公告可重开 |
| 补检：[DataCite](https://api.datacite.org/dois) | `arxiv.content` + UTC 窗 `registered`，0 条 0 页；不代替版史 | 已检查 | DOI 登记不涵盖所有替换或作者首发 |
| 表外：[Stanford CRFM](https://crfm.stanford.edu/2023/03/13/alpaca.html) | 主题与日期补检定位 Alpaca 作者原发，署日 03-13 | 已检查 | 只核具名论文外事件，不是机构题录；本窗无实际触发的按需来源 |

## 3. 候选与判断

无。原榜旧批和具名机构窗外样本在[当日发现记录](../_sources/daily-20230313/DISCOVERY.md)分层留证。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |

## 4. 证据与知识整合

没有落窗候选，未新增证据采用命题，未修改 Books。窗口判定与来源限制不是知识整合产出。

## 5. 缺口与下一步

本窗终态保留项（不用于正面证据、Books 或无遗漏判断）：

- [Google Pubs 原件壳](https://web.archive.org/web/20230312194614id_/https://research.google/pubs/)的当期 `publications-61ae…` 目录载荷取回 404、旧 feed 亦 404。取得同版完整且带日期目录，或取得具名当窗作者发布/同版原文与日期时，定点重开 `SRC-GOOGLE-AI` 对应材料；DeepMind Blog 只限已见页面。
- [Anthropic Research](https://www.anthropic.com/research)、[Meta FAIR Research](https://ai.meta.com/research/)、[Z.ai Research](https://www.zhipuai.cn/zh/research)、[ERNIE Blog](https://ernie.baidu.com/blog/zh/)与 [MiniMax Blog](https://www.minimax.io/blog)：现行目录、边界附近存档、新闻/仓库切片不能确认本窗完整题录。取得任一同期带日期的可读目录、具名官方发行或作者原稿及有效日期时，仅重开该源对应材料，不扩大批次。已核具名样本与端点见[恢复记录](../_sources/daily-20230313/DISCOVERY.md#原始入口恢复的停止位置)。
- [DeepSeek Research](https://www.deepseek.com/)：现名 GitHub 组织元数据只限定该仓源；[Wayback 定点近邻查询](https://archive.org/wayback/available?url=www.deepseek.com%2F&timestamp=20230312)只给出窗前域名中间页，没有研究条目可判采。若取得同期可读的官方研究目录，或具名第一方技术稿和当窗发布时间，定点重开 `SRC-DEEPSEEK`，不以组织创建日代替。
- arXiv 非例行公告或其他渠道先公开：若出现具名窗内线索，需相应公告头、可日期化的精确版本/官方发布或足以锁日的原始联合证据；仅重开受影响事件，不按名义时刻推断全量。腾讯混元继续暂停，只有用户解除后才访问。

## 6. 复核

复核者：Schrodinger（非作者）

结论：通过

[整日独立回执](../_sources/daily-20230313/FINAL_INDEPENDENT.md)复用首批准入，核对窗口两端、3 个 arXiv 事件段及分层样本，独立重取 OpenAI RSS、Seed 入口与 Google 目录载荷，读回 DeepSeek 范围修正和 §5 重开条件。0 候选、无实际 Books 写入。格式校验通过，不代替语义复核。
