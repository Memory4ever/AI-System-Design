# Daily Research — 2023-05-21

**规范：** V3
**窗口：** 2023-05-20 ～ 2023-05-20
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-25T09:17:00+08:00

## 1. 结论

已核实的常规 arXiv 榜仍为北京 05-19 的公告，不把旧榜上的 651 条当作本窗命中。Google Research 的本窗博客切片有一项：差分隐私实践指南是既有综述的配套解读，没有新的机制或可改变取舍的独立对照。当前候选 0，证据审阅 0，无 Books 差额；不以此断言机构目录无遗漏。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 News RSS](https://openai.com/news/rss.xml) 的 2023-05 日期段，05-18 与 05-22 相邻，未列本窗条目 | 已检查 | 限公开 feed 仍保留的切片，不补造首发时间 |
| SRC-ANTHROPIC | [05-27 的 Research 原榜](https://web.archive.org/web/20230527043826id_/https://www.anthropic.com/research)查训练、模型理解及可靠性：05-24 两项下邻为 05-04 | 已检查 | 限该归档 Research 目录，不外推全站 |
| SRC-GOOGLE-AI | [Google Research Atom](https://blog.research.google/feeds/posts/default?published-min=2023-05-19T16%3A00%3A00Z&published-max=2023-05-20T16%3A00%3A00Z&max-results=50) 共 1 项并以原字段裁窗；[Publications 历史壳、同版索引的实读结果](../_sources/daily-20230521/DISCOVERY.md#机构待恢复点) | 受阻 | Blog 已读；当期 Publications 只有年份粒度，DeepMind 新闻切片不覆盖研究目录 |
| SRC-META-AI | [Newsroom 官方接口](https://about.fb.com/wp-json/wp/v2/posts?after=2023-05-19T00:00:00&before=2023-05-21T23:59:59&per_page=100&_fields=link,date,date_gmt,title) 原响应为空数组；[MMS 作者页](https://ai.meta.com/research/publications/scaling-speech-technology-to-1000-languages/)为 05-22 | 受阻 | Newsroom 不替代 FAIR 当期研究目录 |
| SRC-QWEN | [通义官方 04-11 发稿](https://www.alibabacloud.com/en/press-room/alibaba-cloud-unveils-new-ai-model-to-support?_p_lc=1)说明产品线已存在；[Qwen 原仓](https://github.com/QwenLM/Qwen)的公开仓创建在 08-03 | 受阻 | 缺本窗可检索的同期技术目录 |
| SRC-DEEPSEEK | [DeepSeek-Coder 公开仓元数据](https://api.github.com/repos/deepseek-ai/DeepSeek-Coder)创建于 2023-10-20 | 受阻 | 仓创建只限该仓，不能确定组织本窗是否有原始发布 |
| SRC-MOONSHOT | [组织官方历程](https://www.moonshot.cn/)称 2023 春成立、2023-10 推出 Kimi | 受阻 | 产品发布边界不等于组织本窗目录 |
| SRC-TENCENT-HUNYUAN | 用户已暂停，不访问主站及替代来源 | 受阻 | 仅在显式解除暂停后恢复 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)现行目录无法裁历史日窗；[ChatGLM-6B 默认分支](https://api.github.com/repos/THUDM/ChatGLM-6B/commits?since=2023-05-19T16:00:00Z&until=2023-05-20T15:59:59Z&per_page=100)日窗无返回项 | 受阻 | 单仓提交不是机构目录 |
| SRC-BYTEDANCE-SEED | [当前论文目录](https://seed.bytedance.com/en/public_papers)非同期日级目录；[作者项目说明](https://seed.bytedance.com/en/blog/peking-university-bytedance-doubao-large-model-system-software-joint-laboratory-established-focusing-on-key-issues-in-ai-system-software)只界定 2023 成立 | 受阻 | 缺当窗作者发布档案 |
| SRC-BAIDU-ERNIE | [ERNIE 默认分支](https://api.github.com/repos/PaddlePaddle/ERNIE/commits?since=2023-05-19T16:00:00Z&until=2023-05-20T15:59:59Z&per_page=100)当窗无返回项；产品历史只有 2023-05 内测口径 | 受阻 | 缺具日公开技术事件及机构目录 |
| SRC-XIAOMI-MIMO | [MiMo 技术站](https://mimo.xiaomi.com/)已知公开技术线起于 2025 年 | 不适用 | 仅限清单定义的 MiMo 来源 |
| SRC-MINIMAX | [官方 Blog](https://www.minimax.io/blog)现行入口不能裁本窗；[作者披露](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/1231/2025123100025.pdf#page=212)只提供 2023-05 月份级里程碑线索 | 受阻 | 签约或月份级产品事件不证明有本窗技术正文 |
| SRC-ARXIV | [两份同期官方榜回放、历史日历与 DataCite 当窗零注册旁证](../_sources/daily-20230521/DISCOVERY.md#arxiv-公开窗口) | 已检查 | 常规 New/Cross/Replace 无新日批次；并非用 metadata 或旧榜声明任何平台绝对零事件 |

未发现本窗实际触发会议、评测轮次或关联项目重要发布的原始线索；未扫描每周来源。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |

暂无已证实落窗且符合贡献门槛的候选。[排除依据](../_sources/daily-20230521/DISCOVERY.md#首批校准)。

## 4. 证据与知识整合

无已入选材料。Google Research 博客提及的隐私单位、预算与训练覆盖范围属于明确区分保护契约的工程实践；本次读到的是已公开综述的作者讲解，没有可独立归因至本次发布的新增验证，故不产生 `PLATFORM-SECURITY` 书稿差额或 PRE 请求。

## 5. 缺口与下一步

**本窗终态保留项：** 不支持正面证据、候选、Books 或无遗漏判断。

- §2 所列 FAIR、DeepMind、Google Publications、Qwen、DeepSeek、Moonshot、智谱、Seed、ERNIE、MiniMax 的当期技术目录或具名原件缺口，只接受同日可核的官方目录、确定版本的作者正文或具上述边界的公开原件，届时只重开相应来源行。腾讯混元仅待显式解除暂停。

## 6. 复核

复核者：主协调（非日报作者）
结论：通过

[独立复核原件](../_sources/daily-20230521/FINAL_INDEPENDENT.md)重取两份公告原榜、核 DataCite 旁证，复查本窗唯一机构题材的时区、完整正文及排除理由，并抽查 OpenAI 与 Anthropic 的覆盖边界。独立确认无候选、无 Books 写入；余项按 §5 隔离。V3 结构与一致性校验通过，不替代语义复核。
