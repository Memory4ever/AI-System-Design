# 2023-12-16 后到 Replace 独立确版复核

复核者：相邻日期作者（非本日日报作者）。源窗 BJT 2023-12-15，UTC 12-14 16:00 至 12-15 16:00，右界不含。复用 [已独立获取的两真榜](REVIEW_SCOPE_FOLLOWUP.md)，再次按实际条目位复算 R522/R626/R661/R677/R681/R686/R703，早晚顺序和身份相同。下列父子版本 HTML 均独立 HTTP 200，按公式、表单元、题注与实际改写定位；不以提交钟或首代 DOI 决定 Replace 日期。不重读其它批或 Books，不代 §6。

## 可采用的确版差额

| 项 | 独立决定与必要边界 |
| --- | --- |
| R626 [Beyond U v1 §2.2](https://arxiv.org/html/2310.20092v1#S2.SS2)→[v2 §2.2](https://arxiv.org/html/2310.20092v2#S2.SS2) | **重要修订，仅报告 Ch24。** v1 已有局部连续动态块与外部离散过程，但 Eq.1 以旧状态写下一状态、Eq.2 直接当 ODE 终态，容易误读为网络输出新样本。v2 Eqs.1–3 明列沿原离散逆采样步从当前带噪状态求上一状态；替换的是噪声估计，ODE 时间属于网络内部。v2 没有给出任何新速度数据或把整个扩散过程改为连续：T1/T2 两版逐行相同，CelebA 仍见 cU-Net FID 21.44 不及原 19.75、步数 80 对 100。不同外部步数不作固定步时延归因，不替作者补语义等价或采用后版噪声对照。 |
| R661 [GEM v2](https://arxiv.org/html/2312.00878v2#S4.SS2)→[v3](https://arxiv.org/html/2312.00878v3#S4.SS2) | **重要修订，仅报告 Ch23。** OpenImagesV7、zero-shot 点预测的 T3 只真增两行：用 SAM 的掩码候选，再用 GEM 给这些掩码赋语义。CLIP 和 MetaCLIP 单独为 50.9/51.9 p-mIoU、均 37.24 fps；加 SAM 分别 53.4/55.2、均 .45 fps；旧 GroundingSAM 为 53.3/.59。速度列是单 A6000 的该协议，不是通用定位延迟。新两行 Loc. anno. 是 ✓、Loc. FT 是 ✗，要分开 SAM 的训练标注与 GEM 没对该定位任务微调；不称整链无定位标注或新掩码生成机制。 |
| R681 [Audio-Visual LLM v1](https://arxiv.org/html/2312.06720v1)→[v2 App.A](https://arxiv.org/html/2312.06720v2#A1) | **可窄采重要数据披露，仅报告 Ch27。** 旧版已报 260k 指令对及预训练/微调的模态分工；新 T10 才给任务×模态交叉人口：音频 45k、视觉 130k、音视联合 85k；复杂推理 40k 中依次是 5/20/15k。联合项只占 85/260，不能用“260k 视听指令”作联合监督分母，也不是样本重新生成或新增训练制度。新 App.B 的 T11 和 T12 逐单元复现旧 T9 和 T8，不收入新评价；附录措辞与模板作为披露语境，不拿人口推能力因果或性能。 |

## 代表排除

- **R522 [v1](https://arxiv.org/html/2304.07235v1)→[v2](https://arxiv.org/html/2304.07235v2)：** v2 新显式写 pseudo-likelihood 公式，v1 摘要/正文已有同一逆 Potts 映射，核心 replica 泛化结论仍为同一表达。正文由“一、二或三层”收成“一和三层”，旧 Fig.2(a) 的题注本来便只报告一和三层；Fig.2(d)/Fig.3 的 error→loss 改字，不是新的实测误差类型。保窄理论与受控范围的解释，不重计新方法或评价。
- **R677 [v2](https://arxiv.org/html/2312.05497v2)→[v3](https://arxiv.org/html/2312.05497v3)：** 实见删旧附录表、正文资源声明从承诺变成已发布。独立复取[绑定早树](https://api.github.com/repos/Arvid-pku/ATOKE/git/trees/d19e3e980721?recursive=1)实际只有 88 bytes 的 README，窗口精确日切为空；[数据 PR](https://api.github.com/repos/Arvid-pku/ATOKE/pulls/1)窗外 12-16 12:45:08Z 才合入。只确认所查仓与主分支的证据，不宣告没有站外数据早副本；不能用声明或早空仓证明数据当窗可用。因此不另计，沿 [作者的公开事件记录](REVISION_TAIL_EXACT.md)保留具体恢复线索，不改候选日期。
- **R686 [v1](https://arxiv.org/html/2312.06937v1)→[v2](https://arxiv.org/html/2312.06937v2)** 正文结构化段落同序一致，未见会改变卡尔曼滤波表示命题的差额；**R703 [v1](https://arxiv.org/html/2312.08048v1)→[v2](https://arxiv.org/html/2312.08048v2)** 正文对比只见署名机构/致谢差, 抽取的实验表单元和题注同序。均不重计，不把这些比较冒充整个源文件字节一致。
