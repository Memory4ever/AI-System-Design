# CV/RO及系统主题的最后有界补检

实际从已存Nov10官方首日标题中，按多模态foundation/生成、WorldModel/VLA、Transformer表示及服务大模型硬件/状态主题，选63个尚未读题摘的相关/含糊线索；非317篇CV/165篇RO全类队列，也不把其余宽标题都变closure。完整题摘保CVRO_SYSTEM_SUP_AB.json；以下仅贡献门，Y仍须公开/notice/评分及相应必要证据。分批落判不等63均已完成。

| ID | 门 | 具体判断 |
| --- | --- | --- |
| 2611.12886 | Y | 工具调用后的证据缺陷不能只拟合teacher输出→GD-GRPO使返回观察成为依赖，OG-MOPD中途修动作后从修复observation蒸馏→teacher信用需连可见状态资格，不是只多teacher组合 |
| 2611.12885 | Y | 演示缺少当前世界反馈→仿真排练反馈写TaskMemory而非weights并冻结隔离部署→ICL训练支出与真实机器人部署可见输入需分开，具体world-in-loop替代训练路径 |
| 2611.12883 | Y | 冲突模态中注意偏好不等可信性→具名arbitrationheads双向干预改变依赖→信任优先级可在推理时控制，但因果定位/校准迁移需必要核 |
| 2611.12870 | Y | 视频预训练对齐不能默认经action学习仍保留→固定预算改变language/video/action监督与ego/UMI组合→WAM数据监督质量与动作泛化的可比取舍 |
| 2611.12069 | Y | 混分辨率视频质量失败不必固有→每query读本resolutionKV、混latentdecode与自动HR定位分别处理失配→质量/算力新折中而非只4.8x数字 |
| 2611.12042 | Y | 少步压缩将scene/glyph组织挤在短轨迹→条件denoisingfield的localresponse路径正则并做跨模型系数/监督对照→具体fewstep训练机制，非仅新文本图像任务 |
| 2611.11890 | Y | SSL多head不能保证空间分工→两种无标签区域对应focusingloss显式改变head空间选择/多样性→representation训练可控制head specialization，机制必要核不只segmentation指标 |
| 2611.11875 | Y | 逐head重要性不等集体贡献→同规模联合消融、MLP-only适配和跨层短程组合反侧→pruning/解释不能按单head重要性或单hop距离排序 |
| 2611.11873 | Y | 候选box覆盖不等可泛化selection→固定proposal/interface单因素控制下OOD头远逊coordinate decode且proposer不能补→模块分解的失效边界有具名受控反证 |
| 2611.11824 | Y | sourceprompt改善不保证每target有效→冻结/适配四branch以localconfidence与targetcollectionfrequency共同仲裁、系数不在线更新→保留pretrained分支的推理适配替代条件 |
| 2611.11678 | Y | LLM语言接口与连续几何parameterization失配→B-splinepatch的层次语义scaffold保局部detail和独立编辑→生成表示可编辑性的新接口，而非只3D应用指标 |
| 2611.11510 | Y | 接近landmark不等识别目标→替换同landmark邻物体后停点不变、画map与SFT单用无效共同有效→导航success不能代替referentgrounding的受控失败边界 |
| 2611.11500 | Y | worldmodel动作不必运行未来视频迭代生成→单次cleanlatent骨干配训练期futuredepthtoken、部署移除readout→生成先验与动作推理路径可分离的明确替代机制 |
| 2611.11320 | Y | patch相似度entropy不保证feature方向覆盖→rank-guided合成/选样与block自对比→datafree校准不能以数值分散替代方向覆盖 |
| 2611.11136 | N | LLM构建游戏+privileged programmaticexpert给BC数据是现有合成监督组合；完整AB只有150.3h/跨engine指标，无新数据生成机制或已识别旧评价混杂/成立条件，不因VLA名称与零人工收 |
| 2611.11058 | Y | 离散adaptive token删点导致噪声梯度→virtualslots连续插值守attentionmass且端点复现grid→可训练tokenization及离散部署质量/预算新机制 |
| 2611.10717 | Y | iterativediffusion中cyclecost/contentleak无法仅styleprompt解决→IPcrossattention重排与negativecontentguidance→具体condition路由/抑制内容泄漏的生成替代机制，待核操作与反侧 |
| 2611.10678 | Y | 成员判别器不只事后确认泄漏→其信号作条件生成、对抗梯度与parallelbranch提取→判别访问可转训练样本恢复的新隐私攻击路径 |
| 2611.10672 | Y | 异构teacherlogitoffset/scale不应逐样本硬匹配→centeredsoftmax方向与batch关系contrastive目标配非对称augment→异构distillation传关系而非原值的替代设计 |
| 2611.10632 | Y | world预测/最终action监督不充分约束中间表示→非EMA稳定worldlatent与velocityspace单步多模态planner/stopgrad视觉对齐→world-action接口及采样路径的具名替代机制 |
| 2611.10575 | Y | 单模态各能解不代表joint能绑定role→同图/句component预测与directjoint/模块重组控制出现44.9ppgap→VLM融合错误不能仅归视觉或语言组件 |
| 2611.10559 | Y | 额外几何证据不保证增益→固定expert表示改注入时机/interface与破坏测量，同模型退步且跨模型异号→工具evidence信任需核receiver与reliability |
| 2611.10528 | Y | activation可steer不等下游API可用→两不同leakage方向编码为一次boundedpixel扰动、推理无内部访问→隐私保护的编译/部署边界有新机制 |
| 2611.10509 | Y | 保chainrule的hypernetwork不必quartic参数→按输出neuron tokenize及token-space五crossattention替代MLPbody，参数不依赖targetwidth→模型生成参数的架构缩放边界 |
| 2611.10497 | N | 多通道成像ViT的contexttokens去相关+sample调制在cell/satellite分类提高；完整AB未建立multimodal/foundation主线或新的通用模型成立边界，不能因memory/Transformer词把多通道领域encoder组合自动准入 |
| 2611.10448 | Y | 高sparse下近似补偿不准→querygroup代表定位individualkey，非关键KVcluster且variance校weight→trainingfree视频DiT近似注意的质量/预算新机制；arxiv原件不触及受限Hunyuan会话 |
| 2611.10392 | N | 统一15dataset/actioninterface与diffusionproposal→ranker→worldimagining→visualrank为常规模块组合；AB只互补消融/其他proposal可用，无具名新执行机制或旧评价混杂，不能因worldmodel框架收 |
| 2611.10382 | Y | 合理lesson不代表可保留→同source/context有无memory的distribution shift与source-rolealignment过滤，可强化错误action→memory准入有直接可执行因果probe资格 |
| 2611.10344 | N | 独立视角新benchmark/23模型类别难度与geometryaugmentation提高，没有明确受控的旧评价混杂或新融合机制，不能把perception难度分类称长期设计反证 |
| 2611.10160 | Y | 更好reconstruction不等更可diffuse→latent频谱偏差与decoderartifact分开，pretrainedcritic抑高频+单步velocitydecoder→tokenizer需按生成消费而非重建单目标设计 |
| 2611.10013 | N | 单仓库视频/静态Gaussian数字孪生的探索和vendor失败，未评估unseenworldextrapolation且以脚本填补；现有商业模型应用/清理像素取舍不是本主线新worlddynamics机制或充分受控边界 |
| 2611.09964 | Y | 全数据/zeroshot排名不认证适配效率→固定演示与训练steps网格、冻结VLM比较预训练耦合反侧→VLA选择须同时核demonstration/compute budget与组件可适配性；公告/早稿日期另核 |
| 2611.09951 | Y | 暴露相关视频不等引用/联合证据充分→相同boundedlocalwindow人机轨迹与localization/QA对照定位retrieval-to-groundinggap→多轮检索不能以已看reference代替最终证据消费；日期另核 |
| 2611.12382 | Y | 离散轨迹直接输出较弱不等其无用→同表示转为continuousplanning条件反而提高→动作token的condition/commit角色有直接反侧 |
| 2611.12286 | Y | 离线/endpoint蒸馏缺studentvisited与中间ODEstate→每flowstep从路由teacher取detachedlocaltarget并mask有效chunks→动作流蒸馏的可见状态与监督粒度新接口 |
| 2611.12102 | N | temporalabstraction+原featureknowledgepreservation属于常见posttraining目标组合，AB只总success/generalization提高，未具名新训练机制、独立条件或受控旧解释反证，不能因foundationmodels用于robot自动收 |
| 2611.12038 | Y | 扩散补背景不可当实测地图→generatedprimitive带provenance且禁入pose/观测优化，真实显露后独立重建→worldstate中hypothesis与measurement分流及重采用的具体可执行机制 |
| 2611.12806 | Y | 单核心PDF§3.2 pp5–6已定位canonical fingertip geometry/幅值模板、五轴token地址与physics-specific浅MLP/sharedHaT的异构接口，见ONE_CORE_GATE；不因foundation词收，不授完整Methods或无sensor约束 |
| 2611.11941 | N | codingagent在物理仿真迭代完善翻转技能/graph代码的任务应用，AB无新自主执行、反馈或跨场景训练机制；24.7→95.0及物理演示本身不足 |
| 2611.11869 | Y | 坐标等变不等physicalrelation充分→matchedframes/globalpose/contactrelocation与移除厚度制造不可辨识输入→worldmodel action表示要保后果区别且frameuncertainty有具体失效条件 |
| 2611.11798 | Y | raycontext与几何alignment各自不能解appearance/state纠缠→以proprioception对齐联合image-ray、跨相机同state正对→VLA视觉表示不应只追无条件视角不变 |
| 2611.11665 | N | VLMmovabilityprior+GPresidual+层次不确定规划用于roughterrain NAMO，是既有估计/规划组合；AB未给新融合/执行机制或受控通用失效边界，firstsolution标签不足 |
| 2611.11650 | Y | 预训练success/规模不认证新部署适配成本→用flowmatching目标在少量成功demo上probe并对17task实际加数据曲线→离线fit信号可否预测adaptation需求的可检验条件 |
| 2611.11605 | Y | 无显式几何记忆的latentimagination缺可观测视域→frozenonline map条件WM/actorcritic并派生想象progress/contact、FoV惩罚有直接消融→modelrollout需保感知与地图语义接口 |
| 2611.11516 | Y | 安全行车记录造成survivorshipbiased未来→事故/常规混合与bbox监督纠正imminentcollision同时核falsealarm→worldmodel选action不能只验常规视频质量 |
| 2611.11438 | Y | codingagent的数字资源入口能将indirectinjection传到physicalaction且新能力超旧VLA任务集→具名跨数字/物理威胁路径与simulation/实体验证→机器人安全边界不能沿用仅低层VLA任务可行性；安全反侧须必要核 |
| 2611.11085 | Y | visibleflow缺遮挡物体完整运动→全object surface的dense3D轨迹作为跨刚/柔性可操作中间表示与监督接口→worldprediction用于控制需要哪些未见几何状态的新表示选择 |
| 2611.10949 | Y | 滑窗单obs/单action既可拟合多模态也可尖锐单模态→同一精确obs多次query的vinecollection消歧、bestN/expertiteration验证→示范多样性不能从邻近obs外观直接推出conditionaldiversity |
| 2611.10872 | Y | 离线生成humanmotion监督留下learnerstate分布漂移→失败rollout状态重启同reference suffix专家并聚合纠正→referenceconditionedDAgger的状态/意图对齐新数据恢复接口 |
| 2611.10825 | Y | 同routerentropy可为合法phasehandoff或回退→causalrouterhistory区分并在matchedhumancontrolbudget做no-veto反侧→uncertaintygate需绑定transition资格而非单值阈值 |
| 2611.10443 | Y | 单视觉通道适配会覆盖原语义/推理需外部3D→保原path另LoRA空间branch、以actionlossgradient监督tokenrouter→VLA知识保存与动作相关路由具名接口 |
| 2611.10435 | N | position明确largelyuntested/未来researchpriorities，Pareto重排与worldmodel重评是建议而非新证明/机制或修正证据，不为有owner收 |
| 2611.11815 | N | heterogeneousLTI/LQG模仿的控制策略、padding/mask/covariance输入与闭环代价刻画，AB无foundation/VLA/通用Transformer机制新命题；不因用Transformer替stateestimator把一般控制研究纳入 |
| 2611.11098 | Y | neuraldraft过贵不必放弃VLA speculation→dynamicsretrievaldraft、kinematicsacceptance/KVsharing及不规则memory加速协同→需核近似action接受的质量/正确性与硬件对照边界 |
| 2611.11036 | Y | HBF少GPU不等便宜/更高吞吐→fixeddemandSLO与fixedGPU分别建模并扫price/workload→容量offload收益与成本可行域有具体反侧；只仿真不当hardware结果 |
| 2611.11057 | Y | 语法约束不足排语义等价/错误prefix→tokenLLMbias嵌入symbolicrecursive synthesis并语义短路/去等价→统计生成与正确性搜索的执行接口不同于整program候选后验 |
| 2611.10178 | Y | idleKV与跨session共享不应同TTL/LRU→11trace区reuse形态并暴露workload/session/completionsignal→跨storage/engine最小生命周期接口有具名policy反侧 |
| 2611.10315 | Y | 少重做/少prefilltoken不保证每成功goal低能耗→固定恢复策略/cache的boardaboveidle实测同时计failure与成功率→agent恢复预算应按完整goal分母而非已完成工作量 |
| 2611.11113 | Y | 不完整entity假设可引导搜但不能签回答→provisionalname检索与acceptedresult/未解identitycondition回答按DAG分流→RAG候选线索与最终证据消费有明确状态资格接口，需核比常规pipeline的实际差额 |
| 2611.10405 | Y | teacher对negative细序不能只posnegCE/强迫任意gap→boundedminimumgap同时约束pos-neg与neg-neg且远离预测停止→rerankdistillation的具名优化替代机制，非模型榜分本身 |
| 2611.10356 | Y | 跨recommendationstage重复长序列编码→candidateindependentnativeKV接口共享，VM保candidatequery并配cache压缩/分布式storage→encoderreuse从聚合userembedding改为可查询状态的新系统接口，非领域CTR应用 |
| 2611.10011 | Y | objectiveack/completion相同仍可能obsoleteaction→匹配扰动/authority/notice/action轨迹区分，pendingnotice优先guard测试→协作计划更新需证执行接纳而非只receipt；16episode仅局部feasibility |
| 2611.12545 | N | 明确idea/systemdescription且nocomparativeresult；topology/sharingprofile/人主导waveintervention与团队理论组织，不提供新执行机制或已修正设计证据，不因状态术语收 |
