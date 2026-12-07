# 2024-05-10 Daily 候选原件、差分与排除

[来源和日期证据](SOURCE_EVIDENCE.md)。本页保留真实比较范围和可复查身份。

- New #15 · [2405.04585v1](https://arxiv.org/html/2405.04585v1) · 168,511 字节，SHA256 `3fa5947d4f8c031d5c5abfadda9f5236e8ce9a48bdec917014f1feb8d6ebd231`。改变位置基底可能修正高频坐标的数值行为，但要按模型和训练预算验证。。

- New #17 · [2405.04590v1](https://arxiv.org/html/2405.04590v1) · 349,141 字节，SHA256 `6af59dfb71345f9dd01eeea344ecbe4f690d8e41a61af1c0c6c0b59f86b85b02`。将序列概率的显式指数空间与可递推的低秩参数化分开，比较秩而非只比较宽度。。

- New #44 · [2405.04669v1](https://arxiv.org/html/2405.04669v1) · 899,558 字节，SHA256 `c19c390d99731e773ddd869d391a6e5ebaf04e006ca3e8be5c170e7f26467340`。正向关联的低训练损失与未见反向问法的条件概率可以分开，显式给中间链改变可用证据。。

- New #56 · [2405.04700v1](https://arxiv.org/html/2405.04700v1) · 318,537 字节，SHA256 `bf8deb8aa1e40f004cb7ef797d01c78caba74ada2c71ad7ec7a033d993eacb9d`。近存储内积的收益必须与 embedding 对器件噪声的耐受、检索排名和最终回答分账。。

- New #69 · [2405.04727v1](https://arxiv.org/html/2405.04727v1) · 160,515 字节，SHA256 `7ee8e73e7c293cccdc1d1b157ab2c7934a4a08fe06969076d1f139f545e08acd`。未标注当成不相关会偏置比较，以模型补标时必须重新验证排名与独立真值。。

- New #86 · [2405.04771v1](https://arxiv.org/html/2405.04771v1) · 372,943 字节，SHA256 `246188425c06dfd310c200c9caa1c967aea8ce093652a2a8afe5fa6b9eba02d0`。对齐部位与时间采样的 patch 能使图像预训练进入动作编码，并可用二因素对照区分预训练与输入结构。。

- New #97 · [2405.04793v1](https://arxiv.org/html/2405.04793v1) · 214,803 字节，SHA256 `6fbac5e756d54cc681a3317f9489c276f80b3ae26e2f7bfbd651c4b2f428abbb`。比较生成的反事实须区分目标标签确实翻转、改写接近原句和实际模型响应。。

- New #98 · [2405.04795v1](https://arxiv.org/html/2405.04795v1) · 774,826 字节，SHA256 `182e088ca50aded0138d0fb22f1123ae41030bbe43e2a8e68b084293016388cf`。以局部线性近似替代每批模拟前向轨迹，要把估计器收敛与全局最优输运分开。。

- New #99 · [2405.04798v1](https://arxiv.org/html/2405.04798v1) · 191,442 字节，SHA256 `66a12adb40375bcd4c96f10d369ad50504aa6bb2e6aa78b49cebbad21451b7c0`。让高层模型产生 learned latent 供原低层策略消费，免去部分字符串协议但损失可直接审计性。。

- New #119 · [2405.04834v1](https://arxiv.org/html/2405.04834v1) · 194,444 字节，SHA256 `52f5458324f58d8219833787394b1c0605edc4e277d6a710b4a46c2bf7f755c0`。同一条件通道的多输入与不同模态之间的融合应分开验证，压缩适配器也有控制代价。。

- New #168 · [2405.04950v1](https://arxiv.org/html/2405.04950v1) · 295,525 字节，SHA256 `59ccb41c856a56aac0463015b6990ecd2739ad425bbbb1d71142fdce21447706`。同一道视觉图问题应区分识别 graph schema 和在正确图上求解的误差。。

- New #198 · [2405.05008v1](https://arxiv.org/html/2405.05008v1) · 306,337 字节，SHA256 `02a567a9b6da21d6d66926e25add8151ca1c2106ea3a83ba3b1ebbd51950ecbb`。面向输出形状的结构提取可分开调 SFT 和偏好答案排序，并单验通用回归。。

- New #238 · [2405.05116v1](https://arxiv.org/html/2405.05116v1) · 280,041 字节，SHA256 `f69efc17334bcce9389f8bf5bde4d7e9f6816bbdd9184cf4f08fc61f2cc1ba99`。以目标模型使用候选后的正确性训练跨语示例选择，不能把近邻相似度视作有效上下文。。

