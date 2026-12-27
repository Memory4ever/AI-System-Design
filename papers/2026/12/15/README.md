# Daily Research — 2026-12-15

**规范：** V3
**窗口：** 2026-12-14 ～ 2026-12-14
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-25T21:12:12+08:00

## 1. 结论

本窗审阅 25 个材料家族，含 22 项首次公开候选与 3 项已公开制品的实质证据差额；同期已有效审阅的同一事件不重计。12 项深入、13 项标准审阅；Books 2 项整合、2 项已有覆盖，21 项仅报告。试写能够通过服务接口建私有读视图，但这不是数据库快照或原子事务；离散更新的期望降损结论只在额外假设下成立；SFT loss、量化净安全率及单跳正确率均可能掩盖具体行为的回归。独立复核见 §6，具名外部保留见 §5。未运行制品或复现实验。

## 2. 来源覆盖

北京时间窗口对应 UTC 2026-12-13 16:00Z 至 12-14 16:00Z（右端不含）。机构入口的同期访问记录仅摘本日原件及停止位置，详见[来源恢复与筛选](../_sources/daily-20261215/DISCOVERY.md)；没有复用别日日报的覆盖。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/)和[RSS](https://openai.com/news/rss.xml)同期夹窗，理解议程及 00Z 案例可见；Skydive 18Z 已在次日。[Codex 发布第 2 页](https://github.com/openai/codex/releases?page=2)同期记录 12-12 20:04Z→12-14 17:36Z。 | 已检查 | 议程非实际新机制；案例不提供可核系统比较。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)、[新闻](https://www.anthropic.com/news)、[Claude Code](https://github.com/anthropics/claude-code/releases) .346→.347 和官方 changelog 同期可见。 | 已检查 | Plugins GA 12-14 20:16Z 已过右界，RSS 分组不改变归属。 |
| SRC-GOOGLE-AI | [DeepMind 博客](https://deepmind.google/blog/)12-11→12-15，[Research RSS](https://research.google/blog/rss/)无本日研究稿，[AI Studio](https://aistudio.google.com/docs/changelog)12-11→12-15。 | 受阻 | [Google Publications](https://research.google/pubs/)只有年级编目；未取得本日可枚举官方论文切片。 |
| SRC-META-AI | [FAIR 研究](https://ai.meta.com/research/)目录及具名 [Code Proof](https://research.meta.ai/blog/code-proof-for-everybody) 12-14 00:00Z；[同族 arXiv v1](https://arxiv.org/html/2612.19763v1) 12-15 当日公告，分开去重。 | 受阻 | 有具名原件，无可夹窗的 FAIR 研究编年，不断言零。 |
| SRC-QWEN | [Qwen 文档入口](https://qwenlm.github.io/)、[中文 Research RSS](https://qwen.ai/research/rss?language=zh-CN)/[英文](https://qwen.ai/research/rss?language=en-US)识别 12-09 16Z Qwen-SVG 近端；[Qwen Code](https://github.com/QwenLM/qwen-code/releases/tag/v0.30.0)核 .29.10、.30.0 和 .30.1。 | 已检查 | 同源 CLI/SDK/Desktop 不另计。Qwen Image 技术报告是既有模型的已审确版差额。 |
| SRC-DEEPSEEK | [官方 12-14 模型说明](https://api-docs.deepseek.com/news/news261214/)和 [API 更新](https://api-docs.deepseek.com/zh-cn/updates/)核 V4.1-Flash-1214 的路由别名切换。 | 已检查 | 模型确版发布已审，不把作者并行工具表现写成新的 scheduler。 |
| SRC-MOONSHOT | [平台博客](https://platform.kimi.com/blog)、[官方组织](https://github.com/MoonshotAI)及 [Kimi Code](https://github.com/MoonshotAI/kimi-code/releases)同期 Desktop 03:43Z 和 CLI 02:18Z/06:59Z、确版比较。 | 已检查 | canary 可读差异在交互、呈现和测试，不能证明新状态合同或 CDN 已交付。 |
| SRC-TENCENT-HUNYUAN | 沿明确暂停，不访问官方或替代入口。 | 受阻 | 不记零；等解除暂停，定点回本日 Research「全部」。 |
| SRC-ZAI | [官方 Research](https://www.zhipuai.cn/zh/research/)日序 11-22→08-26，核近邻所列版本。 | 已检查 | 同期切片没有可采用的本日原件。 |
| SRC-BYTEDANCE-SEED | [官方博客年度接口](https://seed.bytedance.com/api/get_article_list_v2?article_type=2&publish_year=2026&page_token=0&count=20&order_desc=true)17 项无续页，Seed3D 12-14→Audio 11-30；[论文列表](https://seed.bytedance.com/en/public_papers)顶部 11-14 至页尾 09-25。 | 已检查 | Seed3D 同步多语原件为同事件，未新增可核物理有效性。 |
| SRC-BAIDU-ERNIE | [官方 Research 日期列表](https://ernie.baidu.com/zh/research/)11-11→11-09→11-05 及近邻产品发布的同期检查。 | 已检查 | 不以博客导航壳作为证据；同期具名补查无本日原件。 |
| SRC-XIAOMI-MIMO | [官网](https://mimo.xiaomi.com/)同期博客 #01–08 与 More #09–15 列表末项；具名 MiMo-Code 11-27 越左界。 | 已检查 | 结论只及可见公开目录和具名工件。 |
| SRC-MINIMAX | [官方博客](https://www.minimax.io/blog)同期 12-16→12-07；[OAC 确版](https://github.com/MiniMax-AI/OpenAgentCore/releases) beta.1 15:21Z、beta.2 18:04Z、稳定版 20:35Z。 | 已检查 | 本日 beta.1 只支持安装和镜像说明，其他两个版本均属次日。 |
| SRC-ARXIV | [12 类 New/Cross 当日段保全](../../weekly/_sources/weekly-2026-W51/DEC14.md#arxiv-定点入口)与[当日主题补检](../_sources/daily-20261215/DISCOVERY.md)；12 类 OAI 均到实际无续页，确版 v1 用原件与注册界限交叉核对。 | 受阻 | New/Cross 主题可用；未恢复完整旧 Replacement 日段及部分具名首公开材料，不把 OAI datestamp 当确版公告。 |
| SRC-OPENREVIEW | 只因 [ADMIT 指向的官方记录](https://openreview.net/forum?id=4sP52RCwde)定点触发；论坛浏览器校验，PDF 与 API 未返回可核早稿。 | 受阻 | 需带公开日期的 NeurIPS/作者同版正文或明确的独立版本差额。 |
| 补检：[学术/官方域搜索](https://www.google.com/) | 限定 12-13 至 12-16 临近范围及机构官方域/具体 arXiv ID，核 12-14 机制和确版原件；只作缺页与早稿线索。 | 已检查 | 搜索索引不授权首发时间、不覆盖未检索站点。 |

会议具名补检见 SRC-OPENREVIEW；未见需要新开 MLPerf、USENIX、MLSys 或其它按需来源全站扫描的本日报告触发。非本日报告到期的周频入口未扫描。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Manifold Recrystallization v1](https://arxiv.org/html/2612.17909v1) | 2026-12-14 | 同一 SFT 路径中 NLL 持续降而旧行为可急变；损失读数不能替用户侧能力回归；2+2+3=7 | 深入完成 | 已有覆盖：`TRAIN-SFT` [Ch29 能力与行为](../../../../books/part-04-training-system/29-sft.md#evaluation-应分开能力与行为) |
| [DartMoQP v1](https://arxiv.org/html/2612.18252v1) | 2026-12-14 | [早期公开代码与 ablation](https://github.com/zzningxp/DartMoQ/blob/91d0f499b8014b1b571fb37cbfb44c9f501d9321/README.md)的同家族重要修订（证据差额）：配对直接测量与外推的 0-bit 价格，比较相同预算的反侧；不重复评分 | 深入完成 | 仅报告：Ch49，离线定价选择不提供推理稳定性保证 |
| [LiveSpace v1](https://arxiv.org/html/2612.18693v1) | 2026-12-14 | [早期公开项目页](https://github.com/YoungbeomYoo/LiveSpace/blob/854aa23a19a984006fbd3d48ba8ec9015f45e167/index.html)的同家族重要修订（证据差额）：公开回放如何避免半秒窗口未来泄漏，并拆出 query-ready 成本；不重复评分 | 深入完成 | 仅报告：Ch25，具名实现诊断不证明线上容量 |
| [LIGER v1](https://arxiv.org/html/2612.17562v1) | 2026-12-14 | 候选聚合与单 query 精排分开；prefill 的近似评分不能当 decode 的同分数选择；3+2+2=7 | 深入完成 | 仅报告：Ch22/Ch49，同族索引器有界的分阶段实现 |
| [Depth Without Composition v1](https://arxiv.org/html/2612.17704v1) | 2026-12-14 | 回环提高一跳正确率却未修复条件组合；需测实际读上一轮中间状态的回路；3+2+2=7 | 深入完成 | 仅报告：Ch8，不从两个模型族推普遍深度无效 |
| [ToolVisor v1](https://arxiv.org/html/2612.17637v1) | 2026-12-14 | 把服务接口可观察的试写留在私有效果日志，由后续 live reads 消费；与复制完整状态的隔离合同不同；3+3+3=9 | 深入完成 | 整合：`AGENT-WORKFLOW` [Ch81 外部状态分支](../../../../books/part-07-agent/81-workflow.md#搜索分支必须连同权威外部状态一起分支) |
| [RefCompiler v1](https://arxiv.org/html/2612.18054v1) | 2026-12-14 | 表值留在固定会话数据面，由模型提声明、受限编译器验证后交付精确数值；2+2+2=6 | 标准完成 | 仅报告：Ch78，闭合集合的表格生成边界 |
| [DUET v1](https://arxiv.org/html/2612.18371v1) | 2026-12-14 | [早期公开预览](https://github.com/HYU-VAIL/DUET/blob/c761b8c5e0671339006f53bd658e4c1515f0c1c6/index.html)的同家族重要修订（证据差额）：区分给定连续步和等跳变预算的 MSE 比较与只在特殊 Hessian 下成立的二阶期望损失比较；不重复评分 | 深入完成 | 整合：`TRAIN-PRETRAINING` [Ch28 低比特训练](../../../../books/part-04-training-system/28-pretraining.md#低比特-training-graph无偏不等于免费) |
| [Q3DPress v1](https://arxiv.org/html/2612.18487v1) | 2026-12-14 | 先按物理证据组联合评估多个视图，再在问题条件下融合及保留不同空间实例；2+2+2=6 | 标准完成 | 仅报告：Ch23，三维压缩质量比较 |
| [Cumulative Textual-Information Audit v1](https://arxiv.org/html/2612.18841v1) | 2026-12-14 | 按题从纯文字到细 caption 累加同份感知证据，区分感知收益、文本捷径及难度饱和；3+2+2=7 | 深入完成 | 仅报告：Ch66，当前题集和 caption/评估面板对照 |
| [Topology Governs Steerability v1](https://arxiv.org/html/2612.18975v1) | 2026-12-14 | 可从表示中读出方向不等于能稳定改方向；闭环方向变量的合法表示路径需另验；3+2+2=7 | 深入完成 | 仅报告：Ch25，单一合成刺激的预测器控制反例 |
| [Beyond Recall v1](https://arxiv.org/html/2612.18117v1) | 2026-12-14 | 将跨会话实际取齐金证据和成功使用所取证据分开计量；2+2+2=6 | 标准完成 | 仅报告：Ch77，受限人工材料和测量协议 |
| [PBShareRouter v1](https://arxiv.org/html/2612.18560v1) | 2026-12-14 | 共享预算内保留用户的可升级机会欠额，避免把历史绝对次数当作公平合同；2+2+2=6 | 标准完成 | 仅报告：Ch62/71，回放计划不证明线上公平 |
| [GICO v1](https://arxiv.org/html/2612.18839v1) | 2026-12-14 | 同流模型、solver、函数评价次数下，可单独把采样时刻按任务终局效用分配；2+2+2=6 | 标准完成 | 仅报告：Ch24，有限求解预算的有界分配 |
| [TAME v1](https://arxiv.org/pdf/2612.18973v1) | 2026-12-14 | 整数近似乘法的系统偏差可用 per-output-channel 比例与偏置校准，再独立验证芯片路径；2+2+2=6 | 标准完成 | 仅报告：Ch49，RTX 校准运行与阵列综合不可合并 |
| [Two-Stage Manifold Condensation v1](https://arxiv.org/html/2612.17911v1) | 2026-12-14 | 在匹配 loss 的 checkpoint 上分段观察几何与 ICL，损失拟合不完全解释能力阈值；2+1+2=5 | 标准完成 | 仅报告：Ch7/8，观测不证明几何因果 |
| [RF Linearization v1](https://arxiv.org/html/2612.18631v1) | 2026-12-14 | 无偏指数核估计也有最坏方差，少量 query-key 极端对就能支配无训练替换误差；3+2+3=8 | 深入完成 | 仅报告：Ch22，定理不替代 softmax 归一化和可实现的部署策略 |
| [StrataMem v1](https://arxiv.org/html/2612.18304v1) | 2026-12-14 | 让近时刻流和可检索旧事件成两个互补读口，选择通道由任务时标而非帧数决定；2+2+2=6 | 标准完成 | 仅报告：Ch23/77，监督和内存开销与输入 token 分列 |
| [BluePen v1](https://arxiv.org/html/2612.17625v1) | 2026-12-14 | 从最终任务分数分离逐问题信息价值和何时停问，训练特权信息不交给线上；2+2+2=6 | 标准完成 | 仅报告：Ch78，模拟用户与一项 pilot 的局部对照 |
| [ColorGUI v1](https://arxiv.org/html/2612.18323v1) | 2026-12-14 | 将实时 device 执行和可重置验证器分开，用真实轨迹配受控 mock 并受验证地更新 SOP；2+2+2=6 | 标准完成 | 仅报告：Ch84，特定系统配方和内部基准 |
| [HarnessKG v1](https://arxiv.org/html/2612.19018v1) | 2026-12-14 | 外部记忆表示、检索和渲染作为可版本化候选，经开发集选型再冻结测试；2+2+2=6 | 标准完成 | 仅报告：Ch77，三个分类数据集与受限消费接口 |
| [Project-then-Quantize Embedding Compression v1](https://arxiv.org/html/2612.17664v1) | 2026-12-14 | 把随机旋转下失真分解与查询召回验证分开，用前者预选位宽和维度；2+2+2=6 | 标准完成 | 仅报告：Ch76，特定编码器和 VIBE 分布 |
| [The Language Energy Tax v1](https://arxiv.org/pdf/2612.18774v1) | 2026-12-14 | 同模型分账 prompt 和 completion，使语言相关 token 数进入成本与体验审计；2+2+2=6 | 标准完成 | 仅报告：Ch11/70，短请求单机测量不是价格 |
| [CASE v1](https://arxiv.org/html/2612.18209v1) | 2026-12-14 | 同等激活预算比较路由分值和局部边际贡献；选中、负载、真正有计算价值各自不同；3+2+2=7 | 深入完成 | 已有覆盖：`MODEL-MOE` [Ch21 负载与计算价值](../../../../books/part-02-model/21-moe.md#负载代理与计算价值-teacher-分开验收) |
| [Where Does 4-Bit Quantization Break VLM Safety? v1](https://arxiv.org/html/2612.17862v1) | 2026-12-14 | 固定题目配对验最终数值制品；净安全率可能抵消大量逐题回归，须记录双向翻转与复跑背景；3+2+3=8 | 深入完成 | 仅报告：Ch72，增加部署验收案例而不泛化干预 |

## 4. 证据与知识整合

按精确确版标题记录支持与反证；[日期原件](../_sources/daily-20261215/DISCOVERY.md#新增候选日期凭据)和[同事件去重](../_sources/daily-20261215/DISCOVERY.md#同事件去重和补检排除)另保留原始入口。不做编码器、原论文实验或生产复现。

### [Manifold Recrystallization v1](https://arxiv.org/html/2612.17909v1)

确版 §§2、3.3、5.1、7：0.5B–8B 已对齐 dense 模型常学习率流式单 epoch。Qwen2.5-3B/Phi-3.5-mini 的同两端点权重插值在尾段只小幅改善 held-out Alpaca NLL，受限 refusal 读数却掉阶；同训练协议改用短数学解答时没有同样退步，是任务/监督组成反例。插值是诊断不是原训练轨迹，Landau 势与角度是经验描述，不能凭 probe 代替任务和安全回归。Ch29 已要求 demonstration fit、受限诊断和实际消费者行为分验。

### [DartMoQP v1](https://arxiv.org/html/2612.18252v1)

早期公开 README 已披露把 micro-expert 置零和不同位宽纳入同预算、匹配量化器和关闭 0-bit 选项的消融。12-14 确版 §5.3 表 3、附录 A.3.2 公布原始对照网格和替代路径：直接测置零在 DeepSeek-v2-Lite 1.0 bpw 下有可见 PPL 优势，1.5/2.0 bpw 差额明显收窄；跨五模型并无一致胜者，Qwen3-30B-A3B 又是拟合低估反例。因而拟合复用 1–4 bit 读数有成本优势，但不必作为统一搜索的必要假设；校准失配可重新测零点。DP 的最优性仍只针对分配代理，不把 raw bpw、任务质量和含 metadata 的真实服务代价混用。Ch49 的量化/剪枝联合预算原理不用重写。

### [LiveSpace v1](https://arxiv.org/html/2612.18693v1)

早期页面已公开持久对象/位姿与时序读口，包含同冻结 Qwen3.5-9B、12k 回答输入约束和具名配对消融。12-14 确版 D.5 新披露：通常的 DA3 半秒边界会让整秒帧从未来半秒的观测取几何，基准以另开截至当前帧的窗口、对齐到既有轨迹和按题目截止时间回放杜绝该漏入。§4.3 回答延时假定记忆已就绪；D.5 分开记录增量构建、查询时导出等待和结构化数据之外的帧驻留。单 H200、batch 1、无其它 GPU 进程不能保证可持续部署，也不能拿有限回放验证实际环境一致。用作 Ch25 的实现诊断，而非再次采用已有 12k 结果。

### [LIGER v1](https://arxiv.org/html/2612.17562v1)

确版 §§3–5、附录 B.3–B.6：prefill 以低位分数和组共享生成比最终 K 更大的候选，再逐 query 以 native FP8 精排；decode 保 native FP8 分数，改选取路径以避免重 top-k。对 H200 上 DeepSeek-V3.2 / GLM-5.2 核 native selector、最终任务和端到端；GB200 选择器消融各与本卡 native 相比。可遗漏落在候选池外的历史，临时峰值可下降同时缓存驻留增加，长 prefix 编码和 batch 会改变收益。Ch22 已区分索引器与主 Attention 的职责；保留阶段专用的实现例，不声明精确历史读取或通用吞吐。

### [Depth Without Composition v1](https://arxiv.org/html/2612.17704v1)

确版 §§3–6：匹配 dense 基线，52,827 真实事实问题先要求两个原子事实各自正确，再评条件组合；另用虚构事实对照去掉预训练共现。Ouro/Huginn 增加 loop 时单跳提高，罕见组合／未见虚构配对仍不成立；位置干预显示末位状态被读出不等下一轮用于组合。不能排除专门训练跨 loop 状态使用后有效，也不能把有限 intervention 当所有中间机制的分解。

### [ToolVisor v1](https://arxiv.org/html/2612.17637v1)

确版 §§2.4、4.2–4.4、5.2–5.3、7：工具接口的 speculative write 只记私有效果，后续读把该效果与真实读合并，尚无服务端标识的对象由本地稳定身份引用。Handler 必须能从公开读口与已知服务语义重建所需观察；缺证时标低保真或停用，不能把依赖隐藏状态的服务当已快照，也没有重读一致性或跨服务原子提交。作者对相同起点的 mock／virtualized 调优、具名任务集推理和一租户轨迹分别测量；真实服务变化、接入维护工时和部分不可重建读口均计入判断，不给一般外部副作用保证。已整合至 [Ch81 外部状态分支](../../../../books/part-07-agent/81-workflow.md#搜索分支必须连同权威外部状态一起分支)，保留完整快照、COW 与串行执行的适用边界。

### [RefCompiler v1](https://arxiv.org/html/2612.18054v1)

确版 §§3.1–3.4、4.2–4.3：模型只见会话内不透明句柄和有限 schema，声明式列运算与目标 renderer 通过受限编译器；数值由已验证的后端数据流提供，不经模型逐格抄写。960 集分离整体 exactness 和成功编译后的值抄写误差，另有诊断消融。预算不随行数增长的是模型提示的一部分，后端的读取/计算开销仍随数据；不从表格受限语言推任意工具的隐私、安全或计算正确性。

### [DUET v1](https://arxiv.org/html/2612.18371v1)

早期公开预览已披露按绝对幅度总量分配离散转移、MSE 原理和四 H200 微调乃至小模型消融。12-14 确版 §3.3 式 14–15、附录 C.7–C.8 补可核证明与假设：固定连续目标及相同预期跳变次数，MSE 比较并不自动推出期望损失；后者使用纯梯度步作为目标和 Hessian 为非负标量乘单位阵的局部二阶近似，使两方法的二阶项抵消。不能据此认证使用动量和量化优化器的真实训练步骤、一般曲率或训练收敛。将已公开机制及此差额的边界写入 [Ch28 低比特训练](../../../../books/part-04-training-system/28-pretraining.md#低比特-training-graph无偏不等于免费)，不重报早期大模型 headline 数字。

### [Q3DPress v1](https://arxiv.org/html/2612.18487v1)

确版 B.1–3、C.1/C.4/C.7：同一问题给空间对齐的多视图 patch group 打分，以受观察锚点合并，再去掉空间和语义同时冗余的组。冻结 Video-3D-LLM/VLM-3R，主表匹配已采帧、prompt 和最终视觉 token；C.2 另匹配相同压缩位置以免拿不同中间长度当等算力。实际保留率只含视觉内容 token，不能当总序列或总费用；锚点/点云需要可靠配准，深度或视角失配不能外推。

### [Cumulative Textual-Information Audit v1](https://arxiv.org/html/2612.18841v1)

确版 §§3–6、表 2：从问题本身、OCR/ASR、短 caption 到长 caption 累加对媒体证据的读口，测试原排列和同题置换并以五模型中的中位首次通过划级。两类中间等级的实图／实音增益较大，无文字仍答对与最长 caption 仍无解都不等证明作弊；前者可由题意和常识，后者可由文字提取损失、面板能力或难度。caption 不按问题生成；档配对五个多模态模型、九个可配题集与独立编码分歧均保留。是分层评估法的有界审计，不将等级当普适最小感知信息。

### [Topology Governs Steerability v1](https://arxiv.org/html/2612.18975v1)

确版 §§3–6.3：用冻结 V-JEPA 2、单圆盘 16 帧与未见物理值做隔离，将可读性、探针擦除和对下游预测器的操纵分开，对照方向闭环与速度/加速度开口坐标。合法目标终点的线性编辑也可能传播衰减，等幅样条沿有效支持的修正保留更多方向，局部改善到 predictor 层而不是实体控制。训练物理意义、自然视频与真实动作均未验证，不由该实例建立普适的拓扑干预规则。

### [Beyond Recall v1](https://arxiv.org/html/2612.18117v1)

确版附录 A.6、D.1–D.4 及结果：先为每题标记所需的跨时刻媒体，按相同 trajectory/eval protocol 分离回答前是否取齐与取齐后能否关联并输出。作者检索/记忆配置均值有相当取全后仍失败的份额；不同输入 profile 的 native 视频与 captions 不视为等价。作为 Ch77 对记忆失败定位的材料，不以 benchmark 规模、单个排名或均值证明实际生产记忆质量。

### [PBShareRouter v1](https://arxiv.org/html/2612.18560v1)

确版 §§3–6：预算价格跟经过时间更新，用户机会欠额则按可获得的预计升级增益建模，不要求强制同请求次数。RouterBench/SPROUT 回放固定数据集，在 Oracle、RoBERTa、KNN 等预测层分看平均质量和尾部机会覆盖；价差预测、到达顺序和机会定义与容量和定价联动。不由仿真推演账本公平、用户分布或生产预算保证。

### [GICO v1](https://arxiv.org/html/2612.18839v1)

确版 §§3、5–7：保持冻结生成器及求解器，以连续正密度生成固定 NFE 的步点，从已完成解的终局效用学 surrogate；等 NFE 加匹配 seed 和验证外测试识别 clock 选点额外收益。有限预算的符号误差关系与平滑渐近代理不是同一个结论，固定效用／采样器才能比较，不把图像数据的作者结果与域外应用平均成通用速度。

### [TAME v1](https://arxiv.org/pdf/2612.18973v1)

确版 PDF §§III–V、图 2/表 I–II：以确切 GEMM 为参考，校准每输出通道比例和偏置，以部分和初始值和反量化 scale 消费；RTX 4090 上论文 W8A8 校准与 ImageNet 比较针对已有配置。7nm 8×8 阵列核合成不含 buffer、量化、反量化和寄存器，1.2ns 的功耗为合成估计，不是端到端芯片或 GPU 推理实测。两组收益不相乘，失配应保已验收精确执行。

### [Two-Stage Manifold Condensation v1](https://arxiv.org/html/2612.17911v1)

确版 §§3–5、7：沿 Pythia 多尺寸预训练 checkpoint 与 OLMo 复验，在相近 loss、固定宽度和不同 geometric proxy 对读能力。后期几何 re-expansion 与局部少样本任务分数一起变化，扣除简单 loss 阈值并不建立因果方向；HellaSwag/ARC-Easy 样本子集、单一 OLMo 尺寸和密集 decoder 约束外推。保留测量线索，不引用普遍两阶段法则。

### [RF Linearization v1](https://arxiv.org/html/2612.18631v1)

确版 §§3.1–3.2、4.3、6：结论是有界域中 unbiased exponential-kernel RF 的最坏 MSE 及预训练特定 query-key 配置的结构性错误，非 normalized softmax 的 minimax 下界。零样本 Qwen3-8B/4B 混合解码中，按可计算的解析 MSE 针对少量极端对还原精确核，配对任务准确率恢复支持尾部不是均匀噪声；该回填使用全对误差排序，不当成本可行的线上 selector。训练可适应、偏差设计、重正规化及其它 attention 分支不在定理范围。

### [StrataMem v1](https://arxiv.org/html/2612.18304v1)

确版 §§3、5.1–5.3、表 4/5：因果边界只用截至当前帧的事件记忆；在相同 OVO 题集上比较仅近窗、仅记忆、二者并用，历史回看一栏存在仅记忆高于二者的反侧，不宣称组合每列都赢。LoRA 配方实验额外使用 StrataStream 监督，不能把训练带来的改善归给运行时 memory。摘要生成、读回调用和内存留存也不能用每题 prompt token 代价替代。

### [BluePen v1](https://arxiv.org/html/2612.17625v1)

确版 §§3–6：同基座、相同模拟用户分布及最多 20 个对话对，在有训练特权资料的逐问诊断上下文蒸馏与 outcome-only GRPO/DPO 比较；推理时不持有该资料。收益是小规模用户分布、下游判分和一个真人试点，不能推出本地不确定度就能保证应问问题和最优停止。

### [ColorGUI v1](https://arxiv.org/html/2612.18323v1)

确版 §§3、5、6：可重置的 trace-grounded mock 用于训练校验，与真实 Android app 的动态环境、验证和状态分别对待；offline decision 更新 Operator，在线 rollout 再共同更新 Operator/Compressor，SOP 记忆可在不重训时改善具名切片。真实设备与 mock、自有题库和外部分割、选中的失败切片不能组成统一线上提升。辅助异步压缩的延迟收益不改变真实设备授权。

### [HarnessKG v1](https://arxiv.org/html/2612.19018v1)

确版 §§3–6：冻结 executor，把超图、检索和 renderer 的组合当作开发集选择磨；验证后导出的同一 memory artifact 才一次检索作答。比较 no-memory / flat / text 与未重建 transfer；最强同预算选择与单任务仍存在交叉（如 USPTO 对 MCE），构造搜索的预算和最优单 seed 不可忽略。不把评测中的外部候选演进说成线上无监督记忆或训练后知识。

### [Project-then-Quantize Embedding Compression v1](https://arxiv.org/html/2612.17664v1)

确版 §§2–6：在归一残差的投影、随机旋转、码本条件下，分开投影损失和角误差，谱量替代均值近似有明确 Jensen 间隙。VIBE 16 数据集上配同预算测试误差预测、排序和随机候选召回估算；高召回区吻合不认证低召回、域外近邻分布、 ANN 图布局或严格 SLO。可做 shortlist 的编码器校准证据，不用来免掉实测 recall。

### [The Language Energy Tax v1](https://arxiv.org/pdf/2612.18774v1)

确版 PDF Experiment 1–4：固定语言配对举措分序列 token 与实际测量。在单 A100 设备上对七个开放模型跑 Belebele 短提示、500 题/条件、温度零、最多 48 个输出 token，按模型分解 prompt 与 completion 的板上 Joules；prompt 语言还可能改变答复语言及词重叠 F1。回归解释的是受测条件下方差相关，不是每 token 定价、长上下文或包括 CPU、内存、制冷的系统电费。

### [CASE v1](https://arxiv.org/html/2612.18209v1)

确版主文贡献估计与附录 A.1–A.6/A.9–A.12：固定被激活专家数，对路由 gate 和复用当前状态的局部边际代理比较，保留不重归一化与重归一化消融和完全求子集 oracle；近似需要敏感度非对角项小、阈值裕量适当。稠密回退与额外估计开销不能被所省 exact expert 数盖住；已有 Ch21 实际承载“负载代理与计算价值 teacher 分开验收”，本日将推理分支的受限结果保留作证据而不重写原理。

### [Where Does 4-Bit Quantization Break VLM Safety? v1](https://arxiv.org/html/2612.17862v1)

确版 §§3–6、表 1 和附录 scope 对照：固定题目与量化前后制品，比总 unsafe 率和逐样本双向翻转，再同基线重复采样噪声比较。Qwen/InternVL 的局部对照支持语言子体比视觉编码器更相关，但个别量化/模型组合有反例，不能外推统一组件或某个安全阈值。Ch72 已要求最终部署 artifact 独立安全回归，此处只保存配对检测的风险边界，不提供攻击样例或操作步骤。

## 5. 缺口与下一步

以下均是本窗终态保留项，不支持正面证据、Books 或无遗漏断言；取得各项所列材料后才定点重开。

- **本窗外部保留。** 混元停用不绕行；只有用户解除后回本窗官网 Research「全部」。Google Publications 年份索引、FAIR 具名可见页不能证明可枚举的本窗论文目录；取得带日期的官方本日论文目录或具名同版公开原件再补。
- **本窗外部保留。** arXiv [确版 replacement 恢复线索](../../weekly/_sources/weekly-2026-W51/DEC14.md#修订恢复点)：近期列表 New/Cross 不含历史 replacements，旧 RSS 不能按日期复播。复取 OAI GetRecord 显示九项列出的确版提交均在 12-11、最新元数据戳 12-14；这不能给出确版公告的北京日级最晚界。只有拿到带具体版本与日期的当期 replacement 榜、发行邮件或同期可绑定确版的原始公开记录才重开。Lento v2 的 OAI 当前日期为 12-17、确版提交 12-16 UTC，不能回填 12-14 首版。
- **本窗外部保留。** [ADMIT v1](https://arxiv.org/abs/2612.18217v1) arXiv 公告落本日，但[12-09 同题官方海报与摘要](https://neurips.cc/virtual/2026/loc/sydney/poster/155533)已披露相同机制和评估差额；OpenReview 论坛、PDF、API 未取到早期全文，不能把 arXiv 版本号当新贡献。可核早版全文或明确的独立稿件增量才重开。[Qwen4/H100 v1](https://arxiv.org/abs/2612.17856v1)的[更早活动与同核心稿](https://github.com/divakar-yadav/qwen4-h100-serving/tree/090831fc3bf2838afd7a044f12756db5bf522c08/paper)已有早于本日的同期取证，但无法以提交、空公共 events 或当前可见性证明既往公开状态；带日期的同期公开快照或完整差额可重开。两项不作为本日正面证据，不得进 Books 或证明来源无遗漏。

## 6. 复核

复核者：`/root`（非日报作者）；`dec15_repair` 独立于 Books 写入，核 Ch28、Ch81 正文及两侧。

结论：通过

非日报作者核对 14 个日频来源和具名 OpenReview 触发，复核保存的当日 12 类页段、OAI 的范围与日期边界；未把混元暂停、机构目录缺段或 OAI 更新戳判作已覆盖。逐个对读 25 个最终候选的确版题摘、日期组合、审阅记录及处置；定点打开采用所依赖的小节而非重读 25 篇所有附件。比较三个早期快照与本窗实质差额，单列此前已披露同机制的 OpenAssembler，不重复评分或按上榜日搬移首发。

分层复核材料/科学问题、天气、语言学、工业控制、VLA 组合/规划及视觉稿无实质修订 8 个排除样本；另对量化回归、较早同题及作者限制信号作定点复查。宽榜只查相关题名，不将无关库存算作全量题摘/正文。精确写入与已有覆盖链接均检查；Ch28 的后续论文条件限于等期望跳变预算与局部曲率近似，Ch81 不承诺活服务快照或原子提交。其余外部保留项不作采用或无遗漏保证。V3 校验和窗口回归测试通过。
