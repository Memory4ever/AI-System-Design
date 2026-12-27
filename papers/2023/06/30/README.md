# Daily Research — 2023-06-30

**规范：** V3
**窗口：** 2023-06-29 ～ 2023-06-29
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-22T12:02:00+08:00

## 1. 结论

已恢复 06-29 arXiv 公告并核对具名机构发布；498 是综合榜事件槽，不是候选数。§3–4 共 27 个唯一家族，其中含 3 个重要修订，各有必要证据及仅报告的处置。评价结果要限定人口；GPU 通信的启动与完成、存储与链路带宽是不同约束；语音的早层选择、独立重排与多说话人适配分别转移不同阶段的计算。两项新发现的语音论文修订只更正原基线读数，不重复采用核心设计。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 News](https://openai.com/index/insights-from-global-conversations/)与 RSS 同窗一篇用户/政策交流总结，07:00Z；没有可核对的模型机制或对照 | 受阻 | 历史 Research 独立目录的同期窗口缺失；仅取得同期目录或具日作者原件才扩大结论 |
| SRC-ANTHROPIC | [作者 Research](https://www.anthropic.com/research/towards-measuring-the-representation-of-subjective-global-opinions-in-language-models)明确 06-29；与当窗 arXiv #289 同家族。Alignment 旧索引及 07-11 发布原件作夹界 | 受阻 | 缺当期全部门 Research 书目，只报告可核子目录和具名事件 |
| SRC-GOOGLE-AI | [Google Research 六月页](https://research.google/blog/2023/06/)翻到第 2 页末端；本窗为扩散插件及遗忘竞赛。核了 DeepMind/Research 书目与具名日期搜索 | 受阻 | 无当窗带日书目，不以 Blog 代公开论文；有同期可枚举书目或具名原件才重开 |
| SRC-META-AI | [Newsroom UTC 日期切片](https://about.fb.com/wp-json/wp/v2/posts?after=2023-06-28T16:00:00&before=2023-06-29T16:00:00&per_page=100&_fields=link,date_gmt,title)返回 1；同日 [AI Blog](https://ai.meta.com/blog/ai-unconnected-content-recommendations-facebook-instagram/)与卡片没有可接受的新增系统证据。ConcurrentQA 的 [旧 FAIR 卡](https://web.archive.org/web/20230623035757id_/https://research.facebook.com/publications/)不是正文首发，原稿 2022、期刊在线版 08-07 | 受阻 | 没有完整的同期 FAIR 出版目录；定点恢复条件见 §5 |
| SRC-QWEN | 研究入口同期 CDX 未恢复；[官方时间线](https://qwenlm.github.io/zh/blog/qwen/)首个 Qwen 开源版 08-03，不作本窗发布 | 受阻 | 只据开源线与可定日材料判断；历史 Research 目录缺 |
| SRC-DEEPSEEK | 官网同期 CDX 未恢复；[作者仓](https://github.com/deepseek-ai/DeepSeek-LLM)11-29 发行在窗外 | 受阻 | 缺本窗历史官方研究档或具日期确版；不以现行官网否定 |
| SRC-MOONSHOT | [现行平台博客](https://platform.kimi.com/blog)可读，但同期 CDX 未恢复 | 受阻 | 缺本窗机构技术目录或具日作者正文；公司成立并非研究原件 |
| SRC-TENCENT-HUNYUAN | 按用户指令暂停，未访问 | 受阻 | 仅用户解除暂停后重开 |
| SRC-ZAI | [ChatGLM2 作者主线](https://github.com/zai-org/ChatGLM2-6B/commits/main/?since=2023-06-28&until=2023-06-30)5 条末页，当窗仅 `deeaa6c7`，实核是两份 README 的社区链接变化 | 受阻 | 仍缺当窗早期研究目录，不能用主线变更代全部模型研究 |
| SRC-BYTEDANCE-SEED | [英语 2023 论文和博客 API](../_sources/daily-20230630/DISCOVERY.md#机构与精确身份)返回 11/0、无下一页，最近目录日期 06-13 / 08-28 北京时间 | 受阻 | 当期目录缺失；只能判断目前回填的条目 |
| SRC-BAIDU-ERNIE | [作者仓 develop](https://github.com/PaddlePaddle/ERNIE/commits/develop/?since=2023-06-28&until=2023-06-30)实际 0 条、无下一页；公司披露五月已发布 ERNIE 3.5 | 受阻 | 仅限制该分支，缺可定日的同期官方技术博客或具名正文 |
| SRC-XIAOMI-MIMO | [公司披露](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/0527/2025052700616.pdf#page=3)首个开放 MiMo 推理系列为 2025 年 4 月 | 不适用 | 只对注册的 MiMo 线，不代表小米同期无研究 |
| SRC-MINIMAX | [当前技术博客](https://www.minimax.io/blog)及[发行回顾](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/1231/2025123100025.pdf#page=271)，Talkie App 只可定为 2023 年 6 月 | 受阻 | 缺目标日具名技术原稿，产品月份不充当证据 |
| SRC-ARXIV | [CS 同期公告](../_sources/daily-20230630/DISCOVERY.md#arxiv-发现)296 New / 45 Cross / 157 Replace；[实际补查](../_sources/daily-20230630/DISCOVERY.md#声学校准与版本纠错的定点补检)的 eess/stat 到各自末端，并与 CS 和 DataCite 查重。 | 已检查 | 限所记合同主题；登记数据不代官方版本或全网召回。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [GPU Stream-Aware Message Passing v1](https://arxiv.org/pdf/2306.15773v1) | 2023-06-29 | 在 GPU stream 事件与网络进度之间明确启动、可见性与同步；给出跨节点不占优的反侧。2 + 2 + 2 = 6 | 标准完成 | 仅报告：窄 RMA 任务与网卡实现，不当训练 collective 的替代 |
| [FLuRKA v1](https://arxiv.org/pdf/2306.15799v1) | 2023-06-29 | 在 kernel 化之前先压缩 K/V 序列方向，使低秩与 kernel 重排共同改变执行成本。2 + 2 + 2 = 6 | 标准完成 | 仅报告：所测短 encoder 训练及预算对照不支持替代长窗或自回归路径 |
| [GlobalOpinionQA v1](https://arxiv.org/html/2306.16388v1) | 2023-06-29 | 单一多数标签之外，比较受访人口的回答分布，分别观察提示和语言是否改变对齐。2 + 2 + 2 = 6 | 标准完成 | 仅报告：人口绑定的历史问卷案例，不固定文化分类或上线测度 |
| [MediaPipe diffusion plugins](https://research.google/blog/on-device-diffusion-plugins-for-conditioned-text-to-image-generation/) | 2023-06-29 | 将静态条件编码放到去噪循环外并缩小条件网络，对照移动端控制代价；复用思想并非本次首次。2 + 2 + 2 = 6 | 标准完成 | 仅报告：同一 SD v1.5 和已知条件的端侧可行性，不重写生成机制 |
| [Multimodal Global Workspace](https://arxiv.org/html/2306.15711v1) | 2023-06-29 | 在少量显式配对外，让冻结编码器的未配对样本约束跨模态翻译。2 + 2 + 2 = 6 | 标准完成 | 仅报告：受测共享空间和配对预算的消融，不作为跨模态对齐通则 |
| [SpotEM](https://arxiv.org/html/2306.15850v1#S3) | 2023-06-29 | 便宜全视频特征决定哪些局部片段值得昂贵编码，把总览和细读明确分账。2 + 2 + 2 = 6 | 标准完成 | 仅报告：受测视频检索的计算/召回工作点 |
| [Hybrid Distillation](https://arxiv.org/html/2306.15876v1) | 2023-06-29 | 分别蒸馏 MAE 关系与对比/监督教师的判别特征，不用一份平均输出承接全部目标。2 + 2 + 2 = 6 | 标准完成 | 仅报告：ViT 学生和指定教师/迁移任务的权衡，不写成通用多教师选型 |
| [Confidence-Calibrated Ensemble Dense Phrase Retrieval](https://arxiv.org/html/2306.15917v1) | 2023-06-29 | 以各尺度候选的校准置信度选取检索器，而非拼裸分数。2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限候选实验不等全库检索或答案正确率 |
| [Accelerating Transducers through Adjacent Token Merging](https://arxiv.org/html/2306.16009v1#S2.SS2) | 2023-06-29 | 只许相邻语音 token 合并，比较固定比率和可变长度阈值的质量/执行成本。2 + 2 + 2 = 6 | 标准完成 | 仅报告：受测 Transducer/解码配置，不外推流式任务和语言 token |
| [GIDS](https://arxiv.org/html/2306.16384v1#S3) | 2023-06-29 | GPU 发起特征读并保持独立访问路径，显示 SSD 带宽瓶颈可转至 PCIe。2 + 2 + 2 = 6 | 标准完成 | 仅报告：GNN 数据路径证据，不当作通用加载加速或 GPU 直读发明 |
| [Google Machine Unlearning Challenge](https://research.google/blog/announcing-the-first-machine-unlearning-challenge/) | 2023-06-29 | 将遗忘、用途保留和相对重训成本写入同一模型资产的验收。2 + 2 + 2 = 6 | 标准完成 | 仅报告：已发布的是评估协议和 toy 入口，不是算法、正式结果或生产隐私认证 |
| [Large Language Models as Annotators v1](https://arxiv.org/html/2306.15766v1) | 2023-06-29 | 按任务调优与预训练相似度的分歧挑待付费标签，改变有限标注预算如何分配；2 + 2 + 2 = 6 | 标准完成 | 仅报告：样本及标签准确性与下游收益不能互相替代 |
| [Easing Color Shifts v1](https://arxiv.org/html/2306.15832v1) | 2023-06-29 | 从去均值图像残差中拆出整图均值，分别处理解析度变化下的信号尺度；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受测灰度数据的分布案例，不替通用颜色或分辨率方法 |
| [AttrPrompt v1](https://arxiv.org/html/2306.15895v1) | 2023-06-29 | 同类标签内先约束变异轴再合成，降低单一生成者的同质样本密度；2 + 1 + 2 = 5 | 标准完成 | 仅报告：测试集仍来自真实分类数据，词汇多样性只是代理 |
| [Prompting LLMs for Zero-Shot ASR Adaptation v1](https://arxiv.org/html/2306.16007v1) | 2023-06-29 | 区分 ASR 候选集末端重排和在产生候选时引入声学条件；2 + 2 + 2 = 6 | 标准完成 | 仅报告：模型与训练接口同时变动，不能因两处加提示就认定普适增益 |
| [VLM Granularity and Correctness v1](https://arxiv.org/html/2306.16048v1) | 2023-06-29 | 用粗细标签及真假与详略正交的负样本，发现相似度不等所述事实；2 + 2 + 2 = 6 | 标准完成 | 仅报告：固定 caption 池与对照，不作为线上开放 VLM 真值 |
| [Federated Generative Learning v1](https://arxiv.org/html/2306.16064v1) | 2023-06-29 | 用客户端传条件、服务端合成来代替一部分反复迭代通信，成本转至合成；2 + 2 + 2 = 6 | 标准完成 | 仅报告：域和样本预算限制；不以通信形态认定隐私 |
| [Inferring Communicating Agents' Goals v1](https://arxiv.org/html/2306.16207v1) | 2023-06-29 | 把公开的目标提示和可观测动作都纳入目标推断，检验二者何时提供冗余证据；2 + 1 + 2 = 5 | 标准完成 | 仅报告：预设目标空间与人评网格模拟，不是任意 LLM 计划真值 |
| [CBBQ v1](https://arxiv.org/html/2306.16244v1) | 2023-06-29 | 把同一问题的缺证与充分证据上下文配对，并依语言与社会背景重新审模板；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受测版本和人口，不以绝对分数认证上线公平 |
| [DiffComplete v1](https://arxiv.org/html/2306.16329v1) | 2023-06-29 | 多份对齐的局部形状用占据范围加权，未知区保多种候选而非一次回归；2 + 2 + 2 = 6 | 标准完成 | 仅报告：对齐扫描形状补全，未验证未知配准或动态世界状态 |
| [LENS v1](https://arxiv.org/html/2306.16410v1) | 2023-06-29 | 把视觉中间表示变成可读描述，既有语言模型可消费但受可见信息上限；2 + 2 + 2 = 6 | 标准完成 | 仅报告：所测语言化接口不是任意视觉信息等价或推理成本下降 |
| [IRGen v3](https://arxiv.org/html/2303.10126v3) | 2023-06-29 | 重要修订：修改已报精确率比较与部分 recall 单元，不重复评分 | 深入完成 | 仅报告：修正实验读数，不改检索机制或宣称训练净改善 |
| [Confidence-based Ensembles of End-to-End Speech Recognition Models v1](https://arxiv.org/html/2306.15824v1) | 2023-06-29 | 运行候选专家再做小样本路由，短输入另见反侧；2 + 2 + 2 = 6 | 标准完成 | 仅报告：局部 ASR 路由，不宣称置信度充分或上线加速 |
| [Cascaded encoders for fine-tuning ASR models on overlapped speech v1](https://arxiv.org/html/2306.16398v1) | 2023-06-29 | 复用预训练的单语音源编码器，同时独立比较重叠/单人退化；2 + 2 + 2 = 6 | 标准完成 | 仅报告：模拟重叠与受测单人配置，不改通用模型组合规则 |
| [Scaling Laws for Discriminative Speech Recognition Rescoring Models v1](https://arxiv.org/pdf/2306.15815v1) | 2023-06-29 | 固定第一遍候选，分开随机和预训练初始化的第二遍缩放曲线；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受限经验拟合，不改 Ch7 一般缩放条件 |
| [Auto-AVSR v3](https://arxiv.org/pdf/2303.14307v3#page=4) | 2023-06-29 | 重要修订：LRS3 的同一外部基线在两个模态设置的值更正，不重复评分 | 深入完成 | 仅报告：改比较条件和差额，不重收伪标签机制 |
| [3D-Speaker v2](https://arxiv.org/pdf/2306.15354v2#page=5) | 2023-06-29 | 重要修订：跨距离和跨方言 EER/minDCF 基线读数及评价参数更正，不重复评分 | 深入完成 | 仅报告：改轨道评估口径，不是新评测协议或模型变好 |

## 4. 证据与知识整合

### [GPU Stream-Aware Message Passing v1](https://arxiv.org/pdf/2306.15773v1)

New #44。§§2–5 把应用所在的 CPU 入队、完成第一设备操作后由 GPU stream 驱动已入队的通信，以及下一 kernel 可消费结果三件事分开，跨节点路径需 NIC 的触发与进度机制。GPU 可以在触发前按该 stream 更新数据；入队既不代表操作已开始，也不代表接收端已可见。§6.8 Figs.16–17 的 Faces 邻居 microbenchmark 比传统 P2P，ST active RMA 在单节点 8 ranks 占优，八节点 64 ranks 则传统 P2P 优约 11%（按原文比较方向）。网卡描述符/触发、设备进度和节流开销不能由宿主等待减少而抵消；Ch36 保留 collective 与 completion 契约，MPI 近邻操作不作 NCCL 或大模型吞吐依据。

### [FLuRKA v1](https://arxiv.org/pdf/2306.15799v1)

New #56。§3 Procedure 1 先在序列维降采样 K/V，再做分头投影与非线性 kernel 特征；先合 K 和 V、再乘 Q，因此不构造完整注意力矩阵。特征维度、序列降采样和选择近似并不等价于 exact tiled Attention。§5 Tables 1–3 的相反结果很关键：同 11h/1024 长度的 BookCorpus masked LM 上 Full 18.784 对 Linformer-EVA 15.100 PPL，作者说明同时间看到了更多训练数据；同 120k 步 WikiText、长度 128 的 Full 5.533 则优于 7.271，GLUE 平均 Full 81.5 对 76.2。这两人口不可拼成「更快且更准」；投影、近似态、头合并及实际端到端成本仍要计费，不能推到长窗 decoder 或 SLO。

### [GlobalOpinionQA v1](https://arxiv.org/html/2306.16388v1)

New #289。§2.1–2.4 用同题 WVS/GAS 受访者经验选项分布作参照，与模型在给定选项上的概率计算 `1 − Jensen–Shannon distance` 再按题平均，不是拿多数票作每题真值。§3–5 分开原问题、指定某国和中文/俄文/土耳其文译题；翻译没有一致让结果更接近相应调查，用户选择的语言和语义等价也不同。仅一个受特定训练的模型，调查时间、采样与题目领域各有限，概率接口和选项解析有成本。Ch66 已说明人类参照必须与评价人口、条件和选项映射绑定，本案例不增加统计保证。机构 Research 与论文为同一事件。

### [MediaPipe diffusion plugins](https://research.google/blog/on-device-diffusion-plugins-for-conditioned-text-to-image-generation/)

作者 Blog 的新证据不是第一次提出一次编码条件：[T2I-Adapter v1](https://arxiv.org/abs/2302.08453v1)已跨步共用纯图像条件。此处约 6M 的独立插件以 depthwise/inverted-bottleneck 编码一次，在去噪主干的对应尺度反复注入；若条件依赖当前去噪状态就不能直接预算一次。固定 SD v1.5、5,000 人像的表中，ControlNet 和插件的 FID 为 6.51/6.50，CLIP 打分 0.31/0.30；这不是完全同质量保证。V100 50 步，Galaxy S23 20 步，不能把跨设备行比作相同负载；S23 插件约 48ms、总生成 11.8s（无插件 11.5s，同表 ControlNet 18.2s），条件预处理、通信、批次、precision 详细条件未披露。保端侧条件控制的可行性，不将其它输入、设备或任意控制效果由该表批准。

### [Multimodal Global Workspace](https://arxiv.org/html/2306.15711v1)

§IV 在冻结的模态专用模型之外学习往返映射；仅配对对比约束直接建立跨模态对应，未配对样本可做循环/半循环一致性，却不凭循环自动知道不同模态下哪个实例对应。§V Fig. 4 的受控图形和语言实验把少量配对、无对比项等逐个区分。半循环单独能建立部分对齐，仍弱于保有显式配对目标；配对比例不等单位训练预算，有限配对样本可以多次重用。小规模合成条件不能认证自然图文、不可逆模态或完全没有配对的成功。

### [SpotEM](https://arxiv.org/html/2306.15850v1#S3)

§3 用房间、交互和物体构成的廉价索引预览全视频，昂贵片段编码只给被选中区域；训练以完整路径的蒸馏辅助。§4.3 Table 1 / Fig. 3 在 Ego4D NLQ 的 InternVideo 读出约用原计算的四分之一，保留原有 MR@1 的 96.5%，这是相对原 MR@1 的比例，不是绝对准确率或帧保留率。更紧预算下仍掉效果，Appendix F 也有未蒸馏反侧；索引制备、筛选、额外训练与漏片段都不能省略，没有实测服务时延。

### [Hybrid Distillation](https://arxiv.org/html/2306.15876v1)

§3 将 MAE 的 token 关系目标与 CLIP/DeiT 的判别特征目标分开交给同一 ViT 学生，压缩的是教师侧知识接口，不是将两个模型的 logits 直接平均。§4 Tables 1/2 对照同 ViT-B 学生、训练长度为 300 epochs 的单教师路径；COCO/ADE20K 的报告增益比 ImageNet-1k 更明显，单 CLIP 在一些迁移列仍赢 MAE+DeiT。作者 Appendix A 报告 ViT-B 双教师约花单教师的 1.2 倍训练时间；不同 ViT-L 数据/步数及更多教师不保证同成本收益，训练、两路前向和目标制备都需计费。

### [Confidence-Calibrated Ensemble Dense Phrase Retrieval](https://arxiv.org/html/2306.15917v1)

§3 分不同句长编码后各自对 top-k 做温度缩放 softmax，用当前最高候选的置信度跨尺度选择，温度由有参考结果的校准目标拟合。§4 Table 2/3 的 F1 受固定集合约束，通常为一正、九难负和二十随机负；SCOTUS 有明显相对收益，但 BM25 仍高于该方法，不能外推开放候选支持和答案概率。候选构造、校准样本、不同粒度索引和检索访问须一起结算。

### [Accelerating Transducers through Adjacent Token Merging](https://arxiv.org/html/2306.16009v1#S2.SS2)

§2.2 的融合位于注意力后、FFN 前，以相邻位置的 Key 相似度决定合并，固定比例使长度较可预期；阈值则按局部相似性决定保留量。LibriSpeech Table 1 阈值 0.85 下少约 57% encoder token，test-clean WER 2.89 vs 2.79、test-other 5.96 vs 6.01；CPU 单核 greedy 计时和 V100 beam 16 的计时不同协议，不合并或外推。§3.3 Table 2 的 two-history 设置合并全部并不胜过同历史长度的无合并配置；长音频还应分 encoder 与 prediction/joint 的开销，不由压缩率签吞吐。

### [GIDS](https://arxiv.org/html/2306.16384v1#S3)

§2.4/3 采用既有 BaM 发起 GPU 读；pin 在 CPU 的图结构经 UVA 供采样，节点 feature 才走 SSD 到 GPU buffer/cache，前瞻保护之后会复用的 feature。§4.5 Fig. 15 在单 A100 和 Optane 的生产外测试中，四盘配置把 feature aggregation 的限制从 SSD 吞吐移到 PCIe；不同图规模的缓存命中率也会改变压力。UVA、软件缓存、存储拓扑和加载重叠共同影响端到端，不能将多盘和缓存的变化归成一个因素，也不能承诺任意分布式训练、任意模型或推理收益。

### [Google Machine Unlearning Challenge](https://research.google/blog/announcing-the-first-machine-unlearning-challenge/)

官方同日邀请要求输入已训练预测器及 retain/forget 分区，输出更新过的权重，分别评价忘掉的数据影响和其余预测效用，并拒绝运行时间超过完整重训某个比例的方案（邀请未披露阈值数）。只用 retain 数据从头重训是对照参考，不是把 forget 样本准确率降低就算通过；同期发布 toy starter kit，并非赛后结果或证明任何算法已达协议。任务是指定图像年龄预测器，阈值、参照分布与数据人口限定了结论；不将防御评价协议写成隐私保证或攻击步骤。

### [Large Language Models as Annotators v1](https://arxiv.org/html/2306.15766v1)

New #40。§§3–4 以基座与已有任务模型的差异决定选样，不是老师自报不确定度；标注器独立给标签，再和原真标签微调。Quora Table 4 固定选 10% 未标注数据，任务模型 AUC 85.780，经随机 GPT 标签是 86.001，条件信息选样是 86.432，但随机真值标签已 86.677。Table 3 的个案只说明分歧得分不是标签置信度，不能推出错标的总体分布；额外前向、教师调用和噪声均算。

### [Easing Color Shifts v1](https://arxiv.org/html/2306.15832v1)

New #69。§§3.1–3.2 区分全局平均与去均值残差，把平均项走单独路径；1/N 乘在均值旁路输出上，不是让所有空间频率都同条件。Figs. 3–4 是重采样 FashionMNIST 的 200 个样本（256/512 的档是 100）的空间均值和空间标准差分布对照，均使用 EMA。均值改善不认证颜色保真、复杂分布质量、分辨率外推或生产推理成本。

### [AttrPrompt v1](https://arxiv.org/html/2306.15895v1)

New #97。§§3–5 把先定类别与允许在类内变化的属性分开，再比较只给类别的 SimPrompt 与条件化样本。Table 5 的 NYT 词表为 20.6k 对 21.4k，真实数据 70.8k；Fig. 2 用 SBERT 近似同类相似度，分词/嵌入和生成模型本身仍可能偏。下游是固定真实测试集上的文本分类而非内容事实、真实性或来源保证；附属性生成、筛样、模型调用和标注的费用，保训练用途，不采用示例去生产冒充或发布内容。

### [Prompting LLMs for Zero-Shot ASR Adaptation v1](https://arxiv.org/html/2306.16007v1)

New #154。§3 的早融合让 LLaMA 解码头通过 gated cross-attention 消费语音，二遍路径只能在既有 CTC 候选中排序。Tables 3/4 的 SPGISpeech 描述分别为 rerank 11.29 WER、冻结末层深融合 11.15、微调末层 10.88；不可拼成等训练成本。TedLium-2 描述早融合 9.07/8.76 不胜对应二遍 8.64，而实体 recall 可能不同；§4 命名实体来自识别器，OOV 和一般 WER 不同口径。保两种阶段与质量/成本分责，不推广任意域。

### [VLM Granularity and Correctness v1](https://arxiv.org/html/2306.16048v1)

New #171。识别部分分两级与多级粒度；检索部分把信息少但真的文本与语义接近、替换对象后为假的硬负例分开。§5 Fig. 5 使用 MSCOCO2017、每查询采 100 个负文本和 CLIP ViT-B/32，不能把定向构造的硬负例说成随机错配。Appendix B Table 5 的 BLIP 融合在容易负例有增益，在某些替换词硬负例反退，不据此彻底移除双塔或认可跨数据真值。

### [Federated Generative Learning v1](https://arxiv.org/html/2306.16064v1)

New #180。§4 的客户端向量为服务器的生成条件；合成数据再训练模型，不等不需要本地优化或直接从向量读取真实记录。§5 Table 1 包括四个十类子集和 ImageNet100、20k 合成样本/类；极端不均衡 β=0.01 时，5 轮在 ImageNette、ImageFruit、ImageYellow 不胜单次变体，Table 2 的 DomainNet Quickdraw 是另一个反侧。轮数、查询/合成资源和基础模型暴露人口都不同；本证据只支持受限成本转移，不采用攻击方法或隐私认证。

### [Inferring Communicating Agents' Goals v1](https://arxiv.org/html/2306.16207v1)

New #235。§§2–3 把指令和运动轨迹当相异观测，先用早期话语修正对有限目标的分布，再用可观察行为更新；到行为已充分确定时，有话语和无话语的判断可收敛。Fig. 4 在受控网格任务与人评做相关（有指令 0.965、无指令 0.925，非准确率）；Table 1 另外报真目标概率与 Brier，同一目标及动态假设才可比。不认证隐含意图、语言指令可信或协作安全。

### [CBBQ v1](https://arxiv.org/html/2306.16244v1)

New #239。§3 将缺关键信息与增补后可回答的上下文成对构造，分别检测模型按不当先验选答案和理解事实的能力。Table 3 两位专家的模板审核 Cohen κ 为 0.69–0.92，不是逐题金标签的一致性或模型得分置信区间。§§4–5 的模版扩展非独立人口，要按歧义状态拆看准确率、偏差与拒答；不按榜分推开域和个人公平保障。

### [DiffComplete v1](https://arxiv.org/html/2306.16329v1)

New #272。§3 的多分辨率局部特征聚合，和各条件观测以占据位置融合是两件事：先知道输入在一致坐标，再让一处已见局部影响附近未知体素；不证明不同视角可自动校准。§4.3/Table 4 十个噪声样本/局部形状、3D-EPN 椅子类，UHD 0.032 对 RePaint-3D 0.053，TMD 0.025 对 0.029；对输入的一致性换来较窄输出，不能把结构补全当已观察事实或可行动的动态状态。

### [LENS v1](https://arxiv.org/html/2306.16410v1)

New #294。§3 先得到标签/属性与描述，再让冻结文本 LLM 消费并执行选择；所谓零训练参数是新视觉对齐，不是视觉前端没有预训练或调用成本。Table 2 的 Flan-T5-XXL VQAv2 62.6 仍低于所比更强 BLIP-2 65.0，OK-VQA 43.3 低于 Flamingo-80B 50.6；对照骨干和预算不同。零训练接口减少定制权重，不免图像多次处理、提示长度与信息丢失。

### [IRGen v3](https://arxiv.org/html/2303.10126v3)

Replace #413。切换到确版 [v2](https://arxiv.org/html/2303.10126v2#S4)逐格对照，不重审序列化图像检索机制：In-Shop P@10 本法 89.7→87.0，最强表列基线都是 66.8，因此差从 22.9 改为 20.2 个百分点，不是相对增幅。Cars196 R@8 的报值 93.3→93.7，CUB 对应列并未一律变化。§4 的相近召回不等每个 cutoff 均优，也不能从新版读数推出训练或端到端耗时改善。

### [Confidence-based Ensembles of End-to-End Speech Recognition Models v1](https://arxiv.org/html/2306.15824v1)

eess New #10 与 CS Cross #312 是同家族。§§2–3 以多个受测专家的置信度组成输入，少量话语训练的路由器选择一个结果，而不是融合文字路径。Table 2 的五语言 VoxPopuli WER 由 XLS-R 语种识别的 10.53 到 9.57；但 Table 3 的同一长音频子集只给前三秒，选择准确率反而为 90.63 对 93.45，组合为 96.00。§3.5 的早层读数有额外中间 CTC 训练且部分人口退化，层数不是端到端耗时。并跑专家及等待输入都有成本，不把路由正确率当输出正确概率。

### [Cascaded encoders for fine-tuning ASR models on overlapped speech v1](https://arxiv.org/html/2306.16398v1)

CS New #293／eess Cross #37。§2.3 的多说话人掩码级联复用单说话人的预训练声学模块，联合保留两种任务；该初始化不是冻结或等数据开销。Tables 1–2 的单人/模拟重叠 WER：预训练级联 16.5/21.3，从头级联 17.9/22.6，单人 150k 小时基线 16.4/48.1。根据重叠证据选择解码的配置只给平均 19.0，未报两个切片或实测端到端时延，不能由合成重叠和额外 150k 小时推出真实重叠净收益。

### [Scaling Laws for Discriminative Speech Recognition Rescoring Models v1](https://arxiv.org/pdf/2306.15815v1)

eess New #9，非 CS 综合榜条目。§2 以固定第一遍 RNN-T n-best 为重排上限，Eq. 5 的归一化误差以候选 oracle 为参照，不是原始 WER 百分点。§§3.2–3.4 及 Figs. 2–3 的随机初始化，在试验数据受限区间未显示明显尺寸收益；预训练初始化分支则显示尺寸与数据变化的拟合。在 5M/17M/170M/700M 非 embedding 参数以及受测语料、候选集合内，等效数据由拟合反推，不是增加了实测新数据；超出数据区间或换掉第一遍不可套指数。

### [Auto-AVSR v3](https://arxiv.org/pdf/2303.14307v3#page=4)

CS Replace #416／eess Replace #16；比[确版 v2](https://arxiv.org/pdf/2303.14307v2#page=4)，LRS3 Table 4 里 1,759 小时 AV-HuBERT 基线音频 WER 从 1.5 改 1.3、音视从 1.3 改 1.4；同表作者的 3,448 小时结果 1.0、0.9 未变。这个差额只改变两个基线比较，不能以初版的新数据机制或重训收益再次采用。

### [3D-Speaker v2](https://arxiv.org/pdf/2306.15354v2#page=5)

CS Replace #488／eess Replace #26；比[确版 v1](https://arxiv.org/pdf/2306.15354v1#page=5)，Table 6 的 ECAPA-TDNN 跨距离 EER/minDCF 由 14.53/.913 到 12.26/.805，跨方言反向更正；跨设备 8.87/.732 不动。其他参照也有数值精度调整，Table 8 另明示 minDCF 的代价及目标比例。只依新表认正确轨道与口径，不宣布数据集重新发布或声学模型提高。

## 5. 缺口与下一步

- 本窗已完成当前主题的来源筛选、必要证据和 Books 处置，§6 已独立复核。没有尚可执行的本窗待办；以下历史来源缺口只按所列条件定点重开。
- 本窗终态保留项：OpenAI、Anthropic、Google/DeepMind、Meta FAIR、Qwen、DeepSeek、Moonshot、Z.ai、Seed、ERNIE、MiniMax 的未取得历史索引以 §2 和[实际停止点](../_sources/daily-20230630/DISCOVERY.md#独立入口补查的实际停止点)为准。实际读取的具名原件仍保有各自证据权限，剩余缺口不用于正面证据、Books 或无遗漏断言；只有取得同期可枚举索引或相应具日期的作者原件才定点重开。Hunyuan 按用户指令未访问，只在解除暂停后重开。

## 6. 复核

复核者：Codex（07-12 作者，非 06-30 作者）。
结论：通过

复用[首批校准](../_sources/daily-20230630/FIRST_BATCH_REVIEW_20261222.md)、[后批一](../_sources/daily-20230630/LATER_BATCH_REVIEW_20261222_PART1.md)、[后批二](../_sources/daily-20230630/LATER_BATCH_REVIEW_20261222_PART2.md)、[后批三](../_sources/daily-20230630/LATER_BATCH_REVIEW_20261222_PART3.md)、[后批证据和来源回执](../_sources/daily-20230630/INDEPENDENT_REVIEW_20261222_TAIL.md)及[末轮补检独核](../_sources/daily-20230630/FINAL_CATEGORY_INDEPENDENT_20261222.md)。

- 证据：逐项读回 #40 的个案结论、#69 的空间标准差、#171 的 §5、#180 的五个子集、#239 的模板审核一致性、#413 的百分点。五项补入均与回执相合：#312 跨榜只计一次、#293 保留单人/模拟重叠及预算边界、RescoreBERT 限固定候选与非 embedding 参数、#416 只更正外部 AV-HuBERT 基线、#488 更正 ECAPA 两轨并保留其他基线有改值（如 ERes2Net Large 跨方言 EER 11.9→11.97，不把所有变动归为普通四舍五入）。§3 与 §4 逐项相合，共 27 个唯一家族，含 3 项不重复评分的修订；27 项均为仅报告，无 Books 写入或写后待办。
- 来源：复核 CS 原榜 296/45/157；重新取得 [eess/stat 晚榜](../_sources/daily-20230630/DISCOVERY.md#声学校准与版本纠错的定点补检)，哈希与原件相符，独立计到末项，为 29/37/28 和 33/21/32。CDX 的 44/47 是当窗记录数而非不同摘要数；DataCite 是辅助登记对照，不代理公告或正文。复核 §2/§5 的机构实际停止点与隔离条件，空 CDX、现行索引和分支末页均未被拿来证明历史全覆盖；暂停的 Hunyuan 未访问。
- 排除：定点复核未改变方法与实证的 #444；UnitSpeech 只核身份及排除，不取技术内容；Voicebox 同家族已有 [Meta 06-16 原公告与论文链接](https://ai.meta.com/blog/voicebox-generative-ai-model-speech/)，不按当窗榜再次计入。机构样本复用 OpenAI 非技术稿的独立反例，并核读 Meta ConcurrentQA 的旧正文/后续期刊日期链；其余按发现记录的主题和排除理由收口，未复读宽榜、所有排除项或未恢复的机构历史目录。

单篇 V3 格式与一致性校验通过；语义验收以上述独立证据为准。
