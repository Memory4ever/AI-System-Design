# 2025-04-25 后批五项独立复核

Harvey（非报告／证据作者）。只核 Dirac 的 [后十三项证据中前五项](EVIDENCE.md#后十三项作者证据与-books-比差)：New #116、#138、#163、#333、#384。另八项由 Feynman 独立处理；不覆盖机构、排除、其它候选、书稿写位或整日。

## 窗口与准入

独立核 [05:35:43Z 原榜回放](https://web.archive.org/web/20250424053543id_/https://arxiv.org/list/cs/new) 和 [02:34:10Z 同日回放](https://web.archive.org/web/20250424023410id_/https://arxiv.org/list/cs/new) 已取的原始 HTML（`/private/tmp/aisd0425-list`、`/private/tmp/aisd0425-before`）：各 2,121,893 B，SHA-256 均为 `df4251378a0142fc780361f5ecc0f7e1390650725a1075b336b63b13bf8d269c`。实际解析页头 Thursday, 24 April 2025、New 388／Cross 52／Replacement 272；只提取指定 New 五个榜位，逐项与其精确 v1 题名、完整题摘和版本记录对读。五项按北京时间 **2025-04-24** 的实榜公告归档；v1 页的 Apr 23 是提交，不作公开日，不宣称全球首次可读。

## 正式证据与 Books 比差

- **#116 [Transitive Array v1](https://arxiv.org/abs/2504.16339v1)，3+2+2=7，准入和深入证据通过，仅报告。** [§§2.2–3.4](https://arxiv.org/html/2504.16339v1#S2.SS2) 中两掩码必须读同一输入片；父掩码已算好才可加差位，不同父候选中只取一条合法依赖再平衡树／lane。这不是相同权重值查表，也非免费平行执行。全 tensor 的静态计划可能在小 tile 找不到前缀；[§§5.8–5.9/Fig. 13](https://arxiv.org/html/2504.16339v1#S5.F13) 仅为首个 LLaMA-1-7B FC 的 8-bit TransRow 配置，动态较小 tile 占优，所测行数到 1024 差异缩小至相当；真实位片略好于均匀随机不能推广。§5.1 是 28nm RTL 综合／Cacti／500 MHz 周期模拟，Fig. 10 只计 FC；Table 3 的 5.82（W4/A8）对 Olive 5.86、FP16 5.68 并非同精度实硅对比。[Ch49](../../../../../books/part-05-inference-system/49-tensorrt-llm.md#L2067) 已分输入身份、pattern 复用、存储与执行控制。差额是子集依赖和静态失配；专用阵列的证据不足以更新通用计划选择或部署结论。
- **#138 [SplitReason v1](https://arxiv.org/abs/2504.16379v1)，2+3+2=7，准入和深入证据通过，仅报告。** [§§3.1–3.3、4.1 Fig. 5、4.4、5](https://arxiv.org/html/2504.16379v1#S3)：小模型决定交出／收回一段生成，控制端读取大模型正在写的内容，不用小模型草稿做目标分布验收。需分开实际精度原型和提议的流水：前者 vLLM 0.8.3 尚无 prefill/decode overlap、按 64 token 检查，后者延迟用 A6000 profile 模拟（大于 8B 的 profile 用双卡）。AIME24 上学到的 1.35% 中位交接超过随机 10%，随机本身也有收益，非等总资源的因果对照。GRPO 有准确率分量但不真实交接，不能当联合策略准确率标签；仍付双 KV、额外 prefill、训练与编排。[Ch82](../../../../../books/part-07-agent/82-multi-agent.md#L625) 已有逐步路由与状态／回退成本；本篇的返回控制和双 KV 是特定实现差额，流水收益尚非实测，不能据此写普遍调度准则或精确采样。
- **#163 [TCSM v1](https://arxiv.org/abs/2504.16431v1)，3+2+3=8，准入通过；正式证据需先限定识别命题，Books 仅报告。** [§3 Eqs. (2)–(8)、Props. 1–3，App. B.1–B.3](https://arxiv.org/html/2504.16431v1#S3) 匹配给定同一带噪状态的 clean 序列邻居概率比；其中的 clean 先验比仍乘前向路径似然比，不是把加噪核删掉。严格 proper 损失共享理想匹配解，不当然同值同梯度；Prop. 3 的等价仅在真后验作 proposal、score 用 Gen KL、条件形式用指定加权 forward-KL 与 Itakura–Saito 时成立。Table 2 的 MDLM 等是附参数化／噪声／carry-over 的特例。§5.1 Table 6 的 BCE/Gen KL PPL 21.87/21.74 仍劣于表列 EDLM NCE 21.52；§5.2–5.4 的奖励、偏好、AR 蒸馏为不同实验，teacher 邻居似然需要额外求值或近似，不能把接口可能性当同预算质量优势。[Ch24](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#L2165) 已将目标边缘、联合分布和路径分开；新的 clean 邻域监督接口可留报告，不以不完整的识别条件做书稿 PRE。

  **请作者补反例。** App. B.1 的引理要求整个相应域上均匹配，Prop. 1 证明只得到真支持点上的匹配，不能不加条件地跨到整个模型分布。固定一个带噪状态，用二进制三位串，真实后验 `p(000)=p(001)=1/2`，取 `h=p`、1-Hamming 邻域；模型置 `q(000)=q(001)=1/4, q(110)=1/2`，其余为零。真支持两点相连；分别在二者计算到所有一位邻居的比值，均与真比值逐项相同（`110` 到两点的 Hamming 距离分别为 2、3），但模型为支持之外保留了半数概率质量。实际枚举核过。安全表述：在匹配的连通支持内确定相对质量；若要推出全分布相等，还须同支持或另给排除未约束域外质量的条件。不改论文公式，不用该反例否定表中结果或有支持约束的特例。

- **#333 [RAMba v1](https://arxiv.org/abs/2504.16795v1)，3+2+3=8，准入和深入证据通过，仅报告。** [§§3.1–3.2](https://arxiv.org/html/2504.16795v1#S3) 每步按 query group 选块，共享同批选择和已搬运 KV 给多个 HSA 层，不是整请求只搬一次，也不是所有 query group 必选同一批块；CPU 留完整历史 KV，GPU 的选择键仍随 `L/S` 增长。§4.3/Fig. 3 的 64M 是简单 passkey，正文另述同类 RULER 单针到约 4M，Table 3 的 1M（370M，含 reset）已见单针／高频词 24%／20%，不能混成相同测试。§4.4 [Table 6](https://arxiv.org/html/2504.16795v1#S4.T6.fig2.1.1)：64K prompt，B16、不含 prefill 的 100 token 生成，offload 共享 4.02 s、不共享 5.95 s、不 offload 2.76 s、Mamba-2 2.84 s。印式乘积确为 8,388,608 B（8 MiB），不是 8 GB；不补猜测倍率或把它当全程计量。正文末句的约 90% 训练吞吐对应同栏 [Table 5](https://arxiv.org/html/2504.16795v1#S4.T6.fig1.1.1)，不能引成 Table 6 的 decode 结果。[Ch22](../../../../../books/part-02-model/22-long-context.md#L1338) 已分递推、精确回取、访问预算与端到端正确率；此处的跨层共用具局部度量，不批准常量总显存或通用检索。
- **#384 [GNA v1](https://arxiv.org/abs/2504.16922v1)，3+2+3=8，准入和深入证据通过，仅报告。** [§§3.1–3.3](https://arxiv.org/html/2504.16922v1#S3) 让成组 query 读其组代表的邻域，多个窗口边界相齐才少做结果会被 mask 的计算。stride 与窗大小和分块受约束；这是改变可见集合，不是保相同 mask 的 retile。用访问的 Q/KV tiles 作模型，再在 Blackwell CUTLASS FMHA 实现；Fig. 5 才是局部 attention，Tables 4/6 的 FLOP-wise、tile 模拟、B200 三列均是该 FLUX 配置的端到端口径，不能叫 kernel 倍率。URAE/FLUX-1.dev 4K、80×80、前 9/28 步 dense，stride 1×1→16×16 时三类倍率分别为 1.46×不变、1.42→1.46×、1.37→1.45×（都相对 dense）；dense 129 s→89 s 时 counting 0.5500→0.4969、MAN-IQA 0.3718→0.3462，不能由 GenEval 总分抹平。现有 [Ch49](../../../../../books/part-05-inference-system/49-tensorrt-llm.md#L1580) 已分逻辑 mask、执行分块和实际访存；这项改变 mask 形状的实例保留质量和 tile 边界即可，不能用单个窗口／设备改写 exact retile 或批准净生产加速。

**批次回执：** 五项准入均通过，均属深入，Books 均为仅报告。#116/#138/#333/#384 证据可按上述边界投影；#163 只等作者同步支持外质量反例、收窄识别命题后定点回核。当前实际日报尚未出现这五项；不预签投影、实际 POST 或整日。不改作者稿、Books 或状态；无实验复现。

## 两处修正实际回读

- **#163 TCSM：正式证据通过。** 实读 [EVIDENCE 首段](EVIDENCE.md#new-163-tcsm-v1)，`h=p`、三位串的 `p/q`、两个 1-Hamming 邻居列表及域外 `q(110)=1/2` 都与独立反例相符。已明确真支持内的比值一致只固定相对质量，不能排除域外质量；要推出全分布相等，须同支持或另有排除条件。接下去仍把 Prop. 3 的特定等价条件、三种后训练实验及教师费用分开，不否定额外支持条件下的特例或实验。可投影 8 分深入、仅报告。
- **#138 SplitReason：实测／模拟分界通过。** 实读 [EVIDENCE 修正段](EVIDENCE.md#new-138-splitreason-v1)，Fig. 5 左的精度来自未重叠 prefill/decode 的 vLLM 原型，右图是 A6000 分组件 profile 喂给拟议流水的时延模拟；大于 8B 的双卡是 profile 条件，不是算法固定卡数。双 KV、控制检查粒度和 GRPO 没有实际调用大模型的限制保留。可投影 7 分深入、仅报告。

**本切片五项正式证据均可投影，均仅报告。** 只关闭上述两处证据修正；不预签日报 §3/§4、其余八项、来源或整日。
