# 2024-10-02 论文来源与筛选

目标日北京时间 2024-10-01。原 [Tuesday 公告](https://web.archive.org/web/20241001193459id_/https://arxiv.org/list/cs/new) 的编号与精确 arXiv 版本为证据身份。题摘文与 exact 正文已用于该日，原始路径见[来源侧记](SOURCE_NOTES.md)。

## 可复算的候选定位

| 原位 | 精确版本 | 技术判断 |
| --- | --- | --- |
| New #9 | [2409.18980v1](https://arxiv.org/html/2409.18980v1) | DOM 解析和由节点位置派生的布局序列可让可见界面结构的错误独立于生成字符串分数。 |
| New #23 | [2409.19001v1](https://arxiv.org/html/2409.19001v1) | 改变选中指令的注意力质量，比追加措辞更直接，但需要单独验收同层副作用。 |
| New #32 | [2409.19019v1](https://arxiv.org/html/2409.19019v1) | 组合子问题所需文档数量和无答案条件可分别验证，而非只随机生成问答。 |
| New #35 | [2409.19024v1](https://arxiv.org/html/2409.19024v1) | 有不一致、模糊或低区分度的偏好对时，将清洗和 reward consumer 分开才能辨别指标改变。 |
| New #44 | [2409.19044v1](https://arxiv.org/html/2409.19044v1) | 同训练数据下，逐步扩深能使预训练损失近似的模型在受控推理任务上出现不同结果。 |
| New #74 | [2409.19128v1](https://arxiv.org/html/2409.19128v1) | 代表点选择改变数据分布，修正类权重可与 coreset 大小分别实验。 |
| New #88 | [2409.19150v1](https://arxiv.org/html/2409.19150v1) | 把自回归外部轨迹作为计算资源时，局部决策树的表达界与单步容量界分开。 |
| New #141 | [2409.19256v1](https://arxiv.org/html/2409.19256v1) | 将跨角色数据交接与角色内并行拆开，并在同设备池重排权重分片以复用训练字节。 |
| New #148 | [2409.19272v1](https://arxiv.org/html/2409.19272v1) | 条件相关性代理与双向上下文可改变保留片段，但校准和压缩前向有成本。 |
| New #154 | [2409.19289v1](https://arxiv.org/html/2409.19289v1) | 跨层共享 U/V 与层级中间块分工，可让适配的范围和保存成本独立选择。 |
| New #168 | [2409.19315v1](https://arxiv.org/html/2409.19315v1) | KV 滑窗可用 gain-cell 的读乘/覆写组织改变传输路径，但器件和数字外设成本先入账。 |
| New #180 | [2409.19345v1](https://arxiv.org/html/2409.19345v1) | 相同训练集能插值时，测试误差仍依赖模型内可学信号与噪声相对量。 |
| New #187 | [2409.19375v1](https://arxiv.org/html/2409.19375v1) | 测试样本估类别高阶统计与可选人工反馈的采用边界分开。 |
| New #206 | [2409.19422v1](https://arxiv.org/html/2409.19422v1) | 即使两模态边缘分布匹配，共享成分仍可能有不同的变换身份。 |
| New #207 | [2409.19425v1](https://arxiv.org/html/2409.19425v1) | 保留各自预训练编码器，通过 CKA 筛选、配对数据和分别 MLP 投影改变对比预训练的经济性。 |
| New #225 | [2409.19458v1](https://arxiv.org/html/2409.19458v1) | 在同一邻域的 projected gradient/Loss 近似可减少重训子集次数，再用实际训练核验。 |
| New #242 | [2409.19488v1](https://arxiv.org/html/2409.19488v1) | 跨 job 配额由共享约束下的近似 latency utility 决定，快测和慢调是两个时钟。 |
| New #254 | [2409.19510v1](https://arxiv.org/html/2409.19510v1) | 直出译文与先产转写再译是不同的上下文/时延协议。 |
| New #302 | [2409.19603v1](https://arxiv.org/html/2409.19603v1) | 将少量上下文帧的语言状态与更多帧的局部时序 mask 输入分离。 |
| New #303 | [2409.19605v1](https://arxiv.org/html/2409.19605v1) | 同一 pair loss 下改变抽样与 sigmoid 局部斜率，影响有限可解模型的迭代误差。 |
| New #308 | [2409.19611v1](https://arxiv.org/html/2409.19611v1) | 旧 LoRA 的保存与新任务实际调用是两类决策，可让相互干扰可测。 |
| New #343 | [2409.19681v1](https://arxiv.org/html/2409.19681v1) | 在受控蒸馏中，时间端点、teacher solver、学生混合系数和 step 条件是可单独干预的约束。 |
| New #374 | [2409.19745v1](https://arxiv.org/html/2409.19745v1) | 权重可以在校准后静态折叠，但 proxy 选择和任务外失效要单独监测。 |
| New #410 | [2409.19817v1](https://arxiv.org/html/2409.19817v1) | 一个统一温度掩盖 token 处不同置信漂移，保持原 argmax 的校准目标可单验。 |
| New #445 | [2409.19886v1](https://arxiv.org/html/2409.19886v1) | 多个模型在同 query 上都能成功时，学习归一化匹配可避免只监督唯一赢家。 |
| New #496 | [2409.19984v1](https://arxiv.org/html/2409.19984v1) | 固定同一个真正联合分布可以换分解顺序，但两种实际接口估计的条件分布未必一致。 |
| New #505 | [2409.19998v1](https://arxiv.org/html/2409.19998v1) | 近似 iHVP、是否接近稳定点和参数影响与行为影响的映射是三种独立失败。 |
| New #531 | [2409.20059v1](https://arxiv.org/html/2409.20059v1) | 以 scorer 选偏好会锚定评价标准，其他词面/神经指标需要独立验证。 |
| New #579 | [2409.20163v1](https://arxiv.org/html/2409.20163v1) | 先采样结构化关系和事实，再渲染用户消息和答案，可减轻生成测试题的事实漂移。 |
| New #639 | [2409.20303v1](https://arxiv.org/pdf/2409.20303v1) | 多模型上重测若干原提示效应时，工具必须把任务采样、统计及模型版本分开。 |
| New #653 | [2409.20361v1](https://arxiv.org/html/2409.20361v1) | 将两种 outlier 分开决定近似、权重量化和还原轴。 |
| New #687 | [2409.20434v1](https://arxiv.org/html/2409.20434v1) | 扩写问题的向量期望和区分文档身份的指纹有两个检索角色。 |
| New #702 | [2409.20476v1](https://arxiv.org/html/2409.20476v1) | GPU aware host API 与 GPU initiated 计算内操作的调用和进度所有权不同。 |
| New #711 | [2409.20500v1](https://arxiv.org/html/2409.20500v1) | 掩码语义和清晰度随位置/时点变，不应直接将一次 cross-attention 当稳定对象区域。 |
| New #728 | [2409.20537v1](https://arxiv.org/html/2409.20537v1) | 对齐视觉/本体输入 token 协议，任务输出和控制条件仍由机器端的 head 拥有。 |
| New #731 | [2409.20550v1](https://arxiv.org/html/2409.20550v1) | 仓内 API 名称和依赖关系引用错误可独立于功能测试诊断。 |
| New #743 | [2409.20566v1](https://arxiv.org/html/2409.20566v1) | 高分辨率文字图像、合成 caption 和 SFT 对 grounding/multi-image 提供的证据应分布保存。 |
| Cross #804 | [2409.20007v1](https://arxiv.org/html/2409.20007v1) | 合成语音文本配对与后训练已有 text LLM 的目标可分开。 |
| Replacement #901 | [2308.14007v2](https://arxiv.org/html/2308.14007v2) | 新版明确张量切片的存储身份，以及跨 crossbar 时何处物化数据。 |
| Replacement #927 | [2311.09758v3](https://arxiv.org/html/2311.09758v3) | 新增以另一套对话数据训练的 router，同语料／跨语料分工与计算成本一起比较。 |
| Replacement #930 | [2311.17041v3](https://arxiv.org/html/2311.17041v3) | 为已有跨域 narration 加编码分布诊断与两个开放多模态基线，显式保 context 限制。 |
| Replacement #959 | [2401.10065v3](https://arxiv.org/html/2401.10065v3) | 新增 code-only／text-only 底座和扩展逐模型消融，使 code 格式的收益条件可核。 |
| Replacement #963 | [2401.11374v2](https://arxiv.org/html/2401.11374v2) | 以超曲空间内分层条件配对的额外消融检查原模型。 |
| Replacement #987 | [2402.10612v2](https://arxiv.org/html/2402.10612v2) | 由跨语言一致性扩为跨模型一致性及混合门控，并单列 LLM 调用与检索代价。 |
| Replacement #988 | [2402.11161v2](https://arxiv.org/html/2402.11161v2) | 新增独立预测规则和题型分布，再与原词面特征共同拟合最终判分。 |
| Replacement #995 | [2402.17717v3](https://arxiv.org/html/2402.17717v3) | 将系统提出的澄清条件留给人选择，再检查后续输出与参考的差。 |
| Replacement #1077 | [2405.19425v2](https://arxiv.org/html/2405.19425v2) | 保组长时更换内层模型和去掉协作组件，比较质量与代价。 |
| Replacement #1090 | [2406.07791v4](https://arxiv.org/html/2406.07791v4) | 新增双向逐步 AIC 分析，以分层对照区分模型、任务、答案质量差与长度。 |
| Replacement #1102 | [2406.10851v2](https://arxiv.org/html/2406.10851v2) | 前置 whitespace 的概率归属可变，但更合实验观察条件不必拟合更好。 |
| Replacement #1106 | [2406.11263v2](https://arxiv.org/html/2406.11263v2) | 用额外模型和位置实验校准旧 ROME 分母异常的适用范围。 |
| Replacement #1113 | [2406.12585v2](https://arxiv.org/html/2406.12585v2) | 增 MMLU 的组合规模和翻译/摘要对照，检验额外模型成本的适用边界。 |
| Replacement #1206 | [2409.03256v2](https://arxiv.org/html/2409.03256v2) | 增加各阶段 epoch 损失读数，观察给定训练配置下变化并保留独立的动作验收。 |

## 日期与重复关系

- C804 [2409.20007v1](https://arxiv.org/abs/2409.20007v1)主分类 eess.AS，不能只靠 Cross 重复日期。唯一 v1 提交 09-30T07:01:21Z，截止前，依 [当期规则](https://info.arxiv.org/help/availability.html) 最早公告界 10-01T00:00Z；精确 [DataCite DOI](https://api.datacite.org/dois/10.48550/arXiv.2409.20007) 同身份 `arxiv.content`, `findable`, `registered=2024-10-01T03:39:59Z`。可能期间全部在同一个北京时间自然日。当前 DOI 模型既不证明首公开正文处处相同，也不为别的 Replacement 日期赋权。
- N44 MIDAS [NeurIPS 2024 原刊](https://proceedings.neurips.cc/paper_files/paper/2024/hash/837bc5db12f3d394d220815a7687340c-Abstract.html)为后续正式发表；精确 v1 唯一提交 09-27T17:58:21Z 晚于当天 EDT 截止，目标日公告且 [DOI](https://api.datacite.org/dois/10.48550/arXiv.2409.19044)登记 03:15:08Z。后到 [2512.08819](https://arxiv.org/html/2512.08819v1#S3) 是 MIDAS/LIDAS 演进，对 Ch17 可复用；不拿后作代替本日实验。N242 Faro [ACM EuroSys 2025](https://doi.org/10.1145/3689031.3696071) 与 [作者组发表目录](https://distproto.web.engr.illinois.edu/paper.php)是同家族，正式会议日期在后。本日 [DOI](https://api.datacite.org/dois/10.48550/arXiv.2409.19488) 03:26:37Z，与 09-29 唯一 v1 提交独立。
- N728 HPT 有 [初次代码对象](https://github.com/liruiw/HPT/tree/53dbfce)时间 09-29T13:21:35Z，README 已含多 embodiment 至共享表征、样例和 checkpoint 链但没有 exact 受控正文。对象时间仅证内容时序，不能当网络可见时刻。次一对象 [f0b8571](https://github.com/liruiw/HPT/commit/f0b8571) 10-01T02:21:27Z 只接 arXiv 链。正文 N728 采用独有受控测量解释，不把算法在本日发明绑到 preprint。N743 MM1.5 [Apple 原刊记录](https://machinelearning.apple.com/research/mm15-methods-analysis-insights)标 ICLR 2025，同家族；[精确 DOI](https://api.datacite.org/dois/10.48550/arXiv.2409.20566)的 v1 提交 09-30T17:59:34Z 与登记 10-01T03:54:25Z 同原榜。没有以出版题名为能推的开源模型权重。
- N76 VAB [PMLR ICML 2024](https://proceedings.mlr.press/v235/su24b.html) 07-21–27 原刊公开，视觉条件的 audio masked pretraining、迭代生成和检索/分类已经在原正式论文。10-01 arXiv 新列不重复算，未找到同主题新比较。N639 [原 v1 PDF](https://arxiv.org/pdf/2409.20303v1) 2,021,785 B SHA256 `c364b1155fe35fdfed6b4cdef149ac6da66e04e03f58688feb82ffd0f963221a`，HTML 404 后用精确 PDF，未用同题转载。
- R1206 [09-07 已收 E2CL v1](../../../09/07/README.md)的纠错轨迹与 v2 的 App.C.2/C.3 额外分析分开。R940 Chat-Scene 显示原 v4，09-28 报告已证 v3 从 RGB 追踪；v4/v3 的可见长正文逐行归一差分为 0，结构和原图表已存在。R1048 Trio-ViT v3/v2 同型主要正文规格化差分为 0，数值与动机未当新方法。
- R1240 Archon v4/v3 从已有版只加 Fig.2 文本阐释，调用/模型数路径原有；更早 [09-25](../../../09/25/README.md)和 [09-28](../../../09/28/README.md)对应独立原证。R1218 CLOVER v2 的摘要及计算术语澄清，限制原闭环验收；[09-17 v1](../../../09/17/README.md)已有模型与方法。R1224 TRIM v2/v1 核关联 code/project 链及少量措辞，[09-19 v1](../../../09/19/README.md)已有方法。
- R1039 CONQORD v3/v2 文本改引言/代码链接，R1115 CoT 蒸馏 v2 加文献解释与训练早停细节，没有独立新对照，R1237 divergence calibration v2 主要基金段，R1262 v2 归一差分为非语义字符与页首，均不重计。R1107 Base-Rate v1 §3.3/T2 已包含四种 Nvr-X 最小准确率，新版把 CF 不消除以及定义重写，并无按新 Nvr-X 机制另计。R1122 tool retrieval v2 的 iterations/embedding 窄比较和 v1 已有主体，原下载不作新工具控制权限。R1173 标明新增 GPT-4o，不能仅凭摘要或新模型名字外推任意恶意仿真；保身份与防御边界，不用操作性内容。

## 代表排除与来源止点

| 身份与入口 | 本次理由 |
| --- | --- |
| N3 .18971；N15 .18989；N89 .19151 | 比赛目标的音频分离、早融合及投票共同变化，单一游戏领域 Chat 指标和小语种单次案例未把机制改变从数据或评价单独建立。 |
| N12 .18986；N104 .19177；N174 .19330；N293 .19590 | 临床化验、检查选择、CT 报告和医学机器人在项目边界之外；模态/状态名字本身无准入。 |
| N19 .18996；N186 .19365；R919 .10383；R1257 .16694；R1270 .18169 | 调研索引，不作为技术机制或开放新攻击内容。 |
| N87 .19149、N129 .19232、N205 .19417、N400 .19798、R1005 .08424、R1277 .18708 | 仅留原榜身份。操作性攻击、后门或规避实验不取细节，不把这些身份算作已采用结果。 |
| N46 .19058；C772 .19407；C787 .19750 | 气候、脑信号与天文领域用途在项目的 AI for Science 暂缓范围，主题词不改变准入。 |
| N45 .19051；N53 .19074；N195 .19401；N657 .20365；N739 .20560 | 完整摘要和局部原文的任务分工、RAG、分段视频推断、PDDL 组合给出当前用例，但主要结果依新任务、数据或既有工具组合，未独立换成新部署控制或书章机制。 |
| N258 .19523；N432 .19862；N546 .20094；N567 .20138 | 前者保持神经元选择的机器翻译案例，后几项不以能 map 到多模态/压缩当增量，聚焦在各自目标/样例，未发现超出原候选集合的受控长期变化。 |
| N224 .19457；N261 .19528；N458 .19917；N575 .20154；N691 .20445；N732 .20551 | 普通操控与仿真方向有用，但局部组合、单套数据和任务对照不能分别确认可迁移的长期机制增量。良性 HPT 仍以跨设定独立受控实验和现有模块协议保留。 |

- R1065 [DEEM v2](https://arxiv.org/html/2405.15232v2) 和 [v1](https://arxiv.org/html/2405.15232v1) 精确对读后保 §4.1 Table 5。原榜 text overlap 的 MM-Interleaved 是另外一组作者、在 DEEM 作被测基线。仅采用本次格式反例。

## 独立定点修订与纠错

- R1103 [SamPO v3](https://arxiv.org/html/2406.10957v3)的正文 Table 4 与 [v2 App.I Table 8](https://arxiv.org/html/2406.10957v2)的 Qwen1.5-72B 三项人评与汇总数均相同，只改呈现。R1142 [Recall Fan v2](https://arxiv.org/html/2407.06349v2) Figs.5–6 在 [v1 §§3–4／Figs.3–4](https://arxiv.org/html/2407.06349v1)已经给 Mistral/SOLAR 存在或缺席、人物或地点的同方向比较，新增应用解释没有新机制和对照。两条从候选移除。
- R880 [PRL v3](https://arxiv.org/pdf/2305.18779v3)与 [v2 精确 PDF](https://arxiv.org/pdf/2305.18779v2)实得文本完整对读，所得 111,324 B 文本差仅 arXiv 版本封面戳；HTML 同样仅版本戳。说明标记声称扩充收敛与插值，核所指版本的实际 收敛、插值及附录没有独立语义差分，不因标记重列。
- [R1062 .14251](https://arxiv.org/abs/2405.14251)实际 withdrawn，停止采纳；N185 [新稿](https://arxiv.org/abs/2409.19363v1)与 [早稿 .18617](https://arxiv.org/abs/2402.18617v1)存在管理页重合，题摘的策略学习只在具名多智能体游戏、无新的大模型系统接口，当前不列。C747/C799 的金融与动物医学重复按范围关闭；R1017 是受注明重合的普通机器人控制记录，只保必要状态。R1054 的出版社版本说明没有独立新系统证据；R1242 的 typo 修订不能作为新研究。
