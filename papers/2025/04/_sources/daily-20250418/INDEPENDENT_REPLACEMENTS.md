# 2025-04-18 具名版本差分独立复核

复核员：Harvey（非作者；作者 Feynman）。仅验 [REPLACEMENTS](REPLACEMENTS.md) 指定八项及其可入日报的差分。北京时间 2025-04-17（UTC 04-16 16:00 至 04-17 16:00，不含右端）。实解析 [官方 CS 原榜回放](https://web.archive.org/web/20250417040455id_/https://arxiv.org/list/cs/new)：2,059,696 B，SHA-256 `20c95a4d05235b82b95d52080ad6895e93e028dd7f0ca419a06b0b326e756ee8`，榜头 Thursday, 17 April 2025，364 New／39 Cross／283 Replacement，八个号都在 Replacement。六项用原榜 HTML 链接锁定版本；#600、#632 用原榜题摘、修订注及各自官方版本史锁定 v2。回放时间和提交时间都不替代公告日期；不改各家族初版日期与打分。

## #621 HERMES：有必要补正的非技术差分

- **精确原件。** 逐版对 [v1 正文](https://arxiv.org/html/2504.09775v1) 和 [v2 正文](https://arxiv.org/html/2504.09775v2) 做 HTML 规范化（保留正文、表图注而略版本化链接／ID）；2,252 行只见显示版日和论文许可变化。另对 [v1 官方摘要页](https://arxiv.org/abs/2504.09775v1) 和 [v2 官方摘要页](https://arxiv.org/abs/2504.09775v2) 的 Comments / view license：v1 写有 “Code can shared at request”，v2 **删去这一句**；v2 提交为 04-16 17:34:04Z，后续 v3 不在该榜／窗口。仅比较正文不足以发现 Comments 差额。
- **请作者修侧车。** 写明论文许可证由 [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/) 改为 [CC BY-NC-ND 4.0](https://creativecommons.org/licenses/by-nc-nd/4.0/)；两者都有 NC，后者不授权分享改编材料，不是笼统的“禁止一切改动”。v2 还移除了摘要页“可应请求分享代码”备注。这不是已核的代码许可证变化、曾经实取过代码、代码已撤回或现在必然不可取得，也不据此推断 v1 授权追溯改变。
- **技术边界和 Books。** 正文 §IV / Figs. 5–6、§V 没有新实验：单客户端 vLLM 实测校准，不能替代 80 GPU 的实机验证；后者是复用到达 trace 的模拟器对照，能耗亦按模型估算。承接 [04-16 独立 v1 证据](../daily-20250416/INDEPENDENT.md#L43)，不因版本许可或代码备注变动增加部署／复现信心；[Ch56 调度](../../../../../books/part-05-inference-system/56-inference-scheduling.md) 已将实测尾部验收与估计、模拟区分，无新知识差额。**非技术纠错留侧车，不重列，不写 Books。**

## #573 FastCuRL：独立确认仅报告

对 [v1 §§2–4](https://arxiv.org/html/2503.17287v1#S2)、[v2 Table 3 和 §3.5.2](https://arxiv.org/html/2503.17287v2#S3.SS5.SSS2)、[v2 PDF 第 5–6 页 Figs. 5–7](https://arxiv.org/pdf/2503.17287v2#page=5) 定点复核。Exp-4/5/6 共享论文列示的 8K→16K→24K 三阶段日程；第四阶段同 L2、1K 输入上限、batch 64、rollout 16，更换训练输出上限 32K/24K/16K，Fig. 5 平均分 0.566/0.565/0.575。Exp-6 后再加一轮 L2，末段 24K/16K/8K 的 Exp-7/8/9 为 0.556/0.567/0.535，均未超过 Exp-6。原文交替使用训练阶段和实验组的“stage”，以 Table 3 排程与 §3.5.2 的三组继承关系为准；未核检查点文件、种子或重复区间。仅支持该设置下末段放宽不保证更好；熵曲线和不同训练步的 Exp-1/3 不能替代同成本、独立正确率对照。

v1 §3.4 的 `top_p=.95`、v2 的 `1.0` 确不同；v1 Table 2 与 v2 Table 4 的分数逐项同值，个别模型标签变体不影响这个事实，也不能证明按新参数重跑。每题通常抽 16 次估计单次正确率，不是 pass@16；32,768 是评估生成上限。v2 Table 5 约 860 vs 1,750 是按 batch 128 标准化的训练步，且两方法 GPU 日程不同，不能换算成实测 GPU-hour 或端到端省费。[Ch33](../../../../../books/part-04-training-system/33-grpo.md#L313) 已有长度截断改变训练人口、终局质量和全费的边界，[同章的阶段上限课程](../../../../../books/part-04-training-system/33-grpo.md#L1107) 用的是环境步数，不充作 token 实测。新证据是具体反例而非新控制接口、通用 16K 阈值或可迁移日程规则。**通过仅报告一项重要修订；沿用原 5 分及首公开归属，不增家族，不写 Books。**

## 其余六项

| 榜位与原件 | 独立差分与处置 |
| --- | --- |
| #563 FourierNAT，[v1 PDF](https://arxiv.org/pdf/2503.07630v1) / [v2 PDF](https://arxiv.org/pdf/2503.07630v2) | 实看 v2 Fig. 2：图内蓝/橙/绿为 AR／标准 NAT／FourierNAT，图注则为 FourierNAT／AR／标准 NAT；右图标题和轴写 ROUGE-2，图注／§7.1 写 ROUGE-L。v1 表为 2 次 refinement 达 27.3 BLEU，v2 表为 1 次，v2 正文又称 1–2 次（v1 正文称 2–3 次）。单次 26.5、较 AR 低 2.8 BLEU 是旧取舍，不能说新增图证明更快收敛或一次修订达 27.3。[Ch14 频域混合](../../../../../books/part-02-model/14-self-attention.md#L680) 已有静态混合对内容寻址的取舍；仅留反证，待曲线标签、指标及计数可对应原 run 才重开。 |
| #590 Multi-Mission Tool Bench，[v2](https://arxiv.org/html/2504.02623v2) / [v3](https://arxiv.org/html/2504.02623v3) | 规范化 HTML 仅见显示版日与 Table 1 图例引号变动；精确说是星号和匕首号两处左引号，而非只改星号。两标记含义、所列协议和结果未改；不重列，不推断图资产或运行结果。 |
| #600 DyDiT++，[v1 PDF](https://arxiv.org/pdf/2504.06803v1) / [v2 PDF](https://arxiv.org/pdf/2504.06803v2) | 另用 PDFKit 逐页复核，两份均 47 页，只首页文本不同（arXiv 版本／日期和内页 Date）；TDW/SDT、TD-LoRA 及所列结果不是该榜新增。原榜期刊扩展／重叠说明是与旧工作关系，不是 v1→v2 新机制。不重列，不签图片逐像素相同。 |
| #627 Negate or Embrace，[v1](https://arxiv.org/html/2504.10143v1) / [v2](https://arxiv.org/html/2504.10143v2) | Example 3.1 是形状／大小／颜色的索引举例；B.1 的因果补释沿用正密度和生成假设，不把无直接函数依赖写成无统计或间接因果联系；B.2 是子集编号。独立比对 Assumptions 3.1/3.2 同文，Thm. 4.1、Cor. 4.1/4.2 只有目标下标排版差；输出维度匹配与移位因子条件仍在。v1/v2 附录 Tables 4/5 单元格同值。旧假设下的补释，不重列、不作为任意图文的新增因果实证。 |
| #632 Visual deficits，[v1 PDF 第 6 页](https://arxiv.org/pdf/2504.10786v1#page=6) / [v2 PDF 第 7 页](https://arxiv.org/pdf/2504.10786v2#page=7) | 并列看 Fig. 1，Gemini 1.5 pro 由环形图标换成星形，名称不变。三个模型、51 项（29/22）、24/20/5/2 问型以及 (c) 人类参照未变；PDF 54→57 页，正文到 References 的内容改动是致谢加入 Sarah Weigelt。不重列，不签附件逐图或临床用途。 |
| #643 DRAGON，[v1](https://arxiv.org/html/2504.11197v1) / [v2](https://arxiv.org/html/2504.11197v2) | 规范化正文结构块同文；显示版日、Guihai Chen 署名及联系脚注变动。方法、实验与限制沿用 [04-17 v1 回执](../daily-20250417/INDEPENDENT.md#L47)；不重列，不将分布理想化证明追授给量化／截断原型。 |

**批次回执：** 八项逐项处置已核。日报可投影 #573 一项仅报告的重要修订；其余七项留具名排除或版本差分，不入新候选计数。请作者在侧车补 #621 摘要页版本元数据，并将 #590 的引号描述细化；不影响候选处置。未重扫宽榜、未改作者稿或 Books、未签整日。

## 整日独立验收

复核者：Harvey（非本日报作者、非三处 Books 写入者）。复用已签分批原件核对，实际核 [日报 §2–5](../../18/README.md#2-来源覆盖)、具名纠错及三处实稿；窗口仍为北京时间 2025-04-17，不重读无差分论文或附件。

- **来源与最后修点。** 14 条每日源及实际触发的 FLIP OpenReview 已投影。回读 [Meta 官网正文](https://ai.meta.com/blog/meta-fair-updates-perception-localization-reasoning/)和我们已解包的 [原样回放](https://web.archive.org/web/20250417163913id_/https://ai.meta.com/blog/meta-fair-updates-perception-localization-reasoning/)（187,060 B，SHA-256 `0e1dc1940450f1af933537a97e6316c00ef207010c994ab536a99ef72df75836`）：同一 canonical 显示 April 17, 2025；按合同使用官方日级日期。北京 04-18 00:39:13 是可见上界，00:35:06.414 属视频对象，不是官网正文首发；[ORG_B 的复核修正](ORG_B.md#合发正文的贡献筛选)已明确替代旧日期判断。下一日报只保次日见证，不重复列此官文，不移动任何独立论文或工件日期。实稿对 Locate 3D 的点云特征、编码和语言条件定位，以及 Collaborative Reasoner 的自协作数据与生成服务分别划界，未以共识代正确性、以报告中的改善代等预算或以框、掩码代实际闭环。按 `2+2+1=5` 标准、仅报告；不另计 PE、PLM、Locate 3D、BLT 权重、Coral 或一个第六项事件。Ch26 和 Ch82 已有感知／动作及协作学习和评价的责任划分，不据该披露改书。
- **实际候选与纠错。** §3／§4 以相同原始链接逐一双向对应，29 个唯一条目，均归 04-17：28 新（16 标准、12 深入；19 仅报告、6 已有覆盖、3 整合），加 #573 一项深入、仅报告的重要修订，不重评分或重复计既有家族。实盘修正包括 NodeRAG 的 175／20 各自人口、Climbing 原文节号、InferSave 容量与时间的次序、Trajectory Following 的交叉对照、ReTool 的 Ch33 动作／观察锚点、#252 主模型及节号、#276 正文与附录 KL 相反且梯度可双向、#301 整文译文按句评分人口、FLIP 5 分／只采用离线评价、#398 的 stat.ML New／CS Cross 一稿一计、#104 的能量值分布 Wasserstein-2，以及 #590／#621 两处版本侧车订正。其余具名修订沿本回执；普通排除抽核 #87（专用科学算子）、#124（专用分割）、#191（叙事任务局部测试）与已签 UI-TARS-1.5（贡献不可归因）；#303 仅核安全排除身份，不读实施。不是 686 榜位全量验收。
- **实际 Books。** Ch54 DFloat11 L330、Ch33 d1 L987、Ch24 FramePack L470 均已按各 [Ch54/Ch33 回执](INDEPENDENT.md)及 [Ch24 回执](INDEPENDENT_SOURCES_AB.md#framepackch24-实际写后-post-通过)核实，现有段落哈希、唯一 family marker 与两肩吻合。Ch24 全章其余位置后有变动，不追授本日 POST；本段及两肩未变，不影响该窄位通过。其它 Books 决定沿已核的分批比差。
- **终态边界。** §5 仅保 FAIR 子工件／历史目录、OpenAI 三正文各自首公开边界、其余具名历史目录缺口、暂停混元、FLIP 的可选会前同稿及 #563 图表／运行冲突。逐项保留外部原件或明确恢复条件，限受影响项重开；保留项不作正面证据、Books 或无遗漏断言。不重试受限入口，不访问暂停来源，未用 Catchup。

**整日独立验收通过。** 无剩余常规作者或独立待办；可将本日同步为完成。不修改原有候选日期、Books、其它日期或 Learning State。V3 结构检查不替代本语义回执。
