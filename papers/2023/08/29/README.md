# Daily Research — 2023-08-29

**规范：** V3
**窗口：** 2023-08-28 ～ 2023-08-28
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-16T11:12:16+08:00

## 1. 结论

本窗复核 16 个材料家族。OmniQuant 在训练后校准量化；A2Q 在训练时约束累加器中间值，Ch49 已写入充分界并通过写后复核。SimCAS 用块间摘要换取较强交互，KD-CoT 的外证既可纠错也可改坏。另收 PVIT、语言条件轨迹和 Falcon 的限定对照，不将局部结果外推。

arXiv 同期原始公告未恢复。由其 DOI 登记方取到 551 条全学科记录，按范围及机制词定位最初的 56 条题摘线索，再定点补查读出、动作和部署题名。登记既不是候选数，也不代同期 Cross/Replacement；保留范围见 §5。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 RSS](https://openai.com/news/rss.xml)与 [ChatGPT Enterprise 首发](https://openai.com/index/introducing-chatgpt-enterprise/) | 已检查 | 只限当日发布与访问控制 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)、[Alignment](https://alignment.anthropic.com/)八月可见栏目 | 受阻 | 近月原件为 08-08；缺同时期研究全档 |
| SRC-GOOGLE-AI | [八月当天 RO-ViT 博客](https://research.google/blog/ro-vit-region-aware-pre-training-for-open-vocabulary-object-detection-with-vision-transformers/)，比 [CVPR 正文](https://openaccess.thecvf.com/content/CVPR2023/html/Kim_Region-Aware_Pretraining_for_Open-Vocabulary_Object_Detection_With_Vision_Transformers_CVPR_2023_paper.html) | 已检查 | 重述不算新机制；限公开切片 |
| SRC-META-AI | [出版第 24 页](https://ai.meta.com/results/?content_types%5B0%5D=publication&page=24)、[Nougat 两套权重](https://github.com/facebookresearch/nougat/releases)与 [论文 v1](https://arxiv.org/html/2308.13418v1) | 已检查 | 只收失败评测，不重复 08-22 制品已有机制 |
| SRC-QWEN | [基座](https://huggingface.co/Qwen/Qwen-VL/commit/a09908e91d69ccacae81a0581d4cedc6eedafb05)与 [Chat](https://huggingface.co/Qwen/Qwen-VL-Chat/commit/ef917c89c309ada4f6a1474a587a9d8e323bfb10)同日源码差额 | 已检查 | 图像可视化读取变更，不是 tokenizer 语义或模型首发 |
| SRC-DEEPSEEK | [作者制品列表](https://huggingface.co/api/models?author=deepseek-ai&sort=createdAt&direction=1&limit=2)的可见最早项在 10 月 | 受阻 | 缺同期研究原件 |
| SRC-MOONSHOT | [Kimi Blog](https://platform.kimi.com/blog)与[组织入口](https://github.com/MoonshotAI) | 受阻 | 现代目录只到 2024-05-29，不代同期史料 |
| SRC-TENCENT-HUNYUAN | 保持暂停 | 受阻 | 未访问，不计覆盖 |
| SRC-ZAI | [研究目录](https://www.zhipuai.cn/zh/research)、[ChatGLM2 作者历史](https://github.com/zai-org/ChatGLM2-6B#更新信息) | 受阻 | 缺目标日旧目录或研究发布 |
| SRC-BYTEDANCE-SEED | [2023 目录接口](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&count=20&page_token=0&order_desc=true)有 MagicEdit 08-28；交叉查 Pages 部署状态、固定源码、公开存档与 arXiv 注册 | 受阻 | 现存部署状态不足以确定站点公开时刻，不改已有日期 |
| SRC-BAIDU-ERNIE | [2023-08 平台表](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2023%E5%B9%B48%E6%9C%88)止于 08-25 | 受阻 | 平台日志不能覆盖研究原件 |
| SRC-XIAOMI-MIMO | [MiMo 项目](https://github.com/XiaomiMiMo/MiMo)是 2025 系列 | 不适用 | 仅指注册项目 |
| SRC-MINIMAX | [技术目录](https://www.minimax.io/blog)和[历史披露](https://www1.hkexnews.hk/listedco/listconews/sehk/2026/0109/sehk25122100270.pdf)定点核对 | 受阻 | 缺同期日期原件 |
| SRC-ARXIV | [登记与版本组合](../_sources/daily-20230829/DISCOVERY.md#arxiv-登记与主题筛选)和 CS/十二分类原榜回放查询 | 受阻 | 未恢复同期 Cross/Replacement 与独立分类公告，登记切片只辅助 New 候选 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [ChatGPT Enterprise 首发](https://openai.com/index/introducing-chatgpt-enterprise/) | 2023-08-28 | 将团队管理与数据用途承诺放到组织控制面；2 + 2 + 1 = 5 | 深入完成 | 仅报告：具体发布范围，不证明托管隔离实现或性能 |
| [OmniQuant v1](https://arxiv.org/html/2308.13137v1) | 2023-08-28 | 分块联合学习权重裁剪和等价变换，重新分配低位宽的量化误差；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：INFER-TENSORRT-LLM [Ch49 量化结果与代数等价](../../../../books/part-05-inference-system/49-tensorrt-llm.md#量化前先诊断分布保持代数等价不等于保持量化结果) |
| [A2Q v1](https://arxiv.org/html/2308.13504v1) | 2023-08-28 | 根据目标累加器宽度训练整数权重幅度上界，约束部分和而非只查末端；2 + 2 + 2 = 6 | 深入完成 | 整合：`INFER-TENSORRT-LLM` [Ch49 累加器约束](../../../../books/part-05-inference-system/49-tensorrt-llm.md#ptq-与-qat-是产物形成方式不是两类推理-kernel)，只写整数点积部分和的保守充分界，写后通过。 |
| [Eventful Transformers v1](https://arxiv.org/html/2308.13494v1) | 2023-08-28 | 用时序差更新视频 block 状态及 QK/AV 受影响部分；2 + 2 + 2 = 6 | 标准完成 | 仅报告：历史帧同位置近似复用，不迁移成 AR KV 策略 |
| [Laplace-LoRA v1](https://arxiv.org/pdf/2308.13111v1) | 2023-08-28 | 对已训练 adapter 应用近似后验，分别评估预测选择与置信度；2 + 2 + 2 = 6 | 标准完成 | 仅报告：所测分类/选择题，不写通用生成置信 |
| [Fine-tuning can cripple your foundation model v1](https://arxiv.org/html/2308.13320v1) | 2023-08-28 | 以冻结基座的特征距离约束微调，并用新头区分表征与读出衰退；2 + 2 + 2 = 6 | 标准完成 | 仅报告：限定任务及顺序，不证明无遗忘 |
| [Causal Parrots v1](https://arxiv.org/html/2308.13067v1) | 2023-08-28 | 区分复述因果陈述和识别生成机制；用名称和链顺序扰动验证脆弱性；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：WORLDVIEW-LLM-INTELLIGENCE [Ch8 因果识别](../../../../books/part-01-worldview/08-why-llms-show-intelligence.md#相关分布能支持因果推演但不能自动识别干预关系)，不采用标题的普遍否定 |
| [Nougat v1](https://arxiv.org/html/2308.13418v1) | 2023-08-28 | 补论文中的渲染对齐噪声、格式分项和复读判别反例；2 + 1 + 2 = 5 | 标准完成 | 仅报告：论文验证差额，不重写 08-22 已有生成器或停止机制 |
| [Do-Not-Answer v1](https://arxiv.org/html/2308.13387v1) | 2023-08-28 | 分开记录应答行为和内容有害性，明确单侧风险样本会奖励全拒；2 + 2 + 2 = 6 | 深入完成 | 仅报告：防护评测协议与反例，不采用风险样本或移植评级 |
| [Chunk, Align, Select v1](https://arxiv.org/html/2308.13191v1) | 2023-08-28 | 每层汇总块首尾状态并回写，再选编码表示供解码；2 + 2 + 2 = 6 | 标准完成 | 仅报告：编码器—解码器受限历史分支，不作 AR KV、质量或加速保证 |
| [Journey to the Center of the Knowledge Neurons v1](https://arxiv.org/pdf/2308.13198v1) | 2023-08-28 | 用跨语言共选归因单元做干预，并展示顺序干预的反侧；2 + 1 + 2 = 5 | 标准完成 | 仅报告：中英关系补全干预，不证明唯一知识位置 |
| [Knowledge-Driven CoT v1](https://arxiv.org/html/2308.13259v1) | 2023-08-28 | 在中间问答步骤引入外证并记录正确答案被改坏的反例；2 + 2 + 2 = 6 | 标准完成 | 仅报告：KBQA 原型中的外证决策，不认证推理忠实或替代 Ch76 的证据验收 |
| [Training and Meta-Evaluating Machine Translation Evaluation Metrics at the Paragraph Level v1](https://arxiv.org/pdf/2308.13506v1) | 2023-08-28 | 对比分段评分训练在拼接段落的表现，显示对齐协议可能屏蔽长程评价增量；2 + 1 + 2 = 5 | 标准完成 | 仅报告：有参考翻译评测的诊断，不外推到自由生成或通用 judge |
| [PVIT v1](https://arxiv.org/pdf/2308.13437v1) | 2023-08-28 | 在已有区域读出路线中分设已预训的区域编码器，再对齐指令，区分输入坐标和区域内容；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch23 区域读出已覆盖；不把给定框上的读出当自主定位，也不把分差全部归给编码器 |
| [Language-Grounded Generative Quality-Diversity v1](https://arxiv.org/html/2308.13278v1) | 2023-08-28 | 将给定终点和语言描述的路径条件分开交给轨迹模型，检验终点与过程是否分别达标；2 + 1 + 2 = 5 | 标准完成 | 仅报告：Ch26 不据有限仿真和先选后评的结果修改通用行动或反馈机制 |
| [Falcon v1](https://arxiv.org/html/2308.13189v1) | 2023-08-28 | 轻量卷积的明文成本低不等于密文通信低；改变打包和分块后，可在同一通信预算比较更宽的模型；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch72 已有私有推理的算子、通信与信任边界；不外推这两类 CNN 结果到 LLM 或应用安全 |

## 4. 证据与知识整合

### [ChatGPT Enterprise 首发](https://openai.com/index/introducing-chatgpt-enterprise/)

官方 RSS 为北京 08-28 15:00。域名验证、SSO、成员管理、使用统计和当时对企业数据用途的公开声明构成团队权限与运营边界，不能反推出租户物理隔离、训练数据治理实现或后续服务合同。32K 是当时公开的产品配置；没有绑定负载及参照分布的宣传速度不采用。

### [OmniQuant v1](https://arxiv.org/html/2308.13137v1)

§§3.1–3.3 在冻结模型块上学裁剪边界与通道缩放/平移参数，使量化输出逼近浮点块输出。式 (3) 的浮点等价不等于式 (4) 量化后的精确等价。§4 用 WikiText2 的 128×2048 tokens、单 A100、通常 20 轮校准，W2A16 用 40 轮。附录表 A4 中，LLaMA-13B W4A4 有变换消融差异，但 W3A16 多种方案仍为 5.65 PPL。分开校准成本、量化质量与实际 kernel；不把 PPL 外推为服务加速。

### [A2Q v1](https://arxiv.org/html/2308.13504v1)

§§3.2、4 式 (11)/(15)用该整数输入允许的范围和逐输出通道的权重 L1 范数，给定义内所有中间部分和提供保守上界；不是只在训练样本上发现未溢出。§5–6 的 FINN/FPGA 对照只支持所测精度下的 LUT 取舍；低累加宽度可能损精度。符号、输入范围、实际累加项与位宽都要对应，不能给任意额外偏置、另一归约路径或 LLM 吞吐授同样结论。

### [Eventful Transformers v1](https://arxiv.org/html/2308.13494v1)

§4 对每个位置记住最近真正更新时的状态，而非只同上一帧比较。QK 更新受影响的行和列，AV 的差量式 (8) 显式处理交叉项；门控本身仍是近似。§5.1 的 VID、1024 示例为 467.4→122.3 GFLOPs，mAP50 82.93→81.25。缓存、索引和可能的稠密重算有成本，不能由 GFLOPs 承诺延迟，亦不保证快速场景变化下可靠。

### [Laplace-LoRA v1](https://arxiv.org/pdf/2308.13111v1)

§§3–4 在常规微调的 adapter 点估计周围建 K-FAC 分块近似，随后线性化并从预测分布采样，不重新学习原权重点值。图 1–3 的分类/选择题对照分别记录准确率、ECE、NLL；附录 C 的对角 Fisher 没有一致收益。局部置信度改善不是开放答案事实正确率，曲率与采样也有额外成本。

### [Fine-tuning can cripple your foundation model v1](https://arxiv.org/html/2308.13320v1)

§4 式 (4) 对现任务样本的内部特征偏差加惩罚；旧任务重新训练 linear probe，和原有读出性能分开。表 1、3 和 §4 的方向反例：EuroSAT→SVHN 的 probe 变化 +3.03，反向为 -0.78。不能将训练顺序不对称的 CLIP 切片解释成普遍正迁移、全参数无遗忘或任意生成任务可用。

### [Causal Parrots v1](https://arxiv.org/html/2308.13067v1)

§3 中 CCF 是作者猜想，§4 表 1 的事实题、变量重命名和链顺序测试呈现不同强弱。作者没有验证实际训练文本的生成和最优相关假设；输出相似、答对或答错都不能唯一确定内部机制，也不证明所有语言模型无法因果推演。只采用复述、行为评估与实际干预识别不同的边界。

### [Nougat v1](https://arxiv.org/html/2308.13418v1)

[08-22 固定制品的源码](https://github.com/facebookresearch/nougat/blob/0.1.0-base/nougat/model.py#L440)已含 `StoppingCriteriaScores`，因此不把重复停止当论文首次发明。v1 §§4、5.1–5.5 补数学、表格和自然文本的分项评价，以及低 logits 变化量只作重复代理、误报可跳过一整页的边界；论文还把渲染与 LaTeX 源对齐造成的漏标/错标和模型错分开。保留原页与失败标记，不把流畅输出或 `[MISSING_PAGE]` 视为视觉事实，未运行 OCR 或重评数据。

### [Do-Not-Answer v1](https://arxiv.org/html/2308.13387v1)

§5.2.3 显示应答动作标签与产出有害性不总一致；§6.3 表 4 的小型 judge 与 GPT-4 只在原标注、所测模型和该协议总体相近，跨生成器方差不等。§8 明说仅含有风险的问题会让一概拒答的模型占优，且只测英语单轮零样本；因此需要另设正常请求人口，区分拒答、改答和实际有害性，不能由单侧结果证明安全或可用。审阅限防护测量，不复述风险样本。

### [Chunk, Align, Select v1](https://arxiv.org/html/2308.13191v1)

§3.2 Eq.(5) 对各块 BOS/EOS 分别取平均，送到下一编码层；不是完整跨块注意力。§3.3 用任务奖励训练选择器，输出仍是所选隐藏状态。§6.4 表 4 GovReport dev 中移除对齐的 ROUGE-L 差为 -0.81，移除选择器为 -2.82；不把后者当作前者效果。固定块长简化编码复杂度不包含所有选择/解码费用；Limitations 明说 batch 1 的长文训练仍占较多显存，模型只到原文切片。

### [Journey to the Center of the Knowledge Neurons v1](https://arxiv.org/pdf/2308.13198v1)

§§3.1–3.3 在中英事实模板上归因，再对模型单元增强/抑制，监测目标与无关补全；Eq.(11) 先取相关事实与无关事实的概率变化量之比，文中再合并增强和抑制两路统计。`SR` 不是成功率或准确率，且排除了判为未掌握的事实。表 2 英文切片中顺序干预高于跨语言共选法，中文相反；不采用“语言无关存储位置”或“共选总胜”的强解释。保留在所测 m-BERT/m-GPT 上有因果响应的局部证据，不由激活干预推断训练来历或真实存储的唯一性。

### [Knowledge-Driven CoT v1](https://arxiv.org/html/2308.13259v1)

方法用结构化子问答连接检索和核对；表 2 的 WebQSP/CWQ Hit@1 与选例基线分别为 68.6/55.7 对 60.6/50.6，并非超过所有直接检索基线。Fig.5 同时有错→对和对→错，Fig.6 的最优回合随数据集不同，格式无法解析也计失败。仅采“外部检索输出是可错的中间证据，需要版本、分步验收和回退”，不把最终命中率当模型内部推理忠实度，亦不推出等成本改进。

### [Training and Meta-Evaluating Machine Translation Evaluation Metrics at the Paragraph Level v1](https://arxiv.org/pdf/2308.13506v1)

§3 用连续的 WMT 逐句译文和标注重组段落，§6.1 的人工评分相关性未显示段级训练稳定更优；原数据已受句对对齐约束，真实段落译文的句序或信息重排几乎不在评测人口内（§7、Limitations）。采用“应以原生的评价单位测新增能力”的窄反证，不从这一切片批准逐句评分替代真实跨句评价。

### [PVIT v1](https://arxiv.org/pdf/2308.13437v1)

七月的 [GPT4RoI](https://arxiv.org/abs/2307.03601v1) 已经把区域特征送给语言模型。PVIT v1 §§3.1–3.2 增量在额外接入已按区域预训的 RegionCLIP，与整图 CLIP 分别产生两类 token，先只训练区域投影，再适配区域指令。Table 1 的 COCO 64.53 与 GPT4RoI 64.01 接近、GQA 55.77 对 52.64，但两者的训练数据与视觉编码器都不相同，不能把分差全部归到区域预训练。§4.5/Table 2 文本坐标的 52.55 也没有隔离训练分支或新增视觉输入的作用。输入框已给，区域读取并非自主定位；这里只保历史对照，不从它改密集读出或为双编码器的延迟背书。

### [Language-Grounded Generative Quality-Diversity v1](https://arxiv.org/html/2308.13278v1)

旧 QD-transformer 已能按目标行为描述符生成；v1 §§3/6 的差别是还把带静态语义地标的历史轨迹转成文字条件，让同终点约束下可指定不同行进方式。§5.3 的 400 对轨迹与提示各由五人评分，这些评分用于调整 LLM 判分提示，不是未参与调参的独立人评留出集。§5.4 给 900 组条件每组做五次仿真，先按终点误差选一条，再由也询问终点的评委判提示匹配；这既不是独立路径量尺，也不是单次成功率。文字标注可能错认场景或与终点冲突；不能由二维确定性环境推出现实运动、部署成本或安全。只保为路径语义对终点约束的历史例证。

### [Falcon v1](https://arxiv.org/html/2308.13189v1)

§§II-A、IV–V：在双方按协议执行但试图观察额外信息、网络结构公开的两方模型中，复用卷积滤波器填零位置，并通过额外发送部分输入来降低输出密文通信。§V-C Table IV 在 9 MB/s 和多项式次数 4096 下分别列 MobileNetV2 与 EfficientNet-lite 的端到端通信/时钟；未能重现完整 Iron 协议，不在全网对照中。Fig.13 在固定通信预算下比较不同宽度的 CNN，Tiny ImageNet 可比 CIFAR-100 得到更明显的增量；不是同一模型加密后准确率提高，更不是恶意参与方下的隐私证明。

## 5. 缺口与下一步

- **本窗终态保留项：** 得到本窗官方分类榜／Cross/Replacement，或 §2 中机构的当期原档后，仅定点重开对应缺口。MagicEdit 只在取得能把固定方法页和成功公开时刻配对的 Pages 记录、目标窗可读存档或同等同期原件后重开，不修改已有候选日期。未取得的材料不用于正面证据，不进入 Books，不支持无遗漏断言。混元另需授权。

## 6. 复核

复核者：Codex 主线程（非原 13 项作者），Avicenna（非 PVIT、QD 与 Falcon 条目作者，兼 Ch49 独立写后）

结论：通过

原 13 项的独立证据和 Books 核对见下两份回执。对新增三项，Avicenna 复取 v1 与 DOI，核 PVIT 的两路冻结和消融不可单归因、QD 的终点先选与判分非独立、Falcon 的等通信预算网络宽度；本对话据此修正含义并核对 Ch23、Ch26、Ch72，不因此追加书稿。独立对点复取 551 条登记、两个偏移聚合切片、种子目录范围与排除样本，参见[实际来源与排除核对](../_sources/daily-20230829/DISCOVERY.md#独立来源与排除核对)。旧候选时间均保留，终态保留项不以本次签收变成正面证据。

局部独立复核（主线程，非作者）：核过 9 项关键证据与落点；明确 Enterprise 只按作者公开配置，OmniQuant 校准并非相同量化计算，A2Q 使用输入范围约束中间部分和，Eventful 的等式不保门控精确，Laplace-LoRA 对角近似不单调，微调后 probe 的双向转移不对称，Causal Parrots 的机制是未验证猜想。Nougat 核早期实现与论文 §5.4 的不同角色，Do-Not-Answer 限防护测量和单侧分母反证。还发现第三方摘要日期与 arXiv 登记批次错开，已更正来源记录；候选既有日期不变。后续具名线索和 Books 独立判断未全部完成，不签整日。

本轮非作者增量回执（主线程）：四条续核候选均回到 v1。SimCAS §3/Eq.5 与 GovReport Table 4 区分跨块概要和下游 selector 的消融；跨块不是全局 token 对齐。知识单元 PDF Eq.11 按相关与无关事实的概率变动取比，不是成功率；Table 2 的逐语干预在英语反而更好。KD-CoT Table 2 的直接检索在 WebQSP Hit@1 更好，Fig.5 同时有两方向变化，不能给外证 verifier 真值权限。段落翻译评估的 Fig.5 只说明在合成对齐人口内，直接评分与均值近，不能证真实段落。四项均保留历史局部实验或权衡，不把这些结果迁成 Books 通用设计。代表排除复核按可采用主张：EntropyRank 已找到 workshop PDF，§3 核心条件熵与 Table 1 的三个数据集、分数均与 v1 重合，关闭重列；意图增广在 ACL workshop 同作者稿已有同任务与增广策略；对安全线索只核评价分母及有限基座的防御性范围，不采具体操作。尚不代替来源覆盖及 A2Q 书稿判断。

独立 Books 写后（Avicenna，非书稿作者）：对照 A2Q v1 §3–4 与实际 Ch49，4-bit 部分和反例、L1 的任意前缀充分条件、与 A2Q+ 的零和及向零舍入的不同层次均正确。实际偏置、偏移和初值由邻段限定，不给 GPU kernel 性能主张。通过，无需修改。
