# 2023-12-15 作者补筛交接

仅限 BJT 2023-12-14 `[00:00, 24:00)`（UTC `12-13 16:00` 至 `12-14 16:00`，右开）。当窗[早原榜](https://web.archive.org/web/20231214050240id_/https://arxiv.org/list/cs/new)实际取得 HTTP 200、1,222,208 bytes，按 New/Cross/Replace 三段原顺序定位，本批不以提交钟判断公开日。已有[首批独立校准](CALIBRATION.md)不重做；本页不是 §6。

## 请求补校准

- **N264 Clockwork Diffusion**：[确版 v1](https://arxiv.org/html/2312.08128v1) §§4.2–4.4 是在两次完整 U-Net 调用间，用**训练过的** adaptor 预测低分辨率空间特征；上一时步的低分辨率输出只是条件之一，另有本步高分辨率路径等当前输入，不是整图低分辨率生成，也不是逐步原样复用旧特征。拟 `2+2+3=7`，Ch24 候选，先不写 Books。Table 1/App. B Table 6 至少给 8 步 DPM++ 对照：SD v1.5 在 RTX 3080 为 454→341 ms，A100 235→183 ms；Table 1 同时有 CLIP 0.300→0.295 的反侧。待独立核对去重、蒸馏适用条件及延迟/质量分母，独立通过后才深化该项。
- **R88 DPO**（原榜全序号 #487）：[v1](https://arxiv.org/pdf/2305.18290v1) 26 页与 [v2](https://arxiv.org/pdf/2305.18290v2) 27 页实际逐词比对。新 §6.3/Table 1 是不同输入分布，不是新优化目标：Reddit TL;DR 策略用于 CNN/DailyMail 新闻，在 GPT-4 对新闻真值摘要的成对判分下，温度 0/.25 为 DPO .36/.31、PPO .26/.23；双方均低于 .5，不是新闻上人评，也不推普适泛化。另有 C.1 将 IMDB 的已有实验条件写细。相同新增表已见 [NeurIPS 会刊 §6.3](https://papers.nips.cc/paper_files/paper/2023/file/a85b405ed65c6477a4fe8302b5e06ce7-Paper-Conference.pdf#page=9)，其 [12-14 CST 口头和海报](https://media.neurips.cc/Conferences/NeurIPS2023/NeurIPS2023-Press_Release.pdf#page=3)折到 BJT 12-15；会刊同表与现场时刻均不能独自证明较早 PDF 公开时刻。拟只按新增表判归属，不重收五月机制；在版本去重补核前不写正式候选或 Books。
- **#516 Norm Tweaking（Replace，v1→v2）**：[9 页 v1](https://arxiv.org/pdf/2309.02784v1) 对 [10 页 v2](https://arxiv.org/pdf/2309.02784v2)。不重收既有 LayerNorm affine 校准、合成数据或损失；原 Table 9 只是换版面。拟 `2+1+2=5`、Ch49 仅报告，一条反侧：v2 Table 7 / App. A.1 的较宽 Harness 数据把早版所选模型/任务扩大，暴露同格式局部变差。用实际新增的 BLOOM-176B GPTQ 2-bit 对 Norm-Tweak 2-bit 核同任务方向，而不混精度：HellaSwag 50.04→54.64，MRPC 54.66→35.29，RTE 57.40→58.84；不是平均全面改善，不推真实 kernel。待非作者核新增行、范围与归属，再深化。

## 代表排除及已做边界

- **R196 ReST-EM**（#595）：[v1](https://arxiv.org/pdf/2312.06585v1) 与 [v2](https://arxiv.org/pdf/2312.06585v2) 均 14 页，按同一 PDF 提取器与 Unicode 分词做全文比较；文字差仅 arXiv 头标的版本/日期和增加一位作者，方法及实验无新差额。保留在 [12-13 的原榜版本](../../13/README.md)，本日排除。
- **#572 Fast 2-bit LLM（Replace，v1→v2）**：[七页 v1](https://arxiv.org/pdf/2311.16442v1) / [五页 v2](https://arxiv.org/pdf/2311.16442v2) 已实际对照。共同的二级解量化、内存对齐、异步 overlap 早见 v1。v2 缩范围、删除稀疏 outlier 分支、ChatGLM3 行和一些 kernel 证据；Llama2-7b 2.85 bit 四项评测/平均 65.1 和 Llama2-70b A100 50.5 token/s 均是旧数。v2 Table 2 上同一行的最后一格成本倍数 2.42→2.62 但 token/s 与功耗不变、无新测量，不拿单格改写推性能提升；不借 2024 的 v3/v4。代表排除。
- **N160 PromptBench**：[12 月确版 v1](https://arxiv.org/html/2312.07910v1) §2.2 把数据、模型、输入/输出处理及任务评价接成一个可替换接口；实取 [PyPI 0.0.1](https://pypi.org/pypi/promptbench/0.0.1/json) 官方 wheel（上传 `2023-12-05T14:11:26.631452Z`），包内已有 `dataload/dataset.py`、`metrics/eval.py`、`models/models.py` 与 `dyval/`。动态样本的核心方法及受控难度也已有[9 月作者稿](https://arxiv.org/abs/2309.17167v1)。论文 B.3 是框架演示，未见独立新评价合约或可改变判断的可配平比较；不把包装成论文当新机制，也不采用任何攻击细节或复现。
- **N3 Elastic Reset 由拟入改为代表排除。** [11-21 22:52:13Z OpenReview 原 PDF 重放](https://web.archive.org/web/20231121225213if_/https://openreview.net/pdf?id=6lgugutkin)与[会刊正式 PDF](https://proceedings.neurips.cc/paper_files/paper/2023/file/0a980183c520446f6b8afb6fa2a2c70e-Paper-Conference.pdf)均实际取得 HTTP 200、1,738,069 bytes，SHA-256 同为 `892c0aa051020592d8f6a2cc1e42604e01e70514f202558125653ca87f08e811`；[`id_` 一次 429，而 `if_` 两次是真 PDF]，不把 CDX 元数据当正文。[此次 arXiv v1](https://arxiv.org/pdf/2312.07551v1)实得 2,052,121 bytes，SHA-256 `5486aec960a53a5bb29e16e9dedd87375cdf05a6c1e223895612a1fdead12604`。同提取器逐页词比：第 2～23 页完全相同，第一页只增加 arXiv 页首和 `Canada`。双时钟及三组实验在 11 月已公开，不为本窗做 Ch31 审阅；[同期机构有作者与 OpenReview 入口](https://mila.quebec/en/news/nearly-100-mila-affiliated-scientific-papers-accepted-at-neurips-2023)，仅作身份旁证。

## 第二次主题补筛

[右界原榜](https://web.archive.org/web/20231214154741id_/https://arxiv.org/list/cs/new)实取 200、1,222,146 bytes。早晚均为 New 339 / Cross 60 / Replace 208；以下用该日 CS 联合原榜中每项的原始 subject 与公告序号去重，不宣称所有学科或其他发布渠道独立全覆盖。处理入口为 12 个约定分类：`cs.CL/LG/AI` 模型训练、偏好、持续学习、量化；`cs.DC/AR/PL/OS/PF` 并行与带宽、显存、内核/编译、运行时；`cs.CV/RO` 多模态、去噪/掩码生成、具身；`cs.IR/MA` 检索增强、模拟评价、工具与规划。以这些词和同义项加相关标题有界浏览，再复取具名题摘；此轮先停在跨列 #399（Replace 另按已知实质信号复取）。

| 原榜及确版 | 推荐校准的窄贡献与边界 |
| --- | --- |
| N82 [IDKM](https://arxiv.org/abs/2312.07759v1) | `2+2+2=6`，Ch49。训练量化的聚类迭代内存与隐式反传分离；拟核相同设定对 DKM，区分 ResNet 试验与 LLM / 部署速度。 |
| N127 [Noise in the reverse process](https://arxiv.org/abs/2312.07851v1) | `2+1+2=5`，Ch24。对 SDE/ODE 反过程能保证什么作有条件的理论比较，度量与正则性约束不同，不推实际采样器、少步时延或图像质量的优劣。 |
| N153 [Learn or Recall?](https://arxiv.org/abs/2312.07887v1) | `2+2+3=7`，Ch4。已预训练表示与后增知识不同；在任务增量/类增量控制中区分忘记已有表示与读出层变化。仅审框架内的分类和抽取实验，[2024 ACL 成稿](https://aclanthology.org/2024.acl-long.794/)不倒填。 |
| N192 [LMD](https://arxiv.org/abs/2312.07971v1) | `2+2+2=6`，Ch24。用潜变量重建和按比例变化的空间 mask 材料审训练路径，不当作同模型减少反扩散步或通用文生图吞吐；[AAAI 2024 成稿](https://ojs.aaai.org/index.php/AAAI/article/download/28209/28414)不是本窗证据。 |
| N226 [Compositional Inversion](https://arxiv.org/abs/2312.08048v1) | `2+2+2=6`，Ch24。既有 textual inversion 的概念冲突，用词嵌入分布约束及空间注意平衡两层控制；等同基模型消融，不当作另一个出词分支；[AAAI 成稿](https://ojs.aaai.org/index.php/AAAI/article/view/28565)只用于身份和去重。 |
| N229 [Kimad](https://arxiv.org/abs/2312.08053v1) | `2+2+3=7`，Ch36。测得动态链路预算后对不同层分配梯度编码精度；只拟核明示的吞吐/收敛及对噪声链路的反侧，不直接上推 NCCL、TP/DP 生产吞吐。 |
| N287 [Concept-centric Personalization](https://arxiv.org/abs/2312.08195v1) | `2+2+2=6`，Ch24。拍到文本条件前提不同的两条 guidance（概念保真与控制），不是 N226 的 embedding 注入补丁；核基模型/概念学习新成本与控制保留，不推任何身份复制或原版权限。 |

代表边界：N2 记忆三分类取决于用户预期，案例不构成可配平的泄漏/授权评估，不收具体提取做法；N62 把调用 API 接生物科学工作流，领域演示无可分离的通用执行实证；N74 Word2Vec 定制驻留与 N280 特定 CNN 实现的数据编码没有所需大模型机制/工作负载映射；N99 一次窄知识缺口演示无独立用户验证；N105 只是 OS 模型议程；N146 仅安全信号（正常对齐评估不能代表其他分布），不记录攻击方法；N223 是用户模拟研究议程，不把计划中的 hybrid simulator 当实证；N269 图算法与 N227 传统多机器人 MAPF 非大模型调度；N318 多任务 federated 训练资源安排只作相邻领域线索，暂不作为通用大模型训练账。已锁先前项（含 Petals、SwitchHead）不重开；第二次的七项候选都等非作者校准后再写正式证据。
