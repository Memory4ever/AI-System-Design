# 2023-09-04 Daily：2023-09-03 来源窗

执行开始：2026-12-12 10:54 CST（UTC+08）。只处理北京时间 2023-09-03，UTC `[2023-09-02T16:00:00Z, 2023-09-03T16:00:00Z)`。不访问暂停的混元来源，不用 Catchup。只写本日 README 和本目录。

## arXiv：先判定同期公告

- [官方 availability 文件历史查询](https://api.github.com/repos/arXiv/arxiv-docs/commits?path=source/help/availability.md&until=2023-09-03T16:00:00Z&per_page=1) 返回同期最新提交 `5f9f48f0258fb8d961674381e3e532062b1c6ea4`（2023-08-03 14:09:06Z）；[该确版原文](https://raw.githubusercontent.com/arXiv/arxiv-docs/5f9f48f0258fb8d961674381e3e532062b1c6ea4/source/help/availability.md)写明美东星期五、星期六无常规公告，公告流程包含 New、Cross、Replace、撤回和期刊参考；2023 Holiday 表列美东周一 9 月 4 日，未列 9 月 2–3 日。目标窗口是美东夏令时 9 月 2 日 12:00 到 9 月 3 日 12:00（不含右界）；常规周日 20:00 EDT 对应北京 9 月 4 日 08:00，不在本窗。节假日列名本身不是实际公告日志。
- [CS new exact CDX](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&matchType=exact&from=20230902&to=20230905&output=json&filter=statuscode:200) 返回空数组，仅表示该查询无归档对象。[官方状态的 2023-09 月路径](https://status.arxiv.org/history/2023/september) 返回 HTTP 404，未取得同期状态记录。
- [DataCite arXiv 2309 登记](https://api.datacite.org/dois?query=doi%3A10.48550%2Farxiv.2309.%2A+AND+registered%3A%5B2023-09-02T16%3A00%3A00Z+TO+2023-09-03T16%3A00%3A00Z%5D&page%5Bsize%5D=1) 返回总数 0（含查询右界）。登记时钟仅作 v1 旁证，不单独排除迟登、Cross 或 Replace。

- 同谓词另查前缀 `2308`，本窗也是 0。[北京 09-04 相邻阳性](https://api.datacite.org/dois?query=doi%3A10.48550%2Farxiv.2309.%2A+AND+registered%3A%5B2023-09-03T16%3A00%3A00Z+TO+2023-09-04T16%3A00%3A00Z%5D&page%5Bsize%5D=1)总数 617，返回对照论文 [2309.00132v1](https://arxiv.org/abs/2309.00132v1) 的登记为 `2023-09-04T01:07:48.000Z`，状态 `findable`、登记方 `arxiv.content`。这是夸克混合矩阵的不确定性约束，不是模型或计算系统，且不属于当日候选。北京 09-05 同类登记总数 0，与美东 09-04 节假日日历一致，但它仍只是登记结果。
- 扩大 exact CDX 至 09-01～09-06：`cs/new` 两条（`20230901120742`、`20230906231553`），`cs/recent` 三条（`20230901120820`、`20230902143602`、`20230906223234`），`cs.CL/new` 空。取到 [09-01 CS new](https://web.archive.org/web/20230901120742/https://arxiv.org/list/cs/new)（HTTP 200，1,181,692 bytes），New/Cross/Replace 皆 `Fri, 1 Sep 23`；[窗前约 84 分钟的 CS recent](https://web.archive.org/web/20230902143602/https://arxiv.org/list/cs/recent)（HTTP 200，54,017 bytes）仍是 Fri 1 Sep，显示 319 项中的前 25；[09-06 CS new](https://web.archive.org/web/20230906231553/https://arxiv.org/list/cs/new)（HTTP 200，3,018,319 bytes）三栏为 `Wed, 6 Sep 23`。仅取栏头界标，未逐项筛相邻榜，不借跨度推断中间具体批次。[官方 Blog API](https://blog.arxiv.org/wp-json/wp/v2/posts?after=2023-09-01T00:00:00&before=2023-09-06T00:00:00&per_page=100)返回 200 与空数组，未找到另行特例通知；它不是状态日志。
- 主题检查范围：模型、训练/后训练、推理/GPU kernel/编译与并行、平台/资源调度、Agent/检索、多模态/世界模型/VLA；常规公告判定对来源清单规定的 12 个分类共用。对跨窗误标线索，只按具名精确版本回看；不把月榜、相邻 CS 榜、第三方日历当作初筛队列。跨发、替换和撤回没有 DOI 登记切片可验，不把 v1 对照当作它们的零命中证明。

## 首批校准材料

### 校准入选：百度千帆 09-03 发布

- [百度功能发布记录](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2023%E5%B9%B49%E6%9C%88)从同月标题读至下一段 2023-08，中间 09-03 四组产品条目为数据服务、模型管理、模型服务、API。9 月 13 日新增 API 文档是另一日期。社区 09-19 复刊的可检摘要同样有 2023.9.3 行，但原页本轮直取未成功；日期以实际读到的官方功能发布记录为准。
- [V1.0 前序发布史](https://qianfan.cloud.baidu.com/qianfandev/topic/267104)已列 2023-06 对训练/压缩模型的纳管和私有资源池；09-03 增加从 BOS 上传工件进入已知托管交付路径，不必为了使用这条路径而由平台预上架或重新训练已有受支持的外部模型。主协调人独立准入校准接受 `PLATFORM-MODEL-REGISTRY`，`2 + 2 + 1 = 5`（替代资产接入路径、跨存储/模型管理/部署、厂商版本相关），计一个家族；这是准入回执，不是最终复核结论。
- 同批范围：预置数据集、清洗与 Llama-2-7b-chat 打分只披露功能与评估类别，没有新算法、数据防泄漏或对照；预置模型及 API 扩容不证明该日新增 BLOOMZ 压缩方法或新收益。服务删除的生命周期边界随同家族审阅，不另立或另评分。

### 千帆标准审阅与作者核对

| 原件位置 | 本次可采用的判断和边界 |
| --- | --- |
| [09-03 功能发布记录](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2023%E5%B9%B49%E6%9C%88)的「模型管理」「模型服务」；[前序 V1.0](https://qianfan.cloud.baidu.com/qianfandev/topic/267104)的 2023.6「模型管理」「资源池」 | 日期、差额和删除前置条件以这里为准。此前纳管训练／压缩产物，也有私有资源池；本次增加 BOS 作为 HF 工件外部来源。09-03 行明确服务先下线才能删，删除保留在模型部署任务中的记录。旧服务管理链接现在重定向现行总目录，09 月 exact CDX 无条目；不以现代 API 语义倒填 2023。 |
| [09-19 作者说明](https://qianfan.cloud.baidu.com/qianfandev/topic/267319)「前提准备」「导入模型」 | 需先开通 BOS、预上传 Hugging Face Transformers 文本生成工件，选定 BOS bucket 和模型路径；平台为注册版本分配从 V1 递增的版本号。教程混写了一句训练任务指引，但它的来源字段和第三方例子明确走 BOS；不把这句移植为外部工件必须在千帆训练的约束，也不由版本号推定底层快照或 digest。 |
| 同教程「高级参数说明」、ChatGLM2-6B-Int4 与 SQLCoder 示例、「部署服务」「在线测试」 | 单轮用续写，多轮对话以模板拼接历史和当前输入；加载类和 tokenizer 都可配置。教程警告默认开启的自动批处理对不兼容模型可能产生错误输出，不是性能结果。模型版本到「就绪」只表示导入成功，随后再创建私有资源池上的服务、选部署完成的服务做在线功能测试。官方只给配置／操作例，无指定 workload、硬件、并发或评价对照，不报告加速、质量、隔离或生产保证；未实跑。 |
| 同批下线与删除的适用边界 | 下线是服务可删的前置状态，不等同于删除服务；删除服务与注销版本或回收 BOS 工件无关的机制不能从该条推出。只采用「模型部署任务中仍有记录」作为厂商披露的留痕，不推断记录字段、期限、不可篡改性、实际流量排空、资源回收或恢复能力。 |

Books 对照已完成：Ch59 的「Identity」「Registry 与 Artifact Store」「Promotion」「Producer provenance 与 consumer compatibility」已经区分对象位置、运行时行为身份、发布状态/删除条件与消费者兼容性证据；Ch57 的「平台化的第一性原理」「Adapter Fleet」「Control Plane、Data Plane 与 Evidence Plane」已经把 Artifact、Workload/服务、Resource 和观察/审计记录分工。该例未揭示缺失约束或反证，日报留历史实例即可，Books 判已有覆盖、无写入。

作者侧负面边界复查：相同 UTC 谓词复跑，当窗 2308 和 2309 DOI 登记仍分别为 0，后邻 2309 切片为 617；只核 v1 登记，不外推到跨发、替换及撤回。Meta 是相邻页定界的目录命中，不以签名 PDF 未取到证明同一字节；OpenAI RSS、Anthropic 两入口与 Qwen 已指名分支的未见条目不延伸到全站或站外。历史目录缺口继续按日报 §5 隔离，没有把档案无对象、现行页和空 Git 切片当作源级无发布。最终独立复核仍待主协调人。

### 代表性不入选样本

| 材料及原件 | 初筛处置与可复核证据 |
| --- | --- |
| [RA-CM3，Meta Research](https://ai.meta.com/research/publications/retrieval-augmented-multimodal-language-modeling/) / [arXiv 2211.12561v1](https://arxiv.org/abs/2211.12561v1) | Meta 日期确为 09-03。读完其摘要：用预训练 CLIP 检索文本和图像，给 CM3 自回归生成器提供外部上下文，是多模态生成/检索的实际机制，不能按“仅相关”排除。同题同作者的核心正文 2022 年已有 arXiv 原件；[作者方 2023-05-26 说明](https://crfm.stanford.edu/2023/05/26/ra-cm3.html)和 [ICML 2023 正式稿](https://proceedings.mlr.press/v202/yasunaga23a.html)先于窗口，后者与 Meta 题名、作者、核心题摘/指标一致；arXiv v2 提交为 06-06。Meta 卡无 09-03 重要修订/纠错说明；其下载按钮签名 PDF 未取得，不声称二进制比对。若有真正的独立版本或纠错线索再定点重开，不为目录同题建立缺件。 |
| [YaRN v1](https://arxiv.org/abs/2309.00071v1) / [DOI](https://api.datacite.org/dois/10.48550/arXiv.2309.00071) | 核对 v1 完整题摘，RoPE 外推受训练上下文限制，论文提出较低训练开销的扩窗方案；是 `MODEL-POSITION-ENCODING` 的相关候选线索。原 v1 `2023-08-31T18:18:07Z` 提交，在美东周四 14:00 截止后；最早北京时间 09-04 08:00，[登记](https://api.datacite.org/dois/10.48550/arXiv.2309.00071)为 `2023-09-04T01:06:24.000Z`（北京 09:06:24，`findable` / `arxiv.content`），两界同落 09-04。作者方四个 [NousResearch 分发目录](https://huggingface.co/collections/NousResearch/yarn)的 7B/13B × 64K/128K 主分支历史无 09-03 提交；权重提交记录更早，09-04 05:24～05:28Z 为 README 加论文与代码链接等更新，不能当作 09-03 论文公开。 |
| [RLAIF v1](https://arxiv.org/abs/2309.00267v1) / [DOI](https://api.datacite.org/dois/10.48550/arXiv.2309.00267) | 核对 v1 题摘：用 LLM 的偏好标注替换奖励模型的人工偏好标签，以任务内的对比检验这条替代路径；不是 v2/v3 后来的证据。唯一 v1 提交 `2023-09-01T05:53:33Z`，最早北京 09-04 08:00；登记 `2023-09-04T01:10:54.000Z`（北京 09:10:54，`findable` / `arxiv.content`），联合限定 arXiv 公告为北京 09-04。[第三方视频](https://www.youtube.com/watch?v=HcL87I0v8oA)页面看似 09-03，但原始 HTML 的 `publishDate` / `uploadDate` 都是 `2023-09-03T23:28:11-07:00`（北京 09-04 14:28:11），不是较早的作者稿。 |
| [LCBM](https://arxiv.org/abs/2309.00359) / [DOI](https://api.datacite.org/dois/10.48550/arXiv.2309.00359) | 题摘的行为 token 条件化适配点击、分享等接受者行为，可能关联数据/建模，不单凭营销任务名关闭；v1 提交 `2023-09-01T09:34:49Z`，最早北京 09-04 08:00；登记 `2023-09-04T01:13:02.000Z`（北京 09:13:02，`findable` / `arxiv.content`）。本窗按日期排除，不评其贡献上限。 |
| [Qwen-VL tokenizer](https://huggingface.co/Qwen/Qwen-VL/commit/db0c725e4e808218c69cc194f660cb5b6da7f04c) / [ChatGLM2-6B README](https://huggingface.co/zai-org/chatglm2-6b/commit/5f461323a6f487543aa63ac5dc886e17e8fe1318) | 分发 API 分别记 `2023-09-01T03:50:08.000Z`（北京时间 09-01 11:50:08）与 `2023-09-04T15:47:37.000Z`（北京时间 09-04 23:47:37），不在本窗。标记的是工件提交，不挪为论文公开、不因标题猜变更重要性。 |

日期误标补检入口为[第三方索引](https://blog.sahaj.si/papers/)的 09-03 行，只追 YaRN、RLAIF、LCBM 三个原件，不采用该索引归档日期。三个 arXiv 事件均转作北京 09-04 来源窗（日报 09-05）归属线索，不能证明不存在更早的不同工件或另站作者正文，不写该日报。

## 日频来源：检索与停止位置

归档 exact CDX 以 `from=20230902&to=20230904&output=json&filter=statuscode:200` 查下表历史路径，实际正文另记。GitHub 仅按具名仓库的默认分支 `GET /repos/<owner>/<repo>/commits?since=2023-09-02T16:00:00Z&until=2023-09-03T15:59:59Z&per_page=100`；HF 读 `/api/models/<namespace>/<model>/commits/main`，按实际偏移过滤。空返回只是所查分支不存在本窗已返回条目。

| ID | 本窗原始入口、停止点与限制 |
| --- | --- |
| SRC-OPENAI | [News RSS](https://openai.com/news/rss.xml)返回 1,459 条，读 2023-08/09，最近两边是 08-31 07:00Z 与 09-06 07:00Z（均回官方正文）。Research exact CDX 空，RSS 的发行目录不是站外论文证明。 |
| SRC-ANTHROPIC | Research exact CDX 一条 09-04 14:54:05Z；[原样回放](https://web.archive.org/web/20230904145405id_/https://www.anthropic.com/research)返回 68,673 bytes，Research 列表内最晚日期 08-08；News exact CDX 空，[现站新闻档](https://www.anthropic.com/news?subjects=alignment)近邻 08-23 Claude 2 on Bedrock、09-07 Claude Pro。本窗未见两入口发布。 |
| SRC-GOOGLE-AI | [Google Research 09 月](https://research.google/blog/2023/09/)已至最早 09-06 TSMixer；[DeepMind Publications 页 9](https://deepmind.google/research/publications/page/9/)从 09-04 的热力学领域标题到 08-31 RoboTAP（前者按明示领域排除，不取科学操作内容），页 10 已到 08-01。两 Research 入口 exact CDX 空；Google Research Publications 可按年份而非本日切片，确版核 RLAIF，不能以博客目录替出版索引。 |
| SRC-META-AI | 现行 [Research](https://ai.meta.com/research/)；历史首页 exact CDX 空。刊目日期定点检索命中 RA-CM3 与重复列它的作者页；[Yih 作者页](https://ai.meta.com/people/706397891415751/scott-wen-tau-yih/)邻近为 11-17 FactScore / 06-20 CITADEL，并非两个同日标题。实际定位[出版目录第 24 页](https://ai.meta.com/results/?content_types%5B0%5D=publication&page=24)（直接请求正文），该页范围从 09-21 到 08-24，紧邻为 09-06 与 08-30，唯一 09-03 卡是 RA-CM3，同卡中日期出现两次而非两个条目；相邻第 23 / 25 页分别止于 09-27 / 始于 08-22。不用动态目录证明站外无遗漏。 |
| SRC-QWEN | [官方博客入口](https://qwenlm.github.io/)迁站；[Qwen News](https://github.com/QwenLM/Qwen#news)到 08-21 Int4 与 09-12 finetuning，QwenLM/Qwen、QwenLM/Qwen-VL 默认分支 API 为空。四个作者分发 history：`Qwen-7B` 30、`Qwen-7B-Chat` 36、`Qwen-VL` 33、`Qwen-VL-Chat` 50 个返回条目；本窗均无，VL 两个可定位近邻 09-01 tokenizer 和 09-05 README。 |
| SRC-DEEPSEEK | [公开现站](https://www.deepseek.com/)无当期列表；exact CDX 空；DeepSeek-LLM 主分支日切片空，[作者 Coder 分发仓](https://huggingface.co/api/models/deepseek-ai/deepseek-coder-6.7b-base)创建 10-23 16:15:39Z，[LLM 7B 分发仓](https://huggingface.co/api/models/deepseek-ai/deepseek-llm-7b-base)创建 11-29 03:08:22Z。该时钟为工件仓创建，不是作者所有研究的首公开日。 |
| SRC-MOONSHOT | [Kimi Platform Blog](https://platform.kimi.com/blog)实见是后年列表，老 `kimi.moonshot.cn/` exact CDX 空；Kimi-K2 默认分支日切片为空，现代仓不能补早期目录。 |
| SRC-TENCENT-HUNYUAN | 保持暂停，不发请求、不换入口。 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)终端 HTTP 200 为现站大型页面，未取得历史刊目，exact CDX 重试空；[发布说明](https://docs.z.ai/release-notes/new-released)为现代目录。ChatGLM2-6B、ChatGLM-6B 的 Git 主分支窗口为空，作者 HF `chatglm2-6b`、`chatglm2-6b-32k`、`chatglm-6b` 返回 50/9/50 条，窗口无提交；09-04 两个 README 不冒作候选。 |
| SRC-BYTEDANCE-SEED | [Research](https://seed.bytedance.com/en/research) / [Public Papers](https://seed.bytedance.com/en/public_papers)没有可见早年日期切片、后者历史 exact CDX 重试空；Seed-OSS 日切片空；作者域名补搜索出现后年稿与代码镜像，不作本窗覆盖。 |
| SRC-BAIDU-ERNIE | [2023-09 官方功能史](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2023%E5%B9%B49%E6%9C%88)确认一件功能发布（见送校材料）；[文心 Blog](https://ernie.baidu.com/blog/zh/)地址当前呈现新版首页，exact CDX 空；PaddlePaddle/ERNIE 主分支本窗空。[文心一言 09-04 10:55:12Z 快照](https://web.archive.org/web/20230904105512id_/https://yiyan.baidu.com/)HTTP 200，1,812 bytes、标题「文心一言」，只是产品壳，不补 Research 档。 |
| SRC-XIAOMI-MIMO | [当前入口](https://mimo.xiaomi.com/)与[公司披露](https://ir.mi.com/static-files/ad8fe815-6b9f-4ee5-bd3c-5a83c1c76f9a#page=3)明确首代 MiMo 为 2025-04，当前清单的 MiMo 发布源本窗不适用。 |
| SRC-MINIMAX | [英文](https://www.minimax.io/blog)、[中文](https://www.minimax.cn/blog)、[Agent 技术档](https://agent.minimax.io/docs/techblog)为后年条目，两个清单 Blog 历史 exact CDX 重试均空，MiniMax-01 日切片空。[发行人里程碑材料](https://www1.hkexnews.hk/app/sehk/2025/107986/a128500/sehk25122100286_c.pdf#page=2)仅注明 2023-09 的星野应用上线，未给日级日期或新模型机制，既不是原始论文也不足以把早期研究来源标为不适用。 |
