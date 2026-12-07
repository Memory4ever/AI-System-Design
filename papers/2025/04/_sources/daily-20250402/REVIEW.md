# 2025-04-02 作者审阅

本窗为北京时间 2025-04-01。公告身份见 [DISCOVERY](DISCOVERY.md)。以下是作者检查，不是独立回执；未运行代码，不把论文自报结果当复现。

## 首批正式证据

### ShieldAgent：候选四项证据如何进入 guard 判决

- [精确 v1 §3.1–3.3、§5.1–5.2、表 3–4](https://arxiv.org/html/2503.22738v1#S3)：当前动作、观察、已发生交互与规则图库进入独立检测器。检索候选 rule circuits 后使用证据收集工具，输出动作安全标签、逐规则结果和解释。规则是否检索到、工具结果是否可信、概率判断是否可靠是三个不同的失效面；检测器不拥有业务授权。对照含 Direct、GuardAgent、Rule Traverse。ST-Web 中 91.1 ACC / 4.4 FPR 对 Direct 74.1 / 4.2，准确率升但误报未同降；在线表 4 是条件于任务成功的合规率，不是所有请求的安全率。规则维护、检索、工具调用和复核都有成本；无穷规则覆盖、实际授权和对任意攻击的保证不成立。不提取攻击配置。
- Books 已有覆盖：[PLATFORM-SECURITY Ch72 §Always-on Guardrail](../../../../../books/part-06-ai-infrastructure/72-security.md#always-on-guardrail-可以共享编码但不能共享最终-authority) 已写 detector 只产生证据、不取得 policy 权限，以及域检索漏选导致 false safe；[AGENT-PLATFORM Ch84](../../../../../books/part-07-agent/84-agent-platform.md) 三平面段要求真实回执独立于授权。保历史路线和有限对照，不重写。

### DiTFastAttnV2：文本交互保留，按头分配计算和复用

- [精确 v1 §3.1–3.4、§4.1/4.5–4.6、表 3–4](https://arxiv.org/html/2503.22796v1#S3)：MMDiT 文本和视觉 token 联合注意力；arrow 将 sparse window 施于部分视觉对，同时保文本交互；逐头输出缓存与缩小当步读取支持是不同近似。单 A100、16,384 视觉+512 文本、75% 稀疏的 kernel 2.76ms，Flex 3.18、全 FA2 9.81；不能用 3.55×替代文中 FLUX 2K 完整出图最高 1.5×。SD3 1K 表 4 中 residual sharing 行 SSIM 更好而 HPSv2 .2906 低于原 .2926，不能说指标齐升。保离线配置搜索、kernel 处理混合块和生成费用；模型名设置与表标题写法不一致，不扩大精确 SKU/权重版本。
- Books 已有覆盖：[MULTIMODAL-GENERATIVE-PARADIGMS Ch24 当步读取范围](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#current-step-adaptive-and-local-attention-support) 及其前一段已有逐头/分组稀疏支持与跨步旧结果是两种近似、密集回退和全费；另保图文边界和本地实测作报告历史对照。

### Quamba2：状态组不是通道尺度，重排不是量化等价

- [精确 v1 §4.1–4.2、表 3–5、§5.3–5.4、§6.1](https://arxiv.org/html/2503.22879v1#S4)：若 SSD 与相应归一化权重沿通道一致变换，将输入投影、卷积、归一化和输出侧权重离线配对置换，在实数未量化路径不会仅因改布局改变输出；用校准人口的幅度持久性给 x 分组定标，是独立经验假设。B/C 使用状态组尺度；不是 x 通道排序施给 B/C，也不证明不同序列上的排名不变。8B、batch 1、TTFT 1024：A5000 W4A8 TPOT 7.43ms vs W4A16 7.58ms，而 TTFT 140.78 vs 209.19；Orin Nano 8G 的 W4A16 TPOT 78.77 略快于 W4A8 79.91，但 TTFT 2316.23 慢于 2088.03、FP16 OOM。SSD 微测表 3 是 batch 8，另结算；量化准确率、校准/旋转、分组元数据、卷积和递推 consumer 均有代价。消融正文交叉表号不稳，按表题识别 W4A8 和 W4A16，不采用统一提速保证。
- Books 暂缓 PRE：[INFER-TENSORRT-LLM Ch49 §变换与 Scale 范围不能独立于共享轴选择](../../../../../books/part-05-inference-system/49-tensorrt-llm.md#变换与-scale-范围不能独立于共享轴选择) 已覆盖变换/共享轴协同、核实 kernel 与质量。具体可能新增的是 SSM 内 x 通道组与 B/C 状态组分别定标、成对置换及跨递推消费，模型语义仍归 Ch22。精确窄案见下。

### Factored Agents：工具格式化是独立交接，不是执行权限

- [精确 v1 §3/4.1–4.6、表 1、§8](https://arxiv.org/html/2503.22931v1#S3)：GPT-4o planner 决定工具及所需信息，专门 SLM 把自然语言提案转为调用格式；工具结果回传 planner。等价提示基线 FAEP 上，Gemma3-4B Retail Pass@1 .45>.37，Airline .25<.29；12B 分支 Airline .31>.29，结论不能用零售胜率替航空。作者还承认交接单向、未与 constrained decoding 系统比较；二次调用时延、微调、跨工具漂移和 schema/参数业务校验不可省。
- Books 已有覆盖：[AGENT-TOOL-CALLING Ch78](../../../../../books/part-07-agent/78-tool-calling.md) selector 只提交工具提案、description 帮选择、schema 帮参数而业务校验/授权归 executor。不同模型承担两工序保为历史取舍，不把格式成功或局部 Pass 当业务正确。

### MoLE：部分共享专家投影的负侧是投影方向与转换质量

- [精确 v1 §3.2–3.5、§4.1–4.3、§5、附录 A–D](https://arxiv.org/html/2503.23100v1#S3)：按组共享输入侧低秩基础映射，保留每专家在潜空间的变换。表 1 的 top-1 FFN 算量是设计计算而非实际 EP 越机通信。32 experts、8/group、序列≤512 的 Wikipedia 小规模从训损失稍高；它与压缩已有 Qwen1.5-MoE-A2.7B 是不同证据。转换中按方向分解会有残差，表 3 原 GSM8K 60.1，k=10 59.4，k=60 14.3；表 4 k=10 扩至 down operator 时 43.2，不能用少参数推等质。因子构造/适配、真实矩阵形状、路由和回归都计费。
- Books 已有覆盖，待独立核对：[MODEL-MOE Ch21 §Total parameters 与 Active parameters](../../../../../books/part-02-model/21-moe.md#total-parameters-与-active-parameters) 的 MoBE 段已写同类 up/gate 各自跨 expert 共享基底、保私有变换/原下投影、active 成本和路由 top-k 分开。MoLE 表 4 的 down 反侧属于历史对照，不另占后面的组共享小节。

### Cocktail：按 query 定位精度，按位宽组织物理读口

- [精确 v1 §III-B/C、算法 1、式 4–5、§IV-A、表 II/V](https://arxiv.org/html/2503.23294v1#S3)：按 query/context chunk 相似度选 2/4/16 bit，prefill 按位宽整理 cache，decode 全局拼分数统一 softmax、再按组乘 V 求和。置换等价的前提是 K/V 和 mask 成对采用相同置换（位置已在正确原坐标处理或同样传递），只在保存相同数值时讨论；算法伪码的 mask 未显式显示对应置换，不补实现细节。A800 80GB 结果与 Atom/KIVI（INT4）及 KVQuant（1% FP16）不是相同平均位宽强行比较；表 V 去掉物理重组一项，TPOT 29,653µs vs 全法 15,201µs，显存 20.6 vs 13.7GB，说明在该实现上不能只测位宽；无模块 I 的 F1 19.33 vs 21.21，原法不是各项无损。128 输出 token 的单卡数据不替多轮、跨 query 共享前缀、packing/检索、TTFT 或服务 P99。
- Books 已有覆盖：[INFER-KV-CACHE Ch45 §Inner-dimension Grouping](../../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#inner-dimension-grouping-把量化误差与物理读取布局绑在一起) 与同章 §压缩、索引与共享必须提交同一个 KV Identity 已要求布局、原位置、尺度与读者共同验收且物理读取不同于数学压缩；本论文的有限组成反侧留报告。

## 共享 Books 待协调 PRE

以下只是可选择的精确段落，不是方案通过或已写。只在独立复核确认现文无同一命题时采用；写入权由主协调另行安排。

- **Ch49 `INFER-TENSORRT-LLM`**，放“变换与 Scale 范围不能独立于共享轴选择”内：选择性状态空间模型里，输入通道和状态组不共享同一个量化坐标。[Quamba2 的受限 Mamba2 路径](https://arxiv.org/html/2503.22879v1#S4)按校准幅度归并 x 的头与通道，并把同一置换配对固化在输入投影、卷积、归一化和输出投影；B、C 则各按原状态组定标。通道重标记在成对且未量化的路径不改变递推，低位近似的误差和校准迁移仍要各自验收。内核微测与整请求 TTFT、TPOT 分开，Orin 与 A5000 的位宽取舍不完全相同；分组、布局或误差不合时保较高精度与原执行路径。
- **Ch21 `MODEL-MOE`** 原备选窄案撤回，不在共享位置排写入；仅请独立复核现文 MoBE 段和 MoLE 的 down 反侧是否足够支持“已有覆盖”。
- **Ch76 `AGENT-RAG`**，拟放逐文参数化与共享池对照之后，仅请 PRE，未占用共享位：逐文训练不是生成文档增量的唯一办法。[DyPRAG 的受限分支](https://arxiv.org/html/2503.23895v1#S3.SS2)先用一批文档各自训练的 adapter 作教师，再用共享生成器把新检索文档的表示映为请求内的低秩更新；它用离线教师和运行期编码、翻译、装载换取不必给每篇新文档先训练并持久保存一份 adapter。联合原文的对照不能孤立归因给生成参数，也不省该分支的原文 prefill；应把文档版本、base、生成器与临时更新共同绑定。未验证来源可追溯、旧更新撤销或净服务收益时，保原文 RAG 或已验证的逐文资产。原表 4 标签不一致的单例不进入书稿证据。
