# 2023-02-02 Daily：发现、首批准入与恢复

北京来源窗：2023-02-01。作者发现记录，非独立复核回执。

## arXiv 官方公告与主题边界

- [Wayback CDX](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&from=20230201010000&to=20230202005959&output=json&filter=statuscode:200&fl=timestamp,length,original,digest&limit=20) 返回多份成功存档。实际回放 [01:25:11 UTC](https://web.archive.org/web/20230201012511id_/https://arxiv.org/list/cs/new) 是 01-31 榜；[03:21:39 UTC](https://web.archive.org/web/20230201032139id_/https://arxiv.org/list/cs/new) 页头为 `announced Wed,  1 Feb 23`，才是本窗榜。取公告日，不取存档抓取日或提交日。
- 正确快照止于单页 `1-511`：New 1–271、Cross 272–317、Replace 318–511；按其中的 arXiv ID 去重共 511 条原始记录（不等于项目初筛数）。快照正文 SHA-256：`5ef46c04f0beee83f5e1f2e5db575aaf07e406d2141fda762df14a24c8d0a331`；临时缓存 `/tmp/asd-daily-20230202/cs-20230201032139.html`。
- 仅在清单对应分类内定位语言模型训练/提示/上下文、推理量化/编译/运行时、多模态表示与生成、决策和检索。使用标题及同义词导航，再检查有项目关系的完整题摘；不把宽榜或词命中继续作为逐条关闭队列。不打开安全边界外题摘或正文。
- DataCite 第一次以 arXiv DOI 前缀、02-01 UTC 00:00–15:59:59 的 `registered` 和语言/扩散标题组合补检，18 秒超时且未返回正文。只记访问故障；再尝试按精确 DOI 和完整北京时间边界查询，登记不等于实际公告日。

## 首批准入请求

| 本窗 New 位置、精确版本 | 作者建议（不代替复核） |
| --- | --- |
| #30 [2301.13310v1 AltUp](https://arxiv.org/abs/2301.13310v1) | 固定活跃块宽度下用预测、单块更新和回写扩展总表示，改变宽度与成本的关系；核对推理计时和比较条件。 |
| #70 [2301.13376v1 A2Q](https://arxiv.org/abs/2301.13376v1) | 不假定累加器总能容纳低位宽乘积和；将位宽所允许的权重和约束纳入 QAT，核对不溢出假设及 FPGA 证据外推边界。 |
| #71 [2301.13379v1 Faithful CoT](https://arxiv.org/abs/2301.13379v1) | 不将流畅解释当因果依赖；由模型产生符号中间链、再由求解器计算，核对结构忠实与翻译正确的差别。 |
| #199 [2301.13670v1 Visual ICL](https://arxiv.org/abs/2301.13670v1) | 不是只比较模型能力；同模型下更换示例检索规则来衡量上下文选择，核对随机、无监督和有标签检索对照。 |
| #204 [2301.13688v1 Flan Collection](https://arxiv.org/abs/2301.13688v1) | 用配比与混合提示格式消融区分数据设计和单纯扩数据；[Google Research 同日报告](https://research.google/blog/the-flan-collection-advancing-open-source-methods-for-instruction-tuning/) 合并家族。 |
| #220 [2301.13741v1 UPop](https://arxiv.org/abs/2301.13741v1) | 在跨模态、跨子结构共享预算下搜索剪枝比例，区别于分别指定局部比例；核对预算指标和实际时延证据。 |
| #252 [2301.13823v1 GILL](https://arxiv.org/abs/2301.13823v1) | 在冻结文本 LM 的约束下把输入接入、文本输出与取图/生图接口解耦；核对各分支分别得到什么证据。 |
| #253 [2301.13826v1 Attend-and-Excite](https://arxiv.org/abs/2301.13826v1) | 不重训生成器，而在推理时对对象 token 的弱激活进行干预；核对对象遗漏和属性绑定是否都得到改善、与新增采样成本的取舍。 |

## 分层排除与待定样本

| 层次 | 原件 / 位置 | 作者判断 |
| --- | --- | --- |
| 官方产品，缺机制 | [OpenAI ChatGPT Plus](https://openai.com/index/chatgpt-plus/) | 定价、优先权和供应承诺，未披露实现或可比服务评价；不把更快响应当系统实验证据。 |
| 系统标题，负载不符 | #38 [2301.13324](https://arxiv.org/abs/2301.13324v1) | 车联网系统的 CPU 服务扩缩，完整题摘没有基础模型执行或训练负载。 |
| 编译标题，机制范围 | #103 [2301.13441](https://arxiv.org/abs/2301.13441v1) | 编译抽象用于经典估计器映射到 DL 编译后端，摘要未给基础模型算子、训练或推理执行的判断差异。 |
| 视觉标题，任务应用 | #168 [2301.13592](https://arxiv.org/abs/2301.13592v1) | 对 3D 检测管线增加 2D 几何及对象框先验，不能据检测 AP 推断基础模型模态表示或通用上下文选择。 |
| 更版，待核实 | #505 [2301.12935](https://arxiv.org/abs/2301.12935) | 榜单标为 typo，待对齐精确版本并核实是否改变求解结论，未正式关闭。 |
| 实质更版信号，待核实 | #432 [2210.13432](https://arxiv.org/abs/2210.13432) | 榜单标新增 T-FCM 和 FCM 结果，保留定点核验版本和新增机制，不能按常规重发排除。 |

## 当前停点

Laplace 首批 8 项准入通过；原始通知明确 Google 博客在北京 02-02、FROMAGe v1 只是交错文本与图库检索。以上初稿保留更正前判断作为过程；[日报现稿](../../02/README.md) 已更正并落盘首批精确证据。

## 同窗主题尾批与更版

- New #42/#104/#177/#178/#186/#212/#223/#236/#239/#244/#262 进入具名审阅；各自分别处置混合位宽搜索、学习计算量尺、分层推理 SLO、共享生成/判别表征、路径中途观测、解耦梯度、teacher-forced 与自产前缀、专域预训练、动态作业并行度、表格证据分解、人评参照污染。其余宽榜不构造逐项清单。题摘本身不能算证据审阅。
- 排除或待定：#11 [2301.13268v1](https://arxiv.org/abs/2301.13268v1) 将上下文与额外标注对话状态接入 task-oriented 提示，联合设置的增量不能证明通用 dynamic prompt 另有成立边界；#45 [2301.13335v1](https://arxiv.org/abs/2301.13335v1) 的当前 DOI 题名含 LLM，原窗题摘是检测/深度坐标和 VCR 置信的任务适配，不能把后版标题倒填；#74 [2301.13382v1](https://arxiv.org/abs/2301.13382v1) 是案例展示，变更数据行减少逐例背诵的替代解释，但缺控制的能力边界；#250 [2301.13820v1](https://arxiv.org/abs/2301.13820v1) 为学生摘要的定性方法对比，未给能复核的解释机制改判。#23 [2301.13294v1](https://arxiv.org/abs/2301.13294v1) 是域内翻译和模糊匹配接入既有 ICL；控制范围内语言资源梯度被记录，但本次未见独立的新输入适配接口，不把任务成绩当通用设计。
- Replace #505 [ERA-Solver v2](https://arxiv.org/abs/2301.12935v2) 官方明确撤回，排除、无评分，不补 v3/v4。#429 [Diffuser v2](https://arxiv.org/html/2210.11794v2) 与 v1 必要 Diffusion/稀疏图/理论和实验正文的结构摘要指纹相同；介绍改引用和文字，不据以重报机制。#388 [Embedding Recycling v3](https://arxiv.org/html/2207.04993v3) 将原先写在 v2 Appendix A.4/Table 6 的训练摊销对照上移现 Table 5；冻结基线、六 epoch 摊销、小模型反侧已在 v2，不把移表当新结果。
- Replace #432 [Forgetful CLM v2](https://arxiv.org/html/2210.13432v2) 新增 T-FCM 和微调评估；#450 [Difformer v2](https://arxiv.org/html/2212.09412v2) 改写噪声倍率的解释、变更消融口径，新增分开设置训练与采样倍率的反侧；#431 [InstructRL v3](https://arxiv.org/html/2210.13431v3) 移除 v2 的 10-task HiveFormer/Auto-λ 多任务图及相关基线声称，74-task 对照和 14-task 消融不需重评未变部分。三项按重要修订处理，不把旧版移入该窗。
- 只核另七个具名 Replace 线索的受影响内容，并核先前待定的 #417。#402 [GFlowNets v2](https://arxiv.org/html/2209.02606v2) 相较 v1 增加 §5 的反向路径一致性及 DDPM 证据；#421 [FP-Diffusion v3](https://arxiv.org/html/2210.04296v3) 相较 v2 新增预训练残差、复杂图像 NLL 以及实测训练代价；#428 [HyperLDM v2](https://arxiv.org/html/2210.08942v2) 的部分训练任务缺文字描述对照不同于 v1 全描述与少样本实验的重排。都进入重要修订，不把已存在机制或旧数据再计。
- 精确版本排除：#345 [Insertion Transformer v3](https://arxiv.org/html/2112.06295v3) 将 v2 Fig. 2 已覆盖的批处理结果加表，v2 §4.3 已报告两端效率权衡，主 Table 1 数据未变。#417 [MOAT v2](https://arxiv.org/html/2210.01820v2) 新增 Tables 3–4 的窄 backbone 迁移和 App. A.2.1 Table 9 的 ImageNet-V2，是真新评价；COCO 的对比变更了输入分辨率，检测头占大量参数。App. A.7 Tables 18–19 还新增 TPUv4 峰值内存和 V100/timm 的吞吐 profile：MOAT-1 在 224/384/512 分辨率为 339/91/41 img/s，但没有相同硬件、精度和分辨率下对其他骨干的对照，不能归因于架构；训练用时已见 v1 Table 12。新增单模型部署数据仍不足以改判本项目设计。#425 [CQR v2](https://arxiv.org/pdf/2210.05974v2) 的最小二乘界和 Criteo 规模实验均见 v1，不把 DLRM 数字重述当新 LLM embedding 容量证据。#502 [PromptMix v2](https://arxiv.org/html/2301.12914v2) 的 Tables 1–7 核心数据与 v1 一致，任务级计数/深度已有限定；#509 [Self-Compressing Neural Networks v2](https://arxiv.org/pdf/2301.13142v2) 与 v1 基本正文实验不见变化，接受说明不证新量化结果。未扩扫普通修订。
- DataCite 复取完整北京时间窗 UTC `[2023-01-31T16:00:00Z, 2023-02-01T16:00:00Z)`；查询 `prefix:10.48550 AND registered:[...]` 与标题 language model/diffusion model/vision-language/model quantization/inference scheduling，`page[size]=100` 一页 4 条：2301.13335、2301.13779、2301.13741、2301.13820，均与原榜同 ID。精确 Flan DOI 为 `arxiv.content`、`findable`、`created=2023-02-01T02:03:18.000Z`、`registered=2023-02-01T02:03:19.000Z`。只把后者作官方发号联合界候选，日期直接由公告证明；没有声称该题名补检穷尽原榜。

## 机构入口续跑

- OpenAI 官方 RSS 的本窗记录一项 ChatGPT Plus，RSS 字段 `Wed, 01 Feb 2023 08:00:00 +0000` 是档案日期基准，不作发布钟点；原文不披露性能实现，非技术候选。
- Meta 具名导航论文 [机构研究页](https://ai.meta.com/research/publications/emergence-of-maps-in-the-memories-of-blind-navigation-agents/) 与原榜 New #8（2301.13261）的日期信号须和早公开分开核：[2022-11-06 OpenReview 论坛实物](https://web.archive.org/web/20221106024032id_/https://openreview.net/forum?id=lTt4KjHSsyl) 有同标题、匿名完整题摘、公开访问标记和 PDF 入口，带 `citation_online_date=2022/09/22`。[同期 PDF 实物](https://web.archive.org/web/20221106031534/https://openreview.net/pdf?id=lTt4KjHSsyl) 传输少约 139KB 尾部，不能声称完整原稿读取；首页已渲染并读取实际匿名会稿正文，含相同的盲导航、长期记忆、任务依赖的地图读出。与现有同期 arXiv/Meta 题摘同核心，无具名实质新事件信号，首次正文至迟 2022-11-06 已公开，排除本窗首发，不据目录日期重收。
- Google Research Atom 北京 02-01 窗 0，Flan 官方博客在相邻窗；旧 DeepMind [02-02 06:09 UTC Research](https://web.archive.org/web/20230202060927id_/https://www.deepmind.com/research) 与 [02-04 00:31 UTC 博客](https://web.archive.org/web/20230204003105id_/https://www.deepmind.com/blog) 已取得（前者为原内容 gzip）。邻近 Blog 的页面发布标记为 1 月 24 日，最近可读条目为 2022-12-08；与 Research 页面及 Google Publications 精确 CDX 空响应合看仍不构成完整当窗研究目录，按 §5 保留。
- GLM-130B [01-27 旧库](https://web.archive.org/web/20230127171140id_/https://github.com/THUDM/GLM-130B) 与 ERNIE [02-09 旧库](https://web.archive.org/web/20230209131137id_/https://github.com/PaddlePaddle/ERNIE) 已取得；两库本窗提交查询为空。目标窗口的机构研究、博客若需要日期边界另记缺口，不以二次仓库归档时间代论文时间。
- Seed 年档按官方原始四份 US/CN × 论文/博客响应定点过滤本窗的毫秒时间 `[1675180800000,1675267200000)`（北京时间 02-01）：总量 11/0/0/0，均 `has_more=false`，本窗均无记录。默认重取的空响应单独不作证据；有数据的 US 论文原件是协调会话取得的年档缓存 `/tmp/asd-febmar23/seed-US-1.raw`，只读取本窗匹配，不使用其他日期的研究结论。
- 官方 Qwen 时间边界见[阿里云 2023-04-11 通义千问发布](https://alihome.alibaba-inc.com/en-US/document-1582482069362049024)、[Qwen-7B 官方许可初版](https://huggingface.co/Qwen/Qwen-7B/blob/8e68b4c341cbaf508a2bcfb961ecca63b3faa4a1/LICENSE) 的 08-03，及公开仓的 08-03 创建记录。MiMo 见[小米官方业绩文件](https://ir.mi.com/static-files/ad8fe815-6b9f-4ee5-bd3c-5a83c1c76f9a#page=3) 的首款开放推理模型 2025-04；二者均非当日存在的所列公开研究来源。
