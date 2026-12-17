# 2023-12-13 替换栏的后续定点筛选

日报作者。北京时间 2023-12-12 [同期右缘榜](https://web.archive.org/web/20231212155155id_/https://arxiv.org/list/cs/new)三栏连续编号。先查稿史确定父子对，比较文章题名、段落、图注与表单元后再读有实质变化的原文。此处不把替换总量当逐版全文队列，不代表语义独立复核。作者传统稿史只用于配对，不作公开日期。

- **R799 QARepVGG v1→v2** 窄收为重要修订。[v1 T5](https://arxiv.org/html/2212.01593v1)已报道 S3、S4、旧 A0/B0 量化及 QAT，不能再收主机制。[v2 T4/§3](https://arxiv.org/html/2212.01593v2)加分支消融：固定无 identity BN 的 A0，1×1 分支去 BN 与保无仿射 BN 均 FP32 top-1 70.1%，但 INT8 是 69.5% 对 65.5%；去 3×3 BN 的两组 NaN 中止。重参数化折叠等价不等量化或优化条件等价，既非通用 Transformer 法则，也没有部署指标净增。只报 Ch49 不加书。
- **R898 Extracting Reward v1→v2** 窄收为重要修订。相对 [v1 结果及附录](https://arxiv.org/html/2306.01804v1)，[v2 App. E/T2–3](https://arxiv.org/html/2306.01804v2)加直接用相对奖励训练而非 ground truth 的 Maze 比较及调参范围。MediumMaze 276.10±65.21 对真奖励训练 423.21±51.30，同场景仍有明显缺口；Hopper 的表列范围是引导超参与阶段的敏感性，不是泛化置信区间。v2 T8 换种子可迁移仍为 v1 T6 的旧数据，不能重计。工具轨迹的代理信号不替代任务终局，Ch31 已覆盖，不动书。
- **R826 TestPilot v3→v4**：[v3 §IV/Fig.11/TIV](https://arxiv.org/html/2302.06527v3)与[v4 同部](https://arxiv.org/html/2302.06527v4)现场回核，同库/生成模型的通过和覆盖表不重测；单案例近似度说明为 0.63→0.62 的文图校正，不改变比较或设计门。代表排除，覆盖率从未被当独立正确性。
- **R864 GPT-RE v2→v3**：[v2](https://arxiv.org/html/2305.02105v2)/[v3](https://arxiv.org/html/2305.02105v3)规范投影仅个别相关工作措辞、一个已在表中的结果提示与会议信息，无改变方法/受测条件证据。不重计。
- **R867 CoT 忠实性 v1→v2**：[v1 §3/T8–10](https://arxiv.org/html/2305.04388v1)与[v2 §3/T8–10](https://arxiv.org/html/2305.04388v2)已有相同偏差分组、微平均及主要结果（抽核两模型首行区分 zero/few-shot）；当窗改标题、提示澄清和表述，不以约稿或版次冒充新安全对照。仅记录防御性评价边界，不取触发例或复现流程。
- **R928 Shaped Transformer v1→v2**：非全局 Lipschitz 的局部存在限制、特征协方差早停与 100 次深宽 200 模拟已在 [v1 §4.4/Fig.4](https://arxiv.org/html/2306.17759v1)；[v2 §4.4/Fig.5](https://arxiv.org/html/2306.17759v2)对应图重编号，不视为新稳定保证。预实验仍只支持有限训练配置，不由无限极限推新收敛证据。
- **R1036、R1056、R1104**：[网页正文](https://arxiv.org/html/2310.13191v2)对[父版](https://arxiv.org/html/2310.13191v1)规范化去空后的去重正文块集相同；[训练布局](https://arxiv.org/html/2311.05610v2)对[父版](https://arxiv.org/html/2311.05610v1)6909 个标题/段/表/图注投影块集合相同。[在线数据混合 v1 PDF](https://arxiv.org/pdf/2312.02406v1#page=5)与[v2 PDF](https://arxiv.org/pdf/2312.02406v2#page=5)的具体 §4、Fig.3、T1 同一 22 域、同 MMLU 0.28416 和代价分母，没有新数据分配、实验或设计反例。均不把正文投影当 PDF 或图片字节等价，不重复。
- **R1070 LLaMAC v1→v2** 分开[父版 §4](https://arxiv.org/html/2311.13884v1)与[子版 §4/T2–3](https://arxiv.org/html/2311.13884v2)。两组 Grid（Easy/Hard）所有结果行在单位由 token 改为千 token 及四舍五入后相同；4×8 Hard 原 90% 和 119,773.55 token 对 90% 和 119.8k，不能算实证增加。50 智能体资源配置、非中心化对照受 20 限制、探索与利用对照在 v1 已披露。v2 新 T1 是相关工作比较名表而非新实验；不重复准入，不把模拟配置当实际集群吞吐/授权。

- **R836 LDMVFI v2→v3** 只收重要修订中的域分布对照。[v2 T5](https://arxiv.org/html/2303.09508v2)与[v3 T1](https://arxiv.org/html/2303.09508v3)共享用两种训练来源的主要测项；[v3 App. F/T5](https://arxiv.org/html/2303.09508v3#A6)新增只用 Vimeo90k-triplet 的基线人口，SNU-FILM Hard/Extreme 的 LDMVFI FID 28.726/51.022，反落在 CDFI 20.829/43.418 之后。与双来源训练的同类值 26.520/47.042 仅作数据条件比较，不当同训练体单因素。不能把插帧当预测未来或物理控制；另记 3090 480p 8.48 s、200 DDIM，不能声称实时。Ch24 仅报告。
- **R792 防御性泛化基准**：[v2 PDF](https://arxiv.org/pdf/2211.05523v2)原件实取、PDFKit 抽读泛化与词性两张表；[v3 T4–7](https://arxiv.org/html/2211.05523v3)保留同 IMDB/MR→YELP 的结果列与局部探针的 `34.2/38.6/35.3`。不报告攻击作用或生成操作；此两项不是新防御证据，只在发现具名相关语义差时重开。

R935、R968 由独立 reviewer 查新增分母；上述代表项、纠错与反侧仅供独立核对，仍未日级签收。
