# 2023-04-26 首批非作者准入

复核者：主协调（非报告作者）。校准当窗已具名的候选和排除，不代完整证据、Books、来源验收。

- 独立读实际 [04-25 09:48:18Z 重放](https://web.archive.org/web/20230425094818/https://arxiv.org/list/cs/new)三栏题名与 909 条原位，原件 2019159 字节，SHA-256 `db56a1c22ddaeb1d5ae8f7b56e34610cb3d78e983ae9115ea4e8aadea91d5988`。下列十个 exact v1 题摘都完整核过；台账、官网正文、产品早出和技术比较各用各的证据，不作整宽榜审阅。OpenAI 正文确区分 history 可见、后续训练使用和 30 天滥用审核留存；只采用 2023 当时发布的行为，不纳入「将来 Business」或猜测执行架构。

| 原件/原榜 | 准入范围及待核条件 |
| --- | --- |
| [FSDP](https://arxiv.org/abs/2304.11277v1) #49 | 通过，限旧公开产品以上的新工程论证。定位 all-gather 重叠和 limiter 的显存交换、dispatcher/allocator 的实际设计；不能把同论文不同 workload 视作同配置 ZeRO 对比。 |
| [Pipeline MoE](https://arxiv.org/abs/2304.11414v1) #118 | 通过。布局已经不同，index slice 与节点内 all-reduce 替代全交换的条件要连同复制、路由和 PP 包一起核，不把小骨干吞吐当同规格基线。 |
| [端侧 GPU 扩散](https://arxiv.org/abs/2304.11267v1) #43 | 通过。v1 为 SD1.4、Samsung S23 Ultra、512²、20 步、未 int8，核单 kernel 的比值与输入到解码图的端到端，不能合并后来 Blog 的不同模型条件。 |
| [WizardLM](https://arxiv.org/abs/2304.12244v1) #475 | 通过。分开生成指令复杂度、数量与评估协议，保作者同期 README/正文身份，人工和模型评委不混。 |
| [LLM+P](https://arxiv.org/abs/2304.11477v1) #147 | 通过，限良性模拟域。分有效形式化输入、固定 domain 与 planner 的保证；比较已得 domain 下的三阶段错误，不把 solver 最优转授任意语言输入或真实执行。 |
| [ChatGPT 当时的数据选择](https://openai.com/index/new-ways-to-manage-your-data-in-chatgpt/) | 通过，仅当时用户契约。史册可见性、训练授权、暂留/清除分开，不作为后端隔离或现行政策证明。 |
| [LayerNAS](https://arxiv.org/abs/2304.11517v1) #164 | 通过。资源分桶和按层状态的成本成立依赖搜索空间和可保留前缀；保 CNN 范围及真实部署度量差别。同核 Google 介绍不另算实验。 |
| [GACER](https://arxiv.org/abs/2304.11745v1) #276 | 通过。scalable batch tiling 与时序共置可在小模型比较；不认绝对 occupancy 为在线 LLM 请求 SLO 或公平性。 |
| [LaMP](https://arxiv.org/abs/2304.11406v1) #112 | 通过。按用户参考人口评估打开和关闭个性化条件，核拆分和 profile 读取的相对结果，不据此给予身份或数据权限。 |
| [AutoNeRF](https://arxiv.org/abs/2304.11241v1) #31 | 通过，限静态场景和仿真采集。代理轨迹质量与重建等四个目标需要独立对照，不以地图为动作条件动力学。 |
| [触觉视频预测](https://arxiv.org/abs/2304.11193v1) #12 | 通过，限良性推物和预测。空间融合、触觉模态真实读数与替代对照分开，不能把受测观察误差降低推出控制或因果识别普遍成立。 |

- 代表排除：资格考试 [2304.12198v1](https://arxiv.org/abs/2304.12198v1)只对固定考试、代际模型和提示测试，不确证系统机制；Graph-ToolFormer [v1](https://arxiv.org/html/2304.11116v1)/[v2](https://arxiv.org/html/2304.11116v2)仍是已有图、调用示例格式与同一主评价表，不当新 release，亦不采用数据访问权限主张。
- 具名修订：ICL [2304.09960 v2](https://arxiv.org/html/2304.09960v2#Thmprop3)的 Proposition 3 式 (8) 确加目标输入的歧义因子；最后一步的最大值还必须覆盖该因子，而同段文字只写提示和示例，保留这一条件缺口，不强称该形式无条件成立。GPU [2209.06018 v2](https://arxiv.org/html/2209.06018v2#S4.SS4)已含 mixed-size vision 与 Figs.11–12，不是「v2 只同类」；[v3](https://arxiv.org/html/2209.06018v3#S4.SS5)新增的是 §4.5 同时放 recommender+ResNet 和 Table 3，以及不同软件版本复测拆分。两项均可按不同的准确差额进入重要修订，不重复评分。
