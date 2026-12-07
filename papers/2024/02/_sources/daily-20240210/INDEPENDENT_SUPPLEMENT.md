# 2024-02-10 独立补充准入｜两个 Cross、五个 Replace 与条件项

复核者：Aquinas（非日报作者；作者 Descartes）。只核 [DISCOVERY 补充子集](DISCOVERY.md#第二批主题补核)，不替正式证据审阅、Books 判断、其他 New 或日级验收。来源窗北京时间 2024-02-09（UTC `[2024-02-08T16:00:00Z, 2024-02-09T16:00:00Z)`）。实解析 [同期 arXiv 原样回放](https://web.archive.org/web/20240209050810id_/https://arxiv.org/list/cs/new) 的同哈希本地副本 `/private/tmp/asd240102-boards/20240209-20240209020241.html`：1,276,696 bytes，SHA-256 `c796f488015c0363724856bb361a0a9ad6124d519fb71bd1e513d6e53196954c`，三段头均 Fri, 9 Feb 24，369 New / 55 Cross / 218 Replace；仅定位具名条目，无 Catchup 或全榜重审。文件名与引用回放时刻分开，不作为实际发布时间。

**结论：** #382、#414 的 v1 替代机制/测量边界可进入审阅；#480、#539、#570、#583、#596 只按受影响部分审重要修订，不重新评分或重收首发。#368 和安全条目仅如下条件，不计入这七项。

## Cross｜两个精确 v1

原榜确认两者主类均 `stat.ML`，不是由 CS Cross 标签猜首日。[同期官方规则](https://github.com/arXiv/arxiv-docs/blob/f5ae15ba6afd7151d45e950355595a2fc0875458/source/help/availability.md#L10-L28)下，两个提交都进入周三 14:00–周四 14:00 EST 的批次，名义最早公告为周四 20:00 EST，即 UTC 02-09 01:00。官方最终 ID 的分配规则、同 DOI 的 DataCite `arxiv.content/findable/registered` 字段和所见同期实榜相互支持，整个可能区间均在北京 02-09。登记秒不是公告秒，不证明全球首次公开或 stat.ML 整榜覆盖。

| 榜位及确版 | 核实与准入范围 |
| --- | --- |
| #382 [NFA / empirical NTK v1](https://arxiv.org/html/2402.05271v1#S2.SS3) | v1 提交 02-07 21:31:53Z，[DOI 登记](https://api.datacite.org/dois/10.48550/arXiv.2402.05271) 02-09 02:28:30Z。§§2.2–3.2、Props. 3/5/6 用减去初始权重的 C-NFA 区分早期权重向初始 PTK 对齐与 PTK 自身变化；PTK 是分层经验 NTK 的一个因子，不等于整个 NTK。二阶起点、全连接/梯度下降条件、MSE 与零初始输出演算和单隐层二次激活的精确预测分别限定；两隐层 ReLU 只是近似/经验支持。§4.2/图 5 的层级更新速率试验可作有限干预，不从代理相关推出普遍泛化或训练净收益。 |
| #414 [In-Context Autoregressive Learning v1](https://arxiv.org/html/2402.05787v1#S3) | v1 提交 02-08 16:24:44Z，[DOI 登记](https://api.datacite.org/dois/10.48550/arXiv.2402.05787) 02-09 02:40:49Z。§§3–6 是无噪 AR(1)：将从序列识别转移与给下一步预测分开。增广 token、可交换正交矩阵与单层线性注意力下的一步内目标梯度解释，不是非增广版的证明；后者用对角头、特殊输出位置和无 residual 来刻画零损解。非交换正交是受限实验，不能据此说通常的 softmax Transformer 在推理必做梯度下降、或将同分布拟合当跨分布保证。 |

## Replace｜精确父版和当窗版

下列提交秒仅用于辨认版本，与 R 榜联合确认北京 02-09 公告归属；不回投后版。对读本地作者缓存 `/private/tmp/asd-0210-author/` 中相应两版 HTML 及官方 version history，只讨论差额。

| 榜位及确版 | 差额与必须保留的反侧 |
| --- | --- |
| #480 [NeuralMatrix v2 §3.2](https://arxiv.org/html/2305.14405v2#S3.SS2) → [v3 §3.2/§5.3](https://arxiv.org/html/2305.14405v3#S3.SS2)，02-08 10:11:27Z | 旧固定分段和 GEMM 映射仍在；v3 增加逐段输出偏移校正、按区间改分段宽度及额外参数相对于逼近精度的比较（Fig. 7 / Table 2），可审近似配置与额外存储。两版皆写同型号 XC7VX485T，但 **v2 Table 2 是 1 GHz，v3 Table 1 是 200 MHz**；同型号不能当同频或同精度、同模型/数据对照。仅审 v3 内受控质量与参数代价，不能归因跨版吞吐/能效或套到 GPU。 |
| #539 [Lag-Llama v2 Table 1](https://arxiv.org/html/2310.08278v2#S5.T1) → [v3 Tables 1–2/§6](https://arxiv.org/html/2310.08278v3#S6)，02-08 05:49:04Z | 旧版未见集表仅两集的 zero-shot，另有已训练条件下的扩量分析；v3 在七个未见集分零样本、相应数据微调，并用各训练集最后 20/40/60/80% 历史做少样本适配。后者是微调，不是推理时提示；监督对照由同可用历史从头训，没有配平上游预训练。v3 对零样本平均名次 6.714 与微调后的改善分报，不宣称零样本普遍领先或跨版本提升。只取通用时序迁移，不取行业预测。 |
| #570 [Headless-AD v1](https://arxiv.org/html/2312.13327v1) → [v2 §§4–5/Figs. 6–9](https://arxiv.org/html/2312.13327v2#S4)，02-08 12:30:09Z | 旧版两图已有 bandit 后悔值和动作集合变动，非新机制；v2 增普通 contextual bandit / 网格导航、人为动作集合变化与提示/目标消融。总结必须同时保留短、长回合对提示依赖不同，替代目标的最终后悔值可相近但覆盖的动作更少，不能只取均值。一并核附录 Table 1：A100 普通网格 27h/19h 是训练**加评价**，Headless-AD 评价集合更多，不能当等预算训练开销或加速。只准入有限模拟接口，不采现实或有害操作。 |
| #583 [RoSA v4 §§4–5](https://arxiv.org/html/2401.04679v4#S5) → [v5 §4/Table 2/附录 A](https://arxiv.org/html/2401.04679v5#S5.T2)，02-08 15:43:44Z | v4 已有低秩＋稀疏、Sputnik SDDMM 和小数据集 2/3 epoch 择优；v5 **不是新增延长训练本身**。新增冻结底座 4-bit 双重量化的单 epoch QRoSA/QLoRA/QSpA 比较，及利用掩码分布的专用实现和合成 kernel 测时。v4 Table 2 是掩码估计，不能按表号作前后差。v5 Table 2 的 QRoSA* 是拆分择优，(r=32) 档 SQL 88.3 对 QLoRA 89.0；显存与不同指标不统胜。附录 Fig. 6 的 1.36× 几何均值为合成 SDDMM hotspot 比 Sputnik，非量化训练全程或线上推理。 |
| #596 [UALA v1 Table 2](https://arxiv.org/html/2401.14016v1#S4.T2) → [v2 Table 2](https://arxiv.org/html/2401.14016v2#S4.T2)，02-08 03:53:34Z | 只收普通 QA 测量更正，不重收旧选择机制。UALA-M 的 Llama2-70B HotpotQA EM/调用从 36.4/1,302 改为 38.4/925，但 StrategyQA 从 66.4/492 改为 66.1/572；加 Backoff 的对应两组 40.4/1,302→40.2/925、72.2/492→71.8/572。Table 3 与附录 Tables 12/13 也有对应差分；主要是多次推断行，不能迁移到单次推断或由调用数代全 token/墙钟。校准标签/文字整理不当新实验；原稿未证明数表变化源于一次新受控重跑。 |

## 仅条件｜SPHINX-X 与安全边界

- **#368 [SPHINX-X v1 §3.2](https://arxiv.org/html/2402.05935v1#S3.SS2)：只可继续核当窗正文，非权重或产品首发。** New #368、v1 提交 02-08 18:59:48Z，与当窗原榜吻合。实读 [官方 README 路径历史](https://github.com/Alpha-VLLM/LLaMA2-Accessory/commits/main/SPHINX/README.md?since=2024-01-01&until=2024-02-11) 缓存（末页）；[Tiny 固定对象](https://github.com/Alpha-VLLM/LLaMA2-Accessory/commit/3349f96cfb6b7b6a8ad50740ea50753564bd4fae) 01-12，[MoE 对象](https://github.com/Alpha-VLLM/LLaMA2-Accessory/commit/66f3a9c4c03ecd53fc2450e4f2e45ac15a3812ec) 01-05，项目 README 明列两日 release；不能拿 Git 提交秒当公开秒。论文实际去掉 CLIP-ViT/Q-former，对完全 padding 的子图用可学习占位而不是编码，并将仍冻视觉编码器的训练改为一阶段；不是把任意无信息区域略掉、零 token 或全参数解冻。§3.4/§4 改底座、数据、分辨率或训练方式的组合模型成绩不分摊给任一改法。只核新公开的正文和确实隔离出的对照，不宣称上述机制本窗才上线。
- **范围条件，不签这些材料准入。** #39 只保留更新权重后须独立作安全回归的发布边界，不取破坏对齐的方法；如无可单独采用的防御聚合则继续排除。#277 维持此前安全排除；#638 缓存 v1/v2 的规范化段/表/图题文本一致，未发现可采新防御证据，也不据此判完整图像或制品等同。#186、#268、#319 限可独立读出的防御/正常维护聚合，代理指标不证保密、真实安全或可部署；#42、#363 只限一般非伤害操作的受控聚合，未核其他任务或执行配置。不采用攻击、规避、伤害或复现；不以这些条件替相应候选证据。

仅供作者继续具名证据审阅；未改报告、其他日期、Books 或共享状态，未复核其他候选或日级来源覆盖。
