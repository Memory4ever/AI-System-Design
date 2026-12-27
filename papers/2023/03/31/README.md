# Daily Research — 2023-03-31

**规范：** V3
**窗口：** 2023-03-30 ～ 2023-03-30
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-26T10:41:45+08:00

## 1. 结论

本窗 24 个家族已审阅并通过独立复核：New/Cross 19 条（18 New、1 Cross，其中 #204 是同家族新增证据），另有 5 个 Replace。15 项标准、9 项深入；6 个同家族增量不重复评分。原榜 496 行与 696 个 DOI 只是有界发现。关键反侧是复合评测掩盖局部失败，模型判分可偏来源，且同预算或微调条件下的差额不可用新版榜位代替。Books 2 项已有覆盖、22 项仅报告，未改书；外部覆盖限制已在 §5 隔离。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [同窗 Research](https://web.archive.org/web/20230330060044id_/https://openai.com/research)实际解出 Research index，[News RSS](https://openai.com/news/rss.xml) 1492 项裁窗 0 | 受阻 | 缺同期带日期的 Research 目录，不以 News 代全部研究 |
| SRC-ANTHROPIC | [同窗 Research](https://web.archive.org/web/20230330085847id_/https://www.anthropic.com/research)成功，可见 Claude 等卡片的明示日期早于本窗 | 受阻 | 可见卡片不代完整研究发布目录 |
| SRC-GOOGLE-AI | [旧 Blog Atom 精确窗](https://blog.research.google/feeds/posts/default?published-min=2023-03-29T16%3A00%3A00Z&published-max=2023-03-30T16%3A00%3A00Z&max-results=50)无 entry，Pubs 近邻 03-31 UTC、旧 DeepMind Blog 近邻 04-02 UTC | 受阻 | 缺同窗日期化 Pubs/DeepMind 材料 |
| SRC-META-AI | [Newsroom 精确窗](https://about.fb.com/wp-json/wp/v2/posts?after=2023-03-29T16:00:00&before=2023-03-30T15:59:59&per_page=100&_fields=link,date_gmt,title)实际空，FAIR Research 近邻 03-25 | 受阻 | Newsroom 不替同期研究题录 |
| SRC-QWEN | [具名首发](https://home.alibabagroup.com/en-US/document-1582482069362049024) 04-11 | 不适用 | 只限具名产品路线 |
| SRC-DEEPSEEK | [HTTP 根 Availability](https://archive.org/wayback/available?url=http%3A%2F%2Fdeepseek.com%2F&timestamp=20230330080000)原查及复取为 JSON timeout；[HTTPS 根 Availability](https://archive.org/wayback/available?url=https%3A%2F%2Fdeepseek.com%2F&timestamp=20230330080000)返 200，[最近 20230201222427](https://web.archive.org/web/20230201222427id_/https://deepseek.com/)窗外回放仅为 Cookies 中间页 | 受阻 | 非零索引命中未提供研究正文，也不证明窗内无发布；需同期真实 Research 或具名原发 |
| SRC-MOONSHOT | [发行人披露](https://www1.hkexnews.hk/listedco/listconews/gem/2024/1101/2024110102491.pdf#page=2)成立于 2023-04 | 不适用 | 只限 Kimi/Moonshot 路线 |
| SRC-TENCENT-HUNYUAN | 用户暂停，未访问 | 受阻 | 仅用户解除后重开 |
| SRC-ZAI | [当窗 ChatGLM-6B](https://api.github.com/repos/zai-org/ChatGLM-6B/commits?since=2023-03-29T16:00:00Z&until=2023-03-30T15:59:59Z&per_page=100)复取 200，两条 README 补链及空格均非新机制；Research 近邻在 2026 | 受阻 | 官仓这段已查，不代本窗 Research 或 Blog |
| SRC-BYTEDANCE-SEED | [2023 回填](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&page_token=0&count=20&order_desc=true)按 `x-tt-locale` US/CN 与类 1–4 实返 11/0/0/0、0/0/0/0，终页，本窗无标签 | 已检查 | 只限这两地区可见回填 |
| SRC-BAIDU-ERNIE | [当窗官方旧仓](https://api.github.com/repos/PaddlePaddle/ERNIE/commits?since=2023-03-29T16:00:00Z&until=2023-03-30T15:59:59Z&per_page=100)复取 200 空数组，ERNIE Blog 近邻 2025 | 受阻 | 仓的空结果不代同期 Blog |
| SRC-XIAOMI-MIMO | [具名项目仓](https://github.com/XiaomiMiMo/MiMo)为 2025 工件 | 不适用 | 只限 MiMo |
| SRC-MINIMAX | [中文](https://www.minimaxi.com/blog)和[英文](https://www.minimax.io/blog)近邻均在 2026 | 受阻 | 需同期原始目录或材料 |
| SRC-ARXIV | [原榜](https://web.archive.org/web/20230330004742id_/https://arxiv.org/list/cs/new)正文 Thu 30 Mar，New #1–266/Cross #267–308/Replace #309–496；[发现](../_sources/daily-20230331/DISCOVERY.md)记录三实页和旧榜，以及主题、具名确版停点 | 已检查 | 不把宽表全量当题摘或证据审阅，不推全站无遗漏 |
| 补检：[DataCite](https://api.datacite.org/dois) | 完整 UTC 窗三页 300/300/96，696 个唯一 DOI | 已检查 | 辅助 v1 日期与主题查漏，不代 Replace |

## 3. 候选与判断

归属用公告正文和具名确版，不按抓取秒值。复用[首批准入](../_sources/daily-20230331/ADMISSION_COORDINATOR.md)及[相邻版本独立准入](../_sources/daily-20230331/ADMISSION_REPLACE_INDEPENDENT.md)；#33 仅作范围排除，不打开正文，不入候选。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Quality-Diversity Transformer](https://arxiv.org/pdf/2303.16207v1#page=8) | 2023-03-30 | 低散布轨迹训练连续行为条件模型；2 + 1 + 2 = 5 | 标准完成 | 仅报告：普通仿真的条件插值与代价 |
| [Spatiotemporal SSL for Point Clouds](https://arxiv.org/pdf/2303.16235v1#page=6) | 2023-03-30 | 把空间点簇对照与跨时簇配对分开；2 + 1 + 2 = 5 | 标准完成 | 仅报告：公开点云序列的预训/迁移对照 |
| [HiREST](https://arxiv.org/pdf/2303.16406v1#page=7) | 2023-03-30 | 把视频检索、定位、分步及字幕作为分别受限的评估接口；2 + 2 + 2 = 6 | 标准完成 | 仅报告：HIREST 多阶段证据和条件分母 |
| [Knowledgeable but Inexperienced Solver](https://arxiv.org/pdf/2303.16421v1#page=8) | 2023-03-30 | 把找必要知识、知识正确性与最终答案分开探测；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受限常识问答的知识供给与消费诊断 |
| [Larger Probes](https://arxiv.org/pdf/2303.16445v1#page=4) | 2023-03-30 | 扩大探针并比较不同生成策略，重审小探针结论；3 + 1 + 2 = 6 | 深入完成 | 仅报告：受控句型的量尺修正，非总体语义测试 |
| [Implicit Diffusion Models](https://arxiv.org/pdf/2303.16491v1#page=7) | 2023-03-30 | 扩散特征结合坐标查询，生成支持连续输出尺度；2 + 1 + 2 = 5 | 标准完成 | 仅报告：特定下采样和训练分布内外的画质 |
| [HOLODIFFUSION](https://arxiv.org/pdf/2303.16509v1#page=8) | 2023-03-30 | 以已知相机的二维图监督生成三维特征和渲染；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有姿态输入的四类 CO3D 条件 |
| [LMExplainer](https://arxiv.org/pdf/2303.16537v1#page=7) | 2023-03-30 | 把外部知识图的解释候选和答题接口分开；2 + 1 + 2 = 5 | 标准完成 | 仅报告：有限解释与答案对照，不把读出当原模型因果 |
| [Point2Vec](https://arxiv.org/pdf/2303.16570v1#page=7) | 2023-03-30 | 遮盖的不只是内容，还要检验学生是否可读缺失坐标；3 + 1 + 2 = 6 | 深入完成 | 仅报告：几何掩码通路的受限对照 |
| [Bidirectional Composed Image Retrieval](https://arxiv.org/pdf/2303.16604v1#page=7) | 2023-03-30 | 按方向区分查询，把逆向证据和自然可逆性分开；2 + 1 + 2 = 5 | 标准完成 | 仅报告：固定图库与反向标签的局部检索结果 |
| [G-Eval](https://arxiv.org/pdf/2303.16634v1#page=4) | 2023-03-30 | 开放摘要量尺与偏爱模型输出必须各验；3 + 1 + 2 = 6 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 局部比较和作者来源](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#先核局部比较的来源顺序与质量差额) |
| [MPO Deeper PLMs](https://arxiv.org/pdf/2303.16753v1#page=8) | 2023-03-30 | 共享张量分解中心，将深度与各层独立参数分开；2 + 2 + 2 = 6 | 标准完成 | 仅报告：压缩共享深层编码器，非显存或吞吐验证 |
| [Training with Language Feedback at Scale](https://arxiv.org/pdf/2303.16755v1#page=5) | 2023-03-30 | 同家族重要修订：新增选择器、规模和语言/偏好叠加；不重复评分 | 深入完成 | 仅报告：任务、预算和人评人口的局部实差 |
| [MDP: Manipulating Diffusion Paths](https://arxiv.org/pdf/2303.16765v1#page=6) | 2023-03-30 | 区分编辑改的是潜状态、条件还是预测噪声；2 + 1 + 2 = 5 | 标准完成 | 仅报告：普通编辑的定性对照与反演成本 |
| [BEVSimDet](https://arxiv.org/pdf/2303.16818v1#page=8) | 2023-03-30 | 区分训练教师多模态信息和相机学生的可见输入；2 + 1 + 2 = 5 | 标准完成 | 仅报告：知觉预训和聚合评价，不作物理动作或安全保证 |
| [MaMMUT](https://arxiv.org/pdf/2303.16839v1#page=16) | 2023-03-30 | 共享文字权重但训练对比和生成需要两个通路；2 + 2 + 2 = 6 | 标准完成 | 仅报告：所测双通道训练与任务条件 |
| [AnnoLLM](https://arxiv.org/pdf/2303.16854v1#page=6) | 2023-03-30 | 把示范解释和独立标注准确性作为不同验证对象；2 + 1 + 2 = 5 | 标准完成 | 仅报告：三项既有标注任务与调用预算 |
| [AutoAD](https://arxiv.org/pdf/2303.16899v1#page=7) | 2023-03-30 | 递推文本条件、oracle 上文与当前描述质量分开；2 + 1 + 2 = 5 | 标准完成 | 仅报告：电影描述的聚合指标，不获取影视内容 |
| [Diffusion Schrödinger Bridge Matching](https://arxiv.org/pdf/2303.16852v1#page=10) | 2023-03-30 | 交替投影分开保持边缘分布与参考桥结构；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24 路径与条件](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#同一路径上的目标条件与数值修正) |
| [SmallCap v2](https://arxiv.org/pdf/2209.15323v2#page=7) | 2023-03-30 | 重要修订 #368：新增冻结文字读者比较；不重复评分 | 深入完成 | 仅报告：模型家族、尺寸与任务表现局部对照 |
| [HARE v2](https://arxiv.org/pdf/2209.15469v2#page=14) | 2023-03-30 | 重要修订 #369：补齐检索、重排与查询循环计时口径；不重复评分 | 深入完成 | 仅报告：离线同配置分段计量，非服务尾延迟 |
| [Semantic Latent Space v2](https://arxiv.org/pdf/2210.10960v2#page=32) | 2023-03-30 | 重要修订 #377：阈值消融和同类潜空间多区反证；不重复评分 | 深入完成 | 仅报告：方向选择与目标/保留的受限定性反例 |
| [CLIP Bind v2](https://arxiv.org/pdf/2212.10537v2#page=5) | 2023-03-30 | 重要修订 #420：新增按属性、名词、并错分解；不重复评分 | 深入完成 | 仅报告：固定任务与错误条件分母 |
| [Diffusion Classifier v2](https://arxiv.org/pdf/2303.16203v2#page=6) | 2023-03-30 | 重要修订 #496：测试人口、对照骨干与 ObjectNet 结果修订；不重复评分 | 深入完成 | 仅报告：受影响的比较边界，不重报旧分类机制 |

## 4. 证据与知识整合

### [Quality-Diversity Transformer](https://arxiv.org/pdf/2303.16207v1#page=8)

§4–5 分开从策略仓选低散布轨迹、训练条件 Transformer 和实际 rollout。表 1 模拟 Ant-Omni，均五种子、每目标 10 回合，ME 6.38/3.76（表缩放的距离/散布），ME-LS 3.01/2.33，QDT(ME-LS) 2.86/1.99；大比例收益先来自轨迹筛选，不能全归因架构。图 7 随机降密度仍可插值，整块缺样本时外推弱；仓采样、重复轨迹与模型训练均计费。

### [Spatiotemporal SSL for Point Clouds](https://arxiv.org/pdf/2303.16235v1#page=6)

§3 的空间点到簇监督与基于无监督跟踪连接跨时簇不等；跟踪错配也可能同时污染表示。表 2 KITTI 预训、SemanticKITTI 0.1% 标签微调，SegContrast/P2C/STSSL 可分别读为 34.01/35.48（表 5）/37.71 mIoU；表 4 KITTI→SemanticPOSS 的 STSSL 43.84 略低于 SegContrast 43.88。另付时序关联制备、预训与适配，只说分割聚合，不作实际设备许可。

### [HiREST](https://arxiv.org/pdf/2303.16406v1#page=7)

§4–5 联合基线共享可观视频表征，但按视频检索、时段定位、事件分割及文本描述各记失败。表 3 同为微调，Joint 相对 BMT 在 R@IoU 0.5 为 73.32 对 71.91，IoU 0.7 反向为 32.60 对 39.18；表 5 Joint 蕴含分 43.88 高于微调 SwinBERT 35.09，CIDEr 23.01 对 24.66。给定正确视频或真值片段的下级协议不等全链自动检到，特征、候选、语音模态与切分费用都计；不取媒体。

### [Knowledgeable but Inexperienced Solver](https://arxiv.org/pdf/2303.16421v1#page=8)

§4–6 拆必要知识的提取评价与答题。表 4 的 OpenBookQA 正确/错误分组必要知识 F1 87.94/42.81，是按结果划组的关联而非因果；表 6 有任务在错题组也常能描述相符知识。表 8 追加模型自身知识后，Social IQA 有 5/10 正转误、1/10 误转正，OpenBookQA 则 0/10 与 5/10。提示、注入、补读和人工判分都计，不从一组模型端点差直接归因后训练。

### [Larger Probes](https://arxiv.org/pdf/2303.16445v1#page=4)

§3–4 用模板与 GPT-3 构造两种否定数据，再扩大角色反转。表 1 原 NEG-136 用于对比时不要把旧准确或 top-1 sensitivity 当新版同人口；在 ROLE-1500 中生成器 GPT-3 并非最佳，文章报它与最优相差约 4.5 点。给 GPT-3 加说明后角色测量未见收益，两个否定设置准确率下降约 8–10 个点，而高预测变化率不证明填词更准。扩充时同时改变句型/人口，生成、过滤和词表读出费用留账；只用于对旧探针结论收窄。

### [Implicit Diffusion Models](https://arxiv.org/pdf/2303.16491v1#page=7)

§3–4 在去噪特征上，用坐标和比例条件读出连续超分结果，不把训练尺度外查询等同原像素真值。表 5 用 8× 配对训练，测试 5.3× 时 IDM/LIIF 的 PSNR 与 LPIPS 为 23.34/0.0526 对 27.52/0.1207；12× IDM 为 23.06/0.1800，SR3 在该格不工作，非给定任意倍率都相同质量。只保存公开聚合；全部去噪与高分辨率查询付费。

### [HOLODIFFUSION](https://arxiv.org/pdf/2303.16509v1#page=8)

§3–4 共享编码器多视读出构辅助体素，去噪器获得的是预训练特征代理，渲染用已知相机下的图像监督；解耦特征分辨率和最终图像分辨率不取消体素立方成本。表 1 跨四类平均 FID/KID 从无 bootstrap 的 278.7/0.280 到完整 104.9/0.091；pi-GAN 的 91.7/0.077 更低但表中不通过该视点一致条件。二维统计不是遮挡后几何真值，也不报设备内存实测倍率。

### [LMExplainer](https://arxiv.org/pdf/2303.16537v1#page=7)

§5 先抽 ConceptNet 的局部子图以助预测及选择解释线索，随后由语言模型整理解释；解释效果由新增外部信息、位置与生成预算共同决定。表 1 CommonsenseQA 内部分割 IHtest 77.31 对 GreaseLM 72.60；表 2 官方 OpenBookQA test 68.00 反低于 70.80。解释案例/人评支持可读性，不认证原模型决策因果；抽图、图计算和生成均支付。

### [Point2Vec](https://arxiv.org/pdf/2303.16570v1#page=7)

§4.3 显示原 data2vec–pc 在学生入口仍给被遮 patch 的位置；point2vec 将这些位置留给后接解码器，教师表征作目标。表 5 ScanObjectNN PB-T50-RS 原基线 85.5、只后置 decoder 86.8、再遮位置 87.5，但 ShapeNetPart 表 2 的 mIoU_I 86.3 低于 Point-M2AE 86.5。训练约单 V100 18 小时（§4.1），下游丢教师及 decoder；不要把几何代理或全部结果当无额外成本。

### [Bidirectional Composed Image Retrieval](https://arxiv.org/pdf/2303.16604v1#page=7)

§3 在共享查询接口中标识输入方向、用反向目标补监督，反向难负选择也是单独开关。表 3 完整/基线 CIRR 平均 74.18/73.78，一个消融组合则 73.26；同模型在表 5 正向平均 74.18，而反向只有 46.88。编辑文本未必双射，图库和标签决定分母；多向训练、额外候选和检索编码都收费。

### [G-Eval](https://arxiv.org/pdf/2303.16634v1#page=4)

§2 以任务准则控制 GPT 评分表；表 1 SummEval 平均，默认 GPT-4 为 Spearman 0.514、Kendall 0.418，UniEval 0.474/0.377；不用概率的 0.502/0.446 有平局计分偏差，不能把较高 τ 当测量改善。表 3 QAGS-CNN 的 GPT-4 Pearson 0.631 低于 BARTScore 0.735。§4 图 2 在人类更偏人写的子组，GPT-4 判分仍偏 GPT-3.5 摘要；该人评一致度约 0.07，只是初步来源偏好信号。保留端点、量尺、人工分层和重复判分预算；Ch66 已明确来源和真实质量须分离复核。

### [MPO Deeper PLMs](https://arxiv.org/pdf/2303.16753v1#page=8)

§3 共享大中心张量，仅保层特定辅助项和适配器，深度、总参数和激活量是三个账。表 1 MPOBERT24 的总参数 46M、论文所列 test 平均 82.6（汇总含 SQuAD）；ALBERT24 18M/81.2，不能当同参数比较。表 4 12 层同分支去 adapter 的 RTE 72.9→71.8、总参数 20.0→19.4M；另一个消融的参数量也变化，不能隔离一个等算力共享开关。逐层前向与训练激活预算仍在。

### [Training with Language Feedback at Scale](https://arxiv.org/pdf/2303.16755v1#page=5)

[旧 2204.14146v4](https://arxiv.org/abs/2204.14146v4) 已有修订、选择及监督微调。v1 §4.2 Table 2 以同候选的随机选择为 50%，嵌入相似 48.3±3.0、InstructRM ensemble 56.0±3.0、单 prompt 最高 58.0±2.9。§4.3 图 3 的 5K ILF 微调相对人写摘要胜率 31.3±1.7%，叠加 best-of-64 为 50.8±1.9% 但来自另次人评且比较摘要不同；不将两个数字直接相减估因果。100/1K/5K、反馈来源、五候选生成与最终重选费用各记，只采用普通摘要。

### [MDP: Manipulating Diffusion Paths](https://arxiv.org/pdf/2303.16765v1#page=6)

§4.1–4.2 以相同反演起点比较直接改 latent、改条件与改预测噪声；图 5 对普通背景的操控范围为各方法选定而不同的设置，预测噪声在示例中跨更多范围仍保布局，但不是等预算盲测或均值。本例避免素材、身份和复现设置，不据定性图认证像素保真、省推断开销或可迁移到任意编辑。

### [BEVSimDet](https://arxiv.org/pdf/2303.16818v1#page=8)

§3 将相机侧表征当作模拟教师模态的训练接口，再拆同模态/跨模态/联合蒸馏；训练参考不成为上线真实观测。表 3 官方切片相机基线 35.56 mAP/41.21 NDS，完整 40.40/45.31；表 2 另一组教师/学生同时切换须独立，不能归因一个因素。表 4 BEVDet 为 15.6FPS 对此分支 11.1FPS，精度不替速度，原论文设置不据此签生产指标。

### [MaMMUT](https://arxiv.org/pdf/2303.16839v1#page=16)

§3 的同一个视觉编码器和文字解码器，文字对比读出用双向 mask、生成用因果 mask；共享权重不等一次文字求值同时取两种读出。表 14 对比支路在 Flickr30K I2T R@1 78.1→82.4，表 3 VQA2 test-std 分开后 Yes/No 93.41 与 Number 63.89，不能靠检索提升代替计数。两路前向、任务调参及视觉 token 预算仍在；不把 May Google Blog 当首次。

### [AnnoLLM](https://arxiv.org/pdf/2303.16854v1#page=6)

§2–3 由已标示范给模型解释机会，再让解释示范进入新请求；结果仍对独立任务标签评估。表 3 QK 4-shot 解释方案 test 75.60，比该 8-shot 档 67.80 好，但示例数量与内容同变；表 5 BoolQ 同 8-shot 为 89.10→89.20，表 4 WiC 也只在对应端点报告。解释不认证真值，生成示范与推理多 token 均有成本。

### [AutoAD](https://arxiv.org/pdf/2303.16899v1#page=7)

§3 的冻结图文主干以学习的映射交接，历史描述与字幕是额外条件，真实部署的递推会消费自己先前的错误。表 2 用 V+AD、同 AV-AD/WV 预训，MAD-eval-Named 的 CIDEr 自生成历史 14.3，给真值历史 21.9；另加字幕的格不是相同 oracle，不从有字幕断言普遍提高。只核聚合和预算，不取电影、声音、字幕及人物实例。

### [Diffusion Schrödinger Bridge Matching](https://arxiv.org/pdf/2303.16852v1#page=10)

§3 的理想 Markov 投影保各时点边缘但不保证保参考桥，reciprocal 投影用当前端点联合配原参考桥；结论依赖非退化噪声和相应条件，网络近似与 20 Euler 步不自动精确。表 2 二维 moons→8gaussians，DSBM-IMF/DSB 的 W₂ 为 0.838/0.987，OT-CFM 为 0.716，参考噪声/求解目标不同；DSBM-IMF 的路径能量 41.00 也非 OT-CFM 30.50。Ch24 已分开端点、耦合和有限求解费用，不给新统计量通用认证。

### [SmallCap v2](https://arxiv.org/pdf/2209.15323v2#page=7)

[v1](https://arxiv.org/pdf/2209.15323v1) 已有检索与 cross-attention 容量方案；只采 v2 Table 6 固定 d=16 的读者替换。可训练约 7M 时 GPT2-Base/OPT-125M 的 COCO test CIDEr 119.7/122.0；22M GPT2-Medium 120.7 小于 7M OPT。冻结模型参数、tokenizer/预训和总运行账仍不同，不称相同总计算、通用最佳基座或新机制。

### [HARE v2](https://arxiv.org/pdf/2209.15469v2#page=14)

[v1](https://arxiv.org/pdf/2209.15469v1) 已有迭代与 BEIR 主表。v2 App. A.1 增加同配置下子步骤墙钟相加的口径：MonoT5 一次 BM25 和 top-1000 重排；HARE 另计 BM25/GTR/重排及四轮主要模块，汇总时间之比 0.51。全库索引两边均排除，缓存/refactor 为未测备选，单来源估算不当并发 P99 或等质量整体速度。

### [Semantic Latent Space v2](https://arxiv.org/pdf/2210.10960v2#page=32)

[v1](https://arxiv.org/pdf/2210.10960v1) 已有编辑区间灵敏度与经验 LPIPS 0.33；v2 App. G / Fig. 22 补阈值消融，N.1 发现 ImageNet 同类也可跨多个局部区域。作者据更相似例筛方向，仅是特定下的修订，不能由类别 ID 决定方向，不称有通用划区、像素保持率或相同成本。未取样例素材。

### [CLIP Bind v2](https://arxiv.org/pdf/2212.10537v2#page=5)

[v1](https://arxiv.org/pdf/2212.10537v1) 已有主榜与分组准确率；v2 §5/Table 2 拆单物颜色 generalization 中 CLIP 错例的属性/名词/两者为 83.47%/14.87%/1.65%。Tables 4/6 的微调比较须另看总准确率、错误人口和组合条件；某类错在剩余错例中占比高不等总体错率升高。仅采用新诊断，非实际因果归因。

### [Diffusion Classifier v2](https://arxiv.org/pdf/2303.16203v2#page=6)

[v1 Table 1](https://arxiv.org/pdf/2303.16203v1#page=5) 九组，包括 MNIST（方法 17.4；使用目标标签拟合的扩散特征 98.1），对照使用 CLIP ViT-L/14。v2 Table 1 移除该列、把该行换作 CLIP ResNet-50，方法 ObjectNet 单元 38.56→38.3；仅核表格实际变更，不把缩减人口或切换基线当模型变强，也不移动原 v1 的既有日报归属。

[作者确版证据](../_sources/daily-20230331/EVIDENCE.md)列实际取证边界与 Books；无共享写入。

## 5. 缺口与下一步

无尚可执行的本窗工作，无 Books 写前或写后待办。以下为本窗终态保留项，不用于正面证据、Books 或无遗漏断言。

OpenAI Research 与 Anthropic Research 的同窗入口未覆盖当日的日期化全目录。Google Pubs/DeepMind、FAIR、DeepSeek、Z.ai Research/Blog、ERNIE Blog 与 MiniMax 同样保留 §2 的同期原件缺口；DeepSeek 的窗外 Cookies 中间页、ChatGLM 仓的 README 变更、ERNIE 旧仓空结果均不代研究或博客目录。Seed 的检查仅限已读的地区回填。以上各源只在对应同期可读日期化题录、具名原发或能绑定公开日期的工件出现后，按 §2 定点重开受影响项。混元未访问，仅用户解除暂停后重开。

## 6. 复核

复核者：当前对话主执行（非本日报与作者证据作者）

结论：通过

[独立终审回执](../_sources/daily-20230331/FINAL_INDEPENDENT.md)回读实际来源与停点、全部 24 个候选及代表性和重要更版排除，并核实 2 项 Books 已有覆盖、22 项仅报告、无书稿写入。MPO 测试汇总口径、Diffusion Classifier v1 表页及 DeepSeek 两条档案线路均已定点读回。V3 结构校验单独复跑，不代语义复核。
