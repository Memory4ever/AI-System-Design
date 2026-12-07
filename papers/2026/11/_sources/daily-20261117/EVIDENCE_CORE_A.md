# Nov17标准证据批A（独立待核）

作者nov17_fresh。准入层已root R3通过；本文件是实际方法/评价审阅，不把HTML抓取算已读。两项均5～6标准充分即停，无实现运行或实验复现。

## 2611.17472v1 — Do MoE Routers Benefit from Ensembling?

评分2+1+2=5。本日RAW_abs_17472与RAW_html_17472；官方recent Mon16精确ID出现，当前abs仅v1、未见撤回/纠错标记；版本/事件资格最终汇总不以Nov12提交替公开日。

实际读§3.1–3.6及§4，§2定义随公式核必要范围：router ensemble用算术平均proposal权重，diversity是每router诱导的**预测输出差别**，不是weight vector距离；没有router target gold。性能—diversity分解需平方误差/交叉熵对应的aggregation，式5一般不适用于geometric mean。专家聚合结构不因router averaging就变sparse topK LLM。

实验为underparameterized全连接MLP，CIFAR10/SVHN与Bike/Energy两回归；每seed独立85/15 split，expert/router widths4/8/16、experts2–32、routers0–32；图像100epoch/回归2000epoch、load-balance Gini lambda.2。Scaling固定其他配置跨相同5seeds，展示mean/IQR；gradient/aggregation实验每项100paired配置，随机seed也属配置，不是所有图上100独立重训同一条件。early stopping选validation checkpoint，本文没有独立heldout test，因此只能报告这些validation配置。

机制控制把expert-diversity梯度对expert参数停掉，仅问router是否学习该项；直接router-diversity实验其余task梯度停掉但loadbalance仍在。新增router三任务小幅改善、SVHN主要只0→1有效；expert diversity增而individual expert准确下降，router诱导输出diversity提升但单router表现稳。expert-diversity gradient三任务均值约5%改善却不一致提升expert diversity，作者明确中间机制未明；直接router diversity提高多样却损individual router accuracy，几乎抵消。arithmetic优于geometric三任务，SVHN IQR约±20%，不能称普遍优势。固定uniform localusage100%仍差，usage均衡不能替代有用加权。runtime未测，作者只推测多router费用不值收益，不当实测总训练/推理成本。

硬件/precision/线上length/batch/concurrency/SLO：必要正文Not Disclosed，长度/SLO也不适用于主要MLP损失实验；没有性能保证。不为补这些字段遍历附录/复现。没有将作者“computational cost抵消”写成已测端到端结论。

Books拟仅报告：这是小型soft ensemble的条件性对照，新router输出diversity分析不应直接转成LLM topK/EP生产recipe。已读Ch21 dense→router前导与top2例子，书的主要问题是条件执行参数容量，不因本文router数/soft weighting配置扩一条未获LLM支持的长期选择规则。保其反例与研究线索，不以主题相似自称已有覆盖或必须写Book。

## 2611.17501v1 — Native MXFP6 engineering boundary

评分2+2+2=6。RAW_abs_17501与RAW_html_17501；official Mon16精确ID，current abs仅v1无已见withdrawal/correction。实际读§3/4/5及直接A.5 E2E配置，不读全部A.1–A.4推导/逐图或代码。条件准入的决定事实已经恢复：**不是只把旧量化换广告业务**，而是MI350X原生E2M3×E2M3矩阵路径的24-byte/32值非powerof2存储、scaled matrix instruction/软件pipeline及producer-packed layout同consumer协同；单独activation准备曾让整体linears比FP16更慢。

格式：MXFP8 E4M3/MXFP6 E2M3每32个值共E8M0 scale；相同三mantissa位且scale仅2幂移exponent，normal-range值舍入可同，但E2M3较窄range使相对blockmax约4–8倍以下的subnormal丢精度。不是MXFP6等价MXFP8所有值，也不是只凭位宽保证quality。E4M3的NaN最高编码用OAS-S，E2M3无NaN用OAS，不能混其scale规则。

native kernel让K tile192elements=144bytes、分3×64subtiles，对A走LDS三buffer、B离线preshuffle后VGPR ring，scale直接reg；shape-specific tiling/splitK，额外partial reduction也付费。关键旧失败：分离准备+未调GEMM的linears batch1024比FP16慢1.6–5.2×。Inductor将abs/max/scale/clamp/cast/byte-pack融合到producer才不重复读写。内核最优K-tile-major与当前E2E row-major packed activations不同，后者尚未完全接入最优producer；不能把kernel倍数当当前整模型QPS。

测量：两生产ads模型A/B（非LLM）；real生产捕获A53批/约17.9K用户广告examples/313callsite47shape，B63批/约19.9K/202callsite46shape。跨格式只交集supported callsites，FP8/8bit排除少量head，MXFP6任意shape靠padding；padding在各format对齐。actual低bit GEMM输出QSNR对FP16，QSNR不是业务NE。纯GEMM在预量化activation上、MI350X/batch1024与2048、flushL2/50调用median，不含准备；E2E则AOTInductor/PyTorch2.16/HIP7.0.51831，全model含producer/reduction/hostlaunch、每侧20warmup/200timed/seven alternatedpairs。

E2E A为seed20261028 benchmark-generated requestbatched128/256requests对1024/2048ads，B为real64/128requests；每pair值/shape/dtype/stride一致。NE实验6/3任务均在.01%容忍，A/B分别80.8/72.9%**unique linear weights**为MXFP6，不含bias/embedding，不等wholemodel占比。QPS相对productionFP8为A5.3/1.5%、B14.3/7.6%，95%CI只withinprocess七pair bootstrap，非独立compile/day。数值rtol.01检查对unchanged原模型和NE是两份义务。另FP8/MXFP6双方autotune，A batch2048净提升1.2%，不借用未匹配baseline的1.8%配置改进冒更大收益。在线arrival/concurrency/SLO、整机power/成本未披露，不由throughput预算授线上时延保证。

Books拟已有覆盖：读Ch49“量化为什么不自动带来加速”1699–1750、1777“格式字段与分组缩放必须有共同消费者”、2694“Microscaling Format阶段身份”：实际承载dynamic activation reduction/cast/metadata热路径、packing/layout/kernel消费合同及格式/阶段/shape共同验收；native低bit指令与端到端收益分账已在同一链。本文新增的24B/192tile/MI350X具体路径是实现实例，不把参数数字/广告NE阈值移成通用LLM规则。当前source足以支持新native可行性证据，但无新通用验收机制需要再加书段；不声称现书已含该实现。未改Books。
