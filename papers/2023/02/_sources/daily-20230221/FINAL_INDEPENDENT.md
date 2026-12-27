# 2023-02-21 Daily：最终独立复核

复核者：Lagrange（非本日日报及 Books 写入者）  
结论：通过

实际复核 [该日 V3 正文 §1–§6](../../21/README.md)，报告路径与标题为 2023-02-21，默认前一完整北京时间自然日为 02-20；未把回放的北京时间次日或 DOI 登记钟点当成公告时间。[当时原榜](https://web.archive.org/web/20230220213801id_/https://arxiv.org/list/cs/new)为 Mon, 20 Feb 单页 New 1–211／Cross 212–260／Replace 261–445，核实际停止点、项目主题与按需触发，没有将全宽榜变成逐项队列。机构源覆盖及保留边界见 §2/§5；腾讯混元未访问；Seed 原响应中 ID 22 的 `1676822400000` 是目录字段，核指向同一家族，已验收 02-01 的 v2 去重正确。CreamFL 的 ICLR 参考 PDF 确证身份，不日期补造；另缺来源同样没有用于正面证据、入书或无遗漏判断。

复用并对齐已落盘的[首批准入](ADMISSION_INDEPENDENT.md)、[增量](ADMISSION_SUPPLEMENT_INDEPENDENT.md)、[尾批与更版](ADMISSION_TAIL_INDEPENDENT.md)。核 §3 和 §4 逐项一致：12 个首发家族（THC、PAC、LayoutDiffuse、GLaM/浅融合、构造 Scaling、CDM、JEIT、MSG2、EIKD、MixNeRF、Referential、LaGoNN），5 个有实质变化的更版（GENIE v2、Multimodal-CoT v4、FQ-ViT v4、Kernel view v2、Sparse Upcycling v2）。原件对照保留了成本、反例和协议，不把录取或作者的因果解释写成验证：

- THC 区分共同量化格、非均匀索引和实际归约后端；PAC 仅覆盖参照与校准人口；CDM 的真实加噪起点与局部反向一致性不等同全轨迹或少步保证。LayoutDiffuse 把初始化恒等与全程冻结分开。
- GLaM 仅在优于对照的 41/50 语言子集上计算 3.85%；[JEIT Table 1](https://arxiv.org/html/2302.08583v1#S4.T1)的 MHAT Play 为并列，不接受正文全行胜出措辞；[Scaling v1 Eq. 67](https://arxiv.org/html/2302.09049v1)的对数因子未被用作严格渐近等价。MSG2 没把未观测当负例；EIKD 保留强过滤和 Tiny 反侧；MixNeRF、Referential、LaGoNN 不跨人群、归因或时延协议外推。
- GENIE 的择优、CoT v4 的 3/50 与 82%/88% 冲突、FQ-ViT 的分母及带符号定点纠错、Kernel v2 的 11/14 对 9/14、Sparse v2 的实点和三次均值均落入对应段；没有把后版结果、显著性或旧机制重复计入。

按上述三批回执复看高影响排除及分层样本：#95 的公式/文字冲突、CreamFL 的日期冲突、#306/#400/#403/#442/#443 的具名更版都留下具体依据；跨类 #230 已改为异硬件量的有限模拟，排除依据不是模拟本身。普通排除只抽查综述、任务适配、语音分类和非研究目录项，未检查宽榜剩余原件。

复用[三处独立写前](BOOKS_PRE_INDEPENDENT.md)及[实际写后](BOOKS_POST_INDEPENDENT.md)，再次读到对应 Source Family 的 Ch36 共同格、Ch66 局部弃答和 Ch24 反向短段三个段落；其余已有覆盖与仅报告理由一致。未改日报、Books 或游标。独立验收只限本日报对应日期与上述明确隔离的外部限制；不宣称完全覆盖所有源或论文主张。
