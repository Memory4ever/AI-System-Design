# 2023-06-10 尾批定点读回与独立验收

复核者：本轮主协调，非本次尾批作者。复用前 14 项的原非作者回执及 Ch24 MusicGen 的实际写后；不重新审其不变部分。此处闭合 [A 批](TAIL_REVIEW_A.md) 的修正、余下重要排除、来源收止；[B 批](TAIL_REVIEW_B.md)已通过的 11 项不重审。

## 实际修正读回

- #345 [确版](https://arxiv.org/pdf/2306.05414v1#page=6) Fig.2、§3.2 和 Algorithm 1：目标减源提示，不写成目标减空提示；可选校正在干净潜变量的未编辑空间做显式掩码残差。实读主稿和作者决定，两处一致，保留双条件求值、反演及定性比较限制。
- #475 [v3 §5.4](https://arxiv.org/html/2210.12023v3#S5.F6) 与父版 §3 的不同干预对照：已改为操作数、按是否保持正确答案区分，不把 9.0/5.2 和 9.5 的差额移到文本表面或模型准确率。
- #570 [v3 Table 1 与 §2.5](https://arxiv.org/html/2305.07895v3#S2.T1) 对比父版 Table 1：实际新增 IAM/ReCTS。94.77 是 ReCTS 的监督参考口径；原表 caption 的概括不能抹掉 §2.5 的 NED，不把参考和 zero-shot 子串命中并表作同指标优势。ESTVQA 是已存在切片。
- #386 [v1 §3/§4.3/Table 3](https://arxiv.org/pdf/2306.04952v1#page=9)：保目标 score 与估计 sampler score 的分责；200/1 NFE、20.92/22.29 只在已训 MNIST EBM，单次求值不同计算，未给墙钟单位且 Fisher 失败。#194 [ODiMO v1 Table I](https://arxiv.org/html/2306.05060v1#S4.T1) 实测列标 `E.[uJ]`，对应日报用“能耗”，没有将能量写成功率，也没有外推 GPU 推理。

## 重点不重收与抽检

- 解读 [同期原榜 15:18:16Z](https://web.archive.org/web/20230609151816id_/https://arxiv.org/list/cs/new) 的实际缓存，按主 Abstract 锚核 634/634 去重及 #358/359、#425/426 分段，正文引用不作榜号。Cross 的 #372/#386/#390/#394/#408 与具名版本同号；重点排除 #390 的[实际 v1 Table 2](https://arxiv.org/pdf/2306.05004v1#page=4)中联合方案全类 FAD 11.344，基准 9.702，排除证据限受测条件，不以窄任务本身否定。#240 的[方法分类与普通测试演示](https://arxiv.org/html/2306.05152v1#S3)未给独立可比的闭环验证；#257 的[部署例](https://arxiv.org/html/2306.05212v1#S4)未把改写、检索或核验做具辨别力的独立对照。二者维持贡献排除。
- 父子实际对读：#493 [v2](https://arxiv.org/html/2212.10029v2)→[v3](https://arxiv.org/html/2212.10029v3) 的表、图注一致，关键说明是 GPT3 拼写调整；#571 [v1](https://arxiv.org/html/2305.08714v1)→[v2](https://arxiv.org/html/2305.08714v2) 的 Table 3 数值相同，末列表头 ST→SD，Table 1 的类别标题/拼写可对齐，新增模板不等重跑分数。#575 [v1](https://arxiv.org/html/2305.10782v1)→[v2](https://arxiv.org/html/2305.10782v2) 表内容对齐，实际读两份 Fig.1 导出图，输入、模型分组及四个原理图关系不变；图资源换名不当新实证。#585 [v3](https://arxiv.org/html/2305.17303v3)→[v4](https://arxiv.org/html/2305.17303v4) 本批原件的技术表比对相同，未见可改变项目主线判定的机制；不扩大垂直应用。
- #614 只核[确版 v2 作者撤回标记与版序](https://arxiv.org/abs/2306.03414v2)，不采已撤稿正文、不把后版带入当日。#617 [v1](https://arxiv.org/html/2306.03604v1)→[v2](https://arxiv.org/html/2306.03604v2) 的四个实验设置与实际表内容一致；#631 [v1](https://arxiv.org/html/2306.04431v1)→[v2](https://arxiv.org/html/2306.04431v2)、#634 [v1](https://arxiv.org/html/2306.04607v1)→[v2](https://arxiv.org/html/2306.04607v2) 的归一表、图注、插图资源对齐，未见新增结果或改变约束；不把这个检查当全部资源逐像素验证。
- 核源止点：复用真实三榜与机构前批回执，并抽核[Google 月页](https://research.google/blog/2023/06/)原版有 06-09 EditBench；旧项目页有同名下载线索不证明匿名公开。定点重取 [CL 精确分类 CDX](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs.CL%2Fnew&from=20230608160000&to=20230609155959&filter=statuscode%3A200&fl=timestamp%2Coriginal&limit=4&output=json) 为有效空数组；不得以空录证明零公告。以两组有界官方 Atom 的 35/30 记录、去重 60 及五个榜外差项的具体主题判断收止，不把提交截止候选当公开日期。暂停腾讯不审，§5 其余机构及个别制品以缺原件隔离。无 634 篇全文或跨窗来源覆盖声明。

四项修正及能耗用词通过，尾批 22 项证据闭合。原 MusicGen 论文与作者公告分别绑定同日，其实际 Ch24 改动已获独立回执；旧精确制品可见性不随之推定。没有新增 Books 写入。
