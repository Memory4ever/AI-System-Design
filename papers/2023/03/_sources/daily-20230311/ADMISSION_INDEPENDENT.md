# 2023-03-11 Daily：首批独立准入校准

复核者：Zeno，非 03-11 作者。仅查北京时间 03-10。对[原始 CS 日榜](https://web.archive.org/web/20230310165826id_/https://arxiv.org/list/cs/new)缓存复算 SHA-256，实值 `67717989d2f8d49f9f06d8bfedf23cf0c6433eca48548a07f83c3851ecf77ecb`；读的是 `announced Fri, 10 Mar 23` 和具体 New/Replace 项，并非回放捕获时刻或 abs 提交日期。仅下列具名材料和题名分层，未重扫 529 项。安全/加密/攻击指向不打开正文、不复述、不扩大队列。

## 五项 New 可继续

对照原榜位置和精确 v1，读完整题摘，限定本次要核验的设计差额。不签实测、Books 或日级完成。

| 项 | 裁决、受影响的选择及证据边界 |
| --- | --- |
| #198 [Dynamic Stashing Quantization v1](https://arxiv.org/abs/2303.05295v1) | 准入。拆开当下训练计算与写回、再读取的反传激活副本；若主要瓶颈在 stashing 流量，保存表示的精度可以是独立设计项。进一步核动态量化粒度、误差、回读/反传是否实际降低访问，以及 16-bit fixed-point 参照和任务（IWSLT17 等）。arithmetic/DRAM operation counts 不是墙钟或已经广泛训练 LLM，更不是 INT8 推理。 |
| #214 [Cloudless-Training v1](https://arxiv.org/abs/2303.05330v1) | 准入。控制面调配多区域算力与数据，实际优化依赖区域内/间的参数服务器同步策略：梯度累积的异步分支与模型平均不能混算。确版 HTML 不足，正式证据用[原 v1 PDF](https://arxiv.org/pdf/2303.05330v1)。核实际模型/规模、WAN 争用、同步老化及得出正确性的假设，不能从给出的比例泛化同质量或生产大模型吞吐。不跨到 Hunyuan 来源。 |
| #54 [InfoBatch v1](https://arxiv.org/abs/2303.04947v1) | 准入。依据 loss 对较低信息样本随机保留并重标梯度，改变硬剪样的期望偏差；末尾用回全数据是另一约束。进一步核无偏所需条件、实际训练时/计算与任务质量和方差，不称每步方向、全程收敛或任意设置无损。 |
| #277 [Grounding DINO v1](https://arxiv.org/abs/2303.05499v1) | 准入，限普通视觉 grounding。相较固定类检测头，语言分别作用于特征增强、查询选择与联合解码，改变何处引入类别/指代。核 COCO 零样本训练集限制、LVIS/ODinW 与 RefCOCO 的训练和评价切片，类别与属性指代非同指标，不由单分数说任意对象或实地能力，不用后版或取媒体。 |
| #215 [Adaptive Calibrator Ensemble v1](https://arxiv.org/abs/2303.05331v1) | 准入。发布后测试集难度变动时，固定温度及单一预备校准集不能保证最优；用预备的轻/重难两支及适配权另作校准。核目标难度实验是标签口径还是部署估计、分箱/基线与 ID/OOD 反侧，不由摘要认定准确率更高或任意人群均校准。 |

## 四件 Replace 与一条需收窄的拟判

- #427 [BT² v2 App. E/Table 8](https://arxiv.org/html/2211.03989v2#A5)相对 [v1](https://arxiv.org/html/2211.03989v1)有真实不确定性增量，准入重要修订。新侧训练 5 seeds，旧独立模型与新独立参照各训一次；50k、50 张/类、ResNet50-128、旧 500 类/新 1000 类仅数据变化。均值和标准差不能当所有模型、旧参照或全部兼容实验都有重复保证；不重报转换机制。
- #440 [Style Transfer v2 §§4.3–4.4](https://arxiv.org/html/2211.13203v2#S4.SS3)准入为新增消融与人评：[v1 §3.4](https://arxiv.org/html/2211.13203v1#S3.SS4)已经有 stochastic inversion，不能当 v2 新机制。v2 的对照把 inversion、强度、注意力等分开；§4.4 的 87 人/2,262 票主要就参考样式相合，另一 60 人偏好问卷不能水平均摊或作为内容保真。只凭文字和原文表述，不取任何样式素材。
- #458 [TW-BERT v3 §3.3/§4.4](https://arxiv.org/html/2301.01953v3#S3.SS3)对 [v2](https://arxiv.org/html/2301.01953v2)实际新增分层 frame selector 及阶段/帧数条件的对照，准入重要修订。已有 trajectory–word alignments 不算新；Tables 2–3 对层位和初始帧数的局部结果不授任意长视频、序列总成本或内容完整性保证。
- #497 [DREAM v2 §4.3](https://arxiv.org/html/2302.14416v2#S4.SS3)不承认「独立组件消融首次增加」：[v1 §4.3/Table 4](https://arxiv.org/html/2302.14416v1#S4.SS3)已有相同初始化/代表匹配的独立比较、早期和终局描述，关键行 69.4±0.4、53.1±0.4 继续在 v2 Table 3。v1 摘要称 10×，v2 以 `more than 8 times` 重述达到基线的迭代口径；如收，仅作资源声明修订，作者须把两个阈值绑定到原有曲线/配置，不能说发现新消融或测得真实运行加速。
- #414 [Explanation Evaluation v2 App. B.4](https://arxiv.org/html/2210.07126v2#A2.SS4)暂不按作者所述新增人评/题池模拟准入：[v1 题池模拟与 Fig. 8](https://arxiv.org/html/2210.07126v1#A2.SS1.SSS0.Px9)已是 100 题池、25 题/参与者、20 题时相关趋稳；v1 还有人评和代理相关实验。v2 对应是 B.4/Fig. 10，补充展开不能按新样本记入。若比较 §4.1 和 B.3 实证出现不同代理、样本/统计或影响最终判断的具体新增，再对该差额校准；不宣称两版逐字等同。

另抽 [RBF coresets v1](https://arxiv.org/abs/2303.05151v1) 的局部理论分层：只支持特定 RBF 参数/损失的核论证，不以 coreset 一词当基础模型训练资料。未核其余拟入选、未在表中具名的替换与各机构覆盖；不代作者证据或整日终审。
