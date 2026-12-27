# Daily Research — 2023-05-29

**规范：** V3
**窗口：** 2023-05-28 ～ 2023-05-28
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-25T09:40:31+08:00

## 1. 结论

三份同期 arXiv 仍列 05-26 旧榜，没有北京 05-28 的常规公告；Google 博客精确 Atom 没有条目。ChatGLM-6B 两个本窗主分支合并只维护社区项目链接，具名追查 InferLLM 未发现同窗技术版；无可采用候选、无应写入 Books 的差额。未恢复的机构目录不计为查全或零命中。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 News RSS](https://openai.com/news/rss.xml) 05-25 与 05-31 相邻，无 05-28 条目 | 已检查 | 限官方 feed 所列发稿 |
| SRC-ANTHROPIC | [05-27 Research](https://web.archive.org/web/20230527043826id_/https://www.anthropic.com/research)和 [06-09 Research](https://web.archive.org/web/20230609031542id_/https://www.anthropic.com/research)实际原响应一致，最近两项为 05-24 | 已检查 | 同期可见目录上下夹，不能推出两次间全站无临时改动 |
| SRC-GOOGLE-AI | [05-28 精确 Atom](https://blog.research.google/feeds/posts/default?published-min=2023-05-27T16%3A00%3A00Z&published-max=2023-05-28T16%3A00%3A00Z&max-results=50)无条目；[近窗出版索引](https://web.archive.org/web/20230520075545id_/https://research.google/static/data/publications-5e68ed40932c3b354ff91572e417b76c02b1311baf33c67cd1abf07175919510.json)只具出版年份 | 受阻 | Blog 到达空页；Google/DeepMind 研究目录不具日级覆盖 |
| SRC-META-AI | [Newsroom 日期范围](https://about.fb.com/wp-json/wp/v2/posts?after=2023-05-27T00:00:00&before=2023-05-29T23:59:59&per_page=100&_fields=link,date,date_gmt,title)返回空数组 | 受阻 | 仅新闻分支，缺同期 FAIR 研究目录 |
| SRC-QWEN | 通义已于 [04-11 亮相](https://www.alibabacloud.com/en/press-room/alibaba-cloud-unveils-new-ai-model-to-support?_p_lc=1)，[技术原仓](https://github.com/QwenLM/Qwen)公开历史靠后 | 受阻 | 两个界标不能补齐 05-28 技术发稿 |
| SRC-DEEPSEEK | [Coder 公开仓元数据](https://api.github.com/repos/deepseek-ai/DeepSeek-Coder)仅确认该仓创建日期 10 月 | 受阻 | 缺同期机构发布目录或原始技术稿 |
| SRC-MOONSHOT | [官方历程](https://www.moonshot.cn/)只给春季组织起点、10 月产品事件 | 受阻 | 缺同期技术目录，不以产品日期否定论文 |
| SRC-TENCENT-HUNYUAN | 按用户要求暂停，未访问所有该源入口 | 受阻 | 只在显式解除后继续 |
| SRC-ZAI | [ChatGLM-6B 主分支日期查询](https://github.com/zai-org/ChatGLM-6B/commits/main?since=2023-05-27&until=2023-05-29)经原时间裁窗 2 项；[完整 diff 与具名追查](../_sources/daily-20230529/DISCOVERY.md#chatglm-社区项目链接定点证据) | 受阻 | 单仓内的技术范围已核，整站同期 Research 缺档 |
| SRC-BYTEDANCE-SEED | [官方 2023 年档 API](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&page_token=0&count=20&order_desc=true)论文/博客按 US/CN 共四切片，11/0/0/0 均到终页；`PublishDate` 北京 05-28 为 0 | 已检查 | 限现行目录，不等同期全量归档或作者首次发布 |
| SRC-BAIDU-ERNIE | [官方仓当前默认分支](https://github.com/PaddlePaddle/ERNIE/commits/release/v1.5/?since=2023-05-27&until=2023-05-29)与 [develop](https://github.com/PaddlePaddle/ERNIE/commits/develop/?since=2023-05-27&until=2023-05-29)历史范围，均无 commit group | 受阻 | 单仓两分支不能代机构研究发布，五月产品口径不能定日 |
| SRC-XIAOMI-MIMO | [MiMo 作者技术发布页](https://mimo.xiaomi.com/)公开技术线为 2025 年起 | 不适用 | 限小米 MiMo 模型线 |
| SRC-MINIMAX | [现行 Blog](https://www.minimax.io/blog)与[作者披露](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/1231/2025123100025.pdf#page=212)仅为当代入口和月份界标 | 受阻 | 缺 05-28 研究材料或具日 artifact 发稿 |
| SRC-ARXIV | [当日三份实际回放、历史公告日程、日级注册旁证与主题界限](../_sources/daily-20230529/DISCOVERY.md#arxiv-日窗) | 已检查 | 本日无常规新批次；旧榜不再做当日初筛 |
| 表外：[MegEngine InferLLM](https://github.com/MegEngine/InferLLM) | 由 ChatGLM 新增链接定点触发，检查 [主分支日期段](https://github.com/MegEngine/InferLLM/commits/main/?since=2023-05-27&until=2023-05-29)及[官方 Releases](https://github.com/MegEngine/InferLLM/releases) | 已检查 | 原分支可见两条实际为北京 05-29；只限该仓和日期段，无全站覆盖声明 |

未发现触发其他按需来源的本窗技术事件，未扫描每周来源。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |

没有已确认落窗及符合贡献门槛的候选。[智谱社区链接具名排除](../_sources/daily-20230529/DISCOVERY.md#chatglm-社区项目链接定点证据)。

## 4. 证据与知识整合

被引述的社区端侧推理描述并未在本窗提供新运行机制、对照协议、端侧硬件/精度/上下文条件或版本变更。不把项目清单新增当技术发布，不把其中的资源声明当性能证据。无 Books 差额，不请求 PRE。

## 5. 缺口与下一步

**本窗终态保留项：** 不用于正面证据、Books 或无遗漏断言，亦不计候选。§2 的未恢复机构范围只接受能按北京 05-28 裁切、含可独立核日期的官方目录/确版技术原文/实际版本发布日志，按对应来源定点重开；混元待用户解除暂停。

## 6. 复核

复核者：主协调（非本日报作者）
结论：通过

[整日独立复核](../_sources/daily-20230529/FINAL_INDEPENDENT.md)逐一复核三份原榜、两次实际提交及相关项目日期排除，抽核 Google/Meta、Anthropic 双回放与 Seed 四组现行年档。独立确认无准入项、无 Books 写入；V3 结构与一致性校验通过，不替代语义复核。
