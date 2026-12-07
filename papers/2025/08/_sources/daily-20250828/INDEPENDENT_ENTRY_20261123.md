# 08-28 · 非作者首批准入与具名版差（给 Epicurus）

复核者：Avicenna，非作者。只处理 2025-08-27 BJT；已对实际[日报 §1–§6](../../28/README.md)、[CALIBRATION](CALIBRATION.md)、[SOURCES](SOURCES.md) 和 [TAIL_CALIBRATION](TAIL_CALIBRATION.md) 的具名输入。完成首批与下列实际定点，不签标准 Evidence、Books、来源全覆盖或 DAY。

## 独立复取

[官方 08-27 CS 原响应回放](https://web.archive.org/web/20250827120057id_/https://arxiv.org/list/cs/new)复取 HTTP 200，`/private/tmp/avicenna-0828-cs.html` 实得 2,426,539 bytes，SHA-256 `cae66776480d84f831a3ebfd8b836aea7610f7fb32101122a57217ca4410059e` 与作者一致。独立解析页头 Wednesday, 27 August 2025、New 442（#1–442）、Cross 46（#443–488）、Replacement 319（#489–807）；807 条、807 个唯一 arXiv ID。按[当期公告规则](https://raw.githubusercontent.com/arxiv/arxiv-docs/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md)，周二 20:00 EDT 对应周三 08:00 BJT；只用直接公告归属日期，不把原响应捕获时刻或上传戳写成首公开时刻。实际读首批八个及两个代表排除的完整榜面题摘；具名版差单列，未扫描其它后批。

## 八项首批

| 当窗榜位与固定证据 | 独立处置与最低核验边界 |
| --- | --- |
| #143 [OwlCap v1](https://arxiv.org/html/2508.18634v1) | **6（2+2+2），准入。** 用单元到集合的完整性/正确性双向约束视频描述，不只看复述相似度。Tables 6–7 已有数据、两类 reward 的分臂与同 SFT 底座的 Event Score 对照，但训练时间不同；只核良性动静两类结果、标签评价、训练与 judge 费用。不把 SFT 与 reward 的叠加统归一臂。 |
| #164 [MUA-RL v1](https://arxiv.org/pdf/2508.18669v1) | **5（2+1+2），限良性模拟用户评价。** 动态模拟用户反馈进入交互样本，不等同固定脚本或事后评估反馈；原实验训练用 GPT-4o、部分评测用 GPT-4.1，不因换模型就称独立真人验证。核预算、目标成功口径及静态对照；不取工具执行、脚本或操作，也不外推真实用户可靠性。 |
| #167 [MoE sparsity and reasoning v1](https://arxiv.org/html/2508.18672v1) | **题意符合标准 6（2+2+2）；首公开归属暂缓，暂不填确定候选表。** 固定训练计算下的稀疏性、活跃参数及任务损失/准确率反向是可辨差额；IsoFLOP、固定 TPP 与固定活跃量是不同控制。08-27 官方 New 已证；但另有下述具体早稿指针，不能只用录用日排除，也不能假定 v1 相对早稿已有新实验。 |
| #207 [SISO v1](https://arxiv.org/pdf/2508.18736v1) | **6（2+2+2），准入。** 缓存代表簇关联的答案，替换和阈值改的是命中、错用与费用的联合工作点；是语义结果复用，不是无损 KV。对照同内存/负载并分开 answer-equivalence 标注、阈值误命中、过期和 SLO；离线聚类、生成代表答案与 miss 回退需计费。 |
| #220 [UltraMemV2 v1](https://arxiv.org/html/2508.18756v1) | **6（2+2+2），准入。** 每块布置查找层、value 表示及密度重配是组合替代；§4.2.1/Fig. 2 的 PEER 对照同时调 keys 与 TopM 以配名义算量/访存，并非只换一个代码分支。PEER 的 FFN value 不是 V2 首提；实测吞吐、名义访问量与三类任务效用分账，不从同参数/算量推出同延迟。 |
| #264 [ConfTuner v1](https://arxiv.org/html/2508.18847v1) | **6（2+2+2），准入。** §3.3 Theorem 1 关于给定问题、二元正确性事件与离散报告网格的期望风险；并非任意置信度格式严格 proper，在相邻网格中点不能宣称唯一最优。无人工真概率标签不等不需正确性标签。§4 只核良性问答的 ECE、AUROC、原答正确率和级联/复查费用，不能用排名替概率校准或外推高风险应用。 |
| #363 [CARMA v1](https://arxiv.org/html/2508.19073v1) | **6（2+2+2），准入。** GPU memory 预测、共置干扰上限、故障后恢复是三类门，任何一项不能替其它两项。主结果 trace 按真实训练 trace 特征建模，不是原样生产回放；核错误准入/OOM、拒绝与恢复条件、重启费用和同规模对照。 |
| #437 [MemoryVLA v1](https://arxiv.org/html/2508.19236v1) | **5（2+1+2），限良性评估。** Tables 5–6 在同一个 SimplerEnv-Bridge 上比较单一/并用记忆和长度，双类 71.9、两单类 63.5/64.6；不是完全无记忆移除，长度 4/64 均回到 67.7。Table 4 实物长程为分步成功分数，不是逐回合全成功率；不可将整模型对照当记忆单独效应。只读历史信息条件与聚合，不取动作/控制细节，不推安全。 |

**#167 精确日期停点。** [东北大学 07-11 官讯](https://www.nlp.ecei.tohoku.ac.jp/news-release/13417/)是录用。新找到[同一作者制品的固定 README diff](https://huggingface.co/llm-jp/optimal-sparsity-math-d2048-E16-k4-7.1B-A2.3B/commit/708ecac018e702f377cb0036890bba995e150b7d)：父版引用同题同作者 ICML Workshop [OpenReview Ewj06opLqW](https://openreview.net/forum?id=Ewj06opLqW)，子版换成 arXiv。这比泛会议入口更精确，但只证明引用指针曾存在；论坛与 PDF 原路径触发人机验证，公开 API 本次亦未给可读记录，停止、不绕。重开需要有原日期和当时公开权限的 Workshop 正文/记录（或作者可核的当期公开全文）；若得到，针对固定算量配置或新增对照比较，不用后来 ICLR 版本。早稿日期/同核未决不改变 08-27 arXiv 事件，也不阻塞其它七项。

## 代表排除

- **#75 [DRTA v1](https://arxiv.org/abs/2508.18474v1) 维持排除。** 完整题摘确有 VAE 重构/分类分数的动态 reward 与主动学习，不是没有方法；验证只支持 Yahoo A1/A2 异常检测，未给大模型训练或服务的可分离约束。
- **#230 [中文语法纠错 v1](https://arxiv.org/abs/2508.18780v1) 维持排除。** LLM/Rule-Based RL 是本体，但题摘只给中文纠错/召回贡献，未分离通用更新规则、reward 机制对照或可靠性边界；不是按中文语法任务或 RL 标签排除。

## 具名版差

- **#629 [v3 §3.6](https://arxiv.org/html/2505.00039v3#S3.SS6) → [v4 §4](https://arxiv.org/html/2505.00039v4#S4)：窄重要修订，不重复评分，可仅报告。** v3 已按主题、层级/组件与时间版本限候选域再做向量匹配。v4 加入显式 `SnapshotLast` 区间取点、成员关系快照政策及答案披露，并将时点、层级影响和历史溯源分别规划；真正新增是把多义请求需要的选择变成可声明的查询契约。原公式是取区间上确界处有效版本，不保证资料缺失时自动退到最近快照。只对单域定性案例、现行文本的平索引；没有同语料同覆盖的历史平索引对照，不证效能、法律正确性或泛化。Ch76 若已覆盖版本先行和出处，应保已有边界，未授权或证明需增书。
- **#501 [2309.01377v2](https://arxiv.org/abs/2309.01377v2) 与 #502 [2309.11715v4](https://arxiv.org/abs/2309.11715v4)：** 官方精确版均显示撤回及需大改重传，留状态，不评分、不拿旧版回填。**#504 [2310.10766v4](https://arxiv.org/abs/2310.10766v4)** 是 Sobolev 逼近率、管理员是文本重叠提示而非已撤回，后续 v5 不属于本情形。**Cross #460 [2508.18623v1](https://arxiv.org/abs/2508.18623v1)** 同刊脚注/排版/致谢等文字性变更、天文文献计量，不升格技术纠错。
- **DeepSeek V3.1 固定参考制品：窄兼容/纠错可准入，不重计模型。** [#964](https://github.com/deepseek-ai/DeepSeek-V3/pull/964) 与[窗末 kernel](https://raw.githubusercontent.com/deepseek-ai/DeepSeek-V3/adecc0efbe2fda18945734168fce6e0df0d804c3/inference/kernel.py)、[model](https://raw.githubusercontent.com/deepseek-ai/DeepSeek-V3/adecc0efbe2fda18945734168fce6e0df0d804c3/inference/model.py) 所示：`ue8m0` 路径做幂二向上取整，输出 scale buffer 仍 FP32；RMSNorm 先显式 FP32 计算再按原边界回 dtype。不能说参考实现已把 scale 打包成 UE8M0 字节、正式 API 已切换或存在速度证据。
- **Kimi K2 Fig. 7：图示勘正，原家族不重计。** 独立取得[父版](https://raw.githubusercontent.com/MoonshotAI/Kimi-K2/c6157be8531e1c52f5dfd3bb91a1275b089eac50/tech_report.pdf)与[更正版](https://raw.githubusercontent.com/MoonshotAI/Kimi-K2/23103ece9985a4c3ef7a1dbcd682d7cc1c4f37a5/tech_report.pdf)，渲染并对看物理第 8 页 Fig. 7：microbatch 格及叠算标记确改，邻文 interleaved 1F1B 和 PP warm-up 例外不变。若原判断引用逐格时序，定点更新所引图；没有新机制或实测，不作独立新成果。
- **其它机构窄止点。** [Codex 0.25.0](https://github.com/openai/codex/releases/tag/rust-v0.25.0)只确认 `task_started` 携带 context window 的公开制品差额；不能由字段推 IDE/云接力内部实现、容量或后台继续执行。ERNIE #1180/#1187 及后述四个工程信号未在本回执重核实际 patch，不套用 DeepSeek 或 Kimi 签收。

已到首批停点。没有使用 Catchup、未访问停查源、未写作者文件或共享文件；机构覆盖和其它后批仍由作者推进。
