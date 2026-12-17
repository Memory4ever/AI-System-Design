# 2023-09-13 Daily：来源恢复与初筛

来源日为北京时间 2023-09-12；UTC 窗为 `[2023-09-11T16:00:00Z, 2023-09-12T16:00:00Z)`，即 EDT 周一 12:00 至周二 12:00。首轮检查 2026-12-16 10:41 BJT，同日 15:44 作者续核。只处理本日报，不用 Catchup、不查暂停来源。首批与本轮增量均不等于当日筛完。

## arXiv 原榜与可复算的 v1 日期

- [同期日程和发号规则](https://raw.githubusercontent.com/arXiv/arxiv-docs/5f9f48f0258fb8d961674381e3e532062b1c6ea4/source/help/availability.md)明确周五 14:00 EDT 至周一 14:00 EDT 的稿件通常周一 20:00 EDT 公告，即 09-12 00:00Z/08:00 BJT。先据每篇 v1 投稿时间核最早界，再取同 DOI 的 `arxiv.content/findable` 的 `registered` 为上界。下表所列稿件均符合这一组条件，上界也都落在同一北京时间日；不把上界改称实际公告时间。
- [DataCite 页 1](https://api.datacite.org/dois?client-id=arxiv.content&query=registered:%5B2023-09-11T16:00:00Z%20TO%202023-09-12T15:59:59Z%5D&page%5Bsize%5D=1000)与[页 2](https://api.datacite.org/dois?client-id=arxiv.content&query=registered:%5B2023-09-11T16:00:00Z%20TO%202023-09-12T15:59:59Z%5D&page%5Bsize%5D=1000&page%5Bnumber%5D=2)分别 1,000、194，`totalPages=2`，所有返回的登记时点均在 09-12 02 UTC 小时。宽列表用于语言、推理/量化、训练数据、扩散、多模态、视觉/机器人和 DP/并行主题回捞；不声称是 arXiv 当窗全量或所有研究范围均已筛净。
- [Wayback exact CDX](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&from=20230911&to=20230913&filter=statuscode%3A200&output=json&fl=timestamp%2Coriginal)两条唯一路径回放分别 [cs/new 09-13 07:32Z](https://web.archive.org/web/20230913073221id_/https://arxiv.org/list/cs/new) 与 [cs/recent 09-13 18:56Z](https://web.archive.org/web/20230913185629id_/https://arxiv.org/list/cs/recent)；前者新/交叉/修订三段均为 Wed Sep 13，后者首屏只见 Wed Sep 13 前 25/328，不计作来源日 09-12。同行查询 `cs/pastweek`、`cs.CL/new`、`export.arxiv.org/list/cs/new` HTTP 200、无抓取；09-12 06:00Z 的 Availability 指到 `cs.AI/recent` 与 `cs.LG/recent` 09-08，以及 `cs.CL/recent` 09-15。这些回放未见目标日；随后只恢复下述独立的 cs.SD 切片。

| 具名 v1 原件 | 投稿 UTC | 同身份 DOI 注册 UTC |
| --- | --- | --- |
| [NExT-GPT](https://arxiv.org/abs/2309.05519v1) | 09-11 15:02:25 | [09-12 02:50:27](https://api.datacite.org/dois/10.48550/arXiv.2309.05519) |
| [LaVIT](https://arxiv.org/abs/2309.04669v1) | 09-09 03:01:38 | [09-12 02:30:35](https://api.datacite.org/dois/10.48550/arXiv.2309.04669) |
| [SignRound](https://arxiv.org/abs/2309.05516v1) | 09-11 14:58:23 | [09-12 02:50:23](https://api.datacite.org/dois/10.48550/arXiv.2309.05516) |
| [SA-Solver](https://arxiv.org/abs/2309.05019v1) | 09-10 12:44:54 | [09-12 02:38:46](https://api.datacite.org/dois/10.48550/arXiv.2309.05019) |
| [phi-1.5](https://arxiv.org/abs/2309.05463v1) | 09-11 14:01:45 | [09-12 02:49:04](https://api.datacite.org/dois/10.48550/arXiv.2309.05463) |
| [When Less is More](https://arxiv.org/abs/2309.04564v1) | 09-08 19:34:05，在周五截止后 | [09-12 02:28:10](https://api.datacite.org/dois/10.48550/arXiv.2309.04564) |
| [DePT](https://arxiv.org/abs/2309.05173v1) | 09-11 00:02:05 | [09-12 02:42:23](https://api.datacite.org/dois/10.48550/arXiv.2309.05173) |
| [参数高效 MoE](https://arxiv.org/abs/2309.05444v1) | 09-11 13:31:00 | [09-12 02:48:38](https://api.datacite.org/dois/10.48550/arXiv.2309.05444) |
| [MAmmoTH](https://arxiv.org/abs/2309.05653v1) | 09-11 17:47:22 | [09-12 02:53:34](https://api.datacite.org/dois/10.48550/arXiv.2309.05653) |
| [Hypothesis Search](https://arxiv.org/abs/2309.05660v1) | 09-11 17:56:57 | [09-12 02:53:44](https://api.datacite.org/dois/10.48550/arXiv.2309.05660) |
| [SeaEval](https://arxiv.org/abs/2309.04766v1) | 09-09 11:42:22 | [09-12 02:32:52](https://api.datacite.org/dois/10.48550/arXiv.2309.04766) |
| [Memory Injections](https://arxiv.org/abs/2309.05605v1) | 09-11 16:39:30 | [09-12 02:52:27](https://api.datacite.org/dois/10.48550/arXiv.2309.05605) |
| [PTQ 观察 v1](https://arxiv.org/abs/2309.05210v1) | 09-11 02:58:32 | [09-12 02:43:15](https://api.datacite.org/dois/10.48550/arXiv.2309.05210) |
| [MADLAD-400](https://arxiv.org/abs/2309.04662v1) | 09-09 02:34:01 | [09-12 02:30:26](https://api.datacite.org/dois/10.48550/arXiv.2309.04662) |
| [OPT Neurons](https://arxiv.org/abs/2309.04827v1) | 09-09 15:51:36 | [09-12 02:34:18](https://api.datacite.org/dois/10.48550/arXiv.2309.04827) |
| [FIAT](https://arxiv.org/abs/2309.04663v1) | 09-09 02:43:48 | [09-12 02:30:27](https://api.datacite.org/dois/10.48550/arXiv.2309.04663) |

## 已判断的去重与排除

- [Google Maps 09-12 博客](https://research.google/blog/world-scale-inverse-reinforcement-learning-in-google-maps/)明示是既有 Google Maps IRL 研究的转述，同一 [arXiv v1](https://arxiv.org/abs/2305.11290v1)已在 5 月公开。已有的全球路网扩展结果不能按博客标日再记一次，未用该理由排除其他 IRL。
- [FAIR 相关切片](https://ai.meta.com/results/?content_types%5B0%5D=publication&page=24)的当窗可见标题是拍卖长期价值和广告投放 contextual bandit；没有 LLM 生命周期或策略模型的具名共同持证线索，按广告专用目标及反馈范围排除，不据此宣称 Meta 无其他发布。
- Qwen 文本 [09-12 公告 patch](https://github.com/QwenLM/Qwen/commit/4671c3aed9d74f746432a694dbbfaaa472865671.patch)只改三语 README；实际 09-11 23:47 BJT 已有代码事件，见 [09-12 报告](../../12/README.md)。[#296 固定补丁](https://github.com/QwenLM/Qwen/commit/fcb36b7a941f0c2abfcf3150d20ac9a0cbbfb04c.patch)给四个 LoRA/QLoRA 启动脚本传现有 `--gradient_checkpointing`，非新增 checkpoint 调度或重算算法。FAQ 和 README 更新未计第二家族。
- [Qwen-VL 确版](https://github.com/QwenLM/Qwen-VL/commit/ed5195eeaf3ea20dab43dbdcd34fe60f294002c4.patch)与文本公告不同，直接新增训练入口和调用配置，GitHub 提交字段 09-12 20:33:33 +08:00。两条显示的 09-11 DocVQA/merge 为时区剪裁的窗外行。有效分支 OID 分别是文本 main `2df8e8ac450fa185c421a08b0090ef81826caa6e` 和 VL master `aa00ed04091eea5fcdd32985e7915f1c53e7d599`。
- [Qwen-7B](https://huggingface.co/api/models/Qwen/Qwen-7B/commits/main)、[7B-Chat](https://huggingface.co/api/models/Qwen/Qwen-7B-Chat/commits/main)、[VL-Chat](https://huggingface.co/api/models/Qwen/Qwen-VL-Chat/commits/main)与 [VL-Chat-Int4](https://huggingface.co/api/models/Qwen/Qwen-VL-Chat-Int4/commits/main)均本窗另查，返回 30/36/50/25 条，UTC 窗内无 HF 文件修订。
- [Seed 2023 API](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&count=20&page_token=0&order_desc=true)按官方论文前端送 `x-tt-locale: US`，本日另取 `sub_article_list=11, has_more=false`，北京 09-09 与 10-20 之间无标日。US/CN type 2 与 CN type 1 成功但为空，不用空接口断言历史博客不存在。
- [PTQ 观察 v1 §3–4](https://arxiv.org/html/2309.05210v1)为固定十条输入上扫描 top-k、温度和最大长度；不同配置相同提示，且两项较大模型有 FP16 OOM，不能作为完整配平。重复实词计数随生成长度变化，也不测任务质量；只支持该栈的敏感性描述，不能推出稳定 NF4/FP4 排名或实际部署选型。未发现独立新格式或受控强反证，关闭不列。当前官方 v3 摘要仍在，未见撤回通知；本判断只据 v1。

## HF 当日补检与排除

- [日期 API](https://huggingface.co/api/daily_papers?date=2023-09-12)返回 11 条，响应 Link 指向 [p=1](https://huggingface.co/api/daily_papers?date=2023-09-12&p=1)，实取 HTTP 200 空数组且无下一页；只作线索。`05463/05519/04564/05516` 是已列的 phi-1.5、NExT-GPT、When Less is More、SignRound；`04662/04827/04663` 按上表同身份日期组合新增三项，不用 HF 上榜日替代 arXiv 日期。
- [Dynamic Mesh-Aware Radiance Fields v1](https://arxiv.org/abs/2309.04581v1)有显式 mesh 和 NeRF 的双向渲染、物理模拟耦合，不是只改界面；本案的增量在图形管线与渲染一致性，未提供可迁移的基础模型、学习动力学或策略训练增量，范围排除。
- [P vs. NP 对话试点 v1 §§2、5](https://arxiv.org/html/2309.05689v1#S5)有 97 轮单题对话，但依赖多人指导、检查和多次采样，没有受控的通用系统比较，亦不能据此采纳数学证明。按证据与贡献排除，无需另追日期；其 v1 投稿在周一截止前，而 [DOI 注册](https://api.datacite.org/dois/10.48550/arXiv.2309.05689)在目标窗外，因此也不能仅据日历断言窗外实发或仅据 HF 断言窗内。
- [音频表征 v1](https://arxiv.org/abs/2309.05767v1)投稿 09-11 18:50:21Z，[mesa-optimization v1](https://arxiv.org/abs/2309.05858v1)投稿 09-11 22:42:50Z，都在周一 18:00Z 截止后，最早 09-13 00:00Z；同身份 DOI 注册分别 [09-13 01:13:21Z](https://api.datacite.org/dois/10.48550/arXiv.2309.05767)、[01:15:30Z](https://api.datacite.org/dois/10.48550/arXiv.2309.05858)。归北京 09-13 来源窗，不列本报、不重开其他报告。

## phi-1.5 制品日期核验

- HF `commits/main` 实取 [第 1 页](https://huggingface.co/api/models/microsoft/phi-1_5/commits/main) 50 条，响应 Link 指向[第 2 页](https://huggingface.co/api/models/microsoft/phi-1_5/commits/main?p=1&limit=50) 25 条，无下一页。第 1 页最早卡片更改 09-12 18:40:56Z 不能作为仓历史起点；第 2 页包含 09-12 01:38:42Z [卡片更新](https://huggingface.co/microsoft/phi-1_5/commit/ea95720a352172db6fcbcd89032bfb1cb8481797)。
- 固定树 [16982066 09-10 05:42:14Z](https://huggingface.co/api/models/microsoft/phi-1_5/tree/16982066f0b1b2ee4ffe5d895e348c31477ee1db)和 [d655135c 09-11 21:30:53Z](https://huggingface.co/api/models/microsoft/phi-1_5/tree/d655135ca1783378b889f3b52d5281c2119e85ed)均见 `pytorch_model.bin`，分别 5,673,167,489 和 2,836,623,617 bytes，LFS 对象不同；后者亦有配置及分词器文件。[Transformers #26110 原字段](https://api.github.com/repos/huggingface/transformers/issues/26110)为 09-12 12:00:56Z 创建，现存正文指向 HF 模型仓。前两者只证文件在仓内历史存在，公开 issue 是具名可见线索，均不能证明对应对象可以最早公开下载。不新增制品候选；只有绑定对象的当期公开下载记录或作者发布原件才重开。

## 机构入口实查

- Anthropic [Research CDX](https://web.archive.org/cdx/search/cdx?url=www.anthropic.com%2Fresearch&from=20230911&to=20230913&filter=statuscode%3A200&output=json&fl=timestamp%2Coriginal)三次相同回放（09-13 UTC 01:42、04:22、12:31），解析最早[正文目录](https://web.archive.org/web/20230913014243id_/https://www.anthropic.com/research)，有日期的研究条目从 08-08 向前；其链接的 [Index CDX](https://web.archive.org/cdx/search/cdx?url=www.anthropic.com%2Findex&from=20230911&to=20230913&filter=statuscode%3A200&output=json&fl=timestamp%2Coriginal)四次回放（01:42、04:22、12:32、19:42），[最早回放](https://web.archive.org/web/20230913014253id_/https://www.anthropic.com/index)可见总表从 09-07 Claude Pro 向前。两个可见目录都无 09-12；最早快照约在窗口结束 9 小时 43 分钟后，其时钟只标抓取，不当条目公开时间，也不覆盖未入目录的材料。
- [Google Research 月档](https://research.google/blog/2023/09/)十条可见，09-12 只有 Maps IRL，另一天 09-08 和 09-14 的条目不挪入；[DeepMind 出版第 9 页](https://deepmind.google/research/publications/page/9/)相邻 09-19 与 09-11。Research Publications [精确路径 CDX](https://web.archive.org/cdx/search/cdx?url=research.google%2Fpubs%2F&from=20230912&to=20230913&filter=statuscode%3A200&output=json) 返回 200 空数组。MADLAD-400 与 FIAT 是上述具名作者稿，合入 arXiv 家族，不计两次。
- 百度 ERNIE [develop 分支本窗](https://github.com/PaddlePaddle/ERNIE/commits/develop/?since=2023-09-11T16%3A00%3A00Z&until=2023-09-12T16%3A00%3A00Z)返回 `commitGroups=[]; hasNextPage=false`，与日报已有 release/v1.5 一样只关闭该分支切片。[Z.ai 现行发布说明](https://docs.z.ai/release-notes/new-released)不是 2023 当期档；不能用它与 ChatGLM2 主线的有限结果合成机构阴性。
- MiniMax 中文站旧博客入口跳到[中文现行博客](https://www.minimax.cn/blog)，可见最早 2025-01-15；[旧中文博客路径](https://web.archive.org/cdx/search/cdx?url=www.minimaxi.com%2Fblog&from=20230911&to=20230913&filter=statuscode%3A200&output=json)及 [DeepSeek 官网根路径](https://web.archive.org/cdx/search/cdx?url=www.deepseek.com%2F&from=20230911&to=20230913&filter=statuscode%3A200&output=json)同期成功快照索引均为 HTTP 200 空数组。保留缺源，不扩为机构无发布。

## 次轮精确停点

- [AudioLDM 2 v2](https://arxiv.org/abs/2308.05734v2)提交 09-09 15:33:19Z；[v1](https://arxiv.org/html/2308.05734v1)已有 AudioMAE/GPT-2/扩散主链，[v2](https://arxiv.org/html/2308.05734v2)实际增加训练规模对照（V-A / 表 II）和音频在上下文续播（V-D / 图 8）等证据。按 09-12 Availability 复取 [cs.SD/new](https://web.archive.org/web/20230913185557id_/https://arxiv.org/list/cs.SD/new)只见 09-13 的三段，`eess.AS/new` 最近抓取 10-24，`cs/new` 与 `cs/recent` 仍是 09-13；均未恢复 09-12 的实际 Replacement。保留待定，不用 v1 根 DOI 或 Seed 标注的 09-09 证明 v2 公告；需目标原榜、同期邮件或同修订的带日作者原件。
- 本轮增核 [cs.SD/new 精确 CDX](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs.SD%2Fnew&from=20230911&to=20230912&filter=statuscode%3A200&output=json)，再从 `cs/recent` 的 Wed 328 条首屏沿每页 25 条边界试 [skip=325](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Frecent%3Fskip%3D325%26show%3D25&from=20230912&to=20230916&filter=statuscode%3A200&output=json)及 [skip=328](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Frecent%3Fskip%3D328%26show%3D25&from=20230912&to=20230916&filter=statuscode%3A200&output=json)，均为 HTTP 200 空数组。[AudioLDM 2 作者项目页](https://audioldm.github.io/audioldm2/)可见续播但无绑定此修订的同期日期，未解除时间限制。不据上述查询断言目标条目不在原榜。
- 机构入口续 [日报 §2](../../13/README.md#2-来源覆盖)。本日报道 Moonshot 和 ERNIE 均以各自有效默认 ref 查询本窗，不承袭邻日报的空切片；当前明确是可见分支无条目，不是机构目录均已恢复。

## 09-12 cs.SD 恢复切片与三条线索

- 原件：[20230913185622Z 的 cs.SD/recent](https://web.archive.org/web/20230913185622id_/https://arxiv.org/list/cs.SD/recent)，已实取并解 gzip，HTML 42,565 bytes，SHA-256 `1a589c5bfa999bbf90fb40568a2dd864ee83eac56f73ed92b041cd7f5eb2b632`。页面共 25 条：#1–8 属 Wed Sep 13，不入本窗；Tue Sep 12 标明首 17 / 24，实际 #9–25 共 17 条。下表页位/组内位均从 1 起。回放时钟不是单篇公开时刻；该页不提供 Replacement。

| 切片内具名 v1 | 页位 / 组内位 | v1 投稿 UTC | 同 DOI 登记 UTC |
| --- | --- | --- | --- |
| [SlideSpeech](https://arxiv.org/abs/2309.05396v1) | 11 / 3 | 09-11 11:56:44 | [09-12 02:47:32](https://api.datacite.org/dois/10.48550/arXiv.2309.05396) |
| [TPoS](https://arxiv.org/abs/2309.04509v1) | 20 / 12 | 09-08 12:21:01 | [09-12 02:26:56](https://api.datacite.org/dois/10.48550/arXiv.2309.04509) |
| [LeBenchmark 2.0](https://arxiv.org/abs/2309.05472v1) | 22 / 14 | 09-11 14:13:09 | [09-12 02:49:16](https://api.datacite.org/dois/10.48550/arXiv.2309.05472) |

- SlideSpeech：窗前[固定站点](https://raw.githubusercontent.com/SlideSpeech/slidespeech.github.io/5bca9c223cdddf75a8f0a079c6875858bb45a1cb/index.html)及[推送活动](https://github.com/SlideSpeech/slidespeech.github.io/activity?sort=ASC)已有 OCR/R1/Keyword 表和结果，只粗略称它们是评分词表。正文当时仍是占位 arXiv 号，不以仓活动倒推网页部署或可下载时间。[v1 §§4–5/T2](https://arxiv.org/pdf/2309.05396v1)才有推理词预算与按基线未正确识别定义 R1 的可核定义；入选该差分，不从 v2 或现行模型页回填，亦不重计结果表或单独定权重发布。
- TPoS：周五投稿早于该日截止，通用日历只给较早的可能时点；本案用实际 Tue 分组及同 DOI 登记支持 09-12，登记不是公告钟点。[07-27 推送的固定项目树](https://github.com/ku-vai/ku-vai.github.io/tree/d0d18ea5fa89d546ff08a5c3f3465f4ce3f362ff/TPoS)与[当时正文](https://raw.githubusercontent.com/ku-vai/ku-vai.github.io/d0d18ea5fa89d546ff08a5c3f3465f4ce3f362ff/TPoS/index.html)已有摘要、时序模块和演示，未见可核的论文链接或 T2 数字。[v1 §4/T2](https://arxiv.org/pdf/2309.04509v1)只计同系统 no-TAM/TAM 的实测差分；不报方法或演示首发。
- LeBenchmark 2.0：[2021 原基准](https://datasets-benchmarks-proceedings.neurips.cc/paper/2021/hash/b3e3e393c77e35a4a3f3cbd1e429b5dc-Abstract-round2.html)已给法语 SSL 与多任务评测；[14K-light 的六月固定树](https://huggingface.co/api/models/LeBenchmark/wav2vec2-FR-14K-light/tree/1fac63b6a8102ae944b573c63394923f76cd809c?recursive=true&expand=false)有 104,435,943-byte LFS checkpoint，14K-large/xlarge 的仓史也早于本窗，不把后来的模型卡记录或权重单列。[v1 T2/T3/T5](https://arxiv.org/pdf/2309.05472v1)给数据、训练账及不同消费者的定量反侧，按这一份确版记一次；不把 2024 期刊版混入。
- 以上三个是冻结确版的作者侧判断。页中另外 14 个身份与题名可见，本轮未逐篇审阅。初看 [Mask-CTC v1 摘要](https://arxiv.org/abs/2309.04654v1)是将已有预训方法跨流式架构验证并观察 CTC 尖峰时刻，尚需核与早稿的差额和是否真测端到端延迟；[co-speech gesture v1 摘要](https://arxiv.org/abs/2309.05455v1)有新语音–动作对比条件，不宜凭题名按应用排除，尚需核比赛前公开和人评能否隔离条件作用。均留普通抽核，不作准入或排除。不可见的 7 条需要恢复页面续页 `/list/cs.SD/pastweek?skip=25&show=25` 或另一可核日期分组的完整快照；不能以 #25 当组尾。AudioLDM 2 v2 仍按上一节的版本公告条件单独重开，不将此回放当否定证据。

## 原 16 项口径更正与复核交接

- 沿用用户转交的 Hegel 对原 16 项独立复核范围；原 16 项日期不变。此次只修报告里的知识锚点和定量口径，不写书：NExT-GPT 指向 Ch24 specialist head 而非统一 AR，SeaEval 指向 Ch66 保义变体，Qwen-VL 对照 Ch30 冻结低位底座和 Ch42 制品身份。MAmmoTH 以 v1 T1 的 13 源、约 26 万条和 6 源新整理推理过程为准；DePT 区分 §3.1 的 76,800 参数配平例和 §3.3/Fig.4 的单卡推理评测。
- 待非作者核实际两文件改文、三条新证据和 17/24 覆盖边界。本记录是作者交接，不是 §6 验收。

## 语音切片的两条余项

### Mask-CTC 早会同证核对

非作者复核 [09-05 同题会议议程](https://www.eurasip.org/Proceedings/Eusipco/Eusipco2023/HTML/session-index.html)、[EURASIP 原件表 I–II](https://eurasip.org/Proceedings/Eusipco/Eusipco2023/pdfs/0000056.pdf) 与 [出版元数据](https://api.crossref.org/works/10.23919/EUSIPCO58844.2023.10290112)；出版社标 09-04，不以它捏造全文匿名公开的精确钟。早会原件已有相同的 Transformer-T encoder 初始化和 CBS-ASR encoder 与 CTC 初始化，以及相同 WER 对照。未见本窗 arXiv 版增加可独立采用的实验或机制；保留原候选日期，不作为增量证据，也不把原稿中的前视帧预算当实际端到端测量。

- [Mask-CTC v1](https://arxiv.org/abs/2309.04654v1) 投稿 09-09 01:05:59Z，过前一周五截止；同期日历的 09-12 00:00Z 早界与 [同 DOI](https://api.datacite.org/dois/10.48550/arXiv.2309.04654) `arxiv.content/findable` 登记 09-12 02:30:14Z 同落北京时间 09-12。v1 §§III–IV/T1–2 允许把已存在的 Mask-CTC 预训和新增两种网络及尖峰对照分开；正文所谓延迟由 40 ms 帧周期乘最大前视计算，未测端到端。窄收确版证据，不重计原方法。
- [Co-speech gesture v1](https://arxiv.org/html/2309.05455v1) 投稿 09-11 13:51:06Z，[登记](https://api.datacite.org/dois/10.48550/arXiv.2309.05455) 09-12 02:48:53Z，目标窗 arXiv 事件成立。与 [更早评测原稿](https://arxiv.org/html/2308.12646v1)和[组委会受控流程](https://genea-workshop.github.io/2023/challenge/)对读，SG 的独立人评和分项结果早已有；v1 §§3–6 描述 CSMP 预训、音频和文本条件，但无可单独隔离 CSMP 对人评的对照，手势相对发言人与相对同伴表现亦反向。只保留项目边界排除，不重计旧赛果、不认定该条件已证明跨消费者增益。未通过的网址验证不绕过。

## cs.SD 可见切片四项作者侧收尾

2026-12-16 17:13 北京时间。复取[原回放](https://web.archive.org/web/20230913185622id_/https://arxiv.org/list/cs.SD/recent)，SHA-256 与上面的记录一致，直接在 Tue, 12 Sep 分组命中以下四个身份。另查各 `/abs/<id>v1` 投稿原字段及同身份 `arxiv.content/findable` 登记；四项都在 09-08 周五 18:00Z 至 09-11 周一 18:00Z 的同一公告批，公告早界为 09-12 00:00Z。无需从回放时钟或 DOI 上界补造单篇公开时刻。

| 精确 v1 | 页位 / 组内位 | 投稿 UTC | 09-12 登记上界 UTC |
| --- | --- | --- | --- |
| [FEABASE](https://arxiv.org/abs/2309.05287v1) | 13 / 5 | 09-11 08:11:27 | [02:45:01](https://api.datacite.org/dois/10.48550/arXiv.2309.05287) |
| [EAT](https://arxiv.org/abs/2309.04946v1) | 15 / 7 | 09-10 06:33:17 | [02:37:04](https://api.datacite.org/dois/10.48550/arXiv.2309.04946) |
| [SSWP](https://arxiv.org/abs/2309.05423v1) | 24 / 16 | 09-11 12:50:28 | [02:48:09](https://api.datacite.org/dois/10.48550/arXiv.2309.05423) |
| [合成语音检测与校准](https://arxiv.org/abs/2309.05384v1) | 25 / 17 | 09-11 11:11:28 | [02:47:15](https://api.datacite.org/dois/10.48550/arXiv.2309.05384) |

- **FEABASE：入选受控回归反证。** [作者出版列表](https://jaechang.dev/publications/)指回 arXiv；[作者样例页](https://ml.postech.ac.kr/feature-imbalance-separation/)只给声音示例，无日期与表图全文，2023-07-01～09-11 该精确路径 CDX 有效空。只取 v1 的等样本数反证与 Fig. 5 两轴取舍，不把演示或 shortcut learning 本身算新方法。
- **EAT：只入选 v1 实验差额。** [09-07 固定项目页](https://raw.githubusercontent.com/yuangan/eat/5293773d6a48cbc0413c7bfe661a12592a7b0b45/index.html)及 [09-11 固定版](https://raw.githubusercontent.com/yuangan/eat/75f1fee8cd3d10ceaecd55f2cca2b09a3e734a3b/index.html)已有三路设计、流程图和比较视频，论文链接仍指无关模板 ID `2011.12948`，未见 v1 Tables 4–5 的消融。[固定 README](https://raw.githubusercontent.com/yuangan/EAT_code/742b73c8802e0dc08ae44636b7b73803d5f3923b/README.md)已写 09-07 权重与推理制品；项目页、GitHub 根路径在同一前窗精确 CDX 有效空，提交不证明匿名可下载时点。不能按本窗再报模型、演示、代码、权重或结构首次公开；只取 v1 新的可核对照，不回填 [ICCV 出版稿](https://openaccess.thecvf.com/content/ICCV2023/papers/Gan_Efficient_Emotional_Adaptation_for_Audio-Driven_Talking-Head_Generation_ICCV_2023_paper.pdf)。
- **SSWP：入选边界单元与消费端分验。** 相关旧词粒度对比学习不等于此处把标点和停顿纳入成对单元；以 v1 的 Tables 4–5 分别核边界 F1 和听感。不用后来[作者条目](https://jzmzhong.github.io/collection-archive/)或 [Interspeech 2024](https://www.isca-archive.org/interspeech_2024/zhong24c_interspeech.pdf)改写 v1 的作者、比较表或发布日期，未找到同一证据的更早正文。
- **合成语音检测：入选同表示换读出的防御性反证。** v1 的域内外 EER/ECE 与保留人口对照改变检测验收，不因旧编码器、逻辑回归或后来发表而重计基础方法。[作者发表记录](https://doneata.bitbucket.io/index.html)与 [Interspeech 2024](https://www.isca-archive.org/interspeech_2024/pascu24_interspeech.pdf)未提供更早同证据；后发稿的八数据集和 8.8% 不作 v1 结果。

本段只收这四项，未改变此前具名项归属及处置。可见切片仍为 17/24，这四项正文和 Books 判断待另一人核盘；余 7 条以及独立的 Replacement 缺件不能用登记池代签。
