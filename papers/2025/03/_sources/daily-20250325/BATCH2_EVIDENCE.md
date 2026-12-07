# 03-25 第二批作者证据：八个 New v1

Harvey 作者记录，供独立校准。八个精确 v1 均为本窗 [官方 New](DISCOVERY.md#1-原榜和主题入口)，编号沿榜；原件在 `/private/tmp/codex-daily-20250325.SWJMR1/`（文件名为完整 ID 加 `v1.html`）。不替代非作者验收，不重审已独核六项，不写 Books。只审决定下列命题的段、数量与反侧，未复现。

下文保留原证据交接时的 Books 判断。五个当时待定项的现正文对比和最新作者决定见 [Books 定点交接](BOOKS_HANDOFF.md#其余暂定项的实际-owner-比对)；不改变本批八项的独立范围。

## #35 OS-Kairos

[2503.16465v1](https://arxiv.org/html/2503.16465v1#S4) §§4.1–4.2、5.1–5.3、Limitation，Tables 2–5；SHA-256 `430dca5c1370e3c72416dbbbc8e7b5fb90ef91ef4c8613c16368ba400150b0bc`。多方逐步标注轨迹后用 SFT 联合预测动作和置信分，低置信触发协助而非继续执行；独立核“判断该转交”与“转交能解决”分账。Table 4 的 50 条真机指令，OS-Kairos 的协助方是 GPT-4o 时 TSR 32%，人协助时 70%；这不是无人闭环的 38 pp 提升，也不能用两侧替代提供相同协助的基线。效率段正文写人类最优约 429 步，Table 4 却列 229；不采相对人工步数的净收益。三类构造场景、置信标注/校准成本、人工停顿和真实动作授权均另验。拟 2 + 2 + 2 = 6；仅报告，Ch81 已经把动作前置、权限、证据缺失时转交人工分开，不把评分模型成效写成授权规则。

## #88 KVShare

[2503.16525v1](https://arxiv.org/html/2503.16525v1#S4) §§3–5、Fig.4、Table 1；SHA-256 `7feb714dcdefd6f352fd46601e3240e24b237d4d3e2eb6805ed867bcd57ab8e8`。请求相似度仅提议候选，DELTA Tree/编辑将不同位置设为占位，再局部重算 Q/K/V；保留位置仍受原 prefix 条件影响，语义接近或对齐不证明 same-prefix KV 等价。两张 L40S 上评价 Qwen2.5-7B、Llama3-8B，Fig.4 取筛成 Similar 的会话子集，不能当未筛生产命中率。Table 1：WMT19 的 Qwen BLEU Full Compute 0.3801、KVShare 0.3576、Prefix Cache 0.3745，SAMSum 的 Qwen Rouge-L 0.2234→0.2933，两个任务方向不同，未见足够统计区间支持“无下降”。§5 引预告 §5.3 与 TTFT，但实取 v1 在 §5.2 后到 §6，未见具条件的时延表；不采提速或复用安全。索引、编辑、验证、补算与失败重退都付费。拟 2 + 2 + 2 = 6；仅报告，当作 Ch45 精确身份与近似策略分立的反例，绝不批准跨租户缓存复用。

## #189 EDiT

[2503.16726v1](https://arxiv.org/html/2503.16726v1#S3) §§3.1–3.2、4.1–4.2、4.4，Tables 1–2、Fig.5；SHA-256 `4aa748cde351a14e065a50816a0ee25d06115af5ac976f32d69be4ee22e92094`。query 用卷积吸收本地信息，K/V 做空间聚合；MM-DiT 中 image–image 用线性近似，涉及 prompt 保 scaled dot-product，长文本条件仍付交互成本，线性并非全变量同时线性。PixArt-Σ 和 SD3.5-M 分开，各自有替代注意力/蒸馏消融；RTX3090 1024² 的完整生成分别以 20／28 步报告，不直接跨表合成。Fig.5 的 2.2× 是 Samsung S25 Ultra / Snapdragon 8 Elite 上 4-bit、1024²、单次 DiT forward；MM-EDiT 仍略慢于 SANA-MM-DiT，不当成真机全去噪/解码时间或质量全优。拟 2 + 2 + 2 = 6；暂缓 Books，需同 Ch24 的图文关系分工及 Ch49 部署边界定点比较，不能凭跨层题目就承诺写入。

## #221 Mobile GUI 的 CoT 对照

[2503.16788v1](https://arxiv.org/html/2503.16788v1#S4) §§3、4.1–4.5，Tables 1–3、Fig.4；SHA-256 `5002dc675840a1cca7234358bc4d3a1069a9e05573e9ac18855319a7391c8988`。两对商业 VLM 与受测 agent 设置做静态 ScreenSpot/AndroidControl 和 AndroidWorld 交互任务：部分归一 box 定位明显退步，AndroidWorld 的 Claude reasoning 较强，而另一对不支持普遍升级；即使总分近似，逐任务翻转不符合同一批成功简单加成。测试同时联动 prompt/输出格式和服务变体，不能作唯一 CoT 因果。Fig.4 的 3.11–14.78× 是 Claude 暴露出的 reasoning 和最终输出 token 的比较，不是该倍数的墙钟或金额，未把量化结果外推到 Gemini。拟 2 + 2 + 2 = 6；仅报告，Ch66 的评估边界需要分静态和闭环，Ch56 的预算选择不能由局部成功率独自触发。

## #279 SamuLLM

[2503.16893v1](https://arxiv.org/html/2503.16893v1#S4) §§2、4.1–4.3、5.1–5.5，Figs.11–15；SHA-256 `ad9d1bcf9c2f8d9b830cf5e970775a4d67800fb2a0b36ab0429d43786957e44f`。单机多 GPU，先从每模型经验输出长度分布采样、再模拟迭代，联选哪个模型同跑和各自并行度；实际阶段先后偏移时可重排。8×A100-80GB，目标是离线多模型作业 makespan，非线上单请求 tail SLO。§5.3 的 chain-summary 对 Max/Min 含 1.0× 等号；§5.4 混合作业为 1.2–1.4×，最大额外时间 68 s 或最高占比 4.6% 不保证同一配置。§5.5 无真输出长度时模型误差 6.5–38.7%，平均 25.6%；两项已知长度的另一个范围不能外推差值。分账搜索、profile 制备、编排换并行、抢占状态恢复与请求依赖。拟 2 + 2 + 2 = 6；暂缓 Books，先比 Ch56 现有模拟调度与在线重排邻段，单机离线不进 PD 机制。

## #324 Token Dynamics

[2503.16980v1](https://arxiv.org/html/2503.16980v1#S3) §§3.1、3.3–3.5、4.2–4.6，Tables 1、3–6；SHA-256 `f452da077a6aefd79017dba34df0d2f0cf3b43e8a25c56d429aa959d8e07aa42`。聚类 token 得到紧凑 base；保留网格/帧上的 cluster identity 作为较大的 dynamics map，再用 base queries cross-attend 到 map，不把 map 全部送进 LLM，簇不等追踪出的真实对象。Table 4 基线插值／固定／动态方案平均 3136／32／13.08 token，准确率 57.20／57.46／57.72；不同于所引用完整序列 11664 的全费用；Table 5 同组 LLaVA-OneVision 45.8→39.34（LongVideoBench）、43.5→38.15（VideoMME）。Table 6 只留 base 大幅退，map 要经特定融合才有用；极小 token 比例不能跨表拿来保证长视频同质，更不等总 FLOP 降相同比例。拟 2 + 2 + 2 = 6；暂缓 Books，Ch23 应核 map 暂存并在 token 预算前消费这一差额，不把保持 grid identity 写成运动真值。

## #369 Halton Scheduler

[2503.17076v1](https://arxiv.org/html/2503.17076v1#S3) §§3.1–3.3、4.1–4.2、Appendix H，Tables 1–4；SHA-256 `5142982f5863da5533f25c2721db9238e4e2567fed8402ed60120847855fcf52`。保持 MaskGIT 边缘抽值与不可逆 commit，改变选位；低差异空间次序让早期已知 token 更分散，而非证实空间距大必然条件独立。Table 1 705M／32 步，Confidence→Halton FID 5.93→3.74，IS 301.1→279.5、precision 0.87→0.81、recall 0.46→0.60，非所有指标同向；Table 4 同 480M 自有 T2I 的 FID 31.5→28.8，不与异模型训练数据归一。附录保不可自纠、复杂多对象失配；固定次序无需为换 sampler 重训，不等延迟实证或替所有解码策略。拟 2 + 2 + 2 = 6；Ch24 已分开位置与取值，暂缓判断空间覆盖替换置信次序是否值得独立窄位。

## #426 UniCon

[2503.17221v1](https://arxiv.org/html/2503.17221v1#S3) §§3、4.1–4.3，Table 1、Appendix B/C 的负例及测时；SHA-256 `451c4fa3ac4fa9b7e4883fda1a20566bee3e70e1463632ea043a887ee6`。预训练扩散底座只提供中间特征，trainable adapter 直接读条件并产出终值，不把 residual 回注原主干而必须沿其后部求梯度。仍执行底座 forward，项目不把冻结权重与无反传混称。作者成本配置是单 RTX A6000、同样 100 batch×16、部分输入特征预计算；不把约三分之一显存降／2.3×训练速度推广到完整训练配置，Appendix B 明说推理采样无同等收益。Appendix C 的 Skip-Layer adapter 直接输出可在 Canny 伤质量或 SR 崩溃；Table 2 的常规模型表现不抹该反侧。拟 2 + 2 + 2 = 6；暂缓 Books，仅对 Ch24 条件接入的计算图读口做对比，条件性能不能签掉保主干输出的旧分支。

独立批界：仅本批八项的标准证据及非写入 Books 决定已[独立通过](INDEPENDENT.md#03-25-第二批八项独立正式证据)，不重复首批，不扩成来源或日级签收。本批未改书稿。
