# 2023-09-16 Daily：原榜与 GitHub 停点

北京时间来源日 2023-09-15；UTC `[2023-09-14T16:00:00Z,2023-09-15T16:00:00Z)`。2026-12-16 10:54 BJT 核查。不同日报不共用当天结果，不用 Catchup、不访问暂停源。

- [原始 cs.CL/new 回放](https://web.archive.org/web/20230915174838id_/https://arxiv.org/list/cs.CL/new)可读，虽抓取 UTC 时刻已在下一北京时间日，原三段明确为 Fri 15 Sep 23；[同期规则](https://raw.githubusercontent.com/arXiv/arxiv-docs/5f9f48f0258fb8d961674381e3e532062b1c6ea4/source/help/availability.md)的 Thu 20:00 EDT 公告归来源日北京时间 09-15。按 HTML 的 `dt/dd` 实得 44 New、10 Cross、21 Replacement；本轮浏览当日语言标题再读完整题摘，未以此代替其他分类。
- 补得 [CS 总榜回放](https://web.archive.org/web/20230916120922id_/https://arxiv.org/list/cs/new)，抓取于 UTC 09-16 12:09:22，但三段仍标 Fri 15 Sep 23；按实际 HTML 有 312 New、73 Cross、188 Replacement。总榜和 cs.CL 交叉，不加总；从总榜先补系统、多模态、Agent/机器人主题题摘，不把 573 条变成审阅队列。
- 首批准入的 New 段 arXiv ID：`2309.07311,2309.07412,2309.07462,2309.07694,2309.07852,2309.07875,2309.07915`，对应确版见 [日报 §4](../../16/README.md#4-证据与知识整合)。
- [Agents 框架 v1](https://arxiv.org/abs/2309.07870v1)与 [C-Pack v1](https://arxiv.org/abs/2309.07597v1)均复取 cs.CL New 段实见。Agents §2–3 的 SOP 控制确实参与状态和执行者调度；代码示例说明接口而非后端安全验收。C-Pack 按 [作者发布史](https://github.com/FlagOpen/FlagEmbedding#news)及 HF [large-zh](https://huggingface.co/api/models/BAAI/bge-large-zh/commits/main)、[base-zh](https://huggingface.co/api/models/BAAI/bge-base-zh/commits/main)最早上传（08-02 09:06:59Z/08-05 09:12:11Z）把权重首发及早期 C-MTEB 和本窗 C-MTP 数据/技术报告分开，皆见日报。
- [Google 09-15 FaceStylizer](https://research.google/blog/mediapipe-facestylizer-on-device-real-time-few-shot-face-stylization/)与 [CVPRW BlazeStyleGAN](https://openaccess.thecvf.com/content/CVPR2023W/ECV/html/Jia_BlazeStyleGAN_A_Real-Time_On-Device_StyleGAN_CVPRW_2023_paper.html)作去重：缩短生成器不是本日首发，当前发布文档增加反演编码器/制品路径及分阶段设备数据，部署框架公开仍是预告。本窗只计可查的作者披露。
- [Qwen main](https://github.com/QwenLM/Qwen/commits/main/?since=2023-09-14T16%3A00%3A00Z&until=2023-09-15T16%3A00%3A00Z)和 [Qwen-VL master](https://github.com/QwenLM/Qwen-VL/commits/master/?since=2023-09-14T16%3A00%3A00Z&until=2023-09-15T16%3A00%3A00Z)均有有效 OID、无续页。文本当窗两条提交 `0e07532` 和 `44ce078` 只有同一文档 diff：把 HumanEval 段 MMLU 脚本名换成既有 HumanEval 脚本。修正确实使示例文件一致，但不换 scoring、模型或数据。VL 唯一展示行是前一日 #75。不能从 repo 筛选否定本日 Qwen-VL 论文修订。
- 本窗逐一实查的有效 ref：[Moonshot master](https://github.com/MoonshotAI/moonshotai.github.io/commits/master/?since=2023-09-14T16%3A00%3A00Z&until=2023-09-15T16%3A00%3A00Z) `4501715f7ca55f891990701e91a8bc58b37a7656`、[ERNIE release/v1.5](https://github.com/PaddlePaddle/ERNIE/commits/release/v1.5/?since=2023-09-14T16%3A00%3A00Z&until=2023-09-15T16%3A00%3A00Z) `c5d8c03cfcb5d23876b7b14bf3b0556436ad18fe`、[ChatGLM2 main](https://github.com/zai-org/ChatGLM2-6B/commits/main/?since=2023-09-14T16%3A00%3A00Z&until=2023-09-15T16%3A00%3A00Z) `cb8e8b43c0951b32614f25c03e1ab593a0603a1c`，内嵌 `commitGroups=[]`、`hasNextPage=false`；只界定各项目。
- 重新检查本日 [Qwen-7B](https://huggingface.co/api/models/Qwen/Qwen-7B/commits/main)、[7B-Chat](https://huggingface.co/api/models/Qwen/Qwen-7B-Chat/commits/main)、[VL-Chat](https://huggingface.co/api/models/Qwen/Qwen-VL-Chat/commits/main)、[VL-Chat-Int4](https://huggingface.co/api/models/Qwen/Qwen-VL-Chat-Int4/commits/main) API，响应分别 30/36/50/25 条，按本次 UTC 窗筛 `date` 均 0；不是所有制品仓的全量证据。
- 本日复取 Seed [页面实际 paper API](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&count=20&page_token=0&order_desc=true)，`x-tt-locale: US` 有 11 条、末页，按 `ArticleMeta.PublishDate` 转北京日没有 09-15，近邻为 AudioLDM 2（09-09）、SALMONN（10-20）；CN type 1 和 US/CN type 2 都成功返回 total 0、has_more=false。不是同期站点的全档复原。
- llama.cpp 当窗有 [#3006](https://github.com/ggml-org/llama.cpp/pull/3006) 主线提交 09-14 16:14:44Z，[#3009](https://github.com/ggml-org/llama.cpp/pull/3009) 09-14 16:32:10Z，[#3115](https://github.com/ggml-org/llama.cpp/pull/3115) 09-15 01:09:53Z。GitHub structured 主线 26 条，精确 UTC 筛掉 8 条窗后（例如 #3192 09-15 16:06:03Z），保留 18，末页；先读三个主补丁。其余定点包括 [#2914 Falcon 词表](https://github.com/ggml-org/llama.cpp/pull/2914)、[#2960 可重定位 CMake 制品](https://github.com/ggml-org/llama.cpp/pull/2960)、[#3168 Metal fast matmul 条件](https://github.com/ggml-org/llama.cpp/pull/3168)，不把标题当已审。#3192、#3194 和 #3187 的实际主线合入归北京 09-16，另日处理。
- 逐个通过 `payload.commitsRefRoute.commitGroups` 锁合入：[ #2914 确版](https://github.com/ggml-org/llama.cpp/commit/5c872dbca2c7979b1f6dafc97db0774b8bbf9372.patch) 09-14 17:19:42Z，Falcon 转换器优先使用配置中的词表大小，缺字段才数 JSON 词表；修转换输入元数据，不改 tokenizer 算法或通用装载接口，关闭不单列。[#2960 确版](https://github.com/ggml-org/llama.cpp/commit/990a5e226a1a0ac858abe3aa7e5f3b000d4fa665.patch) 09-14 17:04:40Z，安装布局、导入 target 与外部 CMake 示例，非模型运行时变化。[#3168 确版](https://github.com/ggml-org/llama.cpp/commit/a51b68765799e75e17c7622f376bfbeb66f1bd70.patch) 09-15 08:09:24Z，fast matmul 接受非转置的部分非连续布局，通过 stride 处理；F32 新增的是 `GET_ROWS`。归同窗 llama.cpp 家族作为独立机制，不以 PR 演进中已撤销的变更作最终实现。

## 具名修订与实际续点

- 原榜 Replacement 实见 [Qwen-VL v2](https://arxiv.org/abs/2308.12966v2)（提交 09-14 17:08:39Z）。实比 v1/v2 评价正文，新增 MME、SEED-Bench（视频四帧）及 few-shot 测量，重列 TouchStone 表；纳入 §3–4 的重要修订，不把提交时间当公告时刻。
- [PaLM 2 v2/v3](https://arxiv.org/html/2305.10403v3)两版确版 HTML 可读，规范化的正文、表格行与图注文本未呈现差分，PDF 字节哈希不同。暂不归认新机制或新评估；如复核需证明完全等同，应看版面、嵌入图或 PDF 元数据，不用同尺寸/同文本推全等。[多模态 hallucination v1/v2](https://arxiv.org/html/2306.14565v2)同样比较正文、表格行与图注，可见差分是标题和摘要项目链接措辞，未发现新增控制或结论，不把后出的 v3 回填。
- [能力涌现理论 v3](https://arxiv.org/html/2304.09960v3)在同期 CS 总榜的 Replacement #478。相对 v2 新增共同意图的 Proposition 1 与 Appendix A；数值反例和取舍见 [日报 §4](../../16/README.md#4-证据与知识整合)。本会话以作者身份补证，须另人核反例与确版，不沿用原阶段独立身份为其签字。三层约 2,100 万参数 GPT 型模型的合成语言仍不能证明真实部署的涌现。
- 从已恢复 CS 总榜优先看 `cs.DC/cs.AR/cs.CV/cs.LG` 主题，`stat.ML` 单独查漏。日期不明时只对具名 v1 做投稿与登记联合约束。不以 cs.CL 原榜恢复替代其余来源。

## 单日来源补查

- [Google 技术博客月档](https://research.google/blog/2023/09/)实际日期分段为 09-21、09-15 FaceStylizer、09-14；[DeepMind 现存出版目录第 9 页](https://deepmind.google/research/publications/page/9/)的 09-11 能量模型策略与 09-19 AlphaMissense 之间没有本窗日标。对 `research.google/pubs/`、`research.google/publications/`、`www.deepseek.com/`、智谱 `www.zhipuai.cn/zh/research`、MiniMax `www.minimax.io/blog`/`www.minimaxi.com/blog`/`api.minimax.chat/`、`www.anthropic.com/research` 的 [20230914～17 精确 CDX](https://web.archive.org/cdx/search/cdx?url=research.google%2Fpubs%2F&from=20230914&to=20230917&filter=statuscode:200&output=json&fl=timestamp,original)分别实得 HTTP 200 空数组。缺历史页保持外部范围，不以回放索引空值作机构零发布。
- Anthropic 现行 Research 升序两个连续集分别止于 08-08、始于 10-04，新闻窗边界 09-14/09-19；Meta [第 24 页](https://ai.meta.com/results/?content_types%5B0%5D=publication&page=24)实取日期连续区间 08-24～09-21，邻 09-12/19。DeepSeek 作者模型接口真正返回最早现存 10-23 和 10-28，不证明首公开时点。三者只以同窗新具名技术稿或更精确原站记录重开。
- [stat.ML 原分组](https://web.archive.org/web/20230916125227id_/https://arxiv.org/list/stat.ML/recent)实读周五 09-15 的全部 15 行，其后为周四（首 10/13，不是本窗）。与 CS 交叉的 `2309.07867`、`2309.07418` 及小模型理论 `2309.07663`、统计评价 `2309.07893` 送定点判断；量子电路、临床研究、无关 GLM 应用不扩大范围。CS 继续以低精度、运行时、语言判断、生成、感知与训练目标分组，只让已有全题摘或具名修订进入复核。不以题名词过滤代替贡献判断。

## 主题补检首批准入

Plato 未写本批证据，已对原始 CS 的 09-15 三段逐身份校准：New #6 `2309.07158`、#32 `2309.07254`、#160 `2309.07544`、#230 `2309.07707`、#286 `2309.07867`、#300 `2309.07900` 以及 Replacement #436 `2211.02048v4`。日期按该原始组；不是 PDF 页脚提交日期。只把本日 [SIGE 附录 E](https://arxiv.org/html/2211.02048v4#A5)所示 MPS、LAION 和大编辑补验证算 v4 差额。#543 [eDKM v1](https://arxiv.org/pdf/2309.00964v1)→[v2](https://arxiv.org/pdf/2309.00964v2)对照中，页标、署名排版和质心下标没有改动原换出/去重/分片与 Tables 2–3；[09-07 的 v1](../../07/README.md#4-证据与知识整合)不重报。stat.ML 第 14 项 [SU(2) 量子电路](https://arxiv.org/abs/2309.07250v1)据验证对象排除，不按泛用「优化」标签入选。剩余拟入线索按实际裁决附着本日，不扩到所有学科页。

## 主题补检第二组

只处理这 8 个具名版本，来源日北京时间 2023-09-15（UTC `[2023-09-14T16:00:00Z, 2023-09-15T16:00:00Z)`）。[CS 原榜](https://web.archive.org/web/20230916120922id_/https://arxiv.org/list/cs/new)的 New、Cross、Replacement 均标 09-15；[stat.ML 原分组](https://web.archive.org/web/20230916125227id_/https://arxiv.org/list/stat.ML/recent)按正文周五分组取行。用公告分组而非回放时间或 v1 提交时间定日；三个 stat.ML 与 CS 同 ID 的交叉记录不另建家族。所读为完整题摘和下列确版的定点原件，不对其它行补签。

| 原组身份 | 确版与准入范围 |
| --- | --- |
| CS New #30 | [2309.07251v1](https://arxiv.org/html/2309.07251v1) §§2–3、图 1–2：入，限英语成对偏好和冻结模型；保留 RBS 不要求排序翻转与 COPA 退步。 |
| CS New #194 | [2309.07623v1](https://arxiv.org/html/2309.07623v1) §§3–4、图 3、表 1：入，限标签和条件文本的监督与分项效果；排除把外部模型编排或 JSON 保证当首发。 |
| CS New #311 | [2309.07920v1](https://arxiv.org/html/2309.07920v1) §3.2、表 3、§5：入，限 triplane 内外读出的消融；明确对象拟合费用和复杂类别限制。 |
| CS Cross #350，源自 eess.AS | [2309.07369v1](https://arxiv.org/html/2309.07369v1) §3 式 6–8、§4 表 2–4：入，限文本适配路径；防止把相对自身的 21% 读作相对 AED，或把 CTC 帧假设当严格解耦。 |
| CS Cross #383，源自 math.OC | [2309.07879v1](https://arxiv.org/html/2309.07879v1) 及 [2018 前稿](https://dspace.mit.edu/entities/publication/896837e0-f4f8-4617-abf8-99857af967ff)：限 Theorem 1.1、§3 的递归调度与渐近条件数差额；不重报早稿的短程结论。 |
| CS New #105、stat.ML 第 11 条 Cross | [2309.07418v1](https://arxiv.org/html/2309.07418v1) §§9、13–14：条件式准入，只收给定层数据的带正则局部求解，不采用标题式通用提速。 |
| CS Cross #367、stat.ML 第 2 条 New | [2309.07663v1 PDF](https://arxiv.org/pdf/2309.07663v1) 引言、§5.3、图 1–3：保留候选，争议。确版权重与样本量轴不能混签；晚出的 v2 仅对照记号，不签阈值、不回填本窗、不入 Books。 |
| CS Cross #384、stat.ML 第 4 条 Cross，源自 stat.ME | [2309.07893v1](https://arxiv.org/html/2309.07893v1) §2 式 4–7、§3 表 1：入，限试验噪声调权；不能以一个代理改善换长期真实处理效应。 |

本组由此前独立作准入校准的会话执笔，准入回执不视为本次写入的独立复核。实际新增八条及证据交其他复核者；不复签此前正文，不改报告 §5/§6 或 Books。
