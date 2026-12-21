# Daily Research — 2023-11-01

**规范：** V3
**窗口：** 2023-10-31 ～ 2023-10-31
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-19T17:42:00+08:00

## 1. 结论

共 65 个候选家族，保留原 54 项及日期，新补 11 项确版证据。长卷积可以训练后拟合为低阶递推，但小幅滤波器误差不能代替任务回归；已整合至 Ch22 并通过写后复核。ViT 的新版批量／分辨率对照和旧档的投机解码对照说明，改变算量不等于改变实际工作点。训练与监控的新增证据同样要求分账：训练时没用某类标签，不等于选择过程没用；加一层独立文本处理，也不能只报防御分而不验任务质量和串行费用。Ch56 的 MOSEL 写后回执继续有效。按 §6 验收；§5 的外档缺件不用于正面证据、不进入 Books，也不支持无遗漏断言。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [同期 Research 载荷](https://web.archive.org/web/20231031010146id_/https://openai.com/research/_payload.js)实读首页 20 条，明示 9 页/166 条；[官方 RSS](https://openai.com/news/rss.xml)实读 1,457 项，近邻 10-26 和 11-06。两者可见项无 BJT 10-31，[证据及分页停点](../_sources/daily-20231101/DISCOVERY.md#openai-历史研究载荷恢复) | 受阻 | 页 2 三种精确入口未取到同期原件；需其余分页载荷或具名带日技术正文，不把首页或 RSS 当全部历史研究 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research) 与 [News 日期切片](https://www.anthropic.com/news?subjects=alignment)；10-30～11-01 日期、LLM/训练和研究政策主题补检，旧 index/news exact CDX 200 空 | 受阻 | 缺目标日的同期研究目录或具名正文 |
| SRC-GOOGLE-AI | [Research 十月 Blog](https://research.google/blog/2023/10/) 实看月末日期卡；旧 /pubs exact CDX 200 空；[DeepMind 10-31 具名原文](https://deepmind.google/blog/a-glimpse-of-the-next-generation-of-alphafold/)是项目暂缓范围，排除 | 受阻 | Blog 不代 Publications/DeepMind 历史研究完整目录 |
| SRC-META-AI | [Research](https://ai.meta.com/research/) 与[日期相邻的官方条目](https://ai.meta.com/global_search/?page=10)；同期原路径 exact CDX 空、主题日期补检 | 受阻 | 当前搜索和已见条目不能恢复目标日发布目录 |
| SRC-QWEN | [杭州 10-31 发布官方稿](https://www.alibabagroup.com/en-US/document-1656794610027986944)确认通义 2.0 开放方式；未披露可据以改变机制判断的技术细节。旧 Blog/发布日期检索及 Qwen 主支切片，公开权重 [仓内日志](https://github.com/QwenLM/Qwen#news-and-updates)另列 10-17 与 11-30 | 受阻 | 发布公告不代确版技术报告、比较条件或同期完整档 |
| SRC-DEEPSEEK | Coder/LLM 主支当窗提交查询为空；[33B Base 载荷历史](https://huggingface.co/deepseek-ai/deepseek-coder-33b-base/commits/main)夹至 10-28 和 11-01；官网 exact CDX 空 | 受阻 | 需要 10-31 有确版载荷的公开原件；仓创建、提交不是公开 |
| SRC-MOONSHOT | [Kimi Blog](https://platform.kimi.com/blog)实际目录止于 2024-05；官方回顾将 API 公测定位 2024-01；早期技术域按窗口/主题回查且 exact CDX 空 | 受阻 | 缺同期可定日的长文本、模型或 Agent 原始发布 |
| SRC-TENCENT-HUNYUAN | 保持此前暂停，本次未查询 | 受阻 | 只在用户解除后定点恢复 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)同期 exact CDX 空；ChatGLM3 当窗主支 6 条，定点复核 [#93](https://github.com/zai-org/ChatGLM3/pull/93) 原提案与普通[文档/清理](../_sources/daily-20231101/DISCOVERY.md#机构定点追加)；CogVLM 当窗默认支查询为空 | 受阻 | 已复核项目切片，不代 Research 同期目录 |
| SRC-BYTEDANCE-SEED | [2023 论文接口](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&count=20&page_token=0&order_desc=true) US 实返 11/12；以 `count=1` 按返回 token 至末页，空槽只在 token 0，可见日期夹至 10-20/11-18。见[独立分页复核](../_sources/daily-20231101/CALIBRATION.md#2-每日与实际触发的边界) | 受阻 | 缺空槽实体的题名、日期和原件；没有可继续的分页，不把未返回记为零 |
| SRC-BAIDU-ERNIE | [现技术博客](https://ernie.baidu.com/blog/zh/) 可读、exact CDX 空；默认支当窗查空；[作者公布 ERNIE 4.0](https://www.prnewswire.com/news-releases/baidu-launches-ernie-4-0-foundation-model-leading-a-new-wave-of-ai-native-applications-301958681.html)为 10-17，[千帆卡](https://qianfan.cloud.baidu.com/qianfandev/model/77)标预置 11-21 | 受阻 | 发布及入库均与目标日不同，不能证明 10-31 的同期技术目录无遗漏 |
| SRC-XIAOMI-MIMO | [小米官方中报 p.11](https://ir.mi.com/static-files/29a59068-f19f-4199-9114-4450211c9461#page=11)记 MiMo 首个开源推理模型于 2025-04 推出 | 不适用 | 仅指注册的 MiMo 来源，不推断 2023 小米其他研究 |
| SRC-MINIMAX | [中文博客](https://www.minimaxi.com/blog)迁移后 200，历史 exact CDX 重试 200 空；已定点补查来源域名＋日期和模型主题 | 受阻 | 缺同期正文或可枚举历史档，不作无发布断言 |
| SRC-ARXIV | 同期[早档](https://web.archive.org/web/20231031040902id_/https://arxiv.org/list/cs/new)及[晚档](https://web.archive.org/web/20231031155123id_/https://arxiv.org/list/cs/new)两份完整，New/Cross/Replace 683/78/633。本轮早档重新实取且哈希一致；复用[四类议题查漏](../_sources/daily-20231101/CALIBRATION.md#四个原主题覆盖到哪里还可做什么)并[续核具名项](../_sources/daily-20231101/EVIDENCE.md#第二组确版审阅与代表排除) | 受阻 | 同期榜可读；§5 的具名稿仍须早稿同核心范围／可见性才能归属该增量。已检查约定主题切片，不声称全类全量审阅 |
| SRC-OPENREVIEW | 因本窗早稿去重触发，逐一核 [BARFI、FTP、Tropical、MTS3](../_sources/daily-20231101/EVIDENCE.md#12-12-定点证据续办)、本轮新增的具名会稿线索及[窗前差额](../_sources/daily-20231101/EVIDENCE.md#早稿差额与定点重开)；区分 `odate` 和录用字段，不扫描整个会议。 | 受阻 | 缺具名历史 PDF、公开版本的对照或日期绑定；现版／录用字段不能补齐，按 §5 重开 |
| 表外：[阿里云云栖／PAI 公告](https://www.alibabacloud.com/en/press-room/alibaba-cloud-launches-tongyi-qianwen-2?_p_lc=1) | 10-31 公告确有产品可用性事实；[PAI 原厂版本日志](https://www.alibabacloud.com/help/en/pai/product-overview/feature-release-notes)定位近邻 10-27 / 11-20 | 已检查 | 未取得当窗机制或等条件评价，不由产品开通触发遍历整场会议；遇确版技术文档再核具体增量 |
| 表外：[Redwood Research 作者帖](https://www.alignmentforum.org/posts/9Fdd9N7Escg3tcymb/preventing-language-models-from-hiding-their-reasoning) | 只查 #106 的同题发布；原页面 `postedAt=2023-10-31T14:34:04.633Z`，链接同一 arXiv 家族 | 已检查 | 不重复计作者帖，不扫描论坛，也不采用规避细节 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Speculative Decoding × Batching v1](https://arxiv.org/html/2310.18813v1) | 2023-10-31 | 动态 batch 决定验证并行的余量；离线按批大小建成本表，在线调草稿长度；2 + 2 + 3 = 7 | 深入完成 | 已有覆盖：`INFER-SPECULATIVE-DECODING` [Ch48 的真实成本与有效工作点](../../../../books/part-05-inference-system/48-speculative-decoding.md#从-accepted-progress-到真实成本)已绑定语义流量、请求形状、批与代价；不移植早期批长阈值 |
| [Atom v1](https://arxiv.org/pdf/2310.19102v1) | 2023-10-31 | activation 量化让低比特 GEMM 真正接手计算，KV 位宽另改变容量与占用；2 + 2 + 3 = 7 | 深入完成 | 已有覆盖：`INFER-TENSORRT-LLM` [Ch49 的分组缩放](../../../../books/part-05-inference-system/49-tensorrt-llm.md#格式字段与分组缩放必须有共同消费者)与[量化分布诊断](../../../../books/part-05-inference-system/49-tensorrt-llm.md#量化前先诊断分布保持代数等价不等于保持量化结果)分别约束 group、混精通道与真实 kernel；不移植早期数值配方 |
| [LITE v1](https://arxiv.org/pdf/2310.18581v1) | 2023-10-31 | 中层监督可读出下一 token，但跳过深层不产生该层的未来 K/V；2 + 2 + 3 = 7 | 深入完成 | 已有覆盖：`INFER-KV-CACHE` [Ch45 的执行深度与未来状态](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#改变执行深度也必须补齐未来可读状态)明确缺少 K/V 与状态补全合同；该研究未补缓存实现 |
| [LoRAShear v1](https://arxiv.org/html/2310.18356v1#S3) | 2023-10-31 | 依赖成组裁剪与低秩阶段内恢复组成可缩形模型，不等于把普通 adapter merge 后部署；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch30/49，特定恢复配方、基线差异及缺运行验证，不由此写通用选择规则 |
| [PRCA v1](https://arxiv.org/html/2310.18347v1) | 2023-10-31 | 把可训练决策放在检索器与冻结生成器之间；2 + 2 + 2 = 6 | 标准完成 | 仅报告：训练重写器的局部收益不能代来源保真、端到端质量或部署预算 |
| [Pushdown Layers v1](https://arxiv.org/html/2310.19089v1) | 2023-10-31 | 将递归深度接入 key 打分，不把句法结构当作普通静态位置；2 + 2 + 3 = 7 | 深入完成 | 仅报告：受限句法目标与 silver parse 未给通用模型的压缩、精确回读或性能结论 |
| [Skywork v1](https://arxiv.org/html/2310.19341v1) | 2023-10-31 | 配比、训练曝光与通用能力回归需要同时记录；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：TRAIN-PRETRAINING [Ch28](../../../../books/part-04-training-system/28-pretraining.md#mid-training能力生产链中的独立阶段) |
| [Demonstration Replay / RdSca v1](https://arxiv.org/html/2310.19572v1) | 2023-10-31 | 改变示例可见性，而不是只替换示例或放开全部双向边；2 + 2 + 2 = 6 | 标准完成 | 仅报告：早期特定 mask/示例拼接的消融，没有匹配全成本和服务回归 |
| [What'sUp v1](https://arxiv.org/html/2310.19785v1) | 2023-10-31 | 固定对象只改关系，分开单例、成对和成组正确；2 + 2 + 2 = 6 | 标准完成 | 仅报告：专用短场景评价的反例，不能单独给开放视觉任务或模型代际下结论 |
| [ChatGLM3 #93 公开提案](https://github.com/zai-org/ChatGLM3/pull/93) | 2023-10-31 | token 长度的内部拒绝不等于入口错误合同；2 + 2 + 1 = 5 | 深入完成 | 仅报告：局部实现正确性；未验证 API 行为，不对应一版已发布服务 |
| [Language Models Meet World Models v3](https://arxiv.org/html/2305.10626v3) | 2023-10-31 | 重要修订 v2→v3 增加人工可行性判断及通用回归切片；不重复评分 | 深入完成 | 仅报告：人工可行性不等执行成功，且通用任务有反退 |
| [MQuAKE v2](https://arxiv.org/html/2305.14795v2) | 2023-10-31 | 重要修订 v1→v2 增加时间事实的批量编辑反证；不重复评分 | 深入完成 | 仅报告：候选数与结果受该问答、编辑方案及解码协议限制 |
| [Fine-Grained Human Feedback v2](https://arxiv.org/html/2306.01693v2) | 2023-10-31 | 重要修订 v1→v2 增加整体生成质量的人评，不替换原信息完整度；不重复评分 | 深入完成 | 仅报告：新的主观评价切片并不证明分段奖励的普遍益处 |
| [PaRO v2](https://arxiv.org/html/2310.06003v2) | 2023-10-31 | 重要修订 v1→v2 增加分层 collective 对照并改变实验人口；不重复评分 | 深入完成 | 已有覆盖：TRAIN-ZERO [Ch39](../../../../books/part-04-training-system/39-zero.md)，本次只补可追溯的算术与口径 |
| [ControlLLM v2](https://arxiv.org/pdf/2310.17796v2) | 2023-10-31 | 重要修订 v1→v2 更正工具计划评价表、留下段落冲突；不重复评分 | 深入完成 | 仅报告：不改变工具协议接口或执行判断 |
| [PEQA v2](https://arxiv.org/html/2305.14152v2) | 2023-10-31 | 重要修订 v1→v2 新增 LLaMA 2 三个规模的低比特适配回归，原组粒度表非新增；不重复评分 | 深入完成 | 仅报告：新验证人口内的恢复不一致，不建立新量化通则 |
| [WikiChat v2](https://arxiv.org/html/2305.14292v2) | 2023-10-31 | 重要修订 v1→v2 增加多阶段蒸馏，把训练目标、检索机制和运行成本分开；不重复评分 | 深入完成 | 仅报告：早期特定流水线的训练和服务配方，比较还改变执行后端与阶段数 |
| [DaSLaM v1](https://arxiv.org/html/2310.18338v1) | 2023-10-31 | 用冻结求解器的结果训练外部分解器；2 + 2 + 2 = 6 | 标准完成 | 仅报告：任务反馈和额外调用改变整体预算 |
| [Harvest Video v1](https://arxiv.org/html/2310.19554v1) | 2023-10-31 | 训练丢弃视频 patch 的显存收益与微调后的评价不同时成立；2 + 2 + 2 = 6 | 标准完成 | 仅报告：只证受限训练配置，不能外推在线服务 |
| [LLMaAA v1](https://arxiv.org/html/2310.19596v1) | 2023-10-31 | 伪标预算固定后比较选例方式，单列干净集重权及用途复用；2 + 2 + 2 = 6 | 标准完成 | 仅报告：任务标注配方，不定义统一数据回归协议 |
| [Decision Stacks v2](https://arxiv.org/html/2306.06253v2) | 2023-10-31 | 重要修订 v1→v2：新增遮挡位置和有限模型的条件顺序对照；不重复评分 | 深入完成 | 仅报告：局部离线模拟及两种工作负载，不确立通用因果顺序 |
| [Personalised Distillation v1](https://arxiv.org/html/2310.18628v1) | 2023-10-31 | 随学生错误调整选例与教师指导，而非只扩大固定答案库；2 + 2 + 2 = 6 | 标准完成 | 仅报告：训练和评估人口有限，局部回归或样本量优势不代全链成本 |
| [VideoCrafter1 v1](https://arxiv.org/html/2310.19512v1) | 2023-10-31 | 本窗技术稿公开特定 T2V 版本评价，生成一致性与文本对齐分别验；2 + 2 + 2 = 6 | 标准完成 | 仅报告：不重计旧制品、已有双路机制或将版本总差异当消融 |
| [Text Encoders v2](https://arxiv.org/pdf/2305.14897v2) | 2023-10-31 | 重要修订 v1→v2：新增同实例比较文本重建与整体匹配；不重复评分 | 深入完成 | 仅报告：特定探针和任务的条件比例，不能确定因果来源 |
| [SPAE v3](https://arxiv.org/pdf/2306.17842v3) | 2023-10-31 | 重要修订 v2→v3：新增 few-shot Real-Fast-VQA，示例数与效果非单调；不重复评分 | 深入完成 | 仅报告：对照不单独隔离 codec，不重收冻结语言模型的机制 |
| [DEPS v2](https://arxiv.org/pdf/2302.01560v2) | 2023-10-31 | 重要修订 v1→v2：新增模拟任务显示部分场景未从额外描述与解释获益；不重复评分 | 深入完成 | 仅报告：特定模拟控制器的边界，不用于判断真实环境的自主执行 |
| [ICAT v1](https://arxiv.org/html/2310.18371v1#S5.T2) | 2023-10-31 | 复用其他任务已有的人标分解示例，在固定模型和数量下检验选择规则；2 + 2 + 2 = 6 | 标准完成 | 仅报告：特定任务的所得，无普遍跨编码器距离或训练外泛化保证 |
| [LLMSTEP v1](https://arxiv.org/html/2310.18457v1#S4) | 2023-10-31 | 当窗技术论文增加证明搜索与建议服务的定量切片；2 + 2 + 2 = 6 | 标准完成 | 仅报告：不重计八月公开工具；不同搜索与执行端不构成等预算结论 |
| [Complexity Matters v2](https://arxiv.org/pdf/2307.08283v2#page=17) | 2023-10-31 | 重要修订 v1→v2：将潜变量和生成器容量的关系限定到明确假设；不重复评分 | 深入完成 | 仅报告：没有新实测，不能把理想容量条件升级为可训练性或工程加速 |
| [SiDA v1](https://arxiv.org/html/2310.18859v1#S4) | 2023-10-31 | 直接消费近似路由表以提前换入专家，选中率与最终任务退化分开计；2 + 2 + 3 = 7 | 深入完成 | 已有覆盖：`MODEL-MOE` [Ch21 可缓存历史与改变路由的分界](../../../../books/part-02-model/21-moe.md#router-选择-expertplacement-决定这次选择能否低成本执行)；保留旧表的反证，不新增现代架构性能主张 |
| [MOSEL v1](https://arxiv.org/html/2310.18481v1#S7) | 2023-10-31 | 允许任务在已评估的输入模态方案间选择，用质量下限与排队时间约束消费计划；2 + 2 + 3 = 7 | 深入完成 | 整合：`INFER-SCHEDULING` [Ch56 的多模态调度](../../../../books/part-05-inference-system/56-inference-scheduling.md#迭代生成与流式会话需要显式-progress-state)补「明确授权的输入变更与仅调整顺序不同」，[写后独立复核通过](../_sources/daily-20231101/CALIBRATION.md#96-moselch56-写后独立复核) |
| [SparseByteNN v1](https://arxiv.org/html/2310.19509v1#S4) | 2023-10-31 | ARM 稀疏格式必须由实际向量计算和访存形状消费，FLOPs 不代端侧速度；2 + 2 + 2 = 6 | 标准完成 | 仅报告：同一移动 CNN 和手机的条件性证据，不移植到 LLM kernel |
| [InstructMining v2](https://arxiv.org/html/2307.06290v2#S4.T3) | 2023-10-31 | 重要修订 v1→v2：新增样本量搜索与固定大小参照；不重复评分 | 深入完成 | 仅报告：同切片选参后复测不代独立留出，未配平 token 与总预算 |
| [SimSCOOD v2](https://arxiv.org/html/2210.04802v2#S4) | 2023-10-31 | 重要修订 v1→v2：加入 FT/LoRA 与新底座，按各自全量训练条件归一 OOD；不重复评分 | 深入完成 | 仅报告：相对保留率不等绝对表现或代码执行正确 |
| [KARD v2](https://arxiv.org/html/2305.18395v2#S6.T7) | 2023-10-31 | 重要修订 v1→v2：加入 RAG 与理由蒸馏对照，核检索训练和生成边界；不重复评分 | 深入完成 | 仅报告：组合改动不单独证明 reranker 的效果，无生产检索或领域结论 |
| [Nested Diffusion v3](https://arxiv.org/pdf/2305.19066v3#page=13) | 2023-10-31 | 重要修订 v2→v3：加入预览相对同次最终图的距离；不重复评分 | 深入完成 | 仅报告：与最终图接近独立于预览质量、墙钟和可恢复性 |
| [AllTogether v1](https://arxiv.org/html/2310.18331v1#S5.SS2) | 2023-10-31 | 分开历史动作与当前观察范围的离线影响；2 + 2 + 2 = 6 | 标准完成 | 仅报告：预筛页面候选上的准确率不等于实际导航成功 |
| [LMEA v1](https://arxiv.org/html/2310.19046v1#S4) | 2023-10-31 | 将模型候选提案与确定的可行性和目标打分分开，比较不同实例约束；2 + 2 + 2 = 6 | 标准完成 | 仅报告：固定代数不代表同费用，传统任务算法仍可能更好 |
| [ROME v1](https://arxiv.org/pdf/2310.19301v1#page=7) | 2023-10-31 | 在同批合成图上分别测物体识别与抗先验的属性/关系读取；2 + 2 + 2 = 6 | 标准完成 | 仅报告：不归因某视觉部件或外推真实环境 |
| [MM-Vid v1](https://arxiv.org/html/2310.19773v1#S6.SS4.SSS3) | 2023-10-31 | 本窗技术稿将视频文字中间产物的描述清晰度与时间同步分开人评；2 + 2 + 2 = 6 | 标准完成 | 仅报告：既有流程不重收，极小内部切片不证人机等价与实时性 |
| [DAVT v1](https://arxiv.org/html/2310.19384v1#S4) | 2023-10-31 | 历史拟合和下一批评估分开，为随时监看仍可校准的检测给出条件；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限正常漂移评价，不用于任意相关流、生产阈值或攻击 |
| [The Quantization Model of Neural Scaling v2](https://arxiv.org/html/2303.13506v2#A4) | 2023-10-31 | 重要修订：增加 TinyStories-33M 的低损失样本梯度聚类切片；不重复评分 | 深入完成 | 仅报告：第二个模型的描述性结果，不证明真实离散技能或 scaling 因果。 |
| [BARFI v1](https://arxiv.org/html/2310.19007v1#S3) | 2023-10-31 | 终点潜势满足望远镜消去时，样本梯度期望不变并不保证方差下降；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`TRAIN-PPO` Ch32 相关的经典 RL 估计反例，不视作 LLM 偏好或 PPO 实测 |
| [Multi Time Scale World Models v1](https://arxiv.org/html/2310.18534v1#S6) | 2023-10-31 | 让慢任务条件跨多个细步更新，快速状态仍按当前动作推进；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch25 的条件预测反例，非闭环收益或校准保证 |
| [Lottery-DDPM v1](https://arxiv.org/html/2310.18823v1#S4) | 2023-10-31 | 按深度分配静态非结构稀疏率；训练、生成质量和真实速度必须分账；2 + 1 + 2 = 5 | 标准完成 | 仅报告：Ch24 的指定 DDPM 拓扑稀疏—质量曲线 |
| [Fast Trainable Projection v1](https://arxiv.org/html/2310.19182v1#S4.T1) | 2023-10-31 | 让当前批梯度兼任上一轮投影限制的更新，避免为学习限制另跑专用批次；2 + 1 + 2 = 5 | 标准完成 | 仅报告：Ch29 的域内/外视觉迁移与估计成本，不是 LLM 结果 |
| [Tropical Adapter Pruning v1](https://arxiv.org/html/2310.19232v1#S3.T1) | 2023-10-31 | 相同保留率下，基于 ReLU 结构的离线掩码有时胜过纯幅值，随保留率会反转；2 + 1 + 2 = 5 | 标准完成 | 仅报告：Ch30 的有限 adapter 剪枝，不等 LoRA rank 或真实速度 |
| [BeaverTails v2](https://arxiv.org/html/2307.04657v2#A4) | 2023-10-31 | 重要修订：用同批问答增比两种审核 API，分开误标和漏标；不重复评分 | 深入完成 | 仅报告：Ch66 的有界防御评估，旧 API 切片不作当前部署保证 |
| [Scan and Snap v4](https://arxiv.org/html/2305.16380v4#A3) | 2023-10-31 | 重要修订：更正证明里的 softmax 分母，L2 归一化应作用于汇总后的向量；不重复评分 | 深入完成 | 仅报告：Ch14 的确版公式校正，未改定理范围或提供新实验 |
| [Linear Separation of SSL Representations v1](https://arxiv.org/pdf/2310.19041v1#page=15) | 2023-10-31 | 当增强保留类别相关坐标，邻接由原始距离变为增强条件邻接，可缓解仅观测点时的混合；2 + 1 + 2 = 5 | 标准完成 | 仅报告：Ch5，限定流形与增强生成假设，不支持给真实训练设置数值判据 |
| [Learning Gaussian Multi-index Models v1](https://arxiv.org/html/2310.19793v1#S4.SS3) | 2023-10-31 | 联合学习读出与冻结已知读出在受限构造中具有不同优化几何，后者存在局部停困；2 + 1 + 2 = 5 | 标准完成 | 仅报告：Ch5 的高斯总体动力学反例，不能移作有限样本训练或迁移策略 |
| [MindLLM v2](https://arxiv.org/html/2310.15777v2#S4.T3) | 2023-10-31 | 重要修订：纠正双语 3B 预训练表的 warmup 与峰值 LR，直接影响配方复核；不重复评分 | 深入完成 | 仅报告：版本纠错，不是独立重跑、LR 消融或建议复用此配方。 |
| [Exposing Attention Glitches with Flip-Flop Language Modeling v2](https://arxiv.org/html/2306.00946v2#A2.F12) | 2023-10-31 | 重要修订：增加注意力温度、词表和错误依赖距离对照；不重复评分 | 深入完成 | 仅报告：合成任务的局部错误边界，不外推到实际长文任务。 |
| [Punica: Multi-Tenant LoRA Serving v1](https://arxiv.org/html/2310.18547v1) | 2023-10-31 | 让多个 adapter 共享基座 batch，同时保留 rank 和 adapter 复用率对低秩算子成本的影响；2 + 2 + 3 = 7 | 深入完成 | 已有覆盖：`INFER-CONTINUOUS-BATCHING` [Ch46](../../../../books/part-05-inference-system/46-continuous-batching.md#只读权重也可能有合批限制)已区分共享 batch 和每行权重消费，不迁移旧后端倍率。 |
| [Preventing Language Models From Hiding Their Reasoning v1](https://arxiv.org/html/2310.18512v1#S5.SS2) | 2023-10-31 | 对独立文本处理分别验防御指标、任务得分和额外调用成本，不以改写后可读代替保真；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch67 的独立观测与告警权限不变；历史切片不是现网质量或安全保证 |
| [Laughing Hyena Distillery v1](https://arxiv.org/html/2310.18780v1#S3) | 2023-10-31 | 已训练长卷积的滤波器可单独拟合低阶递推，不要求重训整网，也不保证低阶无损；2 + 2 + 3 = 7 | 深入完成 | 整合：`MODEL-LONG-CONTEXT` [Ch22 的 SSM](../../../../books/part-02-model/22-long-context.md#ssm把累加器推广为有动态的状态)区分精确执行改写与训练后近似替换，写后独立通过 |
| [DeDiER v1](https://arxiv.org/pdf/2310.18590v1#page=7) | 2023-10-31 | 学生浅层的置信错误用于动态加权蒸馏，分列平均与最差组表现；2 + 1 + 2 = 5 | 标准完成 | 仅报告：Ch29 的有标签选择与组别验证约束不变，非生成模型或普遍公平结论 |
| [Device-Edge Cooperative Fine-Tuning v1](https://arxiv.org/pdf/2310.18602v1#page=10) | 2023-10-31 | 每步传提示表示改变链路与端侧负载，信道改善后瓶颈可转为本地计算；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch36 的训练对象与通信分账不变，模拟信道不能认证真实端到端或隐私 |
| [TLM v1](https://arxiv.org/html/2310.18738v1#S4.SS1) | 2023-10-31 | 以 token 为单位按组修改可见性，区别逐边和整 head dropout；2 + 1 + 2 = 5 | 标准完成 | 仅报告：Ch14 的微调正则化对照，非运行时稀疏化 |
| [World Model Based Sim2Real Transfer v1](https://arxiv.org/pdf/2310.18847v1#page=6) | 2023-10-31 | 将相机域适配放在 BEV 表示，另验时间状态对遮挡人口的收益和反退；2 + 1 + 2 = 5 | 标准完成 | 仅报告：Ch25/26 边界，表内为观测重建与分类，不是闭环成功率 |
| [Ever Evolving Evaluator v1](https://arxiv.org/pdf/2310.18893v1#page=5) | 2023-10-31 | 让指标选择蒸馏更新和扩容时机，但留出误差仍可反向；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch29 的选择预算及独立任务验收不变，单试验不授统计保证 |
| [MILL v1](https://arxiv.org/pdf/2310.19056v1#page=7) | 2023-10-31 | 查询扩展前交叉筛生成文本与语料反馈，收益随排序指标和候选数变化；2 + 1 + 2 = 5 | 标准完成 | 仅报告：Ch76，检索排名差额不等事实验证或下游回答收益 |
| [One-for-All KD v1](https://arxiv.org/html/2310.19444v1#S4.SS3) | 2023-10-31 | 中间监督通过共同类别空间交付，避免硬对齐异构隐藏表示；2 + 1 + 2 = 5 | 标准完成 | 仅报告：Ch29 的视觉分类约束，未验证语言任务或跨 tokenizer 设计 |
| [Aurora v3](https://arxiv.org/html/2305.08381v3#S4.T4) | 2023-10-31 | 重要修订：加原底座及 LoRA 的跨数据集零样本检索对照，旧消融不重收；不重复评分 | 深入完成 | 仅报告：Ch30，不将训练参数量与不同表的时间拼成同预算效率结论 |
| [ShiftAddViT v3](https://arxiv.org/html/2306.06446v3#A6) | 2023-10-31 | 重要修订：补批大小与分辨率的交叉点，同设备上线性 Attention 可更慢；不重复评分 | 深入完成 | 仅报告：Ch49 的运行工作点反例，不迁移视觉／设备倍率 |

## 4. 证据与知识整合

[本窗原榜、v1 与实现提案日期的非作者校准](../_sources/daily-20231101/CALIBRATION.md)分别记录首批、第二批和 #93 的局部回执；不代以下全部证据、Books 决定或整日报签收。

### [Speculative Decoding × Batching v1](https://arxiv.org/html/2310.18813v1)

§§3–4 的 draft 与 target 成本函数叠上实测，按 batch 大小预先搜索长度，只 profile 部分档位，未知档保守取邻档较短者。§5.1–5.2 用 RTX 3090、CUDA 11.8、PyTorch 2.0.1、OPT-6.7B/125M 和 1,000 条 prompt，每条固定生成 128 token；图 4 对无投机在 batch 1 与 32 两点为 2.73×/1.31×，测完成整组的时间（含 tokenizer）。§5.3 是 Gamma 合成到达，服务器按积压成批并有 16 条上限，量均值含排队，一条件只生成一条轨迹并给各方案复用；CV=2 的 0.1s/0.6s 两档最佳固定草稿从 2 换成 4。相较最好的固定方案，原文报 CV=5 时额外平均 1.07×，不可套用对无投机的平均 2.3×。重新 profile、draft、验证及队列费用仍在；没有现代调度器的生产尾部验收，长历史 KV 主导时也不能沿用同方向。Ch48 的现有覆盖足够。

### [Atom v1](https://arxiv.org/pdf/2310.19102v1)

§4 区分静态权重、动态 per-token/group activation、较高精度异常通道以及 KV 的低比特存储；通道重排和组内 scale 要由吃低比特数据的实装 kernel 承接。Llama-7B WikiText2 的 Table 4 中 FP16 PPL 5.68；朴素 W4A4 为 2315.52；保留 128 个 FP16 异常通道降至 11.34，再把异常通道换 INT8 为 11.39，group 128 为 6.22，clipping/GPTQ 后 6.04，另量化 KV 到 INT4 回升至 6.16。该顺序消融不分离所有交互；Table 2 的 Llama-7B 常识任务平均从 64.10 变 61.50，不采小于 1.6% 当所有模型结论。§5.3 用 24 GB RTX 4090 与 CUDA 12.1；从 ShareGPT 取 prompt/decode 长度分布，batch 8–256、每档请求量为其 20 倍，按 FCFS 持续补入。Fig.11 实测曲线与显存不足时重用部分 KV 压测访问路径的估计分开，倍率属于同显存下允许不同 batch 的配置，不是相同 batch 的等价内核速度，也不代表 p95、质量不退或所有量化后端。Ch49 已分别解释组内 scale 及其 CUDA 消费成本、敏感通道重排及高精度支路、动态 activation 校准、KV 位宽与增大可容纳 batch 的代价。此处不增加同一取舍的第二份定义，也不把 128 通道、INT8 或 4-bit KV 写成默认组合。

### [LITE v1](https://arxiv.org/pdf/2310.18581v1)

§§2–4 给中间六个选定层与最后一层等权训练损失；训练是 4×A100、LLaMA-2 7B、Alpaca 全参五轮，不是无训练的读取。置信读取命中时 token 直接退出，不经 target 校验；§3.2 明示实验关闭 KV cache，跳过层的 K/V 无法给下一 token 变深时读取。§5.5/T2 在四套受测指令基准与 Claude 代理评审下，对照末层生成的平均 37.86% 是 FLOPs，不是硬件吞吐；激进阈值另有约 49.92% FLOPs 和质量约 5.34% 退化的工作点。Ch45 已有“提前退出不可破未来可读状态”约束，不能用该论文担保补状态路径或 SLO。

### [LoRAShear v1](https://arxiv.org/html/2310.18356v1#S3)

§3.1–3.5 先按共享结构依赖分组，再在低秩适配中约束渐进裁剪与被保留变量，落成缩形模型后分别重采预训练/指令恢复数据，给退化较重的切片更多机会；不能解释成单神经元装一条知识。表 1 的 LLaMA v1 七项平均，20% 裁剪时只用 SFT 恢复 60.63、再加预训练/指令恢复 62.22；同表两行未剪基线却为 68.59 和 63.25，不能把 1% 保证同时给这两支。50% 裁剪时完整恢复为 51.63，质量随裁剪强度非免费；训练数据/预算非全面配平，作者报单 A100 数日量级，不作为推理/峰值显存实测。未复现实际部署。

### [PRCA v1](https://arxiv.org/html/2310.18347v1)

§§3–4 先用监督准备中间重写器，再用最终答复与参照的 ROUGE-L 重叠信号训练。检索器与生成器均不更新，梯度只归重写策略。§4.3/Table 3 与 §5.1 用三套数据、5 个 retriever 和 5 个 generator 配成同模型的有无重写对照；表指标是 GPT-4 参照标准答案所判的正确率，不是训练奖励。作者统计 75 配置中 71 项改善，但 SQuAD 上 BM25/T5 和 SentenceBert/T5 分别退 0.03、0.06。适配后仍须检查重写有没有改掉原证据、对请求能否获益，并计额外重写、训练期下游调用和 API 漂移。Ch76 已分开候选、派生内容与答案验收；本次不足替代这套边界或新增生产规则。

### [Pushdown Layers v1](https://arxiv.org/html/2310.19089v1)

§3/Eq. 5–6、Alg. 1 同时预测下一 token 和句法附着；历史位置的栈深度按当前读位置的已建结构更新，以深度表示修改 key 打分，不是给输入拼上树标记，也不硬删历史。训练能用预计算 silver parse，生成须维护状态且可能积累附着错误。§4.1/Table 1 的受限任务中，语法深度外推 40.6→68.3，Dyck 长度 300 为 14.1→42.9；既不是精确递归，也不是任意长文成功。§4.2/Table 2 的 Pushdown 与 Transformer Grammar 82.3/82.5 差异不显著，不跨 tokenizer 直接比 PPL。仅作 Ch14 内容路由与结构先验的实现例，无通用收益或大规模可执行证据。

### [Skywork v1](https://arxiv.org/html/2310.19341v1)

[作者发布记录](https://github.com/SkyworkAI/Skywork#news-and-updates)把 10-30 制品和 10-31 技术报告分别列出，本窗只收报告。§3.6.2 给 130B 继续预训练：STEM 份额从 10% 增至 40%，总体约 20%；§5.1/Table 7 则是从 0.5T checkpoint 再训 1B 域内 tokens 的单独对照。后一处 CEVAL 28.3→50.8、GSM8K 6.9→40.7，英、中留出 web loss 同时从 1.86→2.09、2.08→2.21。不能用 1B 个例替 130B 配方的等预算比较；词表、全局 batch 与切分也不能从最终结果独立归因。Ch28 已要求同时回归域内、通用、曝露及数据污染，不重复写入。

### [Demonstration Replay / RdSca v1](https://arxiv.org/html/2310.19572v1)

§§3–4 让较早示范访问被重放到前面的后续示范，同时用滑窗限制直接重复访问、保留起始标记；这与只改示例排序或者放开全部双向边不同。Table 2 的 LLaMA-65B 对照普通 59.83、简单重复 60.18、RdSca 64.96、去 SOS 32.20；双向两支 45.15/44.32。Table 1 MMLU 总均分改善但 STEM 51.84→51.57；不是所有任务同向。重放、额外位置、特殊 mask 和 tokenizer 共同付费，未验 TTFT、缓存复用、线上质量或内部因果；不固化为 Ch14/74 的通用示范可见性规则。

### [What'sUp v1](https://arxiv.org/html/2310.19785v1)

§2.1–2.4 与附录 Table 3 分开单个样本解对、配对都解对、整组都解对；固定对象而切换关系的组是检验空间表达而非只认物体。§4.3/Table 2 的 ViT-B/32 增加 COCO/GQA 关系监督后，两个对应任务 47.4→63.9、46.9→59.5，What'sUp 却 31.0→26.7。原始自然图和受控图不具有相同分布；一次受控视觉评价不能判所有更大或更新模型。Ch66 应继续用实际部署任务及条件对照，不采用本早期基准的分数当通用阈值。

### [ChatGLM3 #93 公开提案](https://github.com/zai-org/ChatGLM3/pull/93)

PR 公开为 BJT 10-31 20:26:56，合入为 11-01 10:07:30。确版 diff 在输入移到模型设备后、生成前比较 input IDs 数量与 `model.config.seq_length`，等于或超过均拒绝；静态边界检查按上限 8 验 7/8/9，仅拒绝后两档。无活动异常时裸 `raise` 触发 `RuntimeError`，不等于返回已定义的 HTTP/SDK 错误，也不预留生成 token，无法证明更低负载、SLO 或服务质量。该提案说明局部生成边界与 Ch42 接入合同不同；未启动模型或复现生产行为。

### [Language Models Meet World Models v3](https://arxiv.org/html/2305.10626v3)

[v2](https://arxiv.org/html/2305.10626v2) 已有文本环境内微调规划的主要方法。v3 新增 App A.7 随机抽 150 任务、3 人各审 50 的人工可完成性切片，GPT-J base/微调为 24.0%/62.4%，不是同题重复标注、标注者一致率或实际执行成功。新 App A.8/Table 9 的 BoolQ 45.20→66.00 与 AX-b 57.50→54.00 同时出现。只作独立验计划可行性、环境效果和旧能力的有限补证，不当作因果世界模型的证明。

### [MQuAKE v2](https://arxiv.org/html/2305.14795v2)

[v1](https://arxiv.org/html/2305.14795v1) §4.3/Table 4 已有 temporal 单实例对照，但原批量实验只含 MQuAKE-cf。v2 §4.4/Fig. 2(b)、§5/Table 5 增加 temporal 批量 1/100/500/1868 的测试。GPT-J CoT 的同表 MEND 在 1→1868 时由 38.2 降到 4.6，外置记忆 MeLLo 由 85.9 降到 30.7。模型冻结和记忆可外部控制不等于更大规模仍无退步；比较不是前后版不同测试人口的纵向增益，也未验延迟或在线权限。

### [Fine-Grained Human Feedback v2](https://arxiv.org/html/2306.01693v2)

同 [v1](https://arxiv.org/html/2306.01693v1) 的 §4.4/Table 2 相比，新版额外给对 Preference RLHF 的整体生成质量胜/平/负 30.5/45.0/24.5；原有信息完整度 19.5/71.0/9.5 不变。一个是读者主观总体判断，另一个更聚焦信息内容；不能把分母与目标合并成一个胜率，不能从中识别分段奖励的纯因果贡献或通用语言能力改善。

### [PaRO v2](https://arxiv.org/html/2310.06003v2)

[v1](https://arxiv.org/html/2310.06003v1) 已有部分冗余与分组、HO-Ring 及两档模型训练。v2 §4.1–4.4 增 H-Ring 口径，并把 2 DGX/100 GB 的旧比较换成 16 DGX/1 GB：Ring/H-Ring/HO-Ring 288/183/162 ms 对应 HO 比 Ring 少 43.75%，约 36.5% 实为 H 对 Ring，HO 比 H 少约 11.48%。前后关于网卡支持 SHARP 的描述也有变化，不能当实际启用状态。训练 Fig. 6 的 7B 某档接近 MiCS、65B 部分配置 OOM，非微基准，须保 A100 80 GB、C4、长度 512 及 micro-batch/积累。Ch39 已把分片域和同步域分开，本报告不移植倍率或更换章节条件。

### [ControlLLM v2](https://arxiv.org/pdf/2310.17796v2)

[v1](https://arxiv.org/pdf/2310.17796v1) 与 v2 §4.2 都排除了工具和参数均对、但工具本身无法做成的情况，不能称新版新加此规则。两版 Table 5 的 Adaptive All 0.94→0.93，Beam CR/HR 1.00/0.00→0.99/0.01，Beam All 仍 0.88；v2 §4.3.2 部分文字仍沿用 0.94，未见更正原因。仅记录局部良性评价修数，不能由此推出实际完成效果、授权或执行安全。

### [PEQA v2](https://arxiv.org/html/2305.14152v2)

[v1](https://arxiv.org/html/2305.14152v1) 已有冻结整数码训练 scale、初代 LLaMA 适配及分组粒度；不是本窗新机制。v2 §4.3/Table 7 给 LLaMA 2 的 5-shot MMLU，full precision / 4-bit RTN / 4-bit PEQA 的 7B 为 45.9/43.2/48.1，13B 为 55.7/53.2/55.3，70B 为 69.1/67.0/67.5。相对 RTN 的提升从 4.9 到 0.5 个百分点，70B 尚未恢复至全精度；RTN 的 g256 属表注明确的 LLaMA 2 条件，不套给原 g64 对照。受限于 Alpaca 指令适配与该测量，不从模型载荷大小推峰值显存、低比特内核速度或所有能力恢复。

### [WikiChat v2](https://arxiv.org/html/2305.14292v2)

[v1](https://arxiv.org/html/2305.14292v1) 已有少样本七阶段、检索及核验；v2 §4/§6 新增阶段级蒸馏，以同一个 LLaMA-7B 多任务学习七个教师输入输出合同，移除运行时 few-shot 提示、合并最后两阶段，但不删除检索与查证。模拟对话的人工逐事实判断在 Table 1 为学生 91.1%、WikiChat GPT-4 教师 97.3%，不借真实用户对照替学生做验收。Table 2 单条事实耗时 7.4→2.3 秒，单轮 26.6→7.6 秒，分别约 3.2 和 3.5 倍，都是平均值，不含教师采集与微调，不是尾延迟；外部 Azure API 与本地 A100/TGI、阶段合并与 FlashAttention 同时变化，不能把全部差额归蒸馏，也不能当成单次前向解决整轮。

### [DaSLaM v1](https://arxiv.org/html/2310.18338v1)

§3–4 用原问题及 solver 反馈训练 13B 分解器，并不改 solver 权重。§5 表 2 固定 LLaMA-33B solver，AQuA 的 CoT、无反馈分解和完整方案为 20.0、22.5、26.8；表 3 用的是另一个 GPT-3.5 solver，和 GPT-4 互有胜负。分解训练和多次生成均付费，无等 token 或报价的总成本对照；不把少调一个模型写成调度或质量保证。同族旧仓已含代码，本窗只收 v1 的机制和比较，早稿复核见[回执](../_sources/daily-20231101/CALIBRATION.md#追加校准daslamharvest-videollmaaadecision-stacks)。

### [Harvest Video v1](https://arxiv.org/html/2310.19554v1)

§3 与 §4.5 表 6–7：图像 CLIP 初始化、训练期视频 patch dropping 和文本掩蔽分别改变初始化、视频计算量和语言监督。表 6 单 GPU、每 GPU batch 128，丢弃比例 .7→.9 时训练显存 37.3→16.2 GB，微调后 MSRVTT retrieval R@1 为 48.0→47.4；表 7 的 VQA 对照不是这组检索结果。默认训练用 8 A100、50k 步，另一模型训练时间不能代本组反事实。掩蔽与初始化也是变量，不直接把任何数字移植到推理或另一视频长度范围。

### [LLMaAA v1](https://arxiv.org/html/2310.19596v1)

§3、§5.1 和表 1：select→label→reweight 选的是真实未标注输入，不是先生成新输入；500 个伪标是 50 加九轮各 50。同为 100 人标+500 伪标时，可用随机选择和低置信选择测试选例；仅 100 人标的基线不能当等样本比较。人标集还同时用于教师示范与重权，不能当独立回归集；图 4 在 CoNLL03 的重权增量较弱。教师调用、样本标注和阶段性训练都是成本。10-18 的旧仓只含题名与定位，不当同机制早稿。

### [Decision Stacks v2](https://arxiv.org/html/2306.06253v2)

[v1](https://arxiv.org/html/2306.06253v1) 已有状态、奖励与动作分解。v2 附录 C 表 7 增加 Hopper-medium-expert-v2 的部分观测对照：遮两个位置维时 DS 为 38.9±6.2，低于 DT 的 40.4±3.2；遮两个速度维时 DS 为 81.1±6.9，TT 为 76.7±7.9。该表的误差为 15 种子的标准误，点估计不证显著。附录 E 表 9 的条件顺序对照来自另一工作负载 halfcheetah-medium-replay-v2，不能借上述分母。链式分解形式允许换序，不等于有限模型训练后表现等价；没有通用顺序或真实控制保证。

### [Personalised Distillation v1](https://arxiv.org/html/2310.18628v1)

§3 从学生未通过的普通代码任务选择训练人口，并调整教师给出的示范与反馈。表 4 的 CodeGen-mono 16B、同 2.8k 样本、HumanEval 单步，PERsD/InpD 的 pass@1 是 37.74/36.68；MBPP 的 47.68 对 10k StanD 的 48.90 不是等人口反事实。表 7 的另一 6B 实验混入 InpD 后 MBPP 45.47→43.84，不写成“更多指令必然更好”。表 5 的相似度只是重叠代理，移除题目会换评估人口；部分数据报价不计完整训练、推理反馈与验证，不能当端到端费用。

### [VideoCrafter1 v1](https://arxiv.org/html/2310.19512v1)

表 1 只采用本窗论文明确的 T2V 跨版本比较：23.08→23.10 的文本对齐 51.29→66.76、时间一致性 56.36→60.36，后者仍低于另一系统报告的 69.71。改变的不止一个模块，不拿它评价 I2V 双路 attention；§3.2 的两路投影及分别归一在 [DynamiCrafter v1](https://arxiv.org/html/2310.12190v1) 亦已公开。生成约两秒是视频长度，不是等待或吞吐。窗前作者仓已有权重与样例，同稿时钟与限定归属见[独立原件](../_sources/daily-20231101/CALIBRATION.md#第三批独立校准优先五项)。

### [Text Encoders v2](https://arxiv.org/pdf/2305.14897v2)

对 [v1](https://arxiv.org/pdf/2305.14897v1)，v2 §§4.4–4.5 首次用已训文本重建探针直接读同一个 ControlledImCaps 实例。在 CLIP ViT-L/14 中，只要任一字幕被作者判重建错，Image/Text Score 为零的比例是 96%/83%；两者均重建对仍为 59%/47%。这是同题条件比例，不是探针判对就能完成两路配对，不证明重建正确是严格必要条件，也不排除视觉侧或探针误差。原题型层面的表 4 不重复计入。

### [SPAE v3](https://arxiv.org/pdf/2306.17842v3)

[v2](https://arxiv.org/pdf/2306.17842v2) 已有 codec 与冻结的语言主体。v3 §4.2 的表 3 新增 Real-Fast-VQA；inner shots 为 1/3/5 时，Frozen 7.8/10.1/10.5，SPAE-PaLM 14.3/15.9/15.1，后两档反映增加示例未必同向。基线同时更换输入表示、模型、训练与提示条件，不是一个固定 LLM 的 codec 消融，不用它替跨任务或同预算验证。

### [DEPS v2](https://arxiv.org/pdf/2302.01560v2)

[v1 表 3](https://arxiv.org/pdf/2302.01560v1#page=7) 已有不同重规划轮数；v2 表 4 有局部修数及预算说明，原因未披露，不算新跑或新机制。真正新增的附录 A/表 8 是另一组模拟对照：同 CLIPort 控制器，五个已见任务上 GPT Planner 和 DEP 报相同 80.0% 总均值。DEP 与完整 DEPS 的职责有区别，不把不同系统的其它任务或控制器拼成统一性能结论；这一局部反例只表明额外描述与解释并非每个环境都获益，并不证安全或真机执行。

### [ICAT v1](https://arxiv.org/html/2310.18371v1#S5.T2)

§3–§5 用源任务现成的分解与理由，按 token embedding 拟合的表示比较选择上下文示范。表 2 固定 GPT-3.5-turbo 与自动选取的 6 例，WQA 的 random/kNN/FTD 得到 cover-EM 29.41/30.69/36.00，SvAmp 的 kNN/MMR/FTD exact match 同为 80.70。表中显著性标记对应 Few-shot-CoT，不代替上述成对检验。估计协方差、准备示例和推理上下文都付费，同例数非同 token，且高斯分布对仿射变换封闭不意味着任意跨编码器距离或排序保持。只留可核对实验，不将方法推广到没有来源标注的未知域。

### [LLMSTEP v1](https://arxiv.org/html/2310.18457v1#S4)

[作者 8 月公开的 widget/server](https://leanprover-community.github.io/archive/stream/219941-Machine-Learning-for-Theorem-Proving/topic/llmstep.html) 已能提出 Lean 步骤。此处只收当窗 v1 的定量部分。表 1 的无检索 `mathlib4-test`、10 分钟上限下，Pythia 2.8B 的 `1×32`/`2×32` 为 47.6%/50.1%，ReProver `1×64` 为 48.6%；两次搜索与一次宽搜索并不相同。表 2 只有 17 例，度量服务返回建议的平均时间，比较还换运行端/模型/后端，不是整条证明的等条件延迟。候选生成、搜索和 Lean 验证要分别计量；提出步骤不等于通过验证。

### [Complexity Matters v2](https://arxiv.org/pdf/2307.08283v2#page=17)

[v1 §3.1](https://arxiv.org/html/2307.08283v1#S3.SS1) 已定义生成器族诱导的距离；v2 附录 A.3/Assumption A.2 把容量推论限于嵌套生成器类里，最优距离随容量变化连续、单调且目标误差可达到的设定。在参考预算下还需真有更严格的距离改善。嵌套最多直接给距离不增，不能推出连续性、任意误差阈值的容量优势或优化能找到该解。原表不变，例子和扩散启发不算新实验或墙钟证据。

### [SiDA v1](https://arxiv.org/html/2310.18859v1#S4)

§3.1/Fig.5 的离线预测器在独立线程为每批生成逐 token、逐层的专家和混合权重表，既用于换入/逐出，也直接供前向消费，原 router 不再参与。表没准备好时推理仍可能等待；预测器训练与执行、Host 驻留和搬运都要计费。§4 多数测量用 A100 80 GB 和 Xeon。表 3 的 Switch-base-128 在 SST2 准确率 93.57→87.04，MultiRC F1 59.95→55.49；保真比 92.56%～93.02%，与表注概述冲突，不采用「不到 1%」为一般结论。表 4 的 top-3 命中不等原 top-1 路由一致、实际执行 k 或最终质量；显存/时延的 batch=1 不代吞吐设置。只支持早期 Switch 和作者所测分布，不移植到 decoder-only 多节点。Ch21 已把历史画像供预取与改变既定 route 函数分开，无需为这组反证另建章节规则。

### [MOSEL v1](https://arxiv.org/html/2310.18481v1#S7)

§§4–6 离线按模型、模态组合、batch 建验证集准确率与耗时表；在线根据队列中 job 的期限，必要时缩减前序 job 的模态，以更快、仍估计过其质量下限的方案减少等待。不同模态确实改变模型输入，估计质量不是单次正确率。§7.1/Fig.5–6 在单 A100 80 GB 上，五个微调模型各自预载；按社交访问时序形状重放，流量放缩、质量下限随机，不是生产质量或同驻多服务。低负载吞吐接近；优化策略相对激进策略可出现更多违约并保较高均值，不能用其中一个均值代另一结果。§7.3 决策耗时 12～80 ms，只有有排队工作时才可能与执行重叠；§7.4 高估耗时时会过早丢弃 job，需保留完整请求分母。非冷启动、跨租户、个案质量或硬 SLO 的实证。

### [SparseByteNN v1](https://arxiv.org/html/2310.19509v1#S4)

§§3.2–3.4 联合设计 `1×1` 通道连接成块、`3×3` depthwise 组内模式、重排和 ARM NEON 实现；任意剪去同样权重不等于同样内存访问或矩阵块。表 3 的 MobileNet-v1 权重剪枝由 568 到 339 MFLOPs，所列时延仍 32.22 ms。表 4 另对 Qualcomm 855 上的 MNN（比较时关掉 SparseByteNN 的稀疏 depthwise 加速）；dense MNN/SparseByteNN 为 33.29/32.22 ms，30% 稀疏为 32.55/25.29 ms，50% 为 20.23/19.68 ms。跨框架相对差异不随稀疏率单调增长，不把 T3 的各项质量与 T4 匹配成统一口径。重训、重排及权重格式、索引、硬件支持都付费；无 GPU/LLM 实测或通用稀疏加速保证。

### [InstructMining v2](https://arxiv.org/html/2307.06290v2#S4.T3)

v1 已用代理特征评分并复训；v2 把保留样本数纳入优化。同 LLaMA-2-7B 的 OpenOrca 结果，2,532 条、1,000 条和 20,000 条是 .699/.711/.730 的 MT-Bench loss；另一个指标的前两档 .973/.958 反序。2,532 是在该 MT-Bench 切片内搜索的结果，20,000 是固定参照而非搜索候选。费用应计完整搜索和重训，这里不能证跨任务最佳规模。

### [SimSCOOD v2](https://arxiv.org/html/2210.04802v2#S4)

长度、语法、语义外推以及相关数据可见性研究已有。新版的 CodeT5 text-to-code 全数据 FT/LoRA token-level exact match 为 22.15/21.65，长度外推的 0/24.99% 各除以对应非 OOD 基准。不能当作绝对两百分点或语义正确，Code Llama 没有对应 FT 列也不能补成反事实。

### [KARD v2](https://arxiv.org/html/2305.18395v2#S6.T7)

StrategyQA 的同 T5 Base 下，知识增强微调/RAG 加理由蒸馏/完整 KARD 为 52.11/54.24/56.57。相比旧稿新增的是受限参照，不是检索或理由蒸馏首发。RAG 支路用原问题检索并联合训练检索与生成部分，比较改变多个部件，要计训练和推理中的检索，还需另验来源保真。

### [Nested Diffusion v3](https://arxiv.org/pdf/2305.19066v3#page=13)

新附录 B 的图 11 用 LPIPS 等四类度量，把中间图与**同一次生成**的末态相比较。旧 ImageNet 的 200 NFE 预算下 FID 面积/终态均未变，因而不复计为新结论。自终态接近不是同提示匹配、视觉质量或用户偏好，也不是计时和中断恢复实测。

### [AllTogether v1](https://arxiv.org/html/2310.18331v1#S5.SS2)

固定 GPT-4 及离线 Mind2Web 候选，7/3/0 步历史的总体准确率为 64.73/39.46/40.42，7 步档的正例召回只有 33.33。局部 HTML 3/10/25/40 档的总体准确率为 73.90/66.92/54.80/42.34，最大长度截断另报 64.73。总体对不同类别加权、观察窗口也改变元素覆盖；不认证实时网页操作、时延或一般窗口阈值。

### [LMEA v1](https://arxiv.org/html/2310.19046v1#S4)

群体 16、最多 250 代、每切片五实例；rue-15 相对最优差 (%) 0.06 对 OPRO 5.23，rue-25 则为 18.72，传统 nearest insertion 仅 1.41。受约束的候选仍由确定评分器比较；相同最大代数不配平调用数、token 或墙钟。

### [ROME v1](https://arxiv.org/pdf/2310.19301v1#page=7)

在 1,563 张合成图上，是否识别全部物体与是否按图回答成对属性/关系是不同指标，不以识别成功的子集为第二个分母。表 3 的 LLaVA 得 98.34/0.13，InstructBLIP 为 94.75/63.72；输出格式和评价也有区别，不从图像生成过程归因某个组件。更早项目仓只明确制品预告，不重收流程题名。

### [MM-Vid v1](https://arxiv.org/html/2310.19773v1#S6.SS4.SSS3)

先前项目树已有流程，不算论文首创。v1 §6.4.3 五名正常视力评价者对生成/人工音频描述给清晰准确性 7.83±1.24/8.90±0.74，时间同步 8.53±0.58/8.59±0.95。是不同主观维度的描述结果，不支持人机等价、其它人口的体验或端到端延迟。

### [DAVT v1](https://arxiv.org/html/2310.19384v1#S4)

原假设下非负过程受限于批次条件校准；拒绝阈值控制一类错误，不是接受原假设或在固定样本下必检。Blob 的 batch 90 比较中 swap+projection 与 E-C2ST 表现最好，swap 单用在独立样本下弱；对内相关改变功效，条件独立的另一组依赖已知 Model-X。仍计训练、表示计算和批等待，不移植为任意日志流的监控承诺。

### [The Quantization Model of Neural Scaling v2](https://arxiv.org/html/2303.13506v2#A4)

这里的 quantization 假设把预测计算视作离散单位，不是减少权重位宽。[v1 附录 D](https://arxiv.org/html/2303.13506v1#A4)已有已知稀疏奇偶子任务的反例：设定频率斜率 −1.4，聚类估计接近 −1.1；v2 附录 E 重新编号后仍是同一结果。实际增量是 v2 附录 D：TinyStories-33M 只取交叉熵低于 1 bit 的 10,000 个预测，谱聚类预设 400 簇，图 14 只展示其中四簇。说明此方法也能在第二个模型中给出可描述的梯度簇，但不是随机样本总体、技能个数的估计或可辨识的因果分解；不把筛样、梯度求取和聚类成本当作免费解释。

### [MindLLM v2](https://arxiv.org/html/2310.15777v2#S4.T3)

[v1 §4.2/Table 3](https://arxiv.org/html/2310.15777v1#S4.T3)的 3B 双语混合行写 `2k` 步 warmup、峰值 `4e-4`，同页正文却写 `16k` 和最终降至峰值的 10%。v2 表改为 `16k`、`3e-4`，与沿用的 `3e-5` 终值、80,000 步配置相符；两版同列 `3072` 是 batch size，并非 sequence length，token 数均为 `500B`。配置文字变动不是可验证的两条训练轨迹，也不能用旁边的课程或双语对照把分数收益归给 warmup。

### [Exposing Attention Glitches with Flip-Flop Language Modeling v2](https://arxiv.org/html/2306.00946v2#A2.F12)

[v1](https://arxiv.org/html/2306.00946v1)已有任务定义、非零错误和若干锐化对照，不重复采纳。v2 在 R7 后的图 12 新对比 attention 内部温度（不是输出 sampling）及扩大合成寄存器数据词表，所试组合仍有分布外错误；右图是在另一个指定基线的错误样本上统计读写依赖距离，不与左图合成同一消融。图 13 多数点是主图的分类展示，不能凭图号视为新独立运行。保持这组受限反例，不从试过的调参推出任何结构必然失败或生产回归阈值。

### [Punica: Multi-Tenant LoRA Serving v1](https://arxiv.org/html/2310.18547v1)

v1 §§4–5 用片段索引令同一 batch 的不同请求分别读取各自的低秩参数，基座可以 batched projection，不需要把同一 adapter 的矩阵复制到每条输入行。§7.1 的 Fig.9 在单 A100 80 GB、batch 64、全不同 adapter 下，rank 8/16/32/64 的 LoRA 算子约 72/75/89/118 μs；有权重复用的曲线随 batch 增长较缓，不给一个覆盖所有 rank 的窄绝对范围。算子由两次 SGMV 调用构成，不是 TTFT 或全模型耗时。§7.2 的 Llama-2 7B/13B 同机比较另固定 rank 16、FCFS batch 上限 32、1,000 个按 ShareGPT 长度分布合成的请求，adapter 权重是随机的。当所有请求用同一 adapter，旧 vLLM 只跑基座的分支反而更快；老对手在不同 adapter 时不能合并，且换权重成本未计，不能用这一优势推断对现代多 adapter 后端的 SLO。Ch46 与 Ch50 已把调度资格、每行执行和缓存身份分开，不重写。Duke 的 10-27 记录链接同一 arXiv v1、无独立早期正文；[日级归属回执](../_sources/daily-20231101/CALIBRATION.md#121-punicaduke-日期)只支持 10-31 的公告，不把提交或仓内代码时钟当作首公开。

### [BARFI v1](https://arxiv.org/html/2310.19007v1#S3)

确版 §§2–3、Property 1 与 Appendix A：用同一折扣且终点势为零时，回报中的潜势项望远镜消去，只留下一个不依赖当前动作的状态基线。因此对论文的 `γ`-dropped 估计器，更新期望不变；这不等于它对原折扣目标无偏。单步反例表明方差可以变大，不表示必然变大。§§4、6 的模拟对照比较简单相加、潜势扩展和以原任务收益选辅助信号的双层方案；Table 1 的对照允许动作相关，不在上述状态潜势命题适用范围内，也不检验方差。控制环境支持有限结果，不是 PPO 调参、语言模型偏好或真实用户对齐证据。[确版日期与单项独立复核](../_sources/daily-20231101/REVIEW_20261212_BARFI.md)。

### [Multi Time Scale World Models v1](https://arxiv.org/html/2310.18534v1#S6)

§§3、6.3–6.6 将细步动作及快状态更新和慢任务条件分开。Table 1 按任务各自视距计概率预测，Medium Maze 上同为多时间尺度的 Transformer 反而更好，去除动作摘要与只训练一步可分开测；记忆表示消融同时改了协方差结构，不能只归因于记忆。改变离散间隔并非越慢越好，不推控制收益。在 [11-22](../22/README.md)另处理 v2 仿射观测推导，v1 不作公式依据。 [原件与本批日期依据](../_sources/daily-20231101/EVIDENCE.md#12-12-定点证据续办)。

### [Lottery-DDPM v1](https://arxiv.org/html/2310.18823v1#S4)

v1 Alg.1、Fig.2 和 Appendix A 针对指定 U-Net 的三图像集做迭代回绕、分层非结构掩码与 FID 对照。旧代码已有静态幅值裁剪和 FID 路径，固定代码用共有百分位，与论文按深度分配不同；未见本版整组曲线或等总预算的深度策略隔离对照。多轮搜索付费，不以理论算量认证实际稀疏算子、端到端延迟或按去噪步切换子网。 [原件与本批日期依据](../_sources/daily-20231101/EVIDENCE.md#12-12-定点证据续办)。

### [Fast Trainable Projection v1](https://arxiv.org/html/2310.19182v1#S4.T1)

§3.2 与 §4.1.1/Table 1 比较 TPGM、普通微调与梯度重用；在指定 DomainNet/MoCo-v3 对照中 FTP 每步用时低于 TPGM，域外均值上升但域内不同时改善，普通微调还更快。TPGM 沿用其报告值，FTP 仍用验证集调学习率；不推出总训练更省或语言模型普遍规律。 [原件与本批日期依据](../_sources/daily-20231101/EVIDENCE.md#12-12-定点证据续办)。

### [Tropical Adapter Pruning v1](https://arxiv.org/html/2310.19232v1#S3.T1)

§§3–4 用冻结 RoBERTa-base 的 ReLU adapter，比同最终保留率、无下游迭代重训的纯幅值和几何掩码交集。Table 1 的 TREC 低保留档和更宽档顺序反转；Combined 要开发集择优，离线求解也有成本，不授予跨激活函数或真实稀疏 kernel 收益。 [原件与本批日期依据](../_sources/daily-20231101/EVIDENCE.md#12-12-定点证据续办)。

### [BeaverTails v2](https://arxiv.org/html/2307.04657v2#A4)

v1 §4.1 已有四模型比较，Appendix C.2 已列人工、论文审核模型和 GPT-4 三评审；v2 §4.1 把三评审放进主文，不能整组重收。Appendix E 在 §4.1 的同批样本（140 个提示、四模型每模型 140 对）上增加两种通用审核 API，仍有过标与漏标。这里是条件选样及对照的一致性，不是现行产品的独立全量误报率。v2 §3.1 多报告扩展样本，但作者数据仓已有较早制品线索，不视为当窗首发。Ch66 的评估边界不变，不采用有害语料、样例或复现信息。[原件与本批日期依据](../_sources/daily-20231101/EVIDENCE.md#12-12-定点证据续办)。

### [Scan and Snap v4](https://arxiv.org/html/2305.16380v4#A3)

v4 Appendix C Eq. (15) 把配分项里的 L2 归一化移到经输入表示汇总后的向量。§3 将 `LN` 定义为 `x / ||x||₂`，不是减均值的标准 LayerNorm。正项和 Eq. (16) 本来就按汇总后归一化；两种顺序不因汇总是线性运算而等价。两版 §3.3 的无位置编码、长序列极限与解码器快于注意力三项均不变；新增 Appendix B 比较不同任务和数据模型，不给本定理增加许可。Ch14 的 softmax 权重及 Value 汇总是通用机制，这里只是论文特定读出目标的复算纠错，不改书。[版本边界与旧稿](../_sources/daily-20231101/EVIDENCE.md#12-12-定点证据续办)。

### [Linear Separation of SSL Representations v1](https://arxiv.org/pdf/2310.19041v1#page=15)

确版 §3–4 对照仅观察样本的图 Laplacian 与有增强视图的谱表示。两份近邻流形可能在原始距离图中混接；若增强只沿不影响类别的变化方向取样，用两例增强视图间的期望邻接，就有机会让谱表示更多反映保留坐标。新增是对已有邻接做受限谱分析：Theorems 1、4 均要求流形间距大于邻域半径，在不变坐标维数更低时，增强观察允许更小的可行半径。两者可用信息不同，不是同输入比较两个训练框架。若增强会改类别，它就不提供所需不变量；不由定理宣布任意真实图像、LLM 表示或给定样本量一定可线性分开。[来源、条件与准入边界](../_sources/daily-20231101/EVIDENCE.md#cross-表示与优化的定点筛选)。

### [Learning Gaussian Multi-index Models v1](https://arxiv.org/html/2310.19793v1#S4.SS3)

确版 §3 在高斯输入的总体风险上，让非参数 readout 比低秩子空间无限快地求解，研究消去 readout 后的 Grassmannian 流；不是两个有限网络一起跑优化器。§4.2 的已知径向 readout 仍可恢复，§4.3 Theorem 4.3 给一个有旋转对称的反例：冻结已知 readout 后的 Stiefel 流可能停在非全局解，甚至找对投影子空间但没有找对读出所需的基。两条流的优化对象也变了，不归因于单一额外样本，不主张普通网络都应增加参数或不应冻结 head。仅保留指定总体模型中的负面反例。[来源与书稿边界](../_sources/daily-20231101/EVIDENCE.md#cross-表示与优化的定点筛选)。

### [Preventing Language Models From Hiding Their Reasoning v1](https://arxiv.org/html/2310.18512v1#S5.SS2)

v1 §4.3.2、§5.2–5.3 将防御评价与任务质量分别计量。AQUA-RAT 上，对 GPT-4 回复加独立文本处理，任务表现仍接近原回复且优于让 GPT-3.5-Turbo 从头答；AlpacaEval 的普通回复基线也出现质量下降，原文报告约 8% 的得分下降，不能跨任务复用保真结论。两者用 GPT-4 对照固定参考回答的偏好评分，不测认知过程是否忠实。Appendix B 的费用和串行延迟来自 2023 年 API 价格与速度假设，非同一端到端实测，硬件、精度、并发及 SLO 未披露。Ch67 已分开观测视图、异构信号与停止权；单历史对照不足以增加通用监控规则。不采用规避构造、复现信息或安全保证。[身份与采用边界](../_sources/daily-20231101/EVIDENCE.md#作者定点续核)。

### [Laughing Hyena Distillery v1](https://arxiv.org/html/2310.18780v1#S3)

§§3.1–3.4 逐个拟合预训练卷积的冲激响应或传递函数，不需要用训练语料重新蒸馏整网；有限截断 Hankel 谱用于估计阶数，误差界约束滤波器而不保证生成行为。对角递推的每滤波器状态与单步计算为 `O(d)`（固定阶数 `d` 时不随历史长度增长），但 Prompt 必须先构造初态，仍需顺序扫描或并行/FFT 工作区。§5.3/Table 5.2 的 154M 对照中，LAMBADA 原版 43.2、16 阶 43.1、8 阶 0.0；低阶反例否定“直接换执行方式必然无损”。§5.4/D.4 吞吐试验用 A100 80 GB/FP16、512 输入/256 输出做批扫，固定 batch=1 的延迟另测，和小模型质量表不是同条件；不推广单请求延迟、任意模型或 SLO。Ch22 已在有限频域分支后区分精确执行改写与训练后近似替换，写后回执见 §6。[日期及必要证据](../_sources/daily-20231101/EVIDENCE.md#作者定点续核)。

### [DeDiER v1](https://arxiv.org/pdf/2310.18590v1#page=7)

§4、§5.3–5.4/Table 1：浅层读出在判错时的置信度改变单例教师损失权重，不是全程复用静态错例名单。CivilComments 对比 DeTT 的最差组准确率 75.0→78.3，平均却 86.7→84.4。训练不直接使用组标签，但验证最差组用于早停，仍依赖该分组与标签；额外探头和选参不是免费。只保留分类蒸馏下的证据，未改变 Ch29 的监督与选择职责。

### [Device-Edge Cooperative Fine-Tuning v1](https://arxiv.org/pdf/2310.18602v1#page=10)

§6.1–6.3/Figs. 5–6：单端 Megatron-11B/LAMA 把一次上载原数据换成迭代传输提示表示，A100/20MHz 模拟和设定的端算力下，信道改善后收益收窄，限制转移到本地计算。多端 T5-base/GLUE 是另一试验，比较通信费并出现早期精度退化，不能拼成同质量的真实墙钟。仅保留数据切分与算力／链路工作点，不由少传原数据宣布隐私。

### [TLM v1](https://arxiv.org/html/2310.18738v1#S4.SS1)

§3.2 训练时以选中的 token 为单位限制其被读取或读取其他 token 的边，而不是令整个 head 离线。§4.1/Table 2 的 BERT-small/GLUE 是固定 batch 32、3 随机种子下的局部对照；DropHead 74.1、TLM 75.0，设置的 mask rate 不同且 BERT-base SST-2 略退。只验证有限微调，不把屏蔽边当作减少 kernel 实际计算，亦不外推预训练。

### [World Model Based Sim2Real Transfer v1](https://arxiv.org/pdf/2310.18847v1#page=6)

§§III–V 将第一视角图像转为 BEV 对齐表示供导航，在时间估计不可靠时借助锚点检查；真实序列的 Fig. 7 下半部分是有／无 LSTM 的观测估计消融。一段中的第 1 类准确率 3→77（35 帧），同段第 4 类 91→88（131 帧）。同序列帧相关，不当作独立任务；Fig. 6 的 waypoint 对照是模拟训练并改变奖励距离。保留感知与控制两条验收链，不把代表性重建或模拟学习速度作为真实闭环/SLO 结论。

### [Ever Evolving Evaluator v1](https://arxiv.org/pdf/2310.18893v1#page=5)

§2.2–3.2/Fig. 1：同一 ViT 教师和 CIFAR-100 下，先用无标签教师目标提案，再用有标签训练数据选择更新与扩容，扩容初始化不等于扩容后仍同质量。ResNet-14 对固定扩容从 60.17 到 61.38，但最大模型不胜普通 KD，训练／测试间隙增大。单 seed、重复选择与多候选费用不容把一次名义 z 检验作为全程统计保证。只报告其选择机制与反例。

### [MILL v1](https://arxiv.org/pdf/2310.19056v1#page=7)

§3、§4.2、§§4.5–4.6/Table 2 将生成文本和真实语料的反馈候选交叉筛选后用于 BM25 扩词；这只是相关性代理，不是独立事实判定。TREC-DL-2020 的 NDCG@100 为完整 61.15、去语料过滤 60.29、去生成过滤 59.60。候选数量最优点随指标变动，旧 OpenAI 生成和嵌入 API 的全部调用未作匹配墙钟评价。仅报告检索侧的取舍。

### [One-for-All KD v1](https://arxiv.org/html/2310.19444v1#S4.SS3)

§§3–4/Table 2–3 在学生多个阶段加投影，从共同类别空间消费教师 logits；投影分支与加权损失一起变化。CIFAR-100 ConvNeXt-T→Swin-P 的 FitNet、DKD、OFA 分别 24.06、76.80、78.32，但其它教师组合也存在有用的特征监督。比较不把 CKA 当因果证明，不将学生分类收益转作语言蒸馏或完整预算优势。

### [Aurora v3](https://arxiv.org/html/2305.08381v3#S4.T4)

只收相对 v2 的表 4 新对照：原 BLIP 和加 LoRA 两行。v2 表 4 已有 Aurora 的 MSRVTT/DiDemo R@1 43.1/44.6，所增 LoRA 行是 42.7/43.4；两种适配方案均先用 MSCOCO。原 BLIP 行是未做这一步的参照，不能把它和适配方法的差额归因于单一机制。旧稿已有上下文消融。0.1M 对 10.6M 是可训练参数；附录 E 的运行费以 UniAdapter 为分母，不能拼作 LoRA 等总费的胜出。保留早期 BLIP 局部证据，不扩展 Ch30 的共享参数规则。

### [ShiftAddViT v3](https://arxiv.org/html/2306.06446v3#A6)

新增 Appendix F/T12：同 RTX 3090/PyTorch、PVTv2-B0 的 224² 输入，B1 从 MSA 的 4.62ms 到 Linear Attention 的 6.34ms（[v2 §5.4](https://arxiv.org/pdf/2306.06446v2#page=7)已报这两个值）；v3 新表在 B64 为 64.31ms 到 25.91ms，448²、B1 时关系也已反转。真正的增量是批大小及分辨率改变后工作点反转；不能把另表的 TVM 路径和 Eyeriss 估算合成同条件端到端比较。旧移位模型机制不重收，不向生产 LLM 外推。

## 5. 缺口与下一步

- **本窗复核已收尾：** #233 的 Ch22 和 #96 的 Ch56 均有实际写后回执，新增、确版纠错与代表排除的复核范围见 §6。只在下面指定的缺件获得时定点重开相关条目。
- **复用既有回执：** [BARFI](../_sources/daily-20231101/REVIEW_20261212_BARFI.md)、[Cross 两项](../_sources/daily-20231101/EVIDENCE.md#cross-表示与优化的定点筛选)、#121/#927/#1365/#1090 及六项追加的[非作者回执](../_sources/daily-20231101/CALIBRATION.md)只复用各自不变范围。#1073 未将旧工具对照入选；#1090 只用真实新增图 12。SiDA 已核 Ch21；MOSEL 在 Ch56 的[独立写后检查](../_sources/daily-20231101/CALIBRATION.md#96-moselch56-写后独立复核)继续有效，不再改书或复签。
- **本窗终态保留项（具名外档）：** [ChainPoll #24、CoEval #662](../_sources/daily-20231101/EVIDENCE.md#早稿差额与定点重开)分别缺 10-25 可读原文和旧评审样本到表 5 的人口映射；[OpenReview 具名前稿](../_sources/daily-20231101/EVIDENCE.md#早稿差额与定点重开)逐项记录了已有内容、缺时钟或缺前稿对照的部分和所需原件。未获独立可归属的技术差额，不作当窗候选、正面证据、Books 或覆盖保证；不拿后续正式稿、提交、录用或搜索命中补造时钟。
- **本窗终态保留项（机构档）：** OpenAI 只实读 20/166 及 RSS，重开需同期 Research 余页或具名带日原厂正文；Seed 首 token 缺题名与日期，重开需官方恢复实体或同期具名原件。Anthropic、Google AI、Meta、Qwen、DeepSeek、Moonshot、Z.ai、ERNIE、MiniMax 按 §2 与[实际停止位置](../_sources/daily-20231101/CALIBRATION.md#2-每日与实际触发的边界)分别重开，不把可见子集或空回放当无遗漏。缺件本身不用于正面证据，不进入 Books，不支持无遗漏断言。混元是用户暂停，不访问、不按来源故障处理。

## 6. 复核

复核者：Codex / root（非证据稿作者，按既有非作者分批回执复用）；Ch22 写后由 Boyle 独立复核。

结论：通过

核准的是北京时间 2023-10-31 的这份日报；不把 §5 保留项视为来源完整或候选证据通过。逐项核过主表与证据段的对应关系，65 项有 65 段，旧 54 项的确版链接和日期未动。未变候选复用各批[非作者回执](../_sources/daily-20231101/CALIBRATION.md)；对首批实稿再核 Speculative/Batched 的固定批和动态流量、Atom 的确版表 2/4 与 RTX 4090 范围、LITE 的训练与 FLOPs 口径、LoRAShear 两个未剪基线，及 PRCA、Pushdown、Skywork 的具名对照。PRCA 原稿已纠正，ROUGE-L 是奖赏，表 3 是 GPT-4 代理正确率。对本次新增及受影响旧条目的实际范围见下。

非作者 `h23_1101_cross_review` 复取同期晚档，并复核 #717、#759 的确版、准入、5 分标准审阅和 Ch5 仅报告处置；抽核 #693、#707、#750，纠正 #707 的 oracle 描述。OpenReview 字段的时区换算复核通过，确 ID 访问受限，字段绑定没有获该名复核者独立确认。只签本批范围，不签其余候选、来源或整日。

2026-12-19 非作者 `Codex / root` 复核 §3/§4 新增 #106/#140/#144/#215/#233/#268/#288/#362/#541/#987/#1125，定点对照同日原榜、确版章节、关键图表与现有知识 owner。#268 独立打开确版 PDF 第 6 页图 7，35 帧类与 131 帧类准确率方向相反；#987 独立对读 v2 PDF 与 v3 表 4，明确原 Aurora 两个 R@1 早已存在，增量是两个参照，不复计。Noether 的定点复核另确认 #1125 的 v2 已有 224²、B1 的两个值；v3 T12 的新反转对照不与 T13 合用。#1048 的两版式 (15) 与式 (16) 支持 L2 术语纠错；#1188 只取同批样本的额外审核器，不重收旧三评审。#1051/#1167 只核版本和排除安全范围，未处理攻击方法。

Ch22 实稿独立复核者 Boyle 对标记 `SF-2023-ARXIV-2310-18780` 及前后两段与确版 v1 §§3.4、5.3–5.4 实际读回：保留 154M、16 阶与 8 阶的 LAMBADA 反例范围，区分 Prefill 初态／workspace、逐 token 更新和整条服务成本；质量或费用不满足时保原卷积或更高阶，无需再改。Ch56 仅复用已有 MOSEL 的真实写后回执。

同一非作者读回 §2，确认覆盖限定在同期 New/Cross/Replace 分区、注册的主题切片和已触发的具名外部入口。按不同理由抽核：New #635 原文 §4 明确无实测，避免把点积改写当长文或内核结论；Cross #749 §4 仍需重训/微调特定图像消费者，不作冻结模型的通信证据；Replace #1016、#1062、#1308、#1329、#1351、#1390、#1391 的原榜位置、父子版回执和实稿排除措辞相符，不把局部一致写成文件相同；#21 的应用范围和 #697 的已公开同机制复用既有回执。机构及表外样本分三类：云栖 Qwen 2.0 是具名产品发布，QA/技术报告未公开则不作机制；ChatGLM3 #80/#86 是文档变动，不重计 #93；DeepMind 当日具名项属暂缓领域。其余明确排除未逐篇验收，更不声称原榜全部题摘已读。外档缺件在 §5 隔离，不留作候选的正面证据。

机器校验仅核结构与一致性，不代上述语义复核。
