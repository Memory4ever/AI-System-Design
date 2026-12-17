# 2023-12-15 末轮定点补筛

来源 BJT 2023-12-14，UTC `[12-13 16:00, 12-14 16:00)`。只把下列互相独立的技术命题送独立准入校准，不重开已独核七篇、原 Books POST 或日期明确在右界后的 OpenAI 两项。不是整日复核。

## 主题原榜与确版

[05:02:40Z 实榜](https://web.archive.org/web/20231214050240id_/https://arxiv.org/list/cs/new)及 [15:47:41Z 实榜](https://web.archive.org/web/20231214154741id_/https://arxiv.org/list/cs/new)同为 339 New / 60 Cross / 208 Replace；定点复算下列序号、ID、题名，早晚一致，响应和边界见 [DISCOVERY](DISCOVERY.md)。沿视觉视频适配与输入裁剪、文本/视觉标签空间、评价器成本和执行责任补筛完整题摘；不按关键词认贡献，不重读列表外题目。下表确版 PDF 实取均 HTTP 200；登记为 DataCite exact DOI `registered` UTC 辅证，榜是归属主证，不用提交或未来会刊定日。

| 原榜、确版和登记 | 拟准入、证据核查范围 |
| --- | --- |
| N208 [EZ-CLIP v1](https://arxiv.org/pdf/2312.08010v1)，19 页；[DOI](https://api.datacite.org/dois/10.48550/arXiv.2312.08010) 02:30:38Z | 拟 6 分 Ch23：在以图文预训练的主干冻结条件下，跨帧 visual prompts 与运动目标改变时间信息如何进入读出。分训练参数/算力与推理成本，分零样本与 base-to-novel；只用 v1，[当前仓](https://github.com/Shahzadnit/EZ-CLIP)明确另有后续 T2L，不能逆填。 |
| N292 [LAMM v1](https://arxiv.org/pdf/2312.08212v1)，9 页；[DOI](https://api.datacite.org/dois/10.48550/arXiv.2312.08212) 02:35:49Z | 拟 6 分 Ch23：标签表示本身参与优化，而不只学习模态输入 prompt；须核参数/特征/logits 三个对齐约束、受监督标签/持续学习分母以及独立和配合其它 prompt 的贡献。[AAAI 同族](https://ojs.aaai.org/index.php/AAAI/article/download/27950/27920)不另计、不倒填。 |
| N321 [BD-LLM v1](https://arxiv.org/pdf/2312.08303v1)，9 页；[DOI](https://api.datacite.org/dois/10.48550/arXiv.2312.08303) 02:38:10Z | 拟 5 分，只按防御性评价：教师补问与学生使用解释监督的两个费用和迁移优势分开。只核检测/误判、跨集和本地学生规格，不提取有害例句、规避或运行流程，不证线上效率或普遍安全。[作者机构后收录](https://www.amazon.science/publications/efficient-toxic-content-detection-by-bootstrapping-and-distilling-large-language-models)同家族。 |
| N337 [VLAP v1](https://arxiv.org/pdf/2312.08367v1)，11 页；[DOI](https://api.datacite.org/dois/10.48550/arXiv.2312.08367) 02:39:45Z | 拟 6 分 Ch23：让问题参与帧选择，再用独立的 QFormer 对齐蒸馏；与 [SeViLA](https://arxiv.org/abs/2305.06988v1) 对照时按输入帧数、是否计寻找关键帧的时钟、各数据集与设备分开。更少帧不保证视觉事实或端到端提速；不继承后稿。 |

同段代表处置：N62 [2312.07711v1](https://arxiv.org/abs/2312.07711v1)题摘实为现成 function-calling 接 Phyloflow 加未来系统构想，无独立控制机制且科学应用暂缓；N223 [2312.08041v1](https://arxiv.org/abs/2312.08041v1)为研究计划，拟组合仿真器与延伸任务，还没有实际混合仿真器的独立受控结果，不把未来工作当增量。N215 [2312.08027v1](https://arxiv.org/abs/2312.08027v1)只明确对已有 prompt 组织增加任务对象、摘要、描述并做搜索；仅限题摘所示的少样本场景，不据自述因果保留“位置解锁语言知识”。只在有区分搜索预算与原 prompt 内容/位置的受控反事实后才重开。N146 安全近邻只准独立核非操作性评价边界，不将构造或利用流程进入报告。

## CogVLM #185 公开开启态

[2023-12-14 15Z GH Archive](https://data.gharchive.org/2023-12-14-15.json.gz)实取 HTTP 200、120,301,994 B、SHA-256 `62c959848bb8e14b771815350d8f895b86584850d5e7ac22a48c1f45f72ede08`，解压实有公共 `PullRequestEvent 34174111355`，2023-12-14 15:11:54Z（BJT 23:11:54），`action=opened`、历史仓名 THUDM/CogVLM、PR 185、6 changed files / 1 commit / 604 added / 0 deleted。绑定 `base=4d53d99aa3bfdb8d6c4f7ee7138ecffe3b17de88`、`head=76b44c7a2e6c12a15d1a525a1e7cffe200447142`。[实际 compare 补丁](https://github.com/zai-org/CogVLM/compare/4d53d99aa3bfdb8d6c4f7ee7138ecffe3b17de88...76b44c7a2e6c12a15d1a525a1e7cffe200447142.patch) HTTP 200、25,243 B、SHA-256 `d073b49f93e12ac4772b29ff2c92691d2640f6ca864c50cd5cde96e7f867c25f`，六文件全是 composite demo，只比较这个父子，不将 base 中已有 CLI、15:12:24Z 的后续提交、或窗外合入带进此开启态。

拟为已定日代表性排除：该分支增加演示 UI、历史到本机图文客户端和输出流的封装，不披露新模型接口规范、GPU serving 新机制或端到端评价。静态实现中同步生成仍走在启动后台生成之前，不能把“生成器/线程”签成一次非阻塞请求或生产兼容。源码未执行；不采用路径配置、调用流程或模型能力做 Books。这个已恢复的窗口原件不再挂作外部缺件；同期机构目录仍独立受限。若校准发现有具名线上契约或独立可复现实测，只扩受影响的同一工件。

## 父子版的最后具名补筛

下表 R 后数字为三栏连续原榜位置，身份由本页两真榜确认；父子实际 PDF 200、可完整解析。只对确版中有意义的信号深化，不把提交时间或改刊名称当新公开日期。

| 原榜 | 拟处置 |
| --- | --- |
| R484 AR-Diffusion [v2](https://arxiv.org/pdf/2305.09515v2)→[v3](https://arxiv.org/pdf/2305.09515v3) | 两版各 18 页。v3 §3.3 新增长度/时刻步程示例，但 v2 Alg. 2 已有锚、均匀选递减句级步序列并映射 token 时间，§4.6/T9 已有锚点消融；主要实验表相同。逐步同耗时的 footnote 14 未删，随排版从旧页 9 移至新页 9 的更早位置，仍非通用保证。拟不重计机制和性能。 |
| R492 SViT [v2](https://arxiv.org/pdf/2306.07050v2)→[v3](https://arxiv.org/pdf/2306.07050v3) | 13→15 页。[非作者末轮核验](CALIBRATION_COGVLM_SVIT.md)窄准重要修订：v2 的 T2/T5、重激活率与 Fig.5(b) 重激活图都不是新，旧 Fig.7 是注意力图。v3 **§4.3/Fig.7** 从默认保留率 0.7 改扫 0.5/0.6/0.8/0.9，越低裁得越多；明确反退是 0.6/0.5（末三 block 比例 0.216/0.125）。候选限定检测/实例分割、A100 单图口径，不给通用 token 重激活或延迟规律。未来正式会刊不倒填本窗。 |
| R558 GQKVA [v1](https://arxiv.org/pdf/2311.03426v1)→[v2](https://arxiv.org/pdf/2311.03426v2) | 同 5 页，各 3,543 个规范 token；只有 arXiv 页眉的日期与版本 token。作者/机制/试验同，排除。 |
| R582 DHT [v1](https://arxiv.org/pdf/2312.03038v1)→[v2](https://arxiv.org/pdf/2312.03038v2) | 确版两份 11 页，v2 变化集中在引用、姓名等；T1/T2 既有。现[官方最新页](https://arxiv.org/abs/2312.03038)明确 v3 于 2024-01-10 撤回，和本窗所列 v2 分开，不把后来的撤回说成本窗的 v2 发布，也不采用该家族作新验证或 Books。 |
| R597 HACL [v1](https://arxiv.org/pdf/2312.06968v1)→[v2](https://arxiv.org/pdf/2312.06968v2) | 两版 11 页，各 11,828 个规范 token；除 arXiv 页眉日期/版本，只把一位作者姓拼写 Ya 改为 Yan。前窗已有机制 [12-14 正文](../../14/README.md#hacl-v1)，本窗不重计。 |
