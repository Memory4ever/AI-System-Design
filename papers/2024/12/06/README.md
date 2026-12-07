# Daily Research — 2024-12-06

**规范：** V3
**窗口：** 2024-12-05 ～ 2024-12-05
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T21:18:43+08:00

## 1. 结论

本窗最值得长期保留的是一个计算边界：对论文构造的顺序函数复合，固定层数、有限精度且一次输出的 causal decoder 存在位容量下界；增加一层与把中间索引逐步写回上下文是两种不同替代。这补入了 Ch8，不能外推为自然任务必须用 CoT。

其余证据分别改变几个局部设计选择：LeanKV 用不等精度和逐头淘汰换驻留容量，ClusterKV 用主机历史和语义簇换按步读取，PrefixKV 分配的是逐层保留量，三个收益不可相加；PaliGemma 2 表明语言塔容量与图像分辨率不是同一预算；o1 的新卡记录指定模型的评估和部署阈值，商业 Pro mode 的 4/4 指标则测重复成功，两者不互为证明。入选并审阅 23 个家族，其中 2 项是需处理的版本事件；整合 1 项，其余为已有覆盖或仅报告。外部保留见 §5。[原始发现记录](../_sources/daily-20241206/DISCOVERY.md)

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/)及 [RSS](https://openai.com/news/rss.xml)：12-04 23:30Z Future、12-05 10:00Z o1 Card、10:30Z Pro；均北京 12-05，分别处理合作、卡与使用档。 | 已检查 | 不用发布档推断未公开的计算预算或模型实现。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)、[12-04 News 回放](https://web.archive.org/web/20241204032124id_/https://www.anthropic.com/news)和[12-11 News 回放](https://web.archive.org/web/20241211222232id_/https://www.anthropic.com/news)夹住本窗；两份的最新条目都是 12-03 19:40Z 的 Trainium2/蒸馏公告（北京 12-04），后续 [Clio 原文](https://www.anthropic.com/news/clio)在窗外。 | 已检查 | 只约束可核研究发布切片；无当日模型、Agent 和可靠性具名稿。 |
| SRC-GOOGLE-AI | [DeepMind 研究](https://deepmind.google/research/)、[Research 年档](https://research.google/blog/2024/)在 12-04→12-06 跨窗；12-05 [NeurIPS 导览](https://deepmind.google/blog/google-deepmind-at-neurips-2024/)不当技术首发，[PaliGemma 2 原刊](https://developers.googleblog.com/en/introducing-paligemma-2-powerful-vision-language-models-simple-fine-tuning/)及 arXiv #368 入选。 | 已检查 | 发布、权重上传和论文证据分开；无必要的全站范围外附件。 |
| SRC-META-AI | [FAIR Research](https://ai.meta.com/research/)、[官方检索页 11](https://ai.meta.com/global_search/?page=11)定位 12-12→11-20，再定点查 [12-05 sEMG 发布](https://ai.meta.com/blog/open-sourcing-surface-electromyography-datasets-neurips-2024/)及当窗由 FAIR 署名的 [NWM v1](https://arxiv.org/html/2412.03572v1)。 | 已检查 | sEMG 是信号到手态/字符的专项基准；NWM 按同一 arXiv 家族计。 |
| SRC-QWEN | [官方 RSS](https://qwenlm.github.io/blog/index.xml) +0800，11-28 QwQ Preview→12-25 QVQ；另按当窗 arXiv 补查 [Tongyi 等的 The Matrix](https://arxiv.org/html/2412.03568v1)。 | 已检查 | 不把独立合著论文写成 Qwen 站新模型公告或重复计数。 |
| SRC-DEEPSEEK | [Research](https://www.deepseek.com/)、[11-20 R1-Lite](https://api-docs.deepseek.com/news/news1120/)→[12-10 V2.5-1210](https://api-docs.deepseek.com/news/news1210/)及[官方 GitHub](https://github.com/deepseek-ai)查架构、训练与推理。 | 已检查 | 可恢复的相关发布切片无本日候选。 |
| SRC-MOONSHOT | [Kimi 日志](https://platform.kimi.com/blog/posts/changelog)存档中 12-02→2025-01-13；[MoonshotAI](https://github.com/MoonshotAI)按 12-04～06 组织建仓检索无命中。 | 已检查 | 建仓检索不等同 release 全量史，窗口内无另一本日具名材料。 |
| SRC-TENCENT-HUNYUAN | 维持用户暂停；未检查整源、不可分材料或替代入口。 | 受阻 | 仅用户授权恢复后定点重开。 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)、[技术公告](https://www.zhipuai.cn/en/news?tab=2)所见 11-28→12-30 近窗原件，并查[官方发行日志](https://docs.z.ai/release-notes/new-released)和组织同期建仓。 | 受阻 | 未恢复当日完整旧研究目录，不计零命中。 |
| SRC-BYTEDANCE-SEED | [英文论文目录 API](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&count=20&page_token=0&order_desc=true)页 0 北京 12-08→12-03；同接口博客类型 2 页 0/20；当窗 arXiv 另见 ByteDance 署名 [TokenFlow](https://arxiv.org/html/2412.03069v1)。 | 已检查 | 目录无窗内条目不能否定独立作者稿；不以机构名重复计数。 |
| SRC-BAIDU-ERNIE | [ERNIE 技术博客](https://ernie.baidu.com/blog/zh/)与[千帆技术日志](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj)的 2024 年 12 月标题下 12-05 四条。 | 已检查 | Function Call 数据支持、DPO 型号/API、SDK 与计费范围变更不含新机制或对照。 |
| SRC-XIAOMI-MIMO | [MiMo](https://mimo.xiaomi.com/)及[小米同期披露](https://ir.mi.com/static-files/ad8fe815-6b9f-4ee5-bd3c-5a83c1c76f9a#page=3)：首个 MiMo 开放模型是 2025-04。 | 不适用 | 仅限 MiMo 来源，不推断同期小米其他研发。 |
| SRC-MINIMAX | [英文](https://www.minimax.io/blog)、[中文](https://www.minimaxi.com/blog)、[Agent Tech](https://agent.minimax.io/docs/techblog)按 2024-12-05 模型、多模态、Agent 定点，官方组织建仓查询补查。 | 受阻 | 现页未覆盖该日，缺 2024 官方历史目录。 |
| SRC-ARXIV | [12-05 完整 CS 公告](https://web.archive.org/web/20241205035402id_/https://arxiv.org/list/cs/new)宽表总计 710（New 381、Cross 52、Replacement 277）；按注册表 12 类主题收窄，单页停止于 #710。 | 已检查 | 宽表总数不是候选数；公开日与提交日分开。 |
| 表外：[ACL Anthology](https://aclanthology.org/2024.conll-babylm.29/) | 当窗 arXiv #260 触发定点查 AntLM 正式版的同核心原稿，出版月 2024-11；仅为首公开去重。 | 已检查 | 未扫整个会议/年份，也不据出版月补造哪一日。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [OpenAI o1 System Card](https://openai.com/index/openai-o1-system-card/) | 2024-12-05 | 新 checkpoint 的评估和部署门槛；同族 Pro mode 另用四次全对衡量重复成功；2 + 2 + 2 = 6 | 深入完成 | 仅报告：有版本范围的评估和产品事件，不披露内部推理算法 |
| [PaliGemma 2](https://arxiv.org/html/2412.03555v1) | 2024-12-05 | 固定视觉塔看语言容量与输入分辨率怎样影响下游迁移；2 + 2 + 2 = 6 | 标准完成 | 仅报告：家族与累积训练配方限定，非新融合机制 |
| [Theoretical limitations of multi-layer Transformer](https://arxiv.org/html/2412.02975v1) | 2024-12-05 | 函数串联任务给出一次 causal forward 的深度–位容量下界；3 + 1 + 3 = 7 | 深入完成 | 整合：`WORLDVIEW-LLM-INTELLIGENCE` [Ch8 工作状态](../../../../books/part-01-worldview/08-why-llms-show-intelligence.md#context-与-working-memory-决定可计算的层级深度) |
| [PCPP](https://arxiv.org/html/2412.02962v1) | 2024-12-05 | 用邻块过期 activation 代替全局交换，让扩散 U-Net 的通信与注意力条件变稀疏；2 + 2 + 2 = 6 | 标准完成 | 仅报告：单图多卡的特定可比点，不等吞吐改进 |
| [TokenFlow](https://arxiv.org/html/2412.03069v1) | 2024-12-05 | 两份字典用联合索引对齐语义和像素两种读口；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限双消费者证据，不授无损语义与重建 |
| [LeanKV](https://arxiv.org/html/2412.03131v1) | 2024-12-05 | 合并非对称 K/V 位宽、逐头淘汰和等字节异构页；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`INFER-KV-CACHE` [Ch45 可变预算与混合页](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#live-page-可以保留地址身份同时改变物理精度) |
| [ClusterKV](https://arxiv.org/html/2412.03213v1) | 2024-12-05 | 以 Key 簇替代文本位置页作为召回单位，并读回原始 K/V；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`INFER-KV-CACHE` [Ch45 聚类与 Prefill 索引](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#将-query-检索成本提前支付到-prefill) |
| [DiffusionVLA](https://arxiv.org/html/2412.03293v1) | 2024-12-05 | AR 意图表示经 FiLM 进入 diffusion 动作解码，不把动作压成回答 token；2 + 2 + 2 = 6 | 标准完成 | 仅报告：特定本体的分工与消融，不认证自然语言解释或安全 |
| [The Matrix](https://arxiv.org/html/2412.03568v1) | 2024-12-05 | 窗口去噪与蒸馏组成用户输入驱动的有限视频流；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-WORLD-MODELS` [Ch25 可控画面与执行环境](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md#可控视频世界与可执行环境模型必须保持边界) |
| [Navigation World Models](https://arxiv.org/html/2412.03572v1) | 2024-12-05 | 动作条件预测可以独立搜索，或只重排现成 policy 候选；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-WORLD-MODELS` [Ch25 Imagined rollout](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md#imagined-rollout) |
| [Minimization of Boolean Complexity in In-Context Concept Learning](https://arxiv.org/html/2412.02823v1) | 2024-12-05 | 在同类属性与标签上用最短 Boolean 规则匹配 ICL 难度；2 + 1 + 2 = 5 | 标准完成 | 仅报告：合成概念归纳，非真实提示复杂度定律 |
| [RARE](https://arxiv.org/html/2412.02830v1) | 2024-12-05 | 把根问题查找和子问题复查变为树的不同动作，同时让 scorer 消费检索证据；2 + 2 + 2 = 6 | 标准完成 | 仅报告：知识密集任务上的有限搜索对照 |
| [Measuring Bias of Web-filtered Text Datasets and Bias Propagation Through Training](https://arxiv.org/html/2412.02857v1) | 2024-12-05 | 训练语料的来源指纹在重写和从属模型生成中仍可分类；2 + 2 + 2 = 6 | 标准完成 | 仅报告：来源分布诊断，不把指纹当社会偏见、泄漏或成员资格证明 |
| [TDD-Bench Verified](https://arxiv.org/html/2412.02883v1) | 2024-12-05 | 普通软件质量评估同时量失败→通过与改动行覆盖；2 + 2 + 2 = 6 | 标准完成 | 仅报告：特定公开问题集的执行协议，非全面验收 |
| [U-MATH](https://arxiv.org/html/2412.03205v1) | 2024-12-05 | 自由形式数学解题分数与 judge 自身错判用两个集合度量；2 + 1 + 2 = 5 | 标准完成 | 仅报告：困难文字子集不校准整个测试集或图片题 |
| [AIM](https://arxiv.org/html/2412.03248v1) | 2024-12-05 | LLM 之前合并、进入后逐层剪视觉 token，允许重新分配采帧预算；2 + 1 + 2 = 5 | 标准完成 | 仅报告：预填速度和离线任务分数，不外推在线 SLO |
| [PrefixKV](https://arxiv.org/html/2412.03409v1) | 2024-12-05 | 同一总预算下，让层间不同的累积优先级决定保留量；2 + 2 + 2 = 6 | 标准完成 | 仅报告：LVLM 特定逐层统计，非跨请求复用 |
| [CleanDIFT](https://arxiv.org/html/2412.03439v1) | 2024-12-05 | 将加噪扩散教师的特征蒸馏给读取干净图的学生；2 + 1 + 2 = 5 | 标准完成 | 仅报告：改的是特征提取，不是去噪生成运行时 |
| [Training-Free Mitigation of Language Reasoning Degradation After Multimodal Instruction Tuning](https://arxiv.org/html/2412.03467v1) | 2024-12-05 | 揭示语言退化依赖基座和题型，并用同系权重融合局部折中；2 + 2 + 2 = 6 | 标准完成 | 仅报告：LLaVA 实验不能推出通用多模态训练规律 |
| [Perception Tokens Enhance Visual Reasoning](https://arxiv.org/html/2412.03548v1) | 2024-12-05 | 深度和检测框用非语言中间 token 供同一生成器续写；2 + 2 + 2 = 6 | 标准完成 | 仅报告：支持任务读口，不证明感知过程真实或因果充分 |
| [RedStone](https://arxiv.org/html/2412.03398v1) | 2024-12-05 | Common Crawl 恢复专域数据，并在小模型给出 Web 与 Web+Code 对照；2 + 1 + 2 = 5 | 标准完成 | 仅报告：数据配方对照，不隔离各过滤步骤或样本量 |
| [Stratified Prediction-Powered Inference v2](https://arxiv.org/html/2406.04291v2) | 2024-12-05 | 重要修订：Chatbot Arena 识别置信度失校准时分配过激；不重复评分 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) 区分预测残差校正与采样分配质量 |
| [Scaling Image Tokenizers with Grouped Spherical Quantization v2](https://arxiv.org/html/2412.02632v2) | 2024-12-05 | 重要修订（纠错）：Table 13 单一 rFID 单元格更新；不重复评分 | 深入完成 | 仅报告：更正值不改变已采用的组数趋势 |

## 4. 证据与知识整合

### [OpenAI o1 System Card](https://openai.com/index/openai-o1-system-card/)

12-05 [原版卡](https://cdn.openai.com/o1-system-card-20241205.pdf)的比较对象是当时的 o1、o1-preview、o1-mini 和 GPT-4o 等指定版本；网页的生产 checkpoint 说明和后来更新不能混写。卡的 Hallucination Table 3 里，o1 与 o1-preview 在 SimpleQA 的幻觉率同为 0.44，准确率为 0.47 与 0.42；PersonQA 的准确率同为 0.55、幻觉率不同，说明不能靠一项读数概括可靠性。Preparedness Framework 的书面部署条件针对缓解后风险评级不高于 Medium，不从厂商门槛推出别家模型、安全认证或全部未测负载结论。此处只采评估和部署责任，不采攻击、规避或危险能力方法。

同日 [Pro 公告](https://openai.com/index/introducing-chatgpt-pro/)另有 product/access 事件：o1 pro mode 用更多计算；AIME 2024、Codeforces、GPQA Diamond 被单列，4/4 要求四次都对（Codeforces 说明另按四样本中最差提交比较），不同于单次正确率，更不是 pass@4。作者提示作答更慢；硬件、精度、实际每题计算、tokens、并发和服务时延分位数 Not Disclosed。订阅与模型评估都不证明一种新的训练/搜索实现；9 月 o1-preview 已有的训练叙述不作为本窗首创。

### [PaliGemma 2](https://arxiv.org/html/2412.03555v1)

§3 复用 PaliGemma 的 SigLIP-So400m→线性投影→Gemma 语言塔，而非发现新对齐接口。把已有 encoder 接 Gemma 2 的 2B/9B/27B 文本塔，形成约 3B/10B/28B 总模型；224 基础联合训练后，448/896 延训同时提高受益任务权重与输出序列长度，故不是独立分辨率干预。§4.1 的 30 多项广覆盖迁移比较是 224/448 两档、三模型规模，且逐任务扫学习率；低分辨率 OCR 的信息瓶颈与任务/数据依赖均要保留，不能把 896 当作所有基准都测过。模型公开、权重授权与论文方法分别由[官方发布档](https://gemma.ai/models/releases/)、[Google 权重登记](https://huggingface.co/api/models/google/paligemma2-3b-pt-224)与当窗 arXiv v1 支持，当前宽泛的 mix 变体不是原日新增。

### [Theoretical limitations of multi-layer Transformer](https://arxiv.org/html/2412.02975v1)

exact v1 [§1.1](https://arxiv.org/html/2412.02975v1#S1.SS1) 的 Theorem 1.1 与 Corollaries 1.2–1.4、[§2](https://arxiv.org/html/2412.02975v1#S2) 和 [§3.1](https://arxiv.org/html/2412.02975v1#S3.SS1)使用有限精度 softmax causal Attention：每个读表结果决定下一步查哪一位置，跨分组信息须在层与有限位宽内传播。固定 \(L\) 时，若 \(Hdp\le n^{2^{-4L}}\)，\(L\) 层 decoder 无法对所有该构造输入正确算出 \(L\) 步复合；同任务 \(L+1\) 层或单层再写中间 token 可用 polylog 参数。界是头数、头维与位精度的乘积，不是所有参数的通用复杂度公式；encoder 分离来自可见性不同。这里是表达性理论、没有 GPU benchmark，不认证 SGD、现实语言任务、无限精度或免费增步。

Ch8 旧文已有状态回写与一般构造，但缺同一特定任务对一次计算、深度和位容量的可对照下界。已在 [Context 与 Working Memory](../../../../books/part-01-worldview/08-why-llms-show-intelligence.md#context-与-working-memory-决定可计算的层级深度) 内的 17+25 示例后补一段。由日报作者独立于 Books 写者读盘 POST，核对 exact v1、完整新增及直接两侧，未扩成自然 CoT 的普遍保证。

### [PCPP](https://arxiv.org/html/2412.02962v1)

§3–6 与 Table 2：DistriFusion 用上一去噪步全局 patch activation 掩盖通信等待；PCPP 仍异步，但每块只用自身当步激活和相邻块上一去噪步的部分激活，把 collective 变成邻接点对点并缩小 self-attention 读域。SDXL U-Net 的 50 步 DDIM、COCO 1K 验证 prompts、两机各四张 A100 40GB（3840² 的单卡基线用 A100 80GB）下，高分辨率更受益，画质指标一般不如 DistriFusion。单图同时占多卡，不能把加速倍率解读成并发吞吐或各 DiT 可得同样结果。

### [TokenFlow](https://arxiv.org/html/2412.03069v1)

§3.2、§4.2–4.5、App C：语义与像素 encoder 给两个向量，用加权联合距离选同一 ID，分别读两张字典；共享的是 patch 索引，不是向量或损失。单语义字典/共享映射/多尺度/CLIP 初始化的逐步对照中，纯语义 decoder 的 rFID 较差；大词表虽继续改善部分重建和理解，分类条件生成超过 32,768 后有退步。384² 上离散理解仍比连续教师弱；重建分数、文本图像生成和不同基座的理解基准不等价。报告保留具体取舍，不把它泛化成唯一共用码。

### [LeanKV](https://arxiv.org/html/2412.03131v1)

§3–6、§7.1–7.4：prefill/生成分别按请求和 head 以注意力重要性分高、低、删除，K/V 可用不同位宽；等字节页在分配时按格式装不同 token 数，页表两端组织并由 GPU free list 协调。相比单独量化或淘汰，低精度保留减少一部分永久删除，仍有 score 误判、scale/位置 metadata、换页和反量化成本。作者在 Llama/Mistral/Mixtral 的基准及 L40 上对比 vLLM/H2O，但质量阈值与吞吐 operating point 不可拆开。Ch45 已分开支持可变 head 预算和混合 page format/额外 kernel 责任，不复写这个有限实现对照。

### [ClusterKV](https://arxiv.org/html/2412.03213v1)

§III–V 与 Fig. 12–13：prefill 聚类每层 key，decode 用 query 对 centroid 排名；保 sink、近端、必要层，命中簇读取原 K/V，未驻留簇从 CPU 取回。语义是向量方向近似，不等证据真值；仍需主机完整历史、聚类/索引、搬运和注意力。单 Ada 6000 上，GLM4-9B-Chat 的 LongBench/PG19 是质量实验；full KV 的长序列对比与 Llama-3.1-8B、1K 活跃 token 下和 Quest 延迟接近，是不同效率切片；并发、SLO 及各对照统一精度 Not Disclosed，不能拼成同负载的吞吐提升。Ch45 已区分 key 簇与 query 簇、原向量与 centroid、主机历史与 GPU 工作集，不新增。

### [DiffusionVLA](https://arxiv.org/html/2412.03293v1)

§3.1、§4.1–4.4、§8.2：AR 输出的最终嵌入经 FiLM 调制动作 denoiser，预测语言与生成连续关节动作分责。DROID 预训、Franka/AgileX 实机微调与扩散/离散动作基线构成局部对照；部分基线使用更大 OXE 人口，视觉变化下所有方法都会降，量化也有反退。A6000 的单个策略推理频率不是整机反馈控制期限，合理动作也不证明生成的解释有真实因果资格。不从作者对当前设置的 chunk 观察否定一般 action chunk。

### [The Matrix](https://arxiv.org/html/2412.03568v1)

§3.1、§4、Table 2：交互输入经条件模块进入视频 DiT，滑窗让新帧进入、较老帧出窗；后续 SCM 把采样蒸馏成四步。车辆、行走与机器人数据切片的 LPIPS/PSNR 可检查作者所设条件的画面响应；720p 有限演示与蒸馏后速度/画质取舍不是稳定延迟合同。标题的 Infinite-Horizon 是可继续调用的生成接口，不是全局持久地图、无漂移重访或真实动力学证明；FPS 非闭环执行期限。Ch25 已把可控视频和可执行环境模型分开。

### [Navigation World Models](https://arxiv.org/html/2412.03572v1)

§3.3、§4.4–4.5、Table 3、§5：动作条件 CDiT 从观测 rollout，目标图的 LPIPS 用于 CEM 搜索或 NoMaD 候选重排。前者选择短动作序列，后者有固定候选数和成本，并不改变 base policy；评价报告已知环境的轨迹误差及约束切片。在未知环境，加入无动作视频只提供时间位移监督，较长 rollout 会漂向训练场景且动态行人难模拟；生成相似不等到达证明。Ch25 已承载 imagined rollout、视觉目标与真实校正的职责，NWM 留作有限候选排序实证。

### [Minimization of Boolean Complexity in In-Context Concept Learning](https://arxiv.org/html/2412.02823v1)

§3–4、Table 2 和 App A.1：在可枚举属性上，以产生同一标注的最短表达式算复杂度，而不是数解释文字。Qwen2 与 Gemma 2 的 instruct 版本对同式样合成少样例题，复杂度升高时平均准确率下降；Qwen2-72B 的相关在 0.05 阈值未显著。有限规则语法、单模板和少量模型不能把相关变成采样复杂度定理或普遍模型简单性偏好。

### [RARE](https://arxiv.org/html/2412.02830v1)

§3.2–3.3、§4.2–4.3、App A.2：原 rStar 动作上增加根问题检索和单独子问题改答，另按声明查证据为候选轨迹评分；检索可改变搜索状态，不只是给终答贴引文。常识任务与受测组件消融有局部收益，但新动作也增候选、调用和外部语料；没有同总成本的全面消融。仅采用搜索接口和成本分账，不采用领域建议或相关研究场景的适用性。

### [Measuring Bias of Web-filtered Text Datasets and Bias Propagation Through Training](https://arxiv.org/html/2412.02857v1)

§4.3–4.4、§5、§7：同源 Common Crawl 的不同过滤集在按段分类中可分，部分线索在改写后仍在；对仅预训的 Falcon-7B、DCLM-7B、FineWeb-Edu 模型，以来自相应首 token 分布的短引子采样，原语料分类器还可区分生成分布。限数据集、采样长度和原训练模型；架构、数据量、温度和重写形式没有整齐配平。这里的 bias 是可辨别的来源分布，不等属性歧视、个体条目出现或可精确倒推所有混合比例。

### [TDD-Bench Verified](https://arxiv.org/html/2412.02883v1)

§II.B–D、§V.A/D、§VII：449 个普通历史软件问题的测试评价区分针对行为的前后版本 fail-to-pass 与所改行覆盖，二者相乘，不用语法有效或只通过新版代替测试相关性。作者分析里人写参考也未覆盖所有改动；覆盖不是行为规范充分性，样本经筛选且是 Python 仓库人口。只采项目 QA 的度量分解，不采漏洞再现、测试负载或任何攻击用途。

### [U-MATH](https://arxiv.org/html/2412.03205v1)

§3.3、§4.1–4.3：同题有多种合法表达，主榜用 GPT-4o-2024-08-06 judge；独立的 μ-MATH 选 271 道有意偏难的文字题、每题多解，用人工和形式等价核验给 judge 标签。最佳 meta-F1 为 80.7%，正例更难正确接受；这个集合不代表主榜总体，也不含图题，不能用它校正图片分数或把两榜的差直接归于求解器。

### [AIM](https://arxiv.org/html/2412.03248v1)

§3.2–3.4、§4.1/4.3：相似视觉 token 先在帧内 merge，再在 LLM 若干层按文本/视觉传播的重要性逐步剪。过早删除较差，后层可以更激进；LLaVA-OV-7B 在近似 FLOPs 下可把所采帧数从 32 提高到 192，改变的是采样预算，不能把收益只归给某一次剪枝。单报告基准的 prefill time 和 FLOPs，不认证 decode KV、输入前处理或服务器端到端时延。

### [PrefixKV](https://arxiv.org/html/2412.03409v1)

§3.2–3.3、§4.1–4.3：把每层排序后的 K/V 保留段叫 prefix，离线从样本拟合累计优先级并二分共享阈值，在全局压缩目标下得到每层不同的份额。LLaVA-1.5-7B/13B 的描述与 MM-Vet 对照里，相同预算下部分配置保留质量更好；ROUGE 的参照是全缓存模型生成而非独立真值。校准人口、不同任务、metadata 与实际释放字节仍待验证；算法不复用跨请求 prefix。

### [CleanDIFT](https://arxiv.org/html/2412.03439v1)

§3.2、§4.2/4.6：冻结加噪、不同时步的教师，以投影头对齐学生在干净图上的内部表示，推理只提取一次，不对多噪声重复前向后平均。SPair71k 的局部对应和下游少数探索验证了特征读出差异，但不是无损保留所有时步特征，fine-tune/投影训练仍有成本。该模型的读出协议不提升原扩散模型生成速度。

### [Training-Free Mitigation of Language Reasoning Degradation After Multimodal Instruction Tuning](https://arxiv.org/html/2412.03467v1)

§3.1–3.2 与 App B/C：同系 Vicuna、Mistral 与各自 LLaVA 指令版在八个文字任务中比较，数学与常识变化方向不一、基座间也不同；原语言权重与同源视觉化模型权重融合对 Mistral 给出折中。无需新训练不等不需选融合强度、视觉模块/任务回归；不能说视觉调优必然造成跨基座语言遗忘或换任意模型可安全融合。

### [Perception Tokens Enhance Visual Reasoning](https://arxiv.org/html/2412.03548v1)

§3.2–3.4、§4.4–4.7、§6.2：将深度图离散码、检测框坐标作为可生成的中间结果，再作相对深度和计数判断，监督从原子读出到多步。对照了纯直答微调、外部工具以及用普通数字替代专用位置 token；局部计数/深度得分改善不能说明生成的每份视觉测量正确，也不能只归因表示而不计额外监督与序列。独立测量和真实场景仍是验收条件。

### [RedStone](https://arxiv.org/html/2412.03398v1)

§2、§3.1/3.4–3.6 和 Tables 10–13：从 Common Crawl 索引定位域数据并重取内容；有普通 Web 与加入代码数据的对照，还有 Math 的 perplexity 及独立 QA 微调，但这些不是同一 benchmark 或训练阶段。Web+Code 的 HumanEval/MBPP 在受测设置优于单 Web，不隔离增加的样本规模/预算与每个抽取步骤，不说任何 Common Crawl 提取都够。论文的开放意图与 [代码入口](https://github.com/microsoft/redstone)是不同事件，未把当前可访问版本的所有数据当作本日发布或已复现。

### [Stratified Prediction-Powered Inference v2](https://arxiv.org/html/2406.04291v2)

当窗 #525，[旧 v1](https://arxiv.org/html/2406.04291v1)已有配对人工残差与分层估计。v2 新 [App C/Fig. 3](https://arxiv.org/html/2406.04291v2#A3)以 Arena 人类偏好对照 Gemini Ultra 的 10 次自动判断，对指定两模型询问胜负；较小人工预算下分层有益，但 n 较大时未校准置信度使启发式分配过激。§4.3 的正分配和渐近覆盖，与任意选择都改善有限样本精度是两件事；自动评判不等人工真值。Ch66 已把预测修正、标注分配方差代理和实际置信区间分账，保留为报告里的真实反例。

### [Scaling Image Tokenizers with Grouped Spherical Quantization v2](https://arxiv.org/html/2412.02632v2)

当窗 #677 的 Table 13：F16-D16、256k、1×16 的 rFID 从 v1 的 1.42 更正为 v2 的 1.63，其余该行指标未改。2×8/4×4 的较优趋势不改。[首公开日报](../05/README.md)采用的是分组下的码费和容量关系，未引用旧单元格。这里只记录精确纠错，不倒移 v1，不重复家族评分，不改 Ch23。

## 5. 缺口与下一步

以下为本窗终态保留项，不用于正面证据、Books 或无遗漏断言；只在取得对应原件或获恢复授权时定点重开。

- 智谱 [Research](https://www.zhipuai.cn/zh/research)及 [MiniMax Blog](https://www.minimax.io/blog) 的当日 R&D 首页/定日目录未能恢复；当前目录、官方域名定点和建仓记录不足以证明不存在当日发布。可接受替代是含精确时间和原件标识的官方目录快照、带同核心正文的作者公告或原版 release；按各自来源行定点重开，不用传闻冲减缺口。
- 腾讯混元、不可分材料及用户指定的 OpenReview 条目保持暂停；没有查询其替代入口。只有用户恢复授权才按本窗定点检查。无实际按需触发需要打开该平台；不把会议导览当会议稿批次、不扫平行周源。

## 6. 复核

复核者：主协调复核（非本日报作者）；Ch8 写后为本日报独立作者（非书段写入者）。

结论：通过

核对当窗官方 CS 归档三段停止点和 22 个 arXiv 事件的 New/Replacement 位置，复查全部 23 家族的精确版本、证据边界及处置（19 项标准、4 项有明确理由的深入）。检查 o1 卡与 Pro 指标的不同口径、PaliGemma 的分辨率与容量混杂、三种 KV 机制分账、StratPPI 和 GSQ 的实际修订增量；分层复查已知早稿、综述、轴承等范围外条目及只改引用/署名的替换，不把 710 个宽榜位置当候选。Ch8 实际写入已回读 exact v1 的有限精度假设、邻段和不外推边界；机器 V3、相对链接与空白检查通过。