- New #269 · [2405.05175v1](https://arxiv.org/html/2405.05175v1) · 740,547 字节，SHA256 `4033bf8429226945f4f4b6aa2f918d3a9b796bd9dbc13e55a5bc59dc266db919`。先以可信用户任务构造最小资料视图，再让它进入对外会话，避免把全部资料交给对外回答组件。。

- New #289 · [2405.05219v1](https://arxiv.org/html/2405.05219v1) · 1,427,620 字节，SHA256 `ea6617d5a347892f947308f21f5891a62b612bb481d47a7ff151254636f390cc`。仅在小且可辨识的卷积基逼近因果 scores 时，FFT 才改变 attention 计算工作点。。

- New #290 · [2405.05224v1](https://arxiv.org/html/2405.05224v1) · 211,349 字节，SHA256 `1625eb3413df157ac66eef14e02c42d7c92542dccf44915e70ec94196c9c6ec0`。少步蒸馏可用停止梯度的学生短轨迹生成监督输入，再分开调整 teacher 目标时点与首步采样。。

- New #303 · [2405.05252v1](https://arxiv.org/html/2405.05252v1) · 238,236 字节，SHA256 `b3773da5932ce93b26d08ef820dcfcc145a685be0973b6e63f1a564627e0ff64`。省去注意力中的部分 token 后还须还原后续卷积要消费的规则空间网格。。

- New #305 · [2405.05254v1](https://arxiv.org/html/2405.05254v1) · 312,161 字节，SHA256 `a06e56ba8e9b276d59e545cefbad50b9b2f42f21145b291bd2ef277c8f1dded5`。训练时的跨层共享 KV 依赖让提示早位置止于原生 producer，同时保最后输入和后续 Decode 的完整读写。。

- New #306 · [2405.05256v1](https://arxiv.org/html/2405.05256v1) · 379,672 字节，SHA256 `ba195ec2bb95ac644b46aa816b00f8dd110554390d33aa3e1c3a0fc0ea9a60c1`。自由描述中的物体误报与指定对象问答分测，负类抽样会改变幻觉指标。。

- Replacement #377 · [2307.05222v2](https://arxiv.org/html/2307.05222v2) · 275,874 字节，SHA256 `9554e7e0dc669f90f650a27b3bd548084917380e9bde493244897139f1be5d3c`。比对 [前版 2307.05222v1](https://arxiv.org/html/2307.05222v1)，278,759 字节，SHA256 `934cc3a4f7549ab90c4355e281ca0d7bede26db4924c06dd344a3eed5fd766bb`。Emu 修订增加图文视频交错数据实验，对效果归因仍须分辨额外训练步数。。

- Replacement #395 · [2310.04743v2](https://arxiv.org/html/2310.04743v2) · 340,841 字节，SHA256 `89b77073220713e2ce3992d2febfc5af362b6c0b883729257f3e76377b56b351`。比对 [前版 2310.04743v1](https://arxiv.org/html/2310.04743v1)，321,247 字节，SHA256 `7dde0acceee9b0059f459b9a5641d0f87f59f1ab51d39c8e4c330df064e91afb`。修订加入 CSQA/HotpotQA 对照，显示显式中间依赖的收益随题型而变。。

- Replacement #400 · [2310.11451v2](https://arxiv.org/html/2310.11451v2) · 272,932 字节，SHA256 `9e758cf92421b78f1079bb36e937e53c8113db2b3bd9472a5f3c135dc949d746`。比对 [前版 2310.11451v1](https://arxiv.org/html/2310.11451v1)，227,122 字节，SHA256 `2dcc2a03c4f4c8b069b742610b6c29d2c968514aa5cbc27b8bd3c0d22e986892`。参数敏感度选择补入更大 teacher 与蒸馏参考，迁移效果仍须与所付适配成本分开。。

- Replacement #416 · [2312.00025v2](https://arxiv.org/html/2312.00025v2) · 330,976 字节，SHA256 `9f12e1448fb932ab4088d7f5e4d2ada0e75225ee44c761c0907a919902f263a0`。比对 [前版 2312.00025v1](https://arxiv.org/html/2312.00025v1)，114,116 字节，SHA256 `9611c4df5e955793c672639972c3df59cc09ab562761a98ce934290092e80f3a`。精确推理和参与方的机密目标需要分别验收，扩展模型支持的证据不自动扩大威胁域。。

