# 2023-12-29 Daily：发现与首批准入

窗口：2023-12-28 BJT（UTC `[12-27 16:00, 12-28 16:00)`）；检查 2026-12-09T22:34:56+08:00。

## arXiv

- [同期公告及假日日程](https://raw.githubusercontent.com/arXiv/arxiv-docs/f5ae15ba6afd7151d45e950355595a2fc0875458/source/help/availability.md)：ET 12-27 周三列延期，常规 20:00 槽对应本窗 09:00 BJT；此为名义调度。
- [CDX](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&matchType=exact&from=20231228&to=20231228&output=json&filter=statuscode:200) HTTP 200；[04:08:03Z](https://web.archive.org/web/20231228040803id_/https://arxiv.org/list/cs/new)、[05:46:52Z](https://web.archive.org/web/20231228054652id_/https://arxiv.org/list/cs/new)、[15:11:34Z](https://web.archive.org/web/20231228151134id_/https://arxiv.org/list/cs/new)重放均 200。三栏是 Wed, 27 Dec 23，05:46 与 15:11 两个 1–1023 序号/ID 序列一致。只证明恢复的 CS 常规榜未更新；不复筛前日 1023 条。
- [DataCite 登记检索](https://api.datacite.org/dois?query=doi%3A10.48550%2Farxiv.2312.%2A%20AND%20registered%3A%5B2023-12-27T16%3A00%3A00Z%20TO%202023-12-28T16%3A00%3A00Z%7D&page%5Bsize%5D=1000) 200、`total=0`。限定 2312 arXiv DOI 注册窗口，不用来证明版本、机构或站外无首次公开。

## 首批

| 窗内事件或代表排除 | 首筛与恢复 |
| --- | --- |
| [千帆 12-28 Token 计算、服务发现、训练产物/模型版本元数据](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2023%E5%B9%B412%E6%9C%88) | 拟入选一个平台发布家族。模型端对 prompt 长度计数、可查询部署服务、以及 trainType/评估结果存储身份是不同接口面：客户端可以从“猜 tokenizer 和可调用模型”转向服务自身契约，资产消费者可以区分模型级与版本级元数据。只审已公布契约，不宣布自动路由、精确账单或血缘强一致。令一个 owner 负责主要变化，避免把 API 数量计成候选。 |
| [千帆新增 tao-8k 相关 API](https://cloud.baidu.com/doc/WENXINWORKSHOP/s/7lq0buxys) | 作为同平台本日发布的服务接入子事件可留，不重列模型首发。[Amu 早期公开卡片](https://huggingface.co/Amu/tao-8k/commit/f3fe8d87b84b7f2da8f426a6e0caac60ad4d7470) 12-03 已有用法。官方当日记录可证 8K 模型接口接入，不能证训练机制变化或评测领先；旧 API 链接的精确契约待历史快照。 |
| [Qwen #881 容器依赖固定](https://github.com/QwenLM/Qwen/commit/4aab1d490b268783bdda80b87b7fb501539b7929) | 代表排除：18:14:38 +08:00 主支合入；[具体补丁](https://github.com/QwenLM/Qwen/commit/6c467b507b70e978b8e80f82477c4e7c86e50f05.patch)只把两个 Dockerfile 里的 PEFT 固定为 0.5.0，无具体改变模型训练算法或服务条件的证据。不声称运行已验证。 |
| [DeepSeek-LLM 主支历史](https://github.com/deepseek-ai/DeepSeek-LLM/commits/main/?since=2023-12-28&until=2023-12-29) | 页面实得 No commits，是查询范围的代码证据，不是 release / card / 官网研究零命中。 |
| [ChatGLM3 作者主支历史](https://github.com/zai-org/ChatGLM3/commits/main/?since=2023-12-28&until=2023-12-29) | 可见 OpenAI demo 等变更均为 BJT 12-29（包括带 +09:00 的 01:08 提交），不挪来本窗；只作跨窗去重。 |

旧版千帆链接中，[服务列表](https://cloud.baidu.com/doc/WENXINWORKSHOP/s/4lqoklvr1)、[模型版本详情](https://cloud.baidu.com/doc/WENXINWORKSHOP/s/Ulo5mqk5t)、[训练任务发布](https://cloud.baidu.com/doc/WENXINWORKSHOP/s/Jlnlm0rdx)当前均重定向新版目录，不把新版契约反推至 2023。可采用的事件依据是逐日 changelog 自身；具体返回 schema、适用模型和失败语义尚未恢复。

## 机构入口与缺口

- [Seed 当前官方历史 API](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&count=20&page_token=0&order_desc=true)：HTTP 200，`total=12`、`has_more=false`，实际无条目字段，不能核题名和日期。重开需要 2023 条目列表或同期具名作者稿。
  同日改用 `x-tt-locale: US` 实际取得 `sub_article_list` 11 条，读取发布毫秒字段换算 BJT；最新 Vista-LLaMA 为 12-12，次新 PixelLM 为 12-04，返回条目均不在本窗。`x-tt-locale: CN` 仍无条目；总数与可读数的差一条、CN 博客未覆盖不归零。
- GitHub REST 窗口 `since=2023-12-27T16:00:00Z&until=2023-12-28T15:59:59Z&per_page=100`，Qwen 三仓、DeepSeek 两仓、Z.ai 两仓和 ERNIE 返回速率限制 403。回退到 Qwen、DeepSeek-LLM、ChatGLM3 和 [PaddlePaddle/ERNIE 的 develop 历史](https://github.com/PaddlePaddle/ERNIE/commits/develop/?since=2023-12-28&until=2023-12-29) 的官方 GitHub HTML，均得 200；代码覆盖只限所列分支与日期筛选。其他相关仓库、发行档和模型记录未关闭。
- 对常规机构做 12-28 日期限定的中英模型/架构/系统词发现，尚未恢复完整同期 Research 切片。弱搜索不支撑零命中；混元按授权未查。

## 校准后：平台精确增量

- [原始月表](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2023%E5%B9%B412%E6%9C%88) 实读从 12-29 到 12-20 的相关行：12-28 API 段明确列 ERNIE 的输入 prompt Token 长度、按服务类型获取服务列表，以及第三方 tao-8k 接入。最后一项的[原作者卡片提交](https://huggingface.co/Amu/tao-8k/commit/f3fe8d87b84b7f2da8f426a6e0caac60ad4d7470)为 12-03T11:46:16Z；平台接入不是模型首发或训练证据。
- 同一月表 12-21 API 段已有 `trainType`、`resultDatasetStorageType`、`resultDatasetStorageId`、`resultDatasetRawPath` 以及已有模型新版本说明；12-28 SDK 段重见这些项，不重复作为新增 schema。12-20 计费是分开的事件，不用它把输入估算等同账单。
- 已从现行服务列表、tao-8k、模型管理旧路径跟到新版页面，不反推 2023 契约。[服务列表 exact CDX](https://web.archive.org/cdx/search/cdx?url=cloud.baidu.com%2Fdoc%2FWENXINWORKSHOP%2Fs%2F4lqoklvr1&matchType=exact&from=20231220&to=20240116&output=json&filter=statuscode:200)和 [tao-8k exact CDX](https://web.archive.org/cdx/search/cdx?url=cloud.baidu.com%2Fdoc%2FWENXINWORKSHOP%2Fs%2F7lq0buxys&matchType=exact&from=20231220&to=20240116&output=json&filter=statuscode:200)实返 200 空；Token 行本身没有独立链接。仅采用公告可证的操作类别，不采用精确 schema、兼容保证、正确账单或性能。

## 机构历史补检和停止点

| 来源 | 实查范围及边界 |
| --- | --- |
| OpenAI | [官方 RSS](https://openai.com/news/rss.xml) 1,450 条，按 pubDate 换算 BJT 无 12-28 条目；[12-27 Research 回放](https://web.archive.org/web/20231227091543id_/https://openai.com/research) 200，可读 12-14 原标题，但采集在本窗前。只证 RSS 切片及旧索引，不认证独立 Research 全集。 |
| Anthropic | [现站 Research](https://www.anthropic.com/research)可读较新目录、旧 index exact CDX 返回 200 空；回到具名 [12-07 研究正文](https://www.anthropic.com/news/evaluating-and-mitigating-discrimination-in-language-model-decisions)核日期而排出本窗。缺本窗日级 Research 记录。 |
| Google | [Google Research 十二月原月档](https://research.google/blog/2023/12/) 12 项，最近 12-22，12-28 无；[DeepMind 博客第 10 页](https://deepmind.google/blog/page/10/)与[出版索引第 7 页](https://deepmind.google/research/publications/page/7/)定点到十二月，出版索引夹窗 12-25／01-04，无 12-28。Google Research Publications 的 12-28 单日 exact CDX 重试为 200 空，论文覆盖仅留逐日原件条件。 |
| Meta | [现行 Research](https://ai.meta.com/research/)无日级历史切片，旧 Blog 路径 CDX 当次 503；[官方 Audiobox](https://ai.meta.com/research/publications/audiobox-unified-audio-generation-with-natural-language-prompts/)正对照 12-11，不代同期目录。 |
| Qwen | Qwen 主支仅已列的容器依赖代表排除；[Audio](https://github.com/QwenLM/Qwen-Audio/commits/main/?since=2023-12-28&until=2023-12-29)与 [VL](https://github.com/QwenLM/Qwen-VL/commits/master/?since=2023-12-28&until=2023-12-29)指定分支实返空；[72B](https://huggingface.co/api/models/Qwen/Qwen-72B/commits/main)／[72B-Chat](https://huggingface.co/api/models/Qwen/Qwen-72B-Chat/commits/main) 15／12 条 UTC 工件履历无本窗事件。 |
| DeepSeek | LLM 主支查询空，[Coder 主支](https://github.com/deepseek-ai/DeepSeek-Coder/commits/main/?since=2023-12-28&until=2023-12-29)给出 4 条、原字段均为 12-29 00:21–00:24 BJT，不移入本窗。作者 [67B-Chat](https://huggingface.co/api/models/deepseek-ai/deepseek-llm-67b-chat/commits/main)／[Coder 33B Instruct](https://huggingface.co/api/models/deepseek-ai/deepseek-coder-33b-instruct/commits/main) 7／27 条历史按原 UTC 切片无本窗事件，不能代 Research 日档。 |
| Kimi | [本窗官网 09:10:42Z](https://web.archive.org/web/20231228091042id_/https://www.moonshot.cn/) 200，只有约 1 KB 前端壳、无可读事件目录；[站方开放平台回顾](https://platform.kimi.com/blog/posts/kimi-latest)指平台 2024-01-31 才公测，不能替换 2023 消费端历史。 |
| 智谱／百度 | [智谱现行 Research](https://www.zhipuai.cn/zh/research)与 [ERNIE 研究现站](https://ernie.baidu.com/zh/research/)均不能恢复日级旧研究目录。ChatGLM3 与 ERNIE 指定分支已查；千帆公告是平台的独立实证，不代 ERNIE 研究。 |
| MiMo／MiniMax | [小米发行人 2025 Q1 披露](https://ir.mi.com/static-files/ad8fe815-6b9f-4ee5-bd3c-5a83c1c76f9a#page=3)与[官方技术目录](https://tech.mi.com/opensource)明确首代 2025-04，限定 MiMo 不适用。[MiniMax 中文 Blog](https://www.minimaxi.com/blog)可读日期最低 2025-01-15，当前 [官方技术回顾](https://www.minimax.cn/news/%E9%80%9A%E7%94%A8%E5%A4%A7%E6%A8%A1%E5%9E%8Babab65%E7%B3%BB%E5%88%97)确定 abab 6 为 2024-01，不代 2023 同期原件。 |

除千帆已审发布外，未出现清单内需要追查的会议、推理运行时或评测规则触发。12-28 榜的假期边界及跨日排除不扩张到站外。所有机构缺失按报告 §5 定点恢复。

## 终验线索：官方 SDK 确版

[独立终验发现](EVIDENCE_REVIEW.md)指出 [PyPI 0.2.5 原 metadata](https://pypi.org/pypi/qianfan/0.2.5/json) 的 UTC 发布时钟仍在窗内。验原 wheel 0.2.4/0.2.5 SHA-256 与回执一致（`58fa339c…54f02`、`cb1d90e0…3e5a2`），只解包静态对读相应文件。同一平台家族，0.2.5 工件发行与千帆公告是不同事件，不重复计候选。

- `resources/tools/tokenizer.py` 在 0.2.4/0.2.5 相同，直接核 0.2.2 已有远端 prompt/amount 接线；`resources/console/service.py` 也不变，不用它反推 list 的线上契约。更早真实服务响应时间仍没有证据。
- `resources/llm/base.py` 的 `BatchRequestFuture` 在省略参数时使用 `len(tasks)+1` 个池 worker；`_abatch_request` 仍调度这批 tasks，省参不建 SDK semaphore，显式正整数继续限制本地并发。不能改写成远端批调度、吞吐实测或不限并发。
- `trainer/actions.py` 新 `EvaluateAction` 在有效输入中解析 Model 或 Service，经已存在的 evaluation manager 返回 workflow `eval_res`；恢复重新执行，而非用持久回执去重。entry point 从无到有，但只是普通客户端入口，未证新增服务能力，不另建候选。
- Meta exact CDX 复跑 200 空，替代原暂态 503，仍只限精确路径。
