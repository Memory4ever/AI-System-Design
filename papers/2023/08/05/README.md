# Daily Research — 2023-08-05

**规范：** V3
**窗口：** 2023-08-04 ～ 2023-08-04
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-16T15:38:00+08:00

## 1. 结论

补回此前未纳入的 [Friday CS 原始公告](https://web.archive.org/web/20230804115253id_/https://arxiv.org/list/cs/new)，以另一回放和具名 v1 的登记验证本窗线索。[旧用 Thursday 榜](https://web.archive.org/web/20230804000321id_/https://arxiv.org/list/cs/new)与 Friday 榜分别有 409、414 条原始记录，不以表头或抓取时刻一刀切归日。按授权保留既有候选日期和证据，不用旧榜替代本窗主题筛选。

主表 11 个当窗家族，含四个补核的视觉/多模态项，以及 OpenFlamingo 与 Coherent Sampling 新披露的有界对照。七个旧榜候选的原日期和证据另留审计，不算本窗新增；CASSINI 的 Ch63 已通过的技术复核不撤销。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 RSS](https://openai.com/news/rss.xml)按北京日解析，[产品日志](https://help.openai.com/en/articles/6825453-chatgpt-release-notes)的 Aug 3 更新系分批上线 | 已检查 | 只限实际索引和产品日志，不据相邻产品项或日期不明的部署推断新研究 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)日期索引与 [Alignment](https://alignment.anthropic.com/)邻近项为 08-08 influence functions | 受阻 | 未恢复当期独立 Research 新闻与出版日档 |
| SRC-GOOGLE-AI | [Google Research 8 月第 2/2 页](https://research.google/blog/2023/08/?page=2)标 08-03、08-08、08-09；[DeepMind 新闻第 10 页](https://deepmind.google/blog/page/10/)邻近 RT-2、SynthID | 受阻 | 博客证据不替代 Google Research/DeepMind 同期论文目录 |
| SRC-META-AI | [官方出版第 25 页](https://ai.meta.com/results/?content_types%5B0%5D=publication&page=25)的 08-06/08-03 邻项夹住 08-04；[AudioCraft](https://about.fb.com/news/2023/08/audiocraft-generative-ai-for-music-and-audio/)为 08-02 | 受阻 | 现行出版切片未见本窗条目；缺独立 FAIR 历史日档 |
| SRC-QWEN | [初代 7B/Chat](https://github.com/QwenLM/Qwen#news-and-updates)指向 08-03；按确版查 08-04 demo 与文档两补丁；[#38](https://github.com/QwenLM/Qwen/pull/38)仅是评测说明修订，脚本已在前窗入主线 | 已检查 | 代码日期不等于公开推送；补丁不含新权重、架构或训练机制 |
| SRC-DEEPSEEK | [官方透明度页](https://deepseek.com/en/transparency/)与[作者制品时间顺序](https://huggingface.co/api/models?author=deepseek-ai&sort=createdAt&direction=1&limit=3)，当前最早可见 DeepSeek-Coder 为 10-23 UTC | 受阻 | 制品创建不是公开日，需同期可日期化研究发布 |
| SRC-MOONSHOT | [Kimi 官方开发者博客](https://platform.kimi.com/blog)现存末项 2024-05-29，[作者组织仓](https://github.com/MoonshotAI)核早期站点线索 | 受阻 | 没有能映射本窗的同期公开站点/项目原件 |
| SRC-TENCENT-HUNYUAN | 按历史任务授权保持暂停 | 受阻 | 未核，不计覆盖 |
| SRC-ZAI | [智谱研究目录](https://www.zhipuai.cn/zh/research)及 [ChatGLM2 作者发布史](https://github.com/zai-org/ChatGLM2-6B#更新信息)，邻项 CodeGeeX2 07-25、32K 07-31 | 受阻 | 未恢复同期 Research 目录或其他本窗具名发布 |
| SRC-BYTEDANCE-SEED | [官方目录接口](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&count=20&page_token=0&order_desc=true)的 2023 年论文 11 条、博客 0 条，不跨页 | 已检查 | 仅限现行目录，不外推云雀等未被回收的历史档案 |
| SRC-BAIDU-ERNIE | [文心平台日志](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj)的 08-02/08-08 邻项、现行[技术博客](https://ernie.baidu.com/blog/zh/)与历史仓窗口 | 受阻 | 平台日志无目标日，现博客不是当期档案，仓库日期查询限额；需当期技术公布或可公众验证的发布事件 |
| SRC-XIAOMI-MIMO | [小米官方披露第 3 页](https://ir.mi.com/static-files/ad8fe815-6b9f-4ee5-bd3c-5a83c1c76f9a#page=3)所列 MiMo 于 2025 年 4 月推出 | 不适用 | 本窗尚无该来源；不推广为小米历史研究结论 |
| SRC-MINIMAX | [当代目录](https://www.minimax.io/blog)与[官方披露](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/1231/2025123100025.pdf#page=212)只给历史产品边界 | 受阻 | 回顾材料不能证明逐日覆盖，缺本窗发布或作者原件 |
| SRC-ARXIV | [Friday CS 原公告](https://web.archive.org/web/20230804115253id_/https://arxiv.org/list/cs/new)：New #1–216、Cross #217–249、Replacement #250–414；两次 CS 回放字节相同。复算 CV 的 64 个 ID（49 主类、15 交叉标记），主类前 25 与[独立分类首屏](https://web.archive.org/web/20230804092638id_/https://arxiv.org/list/cs.CV/recent)同序 | 受阻 | 不声称恢复原分类续页或其它分类；[已定点处理的确版与独立复核](../_sources/daily-20230805/DISCOVERY.md#08-05-有界复算与确版处置)见 §5，不把宽榜当作全文队列 |
| SRC-LLAMA-CPP | 按需核到本窗 [`master-415e99f`](https://github.com/ggml-org/llama.cpp/releases/tag/master-415e99f) 与 [`master-5f631c2`](https://github.com/ggml-org/llama.cpp/releases/tag/master-5f631c2) 的发布时间、关联变更和当版测试范围 | 已检查 | 定点静态核验；未运行当版二进制 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [llama.cpp 会话状态与服务端修订](https://github.com/ggml-org/llama.cpp/releases/tag/master-415e99f) | 2023-08-04 | 保存路径脱离整份状态的复制缓冲；同日另一发布把锁释放交给流式响应的资源析构，并缓冲未完行；2 + 2 + 2 = 6 | 标准完成 | 仅报告：保存实现不推导 GPU 峰值；流式生命周期原则已有覆盖：`INFER-REQUEST-LIFECYCLE` [Ch42 Streaming 与完成](../../../../books/part-05-inference-system/42-what-happens-during-inference.md#streaming-与完成) |
| [Multimodal Neurons v1](https://arxiv.org/html/2308.01544v1) | 2023-08-04 | 投影最近词读口未恢复语义，但配同层消融能检验冻结语言模块对已对齐视觉输入的消费；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`WORLDVIEW-LLM-INTELLIGENCE` [Ch8 区分读出和受控干预](../../../../books/part-01-worldview/08-why-llms-show-intelligence.md#表示可读干预有效与原生计算是三种证据) |
| [Scaling Relationship on Learning Mathematical Reasoning v1](https://arxiv.org/html/2308.01825v1) | 2023-08-04 | 受限拒绝采样中区分正确路径数、不同路径数与不同题数，并对照较小教师的汇总；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-SFT` [Ch29 固定数据预算和最终产物](../../../../books/part-04-training-system/29-sft.md#教师选择先固定数据与最终产物)；不采普遍 scaling law |
| [MRQ v1](https://arxiv.org/pdf/2308.01867v1) | 2023-08-04 | 把目标硬件末端乘数限制引回权重再量化；同为 INT8 并不保证产物可移植；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`INFER-TENSORRT-LLM` [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md#量化前先诊断分布保持代数等价不等于保持量化结果)已有变换后重验和消费者约束，单个 MobileNetV2 未建立 LLM 新规则 |
| [WideDeep v1](https://arxiv.org/pdf/2308.01862v1) | 2023-08-04 | 区分评审角色、评审数和串行讨论轮数；加深并不单调提高与人评一致性；2 + 1 + 2 = 5 | 标准完成 | 仅报告：本设置的有界评审预算例证；`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#judge-agreement-不是单一数字)不把 agreement 当真值或公平 |
| [VisAlign v1](https://arxiv.org/pdf/2308.01525v1) | 2023-08-04 | 把人类标签分歧、答或弃的判准及错误费用分开；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#让-evalspec-的构念参照与信息通道逐步闭合) 不以标签分布距离取代实际决策效用 |
| [BEVControl v1](https://arxiv.org/html/2308.01661v1#S5) | 2023-08-04 | 同时给前景框与背景道路，比较共用与独立的条件嵌入；2 + 1 + 2 = 5 | 标准完成 | 仅报告：应用条件与对应测量特定，不能作通用三维或控制证据 |
| [Plain DETR v1](https://arxiv.org/html/2308.01904v1#S3) | 2023-08-04 | 用上一层预测框塑造全局空间读取，分别比较位置归纳偏置和主干预训练；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch23 的空间读取与消费者已分开，局部检测消融不建立通用裁剪或加速规则 |
| [All-Seeing v1](https://arxiv.org/html/2308.01907v1#S3.SS4) | 2023-08-04 | 分开区域伪标签清洗与固定分辨率下的人审适配，核区域消费者的边界；2 + 1 + 2 = 5 | 标准完成 | 仅报告：给定真实框的区域分类反例不改通用开放集定位合同 |
| [OpenFlamingo 特殊 token 对照 v1](https://arxiv.org/html/2308.01390v1#S5.SS1) | 2023-08-04 | 只收六月发布之外的边界 token 嵌入冻结对照；1 + 2 + 2 = 5 | 标准完成 | 仅报告：固定小模型的受限对照不改变 Ch12 的嵌入接口或证明大模型因果 |
| [Coherent Sampling v1](https://arxiv.org/pdf/2308.01850v1) | 2023-08-04 | 限当窗 v1 中相同过去条件模型的过渡采样对照，不重计仓库实现；2 + 1 + 2 = 5 | 标准完成 | 仅报告：Ch24 的多段连续性与语义正确分开，局部动画过渡不建立通用质量规则 |

## 4. 证据与知识整合

§3 的确版证据和 Books 处置已按 §6 独立复核；历史隔离段不作本窗证据。[来源停点](../_sources/daily-20230805/DISCOVERY.md#首批证据定位与排除样本)保留原榜序号、排除证据及修订队列。

### [llama.cpp 会话状态与服务端修订](https://github.com/ggml-org/llama.cpp/releases/tag/master-415e99f)

北京时间 20:09:29 的 [#2488 补丁](https://github.com/ggml-org/llama.cpp/commit/415e99fec27be5a2e4283f1937afd17eb33fbd66.patch)把 `llama_save_session_file` 从分配整份序列化状态缓冲改为内部序列化器和文件写入器，保留 `llama_copy_state_data` 缓冲 API；KV 的 K/V 分别仍物化临时向量，logits 的 `capacity-size` 零填充仍使用临时缓冲。不说明零拷贝、峰值下降幅度或兼容性回归通过。

北京时间 20:11:09 的 [#2391 补丁](https://github.com/ggml-org/llama.cpp/commit/5f631c26794b6371fcf2660e8d0c53494a5575f7.patch)是同家族第二个 release。C++ 把原作用域锁的释放责任交给 chunked response 的完成回调；定点查看配套 [`httplib.h`](https://github.com/ggml-org/llama.cpp/blob/5f631c26794b6371fcf2660e8d0c53494a5575f7/examples/server/httplib.h) 的 Response 资源释放路径。JS 将未见换行的末尾保留到下一个 chunk，使解析单位不再等同网络读取块；仍逐块调用 `TextDecoder.decode` 而未开启流式解码，不声称覆盖跨块 UTF-8、完整 SSE 规范或取消/断连行为。两项均为静态核验。保存路径不改 Ch54 的容量验收；Ch42 已覆盖生成、文本提交与资源完成分责。

### [Multimodal Neurons v1](https://arxiv.org/html/2308.01544v1)

Friday New #77。[§2–3](https://arxiv.org/html/2308.01544v1#S3)基于 LiMBeR：使用经配对图文训练的线性投影将 BEIT 图像块送入冻结 GPT-J 6B。表 2 中把投影结果取最近五个词的语义分数与随机向量无显著差别；这只否定这个离散读法，不否定连续输入含有语义。图 5 在 12 个 COCO 单物体类别上比较同层随机单元，图 6 对梯度选出的单元做消融也有同层随机对照，改变部分 caption token 概率。支持这条 caption 路径实际使用所测单元，不证明模型不靠图文训练即可理解图像、所选神经元唯一或概念在所有输入可定位。语义标签、词表投影与有训练的跨模态接口需分开。

### [Scaling Relationship on Learning Mathematical Reasoning v1](https://arxiv.org/html/2308.01825v1)

Friday New #188。[§3 表 1–2、图 4–5](https://arxiv.org/html/2308.01825v1#S3)对每道 GSM8K 训练题筛最终答案正确的生成轨迹，再按方程列表去同路径；正确答案不是所有中间步正确的证明。表 1 的 LLaMA 33B 单模型、每题生成 100 次有 88.7 条平均正确轨迹，却只有 2.78 条平均不同轨迹，单次正确率相对 SFT 从 54.6 到 54.5；小模型汇总能改善所测结果，但改变教师来源、轨迹数及 token/训练消费。表 4 区分采样和训练成本，预训练成本为引用/估算，不据此证明普遍计算缩放律或教师越小越好。

### [MRQ v1](https://arxiv.org/pdf/2308.01867v1)

Friday New #203。v1 PDF §2.1.2–2.1.3 式 (6)–(12)不是在产物上直接四舍五入原乘数：以受约束的二次幂乘数为目标，先把比例余量折回权重 scale，再从假量化前权重重新量化；偏置校正还依赖校准样本和浮点参照。§3 表 3 同一 MobileNetV2 的 ImageNet 验证原 QAT 为 70.64，强制二次幂分支直接变换为 11.00，加入折叠的组合从 64.90 到 70.00；不是普遍无损，也不是只有打包的整型工件就足够。未实跑设备或等质量吞吐，不迁移到 Transformer 的 INT 路径。

### [WideDeep v1](https://arxiv.org/pdf/2308.01862v1)

Friday New #201。v1 §§4、5.3 表 2–3、图 6：先分角色给评价，再看上一轮评价聚合；图 6 在相同评审数量上限比较方法，表 3 在给定深度和每层人数口径下消融角色。表 2 以每层 4 个评审为例，二层准确率 0.6500、三层 0.6300；但一层到二层不仅换了交互组织，还加入消费其他评分的上下文和调用，固定评审数不等于固定 token 或延迟。英文评审协议只支持该设置的一致性变化，不证明人口公平、普遍最优轮数或降本，中文人工流程的成本比较也不能搬到英文章节。

### [VisAlign v1](https://arxiv.org/pdf/2308.01525v1)

§§3–5、Tables 2–3 把必须作答、必须弃答和人评本身分散的三组分开。前两组各有受测指标偏好的方法；第三组用 Hellinger 距离评价人票与模型分布，并不说明已达到给定误判代价下的最优拒答。另做可靠性评价时使用人评阈值与按错误类型计费，二者并非同一量尺；没有一条方法可靠恢复全部 11 类分布。按 Ch66 继续分报参照、决策和成本，不扩为通用适用阈值。

### [BEVControl v1](https://arxiv.org/html/2308.01661v1#S5)

§3 与 §5 Tables 2–3 在同时提供前景框、道路条件时，比较共享和独立输入嵌入：前景 IoU 从 52.30 到 60.80，背景从 2.90 到 3.18。跨相机的邻视交互与透视对应另用 CLIP 相似代理，不能把这些数当三维几何或真实控制精度。部件和下游消费者都要另验；保留为模型条件接口的有界实例。

### [Plain DETR v1](https://arxiv.org/html/2308.01904v1#S3)

§3 保留全局读取，用预测框角点到像素的相对位置塑造注意力偏置而非丢弃搜索位置。Table 2 的同基线消融分别为 BoxRPB 37.2→46.1 AP、MIM 37.2→44.6，不能相加；附录 Table 9 该对照由 9.9 降到 9.5 fps，Table 6 的同骨干对照也有小目标反退。比较的是给定检测配置，未验证更广的视觉生成或端到端吞吐。

### [All-Seeing v1](https://arxiv.org/html/2308.01907v1#S3.SS4)

§§3.4–3.6、6.3–6.4：先用自动信号清洗区域标签，再把另外经人审的区域数据用作适配条件。Table 10 在该档 COCO 比较清洗为 61.8→67.8；Table 11 在两种分辨率内各比人审：224 下 67.8→70.2、896 下 76.7→80.0。不能把跨分辨率差异或不同表的 LVIS 基线拼为同一因果。区域分类使用真值框，不测是否找到对象，也不证明训练／评测近重已排除。

### [OpenFlamingo 特殊 token 对照 v1](https://arxiv.org/html/2308.01390v1#S5.SS1)

Friday New #16。[六月发布](https://laion.ai/blog/open-flamingo-v2/)已有模型、权重和主要评测，不再重计；v1 §5.1 Table 5 在 OPT-125M、同类 20M 交错训练样本上，比较新增两个边界 token 向量可训练与随机初始化后冻结。零样本 VQAv2 为 17.6／5.5，COCO CIDEr 为 46.5／41.9。能冻结主干不表示新增接口向量可不训；对照也不能解释 4B 模型的全部落差或推广到所有预训练协议。仅保本次新增实验。

### [Coherent Sampling v1](https://arxiv.org/pdf/2308.01850v1)

Friday New #196。§4.4 的机制及[§§5.4–5.5](https://arxiv.org/pdf/2308.01850v1#page=7)中的同一 PCMDM 过去条件去噪器中，原顺序、补绘与组合过渡的距离分别为 0.119／0.090／0.014，另一骨干接相同办法得 0.009，不能把最好值归给 PCMDM。Table 3 增加过渡窗不是总获益，过渡距离不是整段任务语义或完整采样成本。08-03 仓库已公开，但不能证明初次已交付 v1 中这组比较；只采 08-04 的确版实验，不重报历史片段补绘机制或全球首发。

## 5. 缺口与下一步

- **已处理的确版与覆盖：** [本轮具名记录](../_sources/daily-20230805/DISCOVERY.md#08-05-有界复算与确版处置)已复算 CV 的 `49 + 15 = 64`，并同分类首屏逐项校对前 25；两个 CS 回放只算字节相同的重复取样。Friday #404 LISA v1/v2 四个表体相同，239 对已见 v1 正文，不入池。#173 保留表 2 数值差与印刷波动冲突为抽核负例，不采统一下降幅度。旧榜 MEMIT 和相邻日已处置修订不重列。
- **非作者收口：** [CV v1 分流](../_sources/daily-20230805/DISCOVERY.md#cv-精确-v1-分流)中的 #64、#128、#213、#216 已通过独立准入和关键证据核对并写入 §3–4。#116/#151/#211/#173/#404 的独立抽查维持排除。实际落盘、旧批与两项最后增量均已收口，见 §6。
- **不计入本窗的历史候选：** XSTest 及[另六篇旧榜](../_sources/daily-20230805/DISCOVERY.md#前窗候选原记录)的原行日期 `2023-08-04` 已保留，各自 arXiv 公告发生在北京 08-03，不送至另一份日报、不重跑相邻日。
- **早稿判断：** #16 和 #196 已分别采用当窗新披露的确版对照。旧 Thursday #77 [Compositional Questions](https://arxiv.org/pdf/2308.00946v1)的 4 月摘要与 7 月代码树均不证公众可读全文；只在取得附件公开权限时间或同内容同期全文时重开。#196 旧 OpenReview 内容同样只在可绑定正文的窗前公开证据恢复时重开，不抹去本窗已确认的实验事件。
- **其余证据复核：** CASSINI 的 Ch63 POST 复用，不重做。已只读对回 Ch8／Ch29／Ch42 的已有覆盖和 llama.cpp 两个固定 release；锁释放责任及未完行交接是静态证据，不认证运行时取消、断连、跨块编码或零拷贝。独立复核按 §4 确版、条件和反例完成，未复现实验。
- **本窗终态保留项：** 只在取到 §2 相应机构同期目录/具名发布、余分类同日原件或同等级的可校验证据后重开相应切片。CV 若需核原页排序则仍需同日续页；本次集合重建不依赖续页，也不推断其它分类无遗漏。暂停的混元另需明确授权，不访问。上述未恢复原件、历史疑点及已隔离候选不用于本窗正面证据、不进入本窗 Books，也不支持无遗漏断言。

## 6. 复核

复核者：Archimedes（11 项确版和来源；非日报作者），复用 Avicenna 的四项视觉证据与抽检回执

结论：通过

复核按实际两份公告和定点来源收口：旧榜 7 项移出本窗正表且原日期、证据原样保留，CASSINI 技术 POST 不算本窗整合。11 项包括旧有效 5 个家族、四个 CV 补核及两个确版增量。核到 llama.cpp 零填充的所属对象、Coherent Sampling 的实证段和 Qwen #38 文档边界；已按无异议部分与三项窄修条件落实，未宣称原分栏或历史目录无遗漏。

Avicenna 独立回对四个 CV 确版的关键对照与 Books 处置，复查代表排除 #116/#151、UniSim #211、LISA #404 与 #173 的表内差。独立核到 XSTest 早期登记和公开事件均在本窗外；未改变原候选记录日期。

机器检查：V3 格式一致性与 42 项窗口测试通过；不构成语义复核。