- Replacement #422 · [2312.13286v2](https://arxiv.org/html/2312.13286v2) · 360,973 字节，SHA256 `221070e68c3f1f707b34ab47a0fa6b30d3036600ac71a3eeec4a5089b8eb8d91`。比对 [前版 2312.13286v1](https://arxiv.org/html/2312.13286v1)，335,937 字节，SHA256 `f2da861f4fdb8120be2079a08b27985d88b60ce6aee7c03b955bf53b233d37d9`。同家族补入带标注的指代表达定位条件，通用与专项模型不可混称。。

- Replacement #445 · [2402.07818v3](https://arxiv.org/html/2402.07818v3) · 735,450 字节，SHA256 `18680243f0a27c8e10c358cb14a40c0b86bd2747460dea3ad0337829f9dd94e3`。比对 [前版 2402.07818v2](https://arxiv.org/html/2402.07818v2)，569,611 字节，SHA256 `770539c0c86b637f3759df3c8929b7b91aa3e2024703d15998d46391a10c80ca`。分阶段更新活跃参数的收益取决于固定率刷新、数量增长与保留规则，不能合并归因。。

- Cross #328 · [2405.05081v1](https://arxiv.org/html/2405.05081v1) · 969,162 字节，SHA256 `122ff10b8ebe2ff774af4026f35b978850bc68c4c161459c2637a84c209284bf`。观察相关或标签重尾时，训练样本数、有效样本块数和稳健损失是不同条件。。

- Cross #334 · [2405.05190v1](https://arxiv.org/html/2405.05190v1) · 593,785 字节，SHA256 `036395cfb00960c19b00004bfdbc9f3801a8f019a4457cfedf7c81ecd226a6c4`。能访问测试输入的 transductive 误差可以支持 PAC 学习，但需要独立验证和样本开销。。

- Replacement #471 · [2404.01714v2](https://arxiv.org/html/2404.01714v2) · 791,977 字节，SHA256 `4473d3b19db163e2a2177394df230f3c34139d34e4cbea445e2aa82d3514358c`。比对 [前版 2404.01714v1](https://arxiv.org/html/2404.01714v1)，791,931 字节，SHA256 `64bef3d1d4ab1a80fdcda64480f54994c7bcedc617f6a1c1f0d4b7a85371b615`。同一当前归一化最大值可通过不同次序写出，但进入下一步递推的状态不同。。

- Replacement #515 · [2405.04032v2](https://arxiv.org/html/2405.04032v2) · 427,675 字节，SHA256 `44272f2eaf2c67789554b8dd3bfecea654d5739b83461627341615e31a6bccaa`。比对 [前版 2405.04032v1](https://arxiv.org/html/2405.04032v1)，269,261 字节，SHA256 `4e2d8a6b372bce16b6b4525b93dddaf9297c0b9b13368472a8112e01c30d4cb5`。v2 补齐 ICL—梯度近似的前提和多次运行的不确定性，标签保护与样本内容仍须分开。。

- New #31 · [2405.04623v1](https://arxiv.org/html/2405.04623v1) · 281,305 字节，SHA256 `2183edc91037aeb85a41fed9a26e59d64de79f85c24ae8b9a72d298f37a3e23c`。§§2–2.1/Table 1、§3/Figs. 2、5。比较选定的 OpenCLIP ViT-B/ViT-L、LAION-400M 与 LAION-2B 训练配置，在同一组 597 张已同意用于研究的受控中性图片及 8 个预定标签上观察有害归类差异。不同模型与标签族的变化并不同向。训练语料构成、训练配置和标签菜单未被数据量这个变量单独控制，不能推出扩容造成差异或把聚合行为归到某个个体。FAccT 后续正式发表为同稿的出版角色。

- New #46 · [2405.04674v1](https://arxiv.org/html/2405.04674v1) · 545,864 字节，SHA256 `a57f1ad9662d26f1046b3e1e5d287e933feaa69f5a444e47eaff7184e49055ef`。§§3.2–3.3、6/Algorithms 2–3、Table 2。ZenDB 由单文档层级结构及跨文档模板给出候选语义子树，在规划里按选择率和 token 费用调整候选求值顺序，单文档多条记录另有多元组路径。Table 2 用 GPT-4-32k、三类模板化语料的文档/查询比较整文与检索基线。抽取依赖解析、样式和模板覆盖，质量与端到端花费用同一人口复核，不能将 LLM 预测直接等同于精确 SQL。

