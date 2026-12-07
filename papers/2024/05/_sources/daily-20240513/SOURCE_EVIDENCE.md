# 2024-05-13 Daily 来源证据与日期关闭

检查时间：2026-12-03T05:33:12+08:00。窗口北京时间 2024-05-12，自 UTC 2024-05-11 16:00:00 至 05-12 16:00:00（右开）。

## arXiv 原窗口

[2024 年版官方规则](https://github.com/arXiv/arxiv-docs/blob/fc5e1cee3fd566fce1385e55b578c1f195d628d0/source/help/availability.md)列公告当地周日到周四 20:00，周五与周六当地不公告。目标北京日覆盖美东夏令时 05-11 周六 12:00 至 05-12 周日 12:00。下一常规周日 20:00 对应北京时间 05-13 08:00。实际回放证实窗口前后：

| 原首页回放 | 页面内公告日期 | New / Cross / Replacement | 原件 |
| --- | --- | --- | --- |
| [20240510040323](https://web.archive.org/web/20240510040323id_/https://arxiv.org/list/cs/new) | Friday 10 May | 300 / 35 / 193 | 1,549,647 字节，SHA256 `77db4b5db6ddca548a1cbc895edf5fe595f254d0a93ceed3b1a9a10875e9b3d8` |
| [20240512000350](https://web.archive.org/web/20240512000350id_/https://arxiv.org/list/cs/new) | Friday 10 May | 300 / 35 / 193 | 1,549,425 字节，SHA256 `42911784fed4fd26db145ea3bdc4ca41aea50d209635f334ca89d6d5f5aaf7e8` |
| [20240512042922](https://web.archive.org/web/20240512042922id_/https://arxiv.org/list/cs/new) | Friday 10 May | 300 / 35 / 193 | 1,549,794 字节，SHA256 `3055bfa43cc34d14b0c2e9b45989719134afa6624f921d11f773d35fec7f0332` |
| [20240512154755](https://web.archive.org/web/20240512154755id_/https://arxiv.org/list/cs/new) | Friday 10 May | 300 / 35 / 193 | 1,549,794 字节，SHA256 `3055bfa43cc34d14b0c2e9b45989719134afa6624f921d11f773d35fec7f0332` |
| [20240513042759](https://web.archive.org/web/20240513042759id_/https://arxiv.org/list/cs/new) | Monday 13 May | 265 / 33 / 173 | 1,387,283 字节，SHA256 `2a14dc5087710e18cfdafda2cec92ebab8064eb67d1a6ef5f82cf502ccd967fc` |

05-12 的不同响应指纹确有正文差别，逐栏的 ID 集合则与 05-10 完全相同。早晚标题变化只有 `2405.05480` 的 dash、`2405.05898` 的连字符空格和 `2106.11840` 的 dash。正常工作流核主题为 LLM 训练/推理、上下文与评价、Agent 和检索、多模态/控制以及模型运行硬件。因为没有新公告，旧榜只做日期、身份和可见变动核对，没有重跑旧榜初筛。

[官方 DataCite 客户 arxiv.content](https://api.datacite.org/dois?client-id=arxiv.content)用 UTC `registered` 窗及 page size 1000，总数 0。下一日同口径为 671。OAI 以 [ListRecords/2024-05-12/cs](https://oaipmh.arxiv.org/oai?verb=ListRecords&metadataPrefix=arXivRaw&from=2024-05-12&until=2024-05-12&set=cs) 实返十项无续页：`2207.10703`（v1 2022-07-21 UTC）、`2402.18875`（v1 02-29 UTC）为早期身份。另八个 `2405.05286`、`2405.05294`、`2405.05424`、`2405.05596`、`2405.05780`、`2405.05852`、`2405.05855`、`2405.05906` 全在 Friday 10 May New 栏中，datestamp与当日首公开分开。原 DataCite 278 字节，SHA256 `a15ba291c7242947a74fb55f36b1054313c5ca8146f57a0f72d2627c8228e943`，OAI 27,105 字节，SHA256 `e41d7df9c1d14e8a8f6bf65d93fadaa3f13a807dc138d922af846e440433e598`。

## 可核机构发布与排除

- [Anthropic News 05-13 03:25Z](https://web.archive.org/web/20240513032545id_/https://www.anthropic.com/news) 176,894 字节，SHA256 `432ade2211ab77ed5a4ba055b2124041a66bb222e07e1cdbb09acdd81f5cf3b6` 内页只给 05-10 和 05-01 邻接公告，目标时段 SDK 无文件。Research 旧索引只命中窗后日。OpenAI [05-13 22:15Z 的 Research 回放](https://web.archive.org/web/20240513221539id_/https://openai.com/research/) 240,664 字节，SHA256 `24957c94d6856affcdf7cd36e052b325dd5b7cacfca9999604d19eafeced6e4c` 属窗后邻接。Spring Update 与 Hello GPT-4o 发布时间晚于目标日；最近 SDK 固定窗口无上线。
- [Meta 05-11 Research 精选](https://web.archive.org/web/20240511133612id_/https://ai.meta.com/research/) 256,866 字节，SHA256 `91110ffc2f4fe4bbe56b3fb03c0b6aec64b0bd349ec7ae0c8d95f50fdd976133` 和 [05-11 Blog](https://web.archive.org/web/20240511125703id_/https://ai.meta.com/blog/) 154,476 字节，SHA256 `7b126bbfd9878aa2ab27556bbd65b678ece1395c8afc02ce0e486cdfccc46d9e` 都可读，早于目标窗。Blog 首屏是 05-08 的临床应用与更早的 05-07 领域 RAG。没有用这些早档替代 FAIR 日份。
- Meta [Cookbook #502](https://github.com/meta-llama/llama-cookbook/pull/502) 本窗可核，初次打开 UTC 05-11T16:58:16Z，main merge 20:17:11Z，均为北京 05-12。精确 [patch](https://github.com/meta-llama/llama-cookbook/pull/502.patch) 44,910 字节，SHA256 `213dfd5acf1da3a5b90a841a4e7ec727453c4cc4c9b9885a5ec07afd49607bd5` 添加一个 notebook，分别走现有 LlamaIndex 的检索、模型和聊天会话折叠示例。没有成对取舍、对状态流的新实现或公开吞吐结论，作为已知机制组合排除。Android 指南 Git 05-12T17:16:45Z 的作者时钟已越窗，不能拿前一日的 repo 日期猜测更早公开。
- Qwen [博客 p7](https://qwenlm.github.io/page/7/) 实际 05-11 18:10 +08 的标题是 Qwen-Max-0428，四月同页 04-25 才是 Qwen1.5 110B。已查 [#394](https://github.com/QwenLM/Qwen3/pull/394) 开放 UTC 05-10T12:01:23、主分支合入 05-11T08:49:29，均早于本窗，patch 只改变 SFT 示例 padding 的具体配置。具体 [Quickstart 差分](https://github.com/QwenLM/Qwen3/commit/851abca35fee76792093506096aeb82d85804386.patch) 属 05-11 国内日期且只修 JSON 尾逗号。
- [Google Research 2024](https://research.google/pubs/?category=2024) 年度 730 条。DeepMind p4/5 和博客 p9 是邻接范围，项目目录与作者公告角色不同。Gemini 05-10 以及 I/O 条目分别在窗两侧。百度 05-16 模型和更新日志为窗后，ERNIE repo / SDK 日期切片无目标材料。Moonshot 平台 Changelog 2024 部分能见到 06-28，以后的日期无法向五月反推。MiniMax 双语与 Agent 历史未到本日，中文 `/news?page=4` 未返回历史日入口。Seed 当前接口页确有缺段，以下响应里没有本日原稿：论文 19/18/10/0 对总数52，博客 2/0/0/0 对总数31，两类分别到第三与第二页关闭可见 next。Hunyuan 整源继续暂停。

## ChatGLM3 兼容工件

三段 [01时档](https://data.gharchive.org/2024-05-12-1.json.gz)、[03时档](https://data.gharchive.org/2024-05-12-3.json.gz)、[04时档](https://data.gharchive.org/2024-05-12-4.json.gz)均 HTTP200 完整 gzip，分别解压 161,376 / 137,853 / 125,361 个事件。文件：46,626,209 字节，SHA256 `b717180ca9318510c91e1d7ba19ae9c37da67ee88573757897c2334d0ce952e4`，42,902,822 字节，SHA256 `8f01c58c577e4aaf96fa20770a8210b5ad7c1ada05529efc6494d982419dd2db`，41,540,688 字节，SHA256 `ef48d3c2cba5be4fdb52ada2d009408180e5463d6cab115177870326c33fb9ad`。以 repo、public 标志、PR action、head 和历史合并同核对日期，精确事件如下：

| 原始身份 | UTC 当日 | 生效角色 |
| --- | --- | --- |
| 38293473746 / 38293494102 | 01:43:10 / 01:46:08 | fork 公开 push 及上游 [#1209](https://github.com/zai-org/ChatGLM3/pull/1209) open，head `bd653d262946cda730b288da28843516cdd67cce` |
| 38294231648 / 38294286399 | 03:45:46 / 03:56:03 | fork 相邻 head `352535621381d38fb335e0c5e5f362a22a11f80d`（进程 flag），`623238336851cf1f18d995566f2dcfeba071d9f8`（文档） |
| 38294290604 | 03:56:33 | #1209 closed/merged，归 `76ab91d34fa72c71d241f33c374905f184846343` |
| 38294332464 / 38294508211 / 38294516777 | 04:02:21 / 04:32:22 / 04:33:53 | #1210 开启、fork head `0885e8b7857dbead8b25cfb55360212e8f6f3465`、合并 `1e0fe2c54a128d3b34749e1242fdc93350973dd4`，把布尔量输入替换成环境字符串，默认禁用 |
| 38294524202 / 38294531645 | 04:35:09 / 04:36:28 | #1211 opening/merged，同头 `0885e8b7`，主支身份 `6a1d36ff8413cbfa3b0ddd99cde2305c3c50d413` |
| 38294543776 / 38294560018 | 04:38:43 / 04:41:30 | #1212 的 fork 新文档头 `58f83213b0240ccbf1cb9540d9c5c6962f39445b` 和 PR open。网页创建 04:41:29，事件档 04:41:30，都是本窗 |

[完整 patch 链](https://github.com/zai-org/ChatGLM3/pull/1212.patch) 19,675 字节，SHA256 `8e8603822ec2a39fb964b190c681e2c7241fcbe3f15fc55e08cdfa17a24a139d`。前三和第四个 commit 的运行行为分别核查到 `api_server.py` 请求参数建成、`gen_params` fallback、`FunctionCallResponse` 和空本地响应路径。晚 PR 的文档只更改示例环境配置的写法；[实际 #1212 main merge](https://github.com/zai-org/ChatGLM3/pull/1212#event-12795315274) 在 05-14T03:13:54Z，SHA d0be06cd278eb58541b971f69f0544b75613ebdd，明确窗外。定点复核 [0885e8b 的完整 api_server.py](https://raw.githubusercontent.com/zai-org/ChatGLM3/0885e8b7857dbead8b25cfb55360212e8f6f3465/openai_api_demo/api_server.py)（20,532 字节，SHA256 `4617a4a07350fad18d632f70a0815660728c0fa433b4eb1c1f3d363594bcdef3`），流式定义/解析及 custom 分支约 L242–303，非流式提案约 L336–357，确认守卫互斥且没有当场运行。前窗 [#1201](https://github.com/zai-org/ChatGLM3/pull/1201) 的工具名→参数名映射是既有路径。这里保留接口选择和授权层级，未进行联网工具执行或运行复现。
