# 2023-04-04：整日非作者复核

复核者：主协调（非本日报和书稿作者）。本窗为北京时间 2023-04-03。复核结论通过，待作者同步可见状态、§5／§6 并在最终文件复跑机器校验。

## 窗口、边界与日期

解压实际[官方 CS 日榜](20230403.arxiv.20230403031859.html.gz)，New/Cross/Replace 边界为 #1/#242/#278，总数 432，日榜显示 Mon 3 Apr。结合 [来源记录](DISCOVERY.md)、[首批与定点](PRE_AND_PENDING_INDEPENDENT.md)、[第二批](ADMISSION_SECOND_INDEPENDENT.md)及[更版复核](REPLACE_SECOND_INDEPENDENT.md)，当日公告和具体版本对应，不用登记日期或提交戳替代公开日；DataCite 3 页 643 为补查，不是整榜筛选数。逐行检查来源的窗口、状态和外部缺项，机构同期目录和用户暂停源仍明示隔离；不把 News/RSS、现行博客、仓库具名改动或历史快照拼成完整机构覆盖。

除既有两批回执的分层抽检，再定点从原件核 #178 DATUM 同骨干仍非匹配生成内容、数量和适配费用、#237 VC-1 具名 03-31 源与同论文的家族归属、#303 CDDP 旧表已具反侧。首批、修订和机构侧的代表排除依原回执；不声明其余宽列表全文或所有附件都审阅。两项关键更版在对读后作了实质纠正：Dojo v4 是既有实验的精度勘误，扩增 v2 则真实增加 ImageNet 对照。

## 逐项证据与 Books 结果

复读实际 §3–4 的 24 个首版、8 个重要修订、1 条可证公共 Git 训练纠错。逐项核了对应的确版主张和处置依据，而非对全部全文重评：

- oBERTa 的 GMP/OBS 比较依训练阶段，DeepSparse 不能推通用加速；Re-ranking 蒸馏和图库内精排分责，TU-Berlin 精确率反侧实际存在；BOLT 仍有 Eigen 回退，CPU/GPU 与从零训练/微调分开；CAMEL 仅采用普通协作的角色、无进展与终止；FP8/INT8 区分 LSQ、剪裁和累加器估算。
- 继续学习表 1 的 WA/REMIND 累计更新、质量与存储分责；扩散适配器 DreamBooth ANOVA 不等 Flowers 对照；DIME-FM 表 1/2 只匹配指定图像塔而非教师预算；∞-Diff 的坐标查询、平滑、稀疏率退步与频率可保程度分开。四处实际 Books 写后见 [Ch23](PRE_AND_PENDING_INDEPENDENT.md#books)及[Ch24/28](BOOKS_POST_REMAINDER_INDEPENDENT.md)，确认唯一 owner 与实际邻接。
- TernaryMixOE 保近类分层排序反侧；iBaML 图 2 仅后向且依内层近似；Scaling Path 的严格凸/初始化限定不转授有限网；AceCoder 限普通编程下 37.20/45.20/47.40 的组合，不隔离总调用预算；CloFormer 消融不把整套优势归单成分；FDT 的 RV32GC RAM/MAC 非实机时间。
- ProcedureVRL 的 13.7→16.6 及只作为参考的 oracle，不签执行；Paprika 的 1/2-hop 反侧依下游头，HowTo100M TCL 标签更吵；伪深度生成表 3 只在 SDIP Dog，MPF 表 1 相同 PSNR 与不同 SSIM 不作几何证据；Selective KD 的 5% 是固定阈值实验，UKP-SQuARE 表 1 是特定 CPU 异步部署。空间语义只证明模拟条件对照，分段迭代不等同一般动作执行，ODG 的 Office-Home/PACS 反侧和 epoch 时长不签普遍优胜。
- ChatGLM 原 Git patch 训练函数加 `-100` 路径及原事件，消费方与开关作用准确，不宣称质量变化；SAG v4/v5 只新增同 DiT-XL/2 的 CFG 共存对照；TAP-Vid v1/v2 只增加同 PIPs 的 1080p 试验，不把旧 PIPs 行或 v1 的另一处 48.6 混为新证据。其余六项用 [确版两侧回执](REPLACE_SECOND_INDEPENDENT.md)对照同步后的实际正文，只采修订差额、未重复评分。

现有 Books 覆盖引用与仅报告理由均保留具体对照或承载约束，范围未把任务特定实测扩大为通用部署承诺。公开目录未恢复项和暂停源可作为本窗隔离项，待同期第一方原件或解除暂停后只重开对应行。使用实际 V3 校验命令已通过同步前结构；最终版需再跑，不替代这里的独立语义核验。
