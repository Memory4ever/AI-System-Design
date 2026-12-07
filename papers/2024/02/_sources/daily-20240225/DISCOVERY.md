# 发现记录 — 2024-02-25 Daily

- 接力 `ASD-DAILY-2024-0102-RELAY`；本日独立重载合同及 ROADMAP，未见已有日报。来源北京 2024-02-24（UTC 02-23 16:00～02-24 16:00，不含末端）。检查时点 2026-12-03T13:37:35+08:00。不用 Catchup，不恢复混元。

## arXiv 实际快照

直接读共享原件 `/private/tmp/asd240102-boards/20240224-20240224033026.html`。[同一回放](https://web.archive.org/web/20240224033026id_/https://arxiv.org/list/cs/new) CDX UTC 03:30:26、digest `TKNPSTUZT6FPUJOCX6HIVHSHIHIYMSGN`，实际本地文件 SHA-256 `dbd6907bbf6b5b3657e2b5b310fd12c829be95464c3c7c71f2ae3d7c464c35f4`。H1 `Computer Science`、H2 `New submissions`，New/Cross/Replace h3 都是 `Fri, 23 Feb 24`，分别 378/40/244，单页共 662；仅旧榜归属核对，不重复逐项处理 02-23 候选。[当窗 DataCite](https://api.datacite.org/dois?query=registered%3A%5B2024-02-23T16%3A00%3A00.000Z%20TO%202024-02-24T15%3A59%3A59.999Z%5D&client-id=arxiv.content&state=findable&page%5Bsize%5D=5) `total=0,totalPages=0,page=1` 无下一页，[同期官方日程](https://github.com/arXiv/arxiv-docs/blob/13add154e884df8501b38a929340c452660dac29/source/help/availability.md#L10-L43)无周五/六常规批次。登记不能证明旧 DOI 修订为零；回放是观测点，不排除临时公告和站外首发。

## 按需触发：llama.cpp 首批

API 的 UTC 日期范围请求两种参数方案均 403。替代 [GitHub 官方提交列表](https://github.com/ggml-org/llama.cpp/commits/master/?since=2024-02-23&until=2024-02-25)
读 `payload.commitsRefRoute.commitGroups`，响应为按 02-23/24/25 分三组的 18 条，无 pagination，只按 `committedDate` 含 offset 复算本窗，得 4 条。展示当地日期不是北京时间。以下用首批 patch 和主线进入事件，不用 PR 创建代发布：

| 原件 | 处理 |
| --- | --- |
| [#5676 IQ3_S](https://github.com/ggml-org/llama.cpp/commit/4c4cb30736582cacb1a164a9d4bc8e17b1014be7) | **拟入选。** `committedDate=2024-02-24T16:23:52+02:00`，北京 22:23:52。精确 patch 同改 `ggml-quants`、CUDA/Metal、文件类型和测试；新表示只有后端能正确消费才有部署意义。提交汇总包括 IQ3/IQ4 历史试验，不能将汇总里的每条速度/位数都视为最终实现；须核块布局、异构内核和精确最终的权重混合规则。 |
| [#5684 server KV 类型开关](https://github.com/ggml-org/llama.cpp/commit/fd43d66f46ee3b5345fb8a74a252d86ccd34a409) | 同家族待校准，`2024-02-23T21:31:54+02:00` → 北京 02-24 03:31:54。[精确 patch](https://github.com/ggml-org/llama.cpp/commit/fd43d66f46ee3b5345fb8a74a252d86ccd34a409.patch)只加 server 参数支持独立 K/V 类型，两个默认 f16；是把已有类型能力接到服务入口，不是发明 KV 量化。需核支持组合和回退，不凭配置可填宣称可运行。 |
| [#5690 Gemma 导出文件类型补齐](https://github.com/ggml-org/llama.cpp/commit/54fbcd2ce6c48c9e22eca6fbf9e53fb68c3e72ea) | 纠错信号，`2024-02-23T20:39:14+02:00` → 北京 02-24 02:39:14。精确 patch 在转换器增加 GGUF file type 字段写入，不能泛化为改变量化算子或者修了所有 Gemma 产物；需和母家族发布、运行时解析分开复核。 |
| [#5566 server 功能测试初始化](https://github.com/ggml-org/llama.cpp/commit/525213d2f5da1eaf4b922b6b792cb52b2c613368) | `2024-02-24T12:28:55+01:00` → 北京 19:28:55，先作为测试类代表排除，非新推理算法。是否揭示尚未验证的可靠性变更需单点复核。 |

窗外对照：[#5699](https://github.com/ggml-org/llama.cpp/commit/9e359a4f47c1b2dceb99e29706c9f7403d32ab5e) 虽在 GitHub 的 Feb 24 分组，提交者 `2024-02-24T19:16:04+01:00` 实为北京 02-25；并行 slot 行为需按真实源日回源，不能挪到本窗。

## 官方机构首批与代表排除

官方域 `"February 24, 2024"` / `"2024-02-24"` 加模型、训练、架构、可靠性；近邻 02-22～02-27，止于首批和具名原件。[DeepMind 页面](https://deepmind.google/research/publications/77946/)标 02-24 的 Transformer 局限，实际 [2402.08164v1](https://arxiv.org/abs/2402.08164v1) 提交 02-13 01:52:15Z，[DOI](https://api.datacite.org/dois/10.48550/arxiv.2402.08164)登记 02-14 02:38:41.000Z，按同期日历的最早界 02-14 01:00Z 同为北京时间 02-14；目录并非本日首发或修订。[OpenAI 用户拒答讨论](https://community.openai.com/t/gpt-4-api-im-sorry-but-i-cant-provide-the-service-requested/652521)不是厂商版本事故归因或受控证据，不因日期命中入选。

待其余每日来源检查及上述机制/排除的非作者首批准入，未作该日全部证据、Books 或验收声明。

## 作者接续：问题边界与同期来源补检

- arXiv 另实取 [23:45:38 BJT 右缘原榜](https://web.archive.org/web/20240224154538id_/https://arxiv.org/list/cs/new)，解压 1,304,791 bytes，SHA-256 `42733131fb41e2b196c3f7bf6bd466eca812727137399e9005c00e026790523d`。三栏仍标 02-23，378/40/244，夹本窗早晚两观测并与登记辅助相容；不把旧榜按抓档日重列。
- OpenAI 同日 [Research 回放](https://web.archive.org/web/20240224095556id_/https://openai.com/research)真实索引，解压 345,172 bytes，SHA-256 `b125597953049dfa45064643bcc3c034d451e1f874746da8b9bcda706f6ea0a6`。最靠前的研究条是 02-15 Sora；[官方 News RSS](https://openai.com/news/rss.xml)逐 `item/pubDate` 复算 1,441 有效值，UTC `[02-23 16:00, 02-24 16:00)` 为 0，前一项 02-15，下一项 03-05。社区故障同日讨论并非厂商发行或事故原文。
- Anthropic [02-14 News](https://web.archive.org/web/20240214143224id_/https://www.anthropic.com/news)及 [03-02 Research](https://web.archive.org/web/20240302122948id_/https://www.anthropic.com/research)实读，后者解压 99,795 bytes；索引最靠后的时间夹住源窗，公开研究正文最晚仍是 01-14。只限可见目录，03-04 产品发布是窗外。
- Google [完整 2 月研究博客](https://research.google/blog/2024/02/) 7 项、最晚日 02-22，限此博客；[DeepMind 论文页第 6 页](https://deepmind.google/research/publications/page/6/)有本窗目录条目但前节所核正文实际属于 02-14。未从 Google Research 正式论文总库恢复到独立日切片，仍缺那部分带首公开依据的日级查询结果。
- Meta [02-23 Research](https://web.archive.org/web/20240223003648id_/https://ai.meta.com/research/)实取解压 210,476 bytes，只列精选旧文与主题；沿同页的旧域论文索引查询同期，近邻只有 2023-06，不能支撑 02-24。技术原文 [V-JEPA](https://ai.meta.com/blog/v-jepa-yann-lecun-ai-model-video-joint-embedding-predictive-architecture/)为 02-15，日期域检未有另一当窗正文。保留同期出版索引或具名作者正文为定点恢复。
- Qwen [02-20](https://web.archive.org/web/20240220050852id_/https://qwenlm.github.io/blog/)和 [03-06](https://web.archive.org/web/20240306134117id_/https://qwenlm.github.io/blog/)官方历史 Blog 的邻界均为 Qwen1.5 02-04，后者解压 12,734 bytes、SHA-256 `39809acdae7895a1d2637000d59a93be8c451475dc29a383d447f954e35388fa`。目录无当窗新项，不泛化到全部工件。
- DeepSeek [02-22 主站回放](https://web.archive.org/web/20240222013928id_/https://www.deepseek.com/)解压 20,418 bytes，包含公司产品/介绍而非有日期论文目录；[DeepSeekMath](https://arxiv.org/abs/2402.03300v1)和 [现 API 更新](https://api-docs.deepseek.com/updates/)不构成 02-24 的首发或技术档。日期域检止于首次，需同期研究/发布页或具名当日作者稿才可恢复剩余覆盖。
- Moonshot [02-24 12:28:26Z](https://web.archive.org/web/20240224122826id_/https://kimi.moonshot.cn/)解压 4,890 bytes，实际是用户端产品壳，无可读技术目录。现平台 Blog/Changelog 无本期研究条目可恢复；仅同期技术作者公告或当日日志恢复才重开。
- 混元按授权暂停，未查询；小米 MiMo 的[公司原披露](https://ir.mi.com/static-files/29a59068-f19f-4199-9114-4450211c9461#page=11)确认首个同家族开源模型 2025-04，不适用的是该来源家族。
- 智谱 [02-23 16:41:44Z 历史主页](https://web.archive.org/web/20240223164144id_/https://www.zhipuai.cn/)在本窗，解压 2,190 bytes，只有应用容器；现 [Research](https://www.zhipuai.cn/zh/research)不能还原这一天。日期域检未找到当日机制原文；需同期日期目录或带版本的具名公告。
- Seed [2024 目录首批](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&order_desc=true&count=20&page_token=0)和[尾批](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&order_desc=true&count=20&page_token=40)均 200，`total=52`，首段有 `next=20` 尾段 `has_more=false`，返回只有分页外壳和状态，无文章及日期，不能按 52 项已读。日期域检止于首批，无同日报告可确认。取得年度含逐项日期的原始列表或具名正本才重开。
- ERNIE [官方千帆模型更新](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/flxu4ej5u)有清楚的 2024 年 2 月小节，邻接 02-05/02-27；没有 02-24。网页中 `Feb 24` 的另一节是 2025 年 2 月，明确排除。旧技术博客同期档未恢复，产品 release 表不代替所有技术原文或论文。
- MiniMax [中文存在日期的 p9](https://www.minimaxi.com/api/news?page=9&locale=zh)实取 `hasMore=false`，末页 5 条最早 2024-10-23；历史 2 月的技术页并未覆盖，近邻存档指向现代重建页面；本窗索引需同期原件而不是无限追现站分页。

## 首批交非作者的修订后命题

以下只做独立准入校准，不标证据或 Books 终态。四个精确合并补丁都已实取，按各独立组件变化分家族，不能因同仓库合并。#5676 与 #5684 分别是**权重表示和消费方契约**及**服务侧 KV 容量配置**，不是同一机制。

- [IQ3_S #5676](https://github.com/ggml-org/llama.cpp/pull/5676)，建议 `2 + 2 + 2 = 6`。下游内核本来不能直接消费任何新量化表示 → `block_iq3_s` 与 CPU/CUDA/Metal 生产/消费路径同演进，`IQ3_M` 混用非单格式；问在相同权重预算下能否换取局部质量，而非版本新就更快。核合并版 [`ggml-quants.h/c`、`get_k_quant_type`](https://github.com/ggml-org/llama.cpp/commit/4c4cb30736582cacb1a164a9d4bc8e17b1014be7.patch)，256 权重名义 110 bytes(3.4375 bpw)，64 的代码分支不同；评测以相对 fp16 的 PPL 和剔除 `output.weight` 的辩明口径，不采 PR 中杂糅的中间速度。
- [KV 类型 #5684](https://github.com/ggml-org/llama.cpp/pull/5684)，建议 `1 + 2 + 2 = 5`。已有 runtime 可配置 K/V 类型但 server 未暴露 → 独立接入参数、默认两个 f16 不变。核仅是一层接口变化，不能据此证明任意 dtype 符合内核、容量、精度或延时。没有将它写成新 KV 量化算法。
- [Gemma 转换器 #5690](https://github.com/ggml-org/llama.cpp/commit/54fbcd2ce6c48c9e22eca6fbf9e53fb68c3e72ea.patch)，建议 `1 + 2 + 2 = 5`，按兼容/正确性变化定点深审。原转换已写 tensors 等字段 → 增补声明 `file_type`，生产资产与消费方的 metadata ABI 可单独损坏，不靠验证张量存在而通过；不声称这是量化算子修复，不将静态 diff 视为证实已重新导出。
- [server 测试 #5566](https://github.com/ggml-org/llama.cpp/commit/525213d2f5da1eaf4b922b6b792cb52b2c613368.patch)，重开待校准，建议 `1 + 2 + 2 = 5`。实改的不只是测试：`server.cpp` 将 HTTP 监听线程移至模型加载以后；slot 的 idle/processing 计数改为与对外记录的 slot state 同一来源，测试验证消费者可读的一致约束。只核构建和服务启动/观测合同，不提取攻击路径；判定此版本局部纠错还是通用机制。未跑项目测试或生产测时。

### Seed locale 补查

复核同一公开 [2024 论文接口](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&order_desc=true&count=20&page_token=0)的 US/CN locale 原响应，不沿用其他日报结论。US 0/20/40 的实体数 19/18/10，`total=52`、末页 `has_more=false`；CN 0/20/40 仅分页外壳。对可读 47 个独立 `ArticleID` 的 `PublishDate` 按北京时间复算，本窗 0；邻近是 02-23 [MegaScale](https://arxiv.org/abs/2402.15627)、03-02 [SDXL-Lightning](https://arxiv.org/abs/2402.13929)，两者这里只用作站内目录边界，不借该字段制造 arXiv 首公开事件。博客 `article_type=2` 同日期过滤，US/CN 各自可见的 2 项均为 10 月或 12 月，不能代表各自声明总计 31/43。尚未返回的论文/博客实体仍是历史覆盖限制；不是 52 篇全读或本日站点完整零命中。
