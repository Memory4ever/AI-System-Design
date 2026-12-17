# 2023-12-08：机构历史恢复与新具名差分

来源日 BJT 12-07，即 UTC `[2023-12-06T16:00Z,2023-12-07T16:00Z)`。各仓默认支用 GitHub 日粒度页夹窗，再从页面结构字段转 UTC 算精确窗。API 返回限流时才使用公开历史页，不把限流或缺失目录判为零。混元未访问。

| 来源 | 真实结果与重开条件 |
| --- | --- |
| OpenAI | [官方 RSS](https://openai.com/news/rss.xml) HTTP 200、XML 1,451 条带时区，本窗无条目，前/后近邻为 11-29 08:00Z 人事稿及 12-13 08:00Z Axel Springer；同期 Research 精确 CDX 7 秒超时，不以 RSS 证明 Research 全覆盖。待可枚举同期目录或具名技术原件。 |
| Anthropic | 既有 [Discrim-Eval 机构原文](https://www.anthropic.com/research/evaluating-and-mitigating-discrimination-in-language-model-decisions) 与同日 arXiv 去重；旧 `/research` 精确 CDX 当窗实返 HTTP 200 空数组，不从站点当前精选补历史范围。 |
| DeepSeek | [LLM](https://github.com/deepseek-ai/DeepSeek-LLM/commits/main/?since=2023-12-06&until=2023-12-08)、[Coder](https://github.com/deepseek-ai/DeepSeek-Coder/commits/main/?since=2023-12-06&until=2023-12-08)各真实 HTTP 200，均只有夹窗邻日 commit group，本精确窗无记录；官网 exact CDX 200 空。只支持这两个仓的范围，旧 Research 待恢复。 |
| Moonshot | 博客 exact CDX 200 空；[Cookbook](https://github.com/MoonshotAI/MoonshotAI-Cookbook/commits/main/?since=2023-12-06&until=2023-12-08)真实历史页 200，没有当期组。待同期官方历史目录或具名原件，不以现仓代平台。 |
| Meta / Z.ai | Meta Research 精确 CDX 7 秒超时，已证 Imagine/Purple Llama 不重扫；Z.ai Research 精确 CDX 同样超时。智谱另有两组真实具名仓差分，见下节，不由仓覆盖历史研究。 |
| ERNIE / MiniMax / MiMo | [ERNIE](https://github.com/PaddlePaddle/ERNIE/commits/main/?since=2023-12-06&until=2023-12-08)官方历史页 HTTP 200 无组；文心技术博客与 MiniMax 的 `.io/blog`、`.com/blog` 各 exact CDX 200 空。千帆平台账已查，不代研究目录。小米 [发行人中报 p.11](https://ir.mi.com/static-files/29a59068-f19f-4199-9114-4450211c9461#page=11)记首代 MiMo 开源推理模型在 2025-04，2023 年此源不适用，不外推小米其它团队。 |

## 智谱两组追加窄准入

- **ChatGLM3 #552**：[官方 PR](https://github.com/zai-org/ChatGLM3/pull/552)实取 `mergedTime=2023-12-07T03:35:14Z`，BJT 11:35:14；主线 Git 合并时刻早一秒，采用 PR 公开事件。实读 [ee96b07 变更](https://github.com/zai-org/ChatGLM3/commit/ee96b0768c313801480353f334bb22cc83f1c505)：演示客户端的长度参数由固定总长改为 `max_new_tokens`，将输入长度与此生成预算相加与模型 `seq_length` 比较；多个 demo 端传下该预算。候选只取**输出预算与总上下文验收边界**，不重算前一日流式工具编排，不审任何执行环境/工具行为，不把演示前置检查当整个框架限制、安全或运行验证。
- **CogVLM 量化 demo 发布**：[7e28245 作者公告与 CLI 差分](https://github.com/zai-org/CogVLM/commit/7e282454b567ddeefb06d62e8de4b3e9d1e3c623)的 README News 本身标 12-07，当日主支还出现 [665e1a2](https://github.com/zai-org/CogVLM/commit/665e1a2bd4d0e3371d12b45c98b7bc463768322c) 的 web 参数传递/流式开关与 [83e1213](https://github.com/zai-org/CogVLM/commit/83e12134ab686140a1c9a32c3c4f6092c67b98e9) 的 web 量化路径。主支确版提交 UTC 07:06:59、09:25:31、09:37:09，只用于排列这三个版本，作者公告日不补造秒值。原 patch 中 SAT 模型加载区分直上 GPU 和先 CPU 调已有量化接口再搬；网页另将同一配置接入，不算又一次发布。不从 README 11 GB 推最小显存、全部层确实低比特、新权重、精度或部署时延；未运行，不照抄命令。拟仅收模型提供的部署路径确切选择，不当新量化算法。

两组送独立准入。其余来源保现有正向单条/产品手册，不从缺档填零，不重复 Anthropic/Meta 已证项目。

## 历史目录末端补核

- Google Research `research.google/pubs/` 与 Google Blog `blog.google/technology/ai/` 的当日 exact CDX 各实试 9 秒超时（0 字节），不能解释为没有条目。Google DeepMind 的现行夹窗目录和本窗 TPU v5p 正面事件已在发现记录分列；Dynamic Evaluation 的具名海报、会期和正文缺档另见[非作者定点](EVIDENCE_REVIEW_FIRST_REMAINING.md#dynamic-evaluation-日期保留复核)，不按日程或目录标签倒定首公开。仅随同期可遍历的历史索引或带公开时钟的具名正文重开各缺项。
- Meta `ai.meta.com/research/`、`ai.meta.com/blog/` 当日 exact CDX 此次各 HTTP 200、`[]`，更新前次超时结论，但不代表源零；正向原页 Imagine 与 Purple Llama 保持既定两家族处分。目录只在恢复真实历史可遍历实体或新的当窗具名作者原件时定点补核。
- Baidu `ai.baidu.com/tech/nlp/ernie` 的当日 exact CDX 实返 HTTP 200 空数组；既有文心技术博客档案、官方历史仓与千帆产品变更仍分账，不将空档或产品时间戳当 Research 全覆盖。
