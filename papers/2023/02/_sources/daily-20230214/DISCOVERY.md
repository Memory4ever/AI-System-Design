# 2023-02-14 日报：源窗与首批准入提案

北京时间 2023-02-13 全日，UTC `[2023-02-12T16:00:00Z, 2023-02-13T16:00:00Z)`。首批已由[主线程独立校准](ADMISSION_COORDINATOR.md)，不替代证据和 Books 终审。Hunyuan 保持暂停，未访问。不用 Catchup。

## 原榜边界

- [精确窗 CDX](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&from=20230212160000&to=20230213155959&output=json&filter=statuscode%3A200&fl=timestamp%2Clength&limit=12) 实际 200 `[]`；窗边扩展请求遇 TLS 35。[附近 Availability](https://archive.org/wayback/available?url=https%3A%2F%2Farxiv.org%2Flist%2Fcs%2Fnew&timestamp=20230213083000) 指向 20230213210638；[同期实际列表原件](https://web.archive.org/web/20230213210638id_/https://arxiv.org/list/cs/new) 实取，正文明确 `announced Mon, 13 Feb 23`，New #1–226、Cross #227–258、Replace #259–443。回放获取时间晚于本窗，不是公开日期；美东周日晚例行公告按历史日程在北京周一，日期由原榜和登记交叉定位。
- [DataCite 登记补证](https://api.datacite.org/dois?query=client.id%3Aarxiv.content+AND+registered%3A%5B2023-02-12T16%3A00%3A00Z+TO+2023-02-13T15%3A59%3A59.999Z%5D&page%5Bsize%5D=1000) 实取 `total=574 / totalPages=1`；非 CS 日榜的等价列表，也不证明 Replace 具体版本。下表 DOI 登记方均为 `arxiv.content`、状态 `findable`，所列为原字段 UTC，不冒作实际宣布秒数。原响应缓存 `/tmp/asd-20230214/{arxiv-fallback.html,datacite-all.json}`。

## 首批拟入与增量

完整题摘已读。后续只为改变准入、证据取舍或 Books 判断的事实做定点恢复；机构重发不另建家族。

| 原榜 / exact version | DataCite registered (UTC) | 改变的判断 |
| --- | --- | --- |
| #13 [2302.04931v1](https://arxiv.org/abs/2302.04931v1) | 01:43:16 | 长上下文本身不等同多样例收益；比较多示例训练与推断给定示例数，测试增益饱和与长外推的差别。 |
| #28 [2302.04973v1](https://arxiv.org/abs/2302.04973v1) | 01:44:17 | 全局位置容易把外观、姿态纠缠；slot 自己的坐标系进入注意力和生成，核可逆姿态与数据效率能否分开说明。 |
| #56 [2302.05020v1](https://arxiv.org/abs/2302.05020v1) | 01:45:28 | 普通软件修复的评测可能被训练重复和给定缺陷位置混淆；只核正常代码正确性基准、数据泄漏与错误行定位的评估对照，不读利用或攻击材料。 |
| #65 [2302.05040v1](https://arxiv.org/abs/2302.05040v1) | 01:45:58 | 非自回归转写后修正的长度预测与解码同时消费文本和读音，核跨上游 ASR 与相同延迟口径，限语音转写场景。 |
| #79 [2302.05075v1](https://arxiv.org/abs/2302.05075v1) | 01:46:50 | 连续姿态不能直接用 BERT 符号交叉熵；把手/体姿态单元映为离散伪监督，核 tokenize 约束而非只收领域指标。AAAI 同题同作者 #2319 的当地 oral 09:30 / poster 18:00 转北京同为 02-13（03:30 / 12:00），只证日程、不证实际正文优先顺序。 |
| #90 [2302.05096v1](https://arxiv.org/abs/2302.05096v1) | 01:47:20 | ICL 无筛合成不必然改善分类；PVI 基于下游用途筛意图样本，核 few-shot 与充分标注的三组对照。 |
| #100 [2302.05116v1](https://arxiv.org/abs/2302.05116v1) | 01:47:48 | 点集没有卷积网格拓扑；用最优传输对齐网格后再扩散，核是否仍保持几何统计与可微采样；不外推高维/任意点集。 |
| #105 [2302.05128v1](https://arxiv.org/abs/2302.05128v1) | 01:48:07 | 自然语言转目标规范与计划求解可以分离；核普通任务上目标规格正确性、规划器的独立角色、数字/空间和歧义约束。 |
| #136 [2302.05206v1](https://arxiv.org/abs/2302.05206v1) | 01:50:00 | 反馈不一定需要转换为奖励和价值网络；对出错输出重标可达指令，再监督训练，核与 SFT 的真实对照，避免等称完整 RLHF。 |
| #208 [2302.05397v1](https://arxiv.org/abs/2302.05397v1) | 01:54:44 | 单一位宽忽略各层鲁棒性；小无标签校准集允许受目标设备配置限制的混精度分配，核计算开销度量是否来自实测。 |
| #224 [2302.05442v1](https://arxiv.org/abs/2302.05442v1) | 01:55:55 | 视觉 Transformer 扩至 22B 不仅需参数量，还需训练吞吐与稳定性的配套改变；核并行层、注意力稳定化及 frozen probing 的证据口径。 |
| Cross #242 [2302.05259v1](https://arxiv.org/abs/2302.05259v1) | 01:51:18 | 非高斯与约束流形不天然适配高斯 DDPM；星型非 Markov 加噪与 Gaussian 特例、指数族有效统计在同一机制链，核理论条件与实证边界。 |

## 分层排除及暂不判定

- 应用边界：#88 `2302.05093` 完整摘要明示点击日志采样、图文对比及电商重复货源部署；可见贡献主要在封闭商品检索和投放指标，摘要未提供足以改变通用多模态检索取舍的新受控证据。机构规模与线上业务收益不补这一门槛。
- 非技术事件：[Meta Newsroom 精确 UTC 查询](https://about.fb.com/wp-json/wp/v2/posts?after=2023-02-12T16%3A00%3A00Z&before=2023-02-13T16%3A00%3A00Z&per_page=100&_fields=link%2Cdate_gmt%2Ctitle) 实取一项，原字段 15:43:49Z 的区域负责人任命，不含研究机制。
- Replace 不是首发。#436 [Q-Diffusion v2](https://arxiv.org/pdf/2302.04304v2) 对 [v1](https://arxiv.org/pdf/2302.04304v1) 比较：跨时间步抽样与 block calibration 已有；两版均无后来 v3 所述跳连拼接拆分方法。v2 增补表述/引文，删掉简介中未单独实验验证的自动选择描述，并标工作稿；不把说明删改当已测机制变化，保持两版 §4 里的校准分布而非承诺自动搜索，暂不单列。v3 是 6 月材料，不回填。#429 [MRLA v3](https://arxiv.org/pdf/2302.03985v3) 与 v2 两份 26 页 PDF 的抽取正文，仅差作者连接词和水印，关闭此更版。
- #434 [PFGM++ v2](https://arxiv.org/pdf/2302.04265v2) 对 [v1](https://arxiv.org/pdf/2302.04265v1) **拟列实质更版**：v2 Table 1 的分块新增类条件 CIFAR-10 对照，在 35 NFE 下 `D=2048` 最小 FID 1.74、`D→∞` 为 1.79；两行未给 Top-3 均值，不能用已有无条件数值加总、证明反复稳定或重报理论。确版 v2 收件 UTC 2023-02-10 16:45:02，原榜 #434 公开为 02-13；无更新版本。候选命题限「同评测类条件验证补足此前只有无条件」；只报告，不重复首发评分，不据最小 FID 改 Books。
- #349 [PROD v2 §5.7/Table 7](https://arxiv.org/html/2209.13335v2#S5.T7) 对 [v1](https://arxiv.org/html/2209.13335v1)列实质更版：原五个公开数据集机制不重报。本版新增非公开 Bing-Rel/Bing-Ads 检索对照，6 层学生在 12 层 DE→12 层 CE 增序与完整 PROD 下 MRR@10 分别为 43.81→44.37、24.07→24.82；Bing-Rel R@100 连无蒸馏 12DE 的 85.81 都未全胜（85.79）。工业分支因资源未用 24 层教师；不把 MRR 局部变化当线上召回/成本已验。
- #351 [PLOT v2 App. A2.5/Table A3](https://arxiv.org/html/2210.01253v2) 对 [v1](https://arxiv.org/html/2210.01253v1)拟列实质更版：用同 RN50、16 shot 的 11 项 base-to-new 验证在已有 CoCoOp 条件式提示上组合 OT 匹配的 CoPLOT；平均 Base 75.7→75.9、New 64.6→67.6、调和均值 70.2→71.8。原 v1 已有向 adapter 扩展和资源比较，不作此次新增；不从 pooled 表推出所有任务均提高。
- #352 [ASIF v2 §3/Fig. 7/Table 2](https://arxiv.org/html/2210.01738v2) 对 [v1](https://arxiv.org/html/2210.01738v1)拟列实质更版：固定编码器用成对图库相似表示不是新机制；本版新增小编码器在测试库规模内仍未饱和、但整体较弱的图及 `p,k` 跨数据调节实表。如用 Pets 调参到 CIFAR，60.9 对 CIFAR 内调 64.9；ImageNet1K 调参为 63.3。只见经验敏感性，非所有库存、编码器或跨域规格的证明。
- #298 [MLM mask rate v3](https://arxiv.org/html/2202.08005v3) 与 [v2](https://arxiv.org/html/2202.08005v2) 确版对比：15/40/80% 的大模型关键下游行、掩码破坏/预测量分解及 tokenizer 比较早已有；v3 Table 1/7 新加相同微调超参从随机开始的参考，但作者注明可能训练不足，不能用它声称新增同训练预算反证；表 1 还去掉 15%-统一掩率 PPL 一列，不能用剩余 PPL 跨掩率直接排优劣。保留两项限定在排除侧记，不重新计原机制。#355 发现有不纳入项目的攻击评价方向，不打开操作正文，未用该部分做证据。
- #358 [ObjMLM / Object Hallucination v2 §3.1](https://arxiv.org/html/2210.07688v2)对[v1 §3.1](https://arxiv.org/html/2210.07688v1)拟列**指标解释纠错**。v1 将 ground-truth 对象数归为原 CHAIR-i 分母，并把使用生成对象数的 `CHAIR-i′` 称作改进、明示后文都用该式；[CHAIR 2018 原作](https://arxiv.org/html/1809.02156)早已用生成中提到的对象数。v2 公式改回对原定义的正确归属，但同节仍残留「all golden objects」文字，与公式及后文概率解释冲突。约 95% 表行仍相同，不能声称新版按不同分母重算、或 ObjMLM 发明该分母；先核原式、报告所用式与结果受影响范围，只报告纠错，不投入使用冲突口径的比较。
- #421 [Continual DAP v2](https://arxiv.org/html/2302.03241v2) 对 v1 的主要表格、方差表与消融差分只见把 Post 系列改称 DAP、格式调整，不当新实验；#427 [STAR v2](https://arxiv.org/html/2302.03780v2) 对 v1 的普通算术/餐馆推荐部分及 23 个表行，差分是释义和致谢，既有形式求解/翻译边界不再计。
