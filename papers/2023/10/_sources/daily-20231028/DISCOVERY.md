# 2023-10-28 Daily 当日来源证据

北京源窗 `2023-10-27`，UTC `[2023-10-26T16:00:00Z, 2023-10-27T16:00:00Z)`。当前对话只写日报及同日来源文件，未使用 Catchup 或访问暂停来源。

首轮停点保留供追溯；后续对具名 11 项的处理、确版对照与机构补证见[作者续审交接](AUTHOR-RESUME.md)。

[Wayback 同期实物](https://web.archive.org/web/20231027105404id_/https://arxiv.org/list/cs/new)实返 HTTP 200，存档原响应时间 10-27 10:54:04Z、Last-Modified 01:04:32Z。净 HTML 1,254,057 bytes，SHA-256 `c61ff53d8d88fdfa5817ee5755d75ae8ec1080719b814901e32bb8875cf986b5`，[压缩原件](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2023/10/_sources/daily-20231028/raw/arxiv-cs-20231027105404.html.gz)。New #1–346、Cross #347–384、Replace #385–659 的三个标题均为 Fri, 27 Oct 23，dt/dd 各 659，闭合页尾且按原编号。同期按 [arXiv 历史公告规则](https://github.com/arXiv/arxiv-docs/blob/f5ae15ba6afd7151d45e950355595a2fc0875458/source/help/availability.md#L10-L51)，纽约 10-26 20:00 EDT 对应北京 10-27 08:00；实际标题绑定发布批次，不用提交时间代首公开。

主题：CL/LG/AI 的语言模型训练、上下文、机制、评价；CV/RO 的多模态表示、生成、受控视觉与机器人；DC/AR/OS/PF/PL 的矩阵核、边缘运行、并行与内存；IR/MA 的检索和协调。题名/分类为发现，相关项读题摘与真正改变判断的正文，普通领域应用按范围关闭。首批是 #14、#25、#236 的确版报告与下列代表排除。

## 先行公开与代表排除

- #122 Deja Vu，正式 [ICML 2023 PMLR](https://proceedings.mlr.press/v202/liu23am.html)为 7 月，原稿已公开按 token 预测注意力头/MLP 激活子集与异步预测。实比 [PMLR PDF](https://proceedings.mlr.press/v202/liu23am/liu23am.pdf) 与 [10-27 arXiv v1 PDF](https://arxiv.org/pdf/2310.17157v1)，均 40 页，去 arXiv 戳并规范空白后抽取正文均为 22,530 个空白分隔单元，逐单元一致；Tables 4–7（含 OPT-175B W4A16 对照）均已有。无本窗可采用的新正文；不对图像像素、实现或文件字节下同一结论。
- OpenReview：官方具名公开题名查询分别找到 Higher-Order ICL `YKzGrt3m2g`、Binding ID `zb3b6oKO77`、Codebook `LfhG5znxzR`、CADS `zMoNrajk2X`、LoRA 表达力 `likXVjmh3E`、污染测试 `KS8mIvetg2`、JudgeLM `87YOFayjcG`；均 `readers=[everyone]`、`odate=1697213872796`（北京 10-14），不把后来的接收或 `pdate` 当首次公开。MimicGen `rbLbPlKiOK` 的 `odate=1697853857018`（北京 10-21），也是早于本窗。当前摘要只能确认具名同核心，[JudgeLM PDF](https://openreview.net/pdf?id=87YOFayjcG)要求验证，未绕过。只在可定时可见的父稿与当窗 v1 能形成实质差额时纳入，不按当前表值倒推早稿。
- #14 的 [10-24 固定 GitHub README](https://github.com/liangyn22/MCUFormer/blob/3e42e11464fb2097d5e81a56f2c8f49b975acf11/README.md)只有题名和 NeurIPS 字样，未含表格；OpenReview `MWp3SwoHmH` 的公开记录 `odate=1698949713155`（北京 11-03）晚于本窗，`pdate` 不单证提前公开。#281 Concurrence 的 [10-26 北京固定 GitHub README](https://github.com/facebookresearch/CompositionalityValidity/blob/b9cdafe22fb5d9ef64ff0b8fed362e4d1c66d3a3/README.md)已经写排名、数据来源和词项的定性结论；仓史不证明当日公开权限，不重收摘要命题，若收只限论文中的量化对照。
- #21/#30/#204 是健康、聚合物和反应应用，不从类似的模型或模态名扩大范围。对安全、攻击及其他受限题仅保留可公开核验的防御或范围判断，不处理可操作机制。

## 作者停点与机构切片

- 同期总榜相关分类标签（可重复）CL 134、LG 257、DC 9、AI 148、CV 165、RO 42、AR 9、PL 7、OS 1、PF 2、IR 10、MA 10。12 个分类各查 Wayback `/list/cs.<tag>/new` 的 10-27 12:00Z 最近时间；无本窗回放，最近 CL 10-25 21:00:46Z、AI 10-23 11:50:57Z，其余标签 09-25 或 11–01 月。总榜按主题可复查，单分类信息不冒充完整历史回放。
- OpenAI RSS 的本日筛选为零，实际 [10-25 Research index](https://web.archive.org/web/20231025165641id_/https://openai.com/research)有研究条目但不是本窗全集。Google Research 官方月档 10-27 的 [可穿戴心脏监测](https://research.google/blog/2023/10/)范围外；[旧出版页](https://web.archive.org/web/20231001193915id_/http://research.google/pubs/)实有分类导航但不提供本窗名录。Meta [EpiK-Eval](https://ai.meta.com/research/publications/epik-eval-evaluation-for-language-models-as-epistemic-models/)只链接同作者 arXiv；[DataCite](https://api.datacite.org/dois/10.48550/arXiv.2310.15372)精确 DOI 已在 10-25 01:45:29Z findable，早于本窗，不把机构收录当首公开。MiniMax 现中英文索引和 2026 最近快照不证 2023；Moonshot 12-09 回放实有 2,447 bytes 应用壳；DeepSeek 11-07 回放是 2,098-byte Coder 主页；三项只有新的当窗官方原件能重开机构完整性。
- 智谱：ChatGLM3 固定 10-27 版本和清华时间线互证发布；PR #13 公开开帖/合并只证演示差分。CogVLM 的 10-27 固定差分只增双语 demo 通告/中文 README，链接的论文及性能图不能由 Git 时钟推断为本窗实质新结果；重开需当窗新增固定制品或对照。Seed 的分页 token 0/5/10 得 5+5+1，等于 count=20 的 11 ID，北京 10-20 ID 16、11-18 ID 24 之间无条；同期技术 Blog 另待有日期的原件。
- 首批校准后已将四组主题的 17 项写入日报。未落的实际队列：Cross #353 重尾分布式优化、#371 专家演示正则、#373 双层重加权、#377 训练反馈对 A/B 的干扰、#380 JKO 收敛，v1 正文均已取得；先做日期与定点证据、Books 判断。Replace #423/#497/#513/#516/#520/#565 的父子 HTML 已取，尚未完成语义差分；只核影响结论的段表。#620/#627/#656 的父子 HTML 可比表、图题与章节未出现实质变化信号，仍不称 PDF 图像或外部资产一致。其余按报告 §5 续跑，不因当前作者转回 11-10 而归零或自签。