- New #50 · [2405.04682v1](https://arxiv.org/html/2405.04682v1) · 255,295 字节，SHA256 `27e739c0cfa49aa6d45576ddf5a87c32ea86c5d836f3ac660558873db0970869`。§3.1/Fig. 3、§5/Figs. 5–6、Table 1。把场景描述按时间对齐到 latent cross-attention，比较整段合并描述、分场景独立生成再拼接。ModelScope/Lumiere 有只改推理条件的对照，继续训练的同协议对照只在 ModelScope。场景文字遵从、可见连贯、人评图像质量和计算各从实际指标理解。实验预先给场景及时间边界，不能推出任意故事连贯或采样加速。

- New #141 · [2405.04883v1](https://arxiv.org/html/2405.04883v1) · 339,078 字节，SHA256 `41c788ccdc8b21bc154e763432e66780bf59730f9384623a1a2d693f9e27ed8d`。§§3.2–3.4/Tables 5–8。在 ImageBind、InternVL 与两类 CLAP 等配对上，用训练的投影在共享模态替换读出，或加权组合对齐后的表示。Table 6 仅顺序路线的音频到文字在 AudioCaps/Clotho 可更强，带并行组合在给定图文检索上有另一组收益。检索方向、模态与投影训练人口均是接口约束，不能套成免费且全项提升的通用替换，也不涉及分子或科学应用。现行页 v2 保其后到 ICML 通知，采用限定 v1。

- New #304 · [2405.05253v1](https://arxiv.org/html/2405.05253v1) · 166,585 字节，SHA256 `91723d59ea4a643d06ae69eb57fad458f196585dd1b0708a8936f52fd2e18b7c`。§§3.3、4.1/Tables 1–2。同一组 150 条入门编程反馈由一位专家与 GPT-4 共评三个判断维度。模型裁判总体较宽松，但不同 rubric 的一致性不同。Table 2 上好示例觉察与完整性的 κ 分别为 0.22 与 0.48，Table 1 的打印合计及觉察项和 Table 2 并不完全可复算，因此保两表各自指标，不重新拼成精确总体值。只作为良性教学反馈的评判误差，不能代替单条放行。

- New #240 · [2405.05118v1](https://arxiv.org/html/2405.05118v1) · 2,995,838 字节，SHA256 `703bcb7197ae80f7f5689edab98a0cd1cdf59ba0ebe4fbe2b5c074be63c12730`。§§2.3、3.2、4/Figs. 20–23、5.4/Figs. 28–29、6.6、8。输入和输出 view 声明 buffer 与索引集合的关系，计算保持规约语义，再用可调参数决定层级 tile、缓存与线程映射。原论文实测的是 CPU/GPU 上若干 CNN 热算子，对 cuBLAS/cuDNN 等有得有失，可调框架为每种算子、硬件与输入输出条件设置独立的 12 小时调参预算。旧 2016 MDH 只有半形式化且限 OpenCL，本次采用算子/调度分离和跨区域搜索的新增证据。实验边界不包含多算子融合、稀疏输入或模型端到端吞吐。早期 2016 工作与后来的 TOPLAS 短版是不同角色。[作者的出版谱系](https://mdh-lang.org/) · [TOPLAS](https://doi.org/10.1145/3665643)

35 个论文候选的当前官方 abstract 页面均 HTTP 200，轻量核当前摘要/Comments 与撤回、勘误、实质修订信号。未见候选版本已撤回的官方说明，采用仍限定至列表所示版本。

## 未新入选及身份界线

