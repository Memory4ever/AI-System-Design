# 2023-05-09 独立准入校准

复核者：Russell（非本日报作者；按 Popper 的 `ADMISSION_HANDOFF.md` 接手）。结论：下列限缩口径准入；不代精确证据终审、实际 Books 处置或日级 §6。未改日报、Books 或共享状态。

## 实际范围与日期

- 路径为 `papers/2023/05/09/README.md`，源窗北京 05-08，UTC `[2023-05-07T16:00:00Z, 2023-05-08T16:00:00Z)`。独立读 [01:20:31Z](https://web.archive.org/web/20230508012031id_/https://arxiv.org/list/cs/new)、01:33:11Z、15:46:58Z 三份实际缓存 HTML，三栏头均是 Mon 05-08，269/45/142，共 456 条，提取出的有序 ID 列逐项相同。只读下列主题原位完整题摘和具名修订，不把总榜当阅读量，也不以 DataCite 登记推类别全覆盖。
- 实读同期 [Anthropic Research](https://web.archive.org/web/20230508123656id_/https://www.anthropic.com/research)正文，可见最晚 05-04 Composition & Superposition。Meta 与 Google 的目录限制沿[作者定点记录](TAIL_SCREEN.md#机构同期实体)，本回执不代逐端点再抓或完整机构覆盖。暂停与受限主题没有主动扩扫。

## 原位题摘与准入限定

| 原始材料 | 独立限定 |
| --- | --- |
| #14 TAED、#22 MUCMM | 准入。TAED 换语音条件 predictor 并匹配 read/write 训练，至少一个翻译方向仅相当，需锁延迟和离线/流式口径。MUCMM 的共性/个体表示有不同目标，视觉梯度只作探针，不是潜因子的已识别因果。 |
| #17 BIRD | 限普通基准、授权数据下的只读执行与评价准入。实际本窗有论文，正式网站回放支持规模与结果字段，不能把此前 Pages commit 或榜内日期认作数据包首公开。把给定额外证据、EX 和 VES 的合格条件分开，40.08 与人工 92.96 不推部署或安全；不读利用、绕过或未授权访问内容。 |
| #23 Prolex、#24 Chain-of-Skills | 准入。前者是普通仿真示范的一致性筛选与求解预算，80% 和「在求出解的样本中」81% 不共分母；不由合成程序支持真实执行或安全。后者要在同任务与供证下区分模块配置、共享预训和未见数据；不把多跳结果直接归因专家隔离。 |
| #33 SALIENT++、#35 Hardware-Accelerated Communication | 准入。前者把远端特征缓存转到按采样进入概率分配，并核复制驻留；不以跨 1/8 机或异实现整体倍率证明该项。后者在普通视觉 offload 中分责预处理、主机和 GPU 数据移动，Ch55 只对照传输接口，不称本实验就是 P/D 解耦。 |
| #52 AttentionViz、#79 Verify-and-Edit | 准入。共同投影可发现跨样本模式，不能拿投影当原注意或因果解释；外证后改的正常问答须分检索可用、答对和证据支撑，不采用攻击或防线绕过用途。 |
| #104 HiPool、#119 MindGames、#128 DisenBooth | 准入。分段图传播限文档分类而非 LLM Decode；形式观察／信念题需要规则、测试人口和评分分开；个性化只核普通对象与背景的目标分责，不作为真人仿制或可靠身份保留证据。 |
| #138 OTSL、#162 Descend、#163 Bilinear Layers | 准入。先划语法可解析、结构准确与 decode 总费；静态所有权只核普通程序防御性正确性及可表达范围；三阶交互张量是分析表达，不授真实因果、通用质量改进或安全证明。 |
| #196 BSL、#243 WikiWeb2M、#249 COLA、#252 Vera | 准入。源任务学习提示子空间不等任意新任务保证；结构化全局读口应保等内容/预算；COLA 的对象属性错配和单/双模态适配分问；Vera 的 plausibility 与校准不是事实证据。 |
| ChatGLM #954 | 具名纠错准入。独立回读 [PR 合并事件](https://github.com/zai-org/ChatGLM-6B/pull/954#event-9186131972)为 04:18:32Z，北京 12:18:32；[单独提交 patch](https://github.com/zai-org/ChatGLM-6B/commit/486edfed8144112489d620678aee2f7c2d939664.patch)只改 `ptuning/main.py` 的 `evaluate`/`predict`：从固定 512 改源上限＋目标上限＋1 的总长。不是 `max_new_tokens`、实际修复率或生产可靠性；不纳同一合并中的无关变动。 |

## 去重、补检和更版

- #80 Deep RL 和 #269 Otter 不重记首发。实读 4 月[作者 PDF 快照](https://web.archive.org/web/20230413071730id_/https://rl-at-scale.github.io/assets/rl_at_scale.pdf)与本窗 Deep RL v1，9527 小时、4800 次评价均已在早版；Otter [05-03 18:57:37Z 作者仓公开页](https://web.archive.org/web/20230503185737id_/http://github.com/Luodian/Otter)已有 OpenFlamingo、多图指令与权重入口。本次仅保原当窗论文身份；新受控差额未确证。#188 Diffusion Explainer 是讲解工具；#289 高斯 MoE 是另一问题，不能借名称为稀疏路由新增证据。IBM discussion 只给已知模拟器行为解释，非新增算法或实测。APO 含受限信号，不打开或采用相关实验、配方及样例。
- 重要修订准入：#383 [Concept-sharing ICL v2](https://arxiv.org/pdf/2212.01692v2) 新增 FLAN 族、不同任务/尺寸对照（v1 实读无 FLAN），词例、模板、任务与模型改变，限规模未必消除不稳定；#421 [Progressive-Hint v2](https://arxiv.org/pdf/2304.09797v2) Table 9 的普通数学难度切片总体 50.36→53.90 在 v1 未见，额外调用/上下文付费，不重复给首发分。#418 是撤回，不能从在榜推采用；#422/#428/#437 的排除沿作者确版对勘作为待终审的定点，不在本回执冒称逐篇重读前后完整 PDF。
- 补查八条完整原榜题摘。#50 VideoOFA、#114 TextVR、#141 CAAFE、#189 跨语视觉语言适配、#213 滚动窗口翻译、#225 生成替代不匹配图像、#238 生成式扩 query、#255 LMEye 均有可检验信号，**仅进入下一段标准证据**。分别核独立视频中间阶段、OCR 读入的收益归因、表格外层评估与运行权限、同翻译/标注及 adapter 预算、相似度之外的 domain 顺序、合成图错配与过滤、同 retriever 的召回与搜索成本、静态映射对下游请求控制。此类草案不代正文/Books 或日级签收。
