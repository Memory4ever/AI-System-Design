# 2023-02-11 Daily：日级独立复核

复核者：Sartre（02-21～03-02 作者，未撰写本日报）。

结论：通过。核的是北京时间 2023-02-10 窗的 [02-11 日报](../../11/README.md) 与 [来源](DISCOVERY.md)、[证据](EVIDENCE.md)。以下隔离项不算覆盖通过；请作者在 §5 清除已完成的“两个重要修订与整日独立复核”待办，在 §6 引用此回执、保留 Book 写后引用并关闭状态。

- **路由与日期**：独立取得的 [02:26:25Z 原榜](https://web.archive.org/web/20230210022625id_/https://arxiv.org/list/cs/new) 的页头实际为 Fri 10 Feb，SHA-256 与来源记录一致。原榜 New 242、Cross 32、Replace 166；01:11:17Z 原件仍是 Thu 9 Feb。两页 DataCite 是补线索而非原榜或逐篇发布时间。主题边界按模型、生成、训练迁移、推理系统及 Agent/RAG 收窄，不把 440 行变为全文队列。按 [首批](ADMISSION_INDEPENDENT.md) 和 [尾批](ADMISSION_SUPPLEMENT_INDEPENDENT.md) 复用精确身份及已核命题；EVA、HIT 两个 ICLR 日期保留项有原稿线索但无足以证明早公开日期或实质差分的当时记录，不归零。
- **14 个首发工作家族**：八个尾批沿用独立回执并与 §3/4 逐项对齐，未见删除关键反证；另外六项复读确版正文及直接对照。Toolformer [§2、Tables 4/8](https://arxiv.org/html/2302.04761v1) 的无调用及无返回是两种反事实，数学收益不等授权或总体语言建模提升。Q-Diffusion [Alg. 1、Tables 2/5](https://arxiv.org/html/2302.04304v1) 固定 100 步的 DDIM 比较不能推出 CUDA 加速；此处只承认 v1 跨步状态校准，并对到 Ch49 的实际共享权重/轨迹区别，不倒填后版拼接机制。UniPC [Fig. 1、Table 1](https://arxiv.org/html/2302.04867v1) 复用网络结果，校正仍需计算，选择随 NFE 改变。FLS [§3.2/§4](https://arxiv.org/html/2302.04440v1) 核宽用 train 子集、评价用 test，复制诊断受表示和抽样约束。Offsite-Tuning [Fig. 2、Table 4](https://arxiv.org/html/2302.04870v1) 代理训练及插回困惑度不同，不能认证保密。Re-ViLM [§3.3、Tables 1/2/4](https://arxiv.org/html/2302.04858v1) 两种过滤所需的信息不同，参数、8-shot 退步和维护代价没有被抹平。
- **两项更版**：[COMPS v4 的 §4 及 Appendix C.1–C.3](https://arxiv.org/html/2210.01963v4#A3) 对 [v3](https://arxiv.org/html/2210.01963v3) 确为新增 GPT-3/miniCOMPS、nonce 和模板稳健性；Table 5 整体 80.0%、两种干扰 73.9%/73.0% 是相对偏好一致率，不是正确率。GPT-3 的特定中插干扰结果保留反证，不重算家族分。[Better Pre-Training v2](https://arxiv.org/html/2210.04246v2) 的 Eq. (10) 相对 [v1](https://arxiv.org/html/2210.04246v1) 确实删位置投影，额外参数 0.0084M→0.0043M；核主 GLUE 表未变，不推作者以新式重训或实际吞吐提高。两项仅报告的边界成立。
- **分层排除**：复用首批的应用换壳、传统子任务、系统同词等抽样，定点复核 #51 的确版/后来撤回区别和 #240 的较早 CVPR 原文身份；另比对 #363 TPU-MLIR（lowering/算子编译）、#401 Multimodal-CoT（关键 ScienceQA 关键对照不变）、#414 Computation vs. Communication（原 DP/TP 实验假设未因改写改变）、#417 Expert LMs（专家路由机制不变）、#435 MRLA（递归路径与主要评测不变）五组版本信号。不是复读全榜或其他排除家的证据全文。
- **机构和 Books**：定点复算 Newsroom 和两具名仓的空数组；同时区分 FAIR 当日首十卡片/非本日分页、Google 只到年的近邻原目录、Anthropic/DeepMind 窗外回放以及机构同期目录空档。具名后发路线与不适用均只支持其项目范围；Seed 年度接口不是历史覆盖，Hunyuan 保持用户暂停。§5 的原件/日期要求只可定点恢复；不用于正面证据或 Books。Toolformer 复用 [独立 PRE](ADMISSION_SUPPLEMENT_INDEPENDENT.md#toolformer-v1独立-pre-通过限既有-ch78-一段) 和 [总协调实际 POST](BOOKS_POST_COORDINATOR.md)；日级核只对齐报告、实际位置及受限训练主张，不重复改书或签一份 POST。

校验：`validate_research.py --report papers/2023/02/11/README.md` V3 通过，`git diff --check` 无诊断。此回执未改日报、Books 或游标。