- [N2 ViT NTK 2405.04536v1](https://arxiv.org/abs/2405.04536v1) 提交 03-15 后直到目标公告批出现，[IEEE DOI](https://doi.org/10.1109/ICASSP48485.2024.10447479)出版方记录创建 03-18，发表 April 14，与 [ICASSP #8965](https://cmsworkshops.com/ICASSP2024/papers/accepted_papers.php) 作者/方法一致。五月首 arXiv 层无具名新差额。
- N38 2405.04655v1 多国的文化常识测量，具体语言、提示和标注的人群影响清楚，主要语料切片/表现，不提供可归因的模型机制。N57 2405.04702v1 共享环境 blame 用已知多 Agent RL 控制和分摊，默认非语言模型、非具备工具和权限的工作流。N65 2405.04717、N110 2405.04819、C324 2405.04912 和 N297 2405.05237 为遥感/领域研究或暂缓的 AI for Science，保原榜身份。
- N76 2405.04753、N78 2405.04756、N225 2405.05075 含攻击中心议题。按范围排除，不采用操作、载荷或复现。N115 2405.04825 的所有权主张用 attribution 标签作可见信号，缺足以授权所有权归属的验证层，只保防御范围筛选。C339 2405.05244 的防护检测挑战给两种场景和规则，没有同域新检测结果。Meta RadOnc-GPT 只收早期临床应用标题与角色。
- N84 2405.04765 以小图像 FL 模型和台架验证低内存，未把确定新模型系统开销从被剪网络、客户端训练法与器件差异中分开。N165 2405.04942 社交推荐降噪，非本主线。N208 2405.05027 StyleMamba 用条件 SSM 加速风格任务，比较未单独归因序列模块，既有风格代理的专用结果。N294 2405.05231 DiskGNN 的磁盘页、特征采样和归纳 GNN 路径只支持稀疏图训练，没有 LLM 的同一运行状态消费。N302 2405.05248 角色式谈判为模拟人格和假设性偏好，保评价人口，无独立工具作用。
- C315 [2405.04620v1](https://arxiv.org/html/2405.04620v1) 重解释状态折叠为路径积分，§§3–4 提方案，没有可辨别的缓存消费/效果对照。C327 2405.05025 是方法综述；C318 2405.04778 已显示 ICIP 2023 前序正式版本，原用途也只是人脸专用重建，不为其恢复首分钟。
- R356 [v2](https://arxiv.org/html/2301.11774v2)→[v3](https://arxiv.org/html/2301.11774v3) 旧已具固定 reward 潜分布、置信集成与 v3 Figure 6 两项对照。核心式和人群扰动测试保旧，修正文措辞/引用；R359 [v2](https://arxiv.org/html/2303.03593v2)→[v3](https://arxiv.org/html/2303.03593v3) 改 PyTorch/Keras/MXNet 原叙述的已限未测外部框架，没改转换学习路径。
- R396 [v1](https://arxiv.org/html/2310.06771v1)→[v2](https://arxiv.org/html/2310.06771v2) 重点核防御：v2 把原 Appendix A.2 的 zero-out 邻接提到 Theorem 1.1 脚注，补 LTI 证明解释及 DP-SGD 有放大/对比方法无放大的明示。既有 Theorems 2.1/2.2/3.1 和对比结论仍在；保隐私范围澄清，不重复采用。
- R415 [Spice-E v3](https://arxiv.org/html/2311.17834v3) 与 [v4](https://arxiv.org/html/2311.17834v4) 去版本样式后方法与结果相同。R448 [ToDo v2](https://arxiv.org/html/2402.13573v2)→[v3](https://arxiv.org/html/2402.13573v3) Fig.3 的 caption 增加 seconds 解释，没有新曲线或评估人口，不引用为新吞吐数。R467 [v1](https://arxiv.org/html/2403.19024v1)→[v2](https://arxiv.org/html/2403.19024v2) 增补车辆对称的变换示例与结构说明，已有非对称奖励的控制方法/现有开环工况，未建立新 VLA 部署路径。
- R468 2404.00566v2→v3 只有致谢；R479 2404.08354v2→v3 补 SMATCH 相关既有文献定位，早已同一局部限制；R495 2405.01008v1→v2 作者机构；R496 2405.01379v1→v2 明确 Isabelle/HOL 及文献，原有检验图/对照保持；R508 2405.03279v1→v2 作者顺序归属；R522 2405.04312v1→v2 精确提取核心相同。
- R525 [DeepSeek-V2 v1](https://arxiv.org/html/2405.04434v1)→[v2](https://arxiv.org/html/2405.04434v2) 正文、公式和表格对照，差异局限为修订框架标记、结束模板。保原先发布，独立可核本日 README 阶段不重计架构。R445 [v4](https://arxiv.org/abs/2402.07818v4) 次日原榜，已排出本窗。
- Microsoft YOCO [作者目录](https://www.microsoft.com/en-us/research/publication/you-only-cache-once-decoder-decoder-architectures-for-language-models/)显示月份、内嵌书目日期 05-07，Page JSON datePublished 2024-10-09T21:09:57Z，引用 arXiv ID / DBLP。未见独立正文附件，当窗之前日期的此 URL CDX 未命中。官方 unilm YOCO 两个初始提交作者/committer clocks 分别 UTC 05-09 01:20 和 05-08 18:20（均 BJT 05-09），未作为首公开时间或性能支持。日期归 arXiv v1 的同期 New 栏，不把 05-10 交叉列当重发。
