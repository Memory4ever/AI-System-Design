# 08-15 Daily：后批独立准入回执

复核者：Gibbs，非本日报作者。仅 2025-08-14 BJT；按当前合同复核 [作者后批](TAIL_CALIBRATION.md)，不重验[首批](INDEPENDENT_ENTRY.md)。实读 `/tmp/asd-0815-cs.html` 的八个具名位置及完整题摘；SHA-256 `4de63f6e027075cc8e649e625173422acf243b877a00bd533e77a2b335c5422c` 与[官方公告原响应](SOURCES.md#arxiv-官方日榜)记录相符，页头为 Thursday, 14 August 2025。未把所核八个位置外推为榜单审完或来源覆盖完成。以下仅准入和受影响的版本纠错，不签作者证据或 Books。

## 五个 New：通过

| 榜位 / 固定版本 | 处分与必要证据边界 |
| --- | --- |
| #26 [Camel v1](https://arxiv.org/html/2508.09173v1) | **2+1+2=5**，`INFER-SCHEDULING` Ch56。Jetson AGX Orin / llama.cpp 把 GPU 频率和批大小当联合配置；§1 Fig. 1 在指定到达流的 7×7 网格见到内部最优，不只「对比几个默认值」。仍须分格点比较、搜索阶段平均费用和固定配置验证；加权归一成本不是 EDP，默认边角对照不是线上可行区间；同质量、真实到达和搜索开销单列。 |
| #29 [DQT v1](https://arxiv.org/html/2508.09176v1#S4) | **2+1+2=5**，暂映射 `INFER-TENSORRT-LLM` Ch49 的精度接口，非 TensorRT-LLM 已支持。保留高位 master，从该表示往低位做移位；不是从已丢位的低档恢复高档。§4 Eq. 4 明列近似误差，靠受约束的 scale 与重写整数算子成立。ResNet 的 BitOPs、移位和浮点 MAC 是不同计数；需查控制器/驻留与真正硬件代价，不授 Transformer 或净速。 |
| #108 [Memory-side Tiering Telemetry v1](https://arxiv.org/abs/2508.09351v1) | **2+1+2=5**，`INFER-GPU-MEMORY` Ch54 只作观测/放置边界。真实 CXL 请求 logger 给访问轨迹；未来 HMU 的热度规则与 DLRM 页放置潜在收益是软件模拟/轨迹分析，不能写成实测在线迁移。比较对象是 Linux NUMA balancing 与 Host-DRAM，不是 GPU KV；需核 logger 覆盖、主机采样漏项、迁移与跨层总费。 |
| #278 [EffiEval v1](https://arxiv.org/html/2508.09662v1) | **2+1+2=5**，`PLATFORM-EVALUATION-SYSTEM` Ch66。§3 全题子集以指示模型运行时的激活神经元并集做覆盖，默认 LLaMA-3.1-8B-Instruct；不是用待评模型正确率排序，也不是模型无关或覆盖真实能力的证明。准确率分组检验和用排行相关性挑选子集大小不等完全隔离；证据阶段分清指示模型是否也进评价池、选择与验证用的族/集，且排名、绝对误差和罕见切片不能互代。 |
| #390 [Memory Decoder v1](https://arxiv.org/html/2508.09874v1) | **2+2+2=6**，`AGENT-RAG` Ch76 限于替代 token 检索路径。小解码器学非参数检索器后，和冻结基模型并行出分布、再插值；减少线上索引查询而非省去额外模型前向。共享 tokenizer 支撑被测的无改权重复用；不同词表实验需额外对齐训练，不能当零样本兼容。区分 kNN-LM 对照、通用证据 RAG 与新资料即时更新；只推进非临床的必要比较，不以 PPL 或有限 QA 代事实可追溯或服务净省。 |

## RIZE：重要修订通过，不重复评分

Replacement #600。原榜 comments 明示重写数学推导；[官方 v2 版本史](https://arxiv.org/abs/2502.20089v2)的 08-13 UTC 是提交字段，所属窗以 08-14 公告为准，不借 v3。对读 [v1 §4.2 及 Appendix](https://arxiv.org/html/2502.20089v1#S4.SS2) 与 [v2 §4.2 Eq. 9–12、Appendix A.1–A.3](https://arxiv.org/html/2502.20089v2#S4.SS2)：v1 只留下两目标的凸组合；v2 在固定策略和目标、`c>0`、专家与策略占用率之和非零的点上，另有归一占用率差项，奖励界两端各可扩 `1/(2c)`；占用率相等才消去该项，不能回填两占用率均为零的点。v2 明说交替 SAC 的收敛证明未有；固定条件的点态最优值界不是训练中的每步约束。§5 Fig. 5 增三条专家轨迹的 MuJoCo point critic 对照；Humanoid 点估计未复现专家表现，不推演为语言模型或所有 critic 的优势。`TRAIN-RLHF` Ch31 仅供随后核隐式奖励推导，未签 Books。

## 两个代表排除：维持

- #322 [TriForecaster v1](https://arxiv.org/abs/2508.09753v1)：有 RegionMixer、上下文/时间专家、四个负载预测集和真实城市部署；其可证创新和比较仍绑定多地域电力预测，未改变本项目通用专家路由、训练或系统执行判断。不是无机制或无实测。
- #430 [January Food Benchmark v1](https://arxiv.org/abs/2508.09966v1)：有 1,000 张人审图、领域综合指标、通用与专用模型对照。结论仅及食品分析任务与其人口，综合分没有隔离能改通用多模态验收的因素。不是无指标或无通用模型基线；不取营养/健康结论。

停在具名八项；#49、#395、#148、M3-Agent 和其他日期不在本批。零混元请求，无 Catchup、无受限替代、无日报或共享章修改。
