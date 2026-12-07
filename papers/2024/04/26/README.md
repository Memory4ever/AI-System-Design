# Daily Research — 2024-04-26

**规范：** V3
**窗口：** 2024-04-25 ～ 2024-04-25
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T12:35:14+08:00

## 1. 结论

长材料的缓存不必总是原模型的逐层 KV。XC-Cache 用独立编码得到材料的末层状态，再由新增读口接入冻结的解码器；它换了条件输入合同，不是对原提示缓存的无损压缩。这个取舍已补入 Ch45。另两条结论值得分开读：BASS 在不齐的序列长度下重新选择 attention 执行粒度，不改变每条序列的接受规则；Gated SAE 把“哪些方向要开”和“打开后幅度多大”拆开，不能由更好的重构直接认证可解释性。

本窗处理 31 个唯一材料家族（30 首发、1 实质修订），完成 10 项深入、21 项标准审阅；1 项 Books 整合、3 项已有覆盖、27 项仅报告。作者自测没有独立复现；有界来源缺口与复核状态在 §5–6。原始宽板 616 行只是发现/查漏库存。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 RSS](https://openai.com/news/rss.xml) 04-24 与 04-29 相邻段，查 [Research](https://openai.com/research/) 模型/系统当日原件 | 已检查 | RSS 04-24 的 [GPT-4 API GA](https://openai.com/index/gpt-4-api-general-availability/) 与 [Whisper APIs](https://openai.com/index/introducing-chatgpt-and-whisper-apis/) 页面日期均在 2023，不算本窗；04-25 无具名命中 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research) 与 [Alignment News](https://www.anthropic.com/news?subjects=alignment) 按 Claude/解释性和目标日定点；核 [Circuits Updates](https://www.anthropic.com/news/circuits-updates-april-2024) | 受阻 | 现行列表不是 04-25 目录快照；Circuits 官方为 04-26，不填回 |
| SRC-GOOGLE-AI | [Google Research 4 月博客](https://research.google/blog/2024/04/) 月段含 04-23；[DeepMind Publications p5](https://deepmind.google/research/publications/page/5/) 和 [Gated SAE 原页](https://deepmind.google/research/publications/88147/) | 已检查 | Gated SAE 04-25 与 arXiv 2404.16014 吸收为一族；未见可证第二个本窗独立正文 |
| SRC-META-AI | [Meta AI Blog 历史分页](https://ai.meta.com/blog/?page=8)、[FAIR](https://ai.meta.com/research/) 按 04-25 语言模型/系统定点，并核 [Llama 3 官方原公告](https://ai.meta.com/blog/meta-llama-3/) | 已检查 | Llama 3 04-18，不把本窗比较基线当日公告 |
| SRC-QWEN | [Qwen Blog](https://qwenlm.github.io/) + [110B 首发](https://qwenlm.github.io/blog/qwen1.5-110b/)，[base](https://huggingface.co/Qwen/Qwen1.5-110B/commits/main) 与 [Chat](https://huggingface.co/Qwen/Qwen1.5-110B-Chat/commits/main) 仓的可见上传日期 | 已检查 | 当日首发及 base payload 归一族；Chat 权重可见提交折为次日 BJT，未当作本窗 artifact |
| SRC-DEEPSEEK | [DeepSeek](https://www.deepseek.com/)、[DeepSeek-VL](https://github.com/deepseek-ai/DeepSeek-VL#2-release)、[DeepSeek-V2](https://github.com/deepseek-ai/DeepSeek-V2#2-news)、[官方 API 日志](https://api-docs.deepseek.com/updates/) 按 04-25 模型与推理定点 | 受阻 | VL/V2 锚只能支持邻月事件，缺目标日历史索引 |
| SRC-MOONSHOT | [Kimi Platform Blog](https://platform.kimi.com/blog) 现存早期档与 [MoonshotAI](https://github.com/MoonshotAI) 长上下文/Agent 定点 | 受阻 | 现存可证页未形成 04-25 公开目录 |
| SRC-TENCENT-HUNYUAN | 按授权维持暂停，未查询等效来源 | 受阻 | 本窗不恢复该来源，不作覆盖断言 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)、[GLM-4 项目](https://github.com/zai-org/GLM-4#project-updates)、[官方日志](https://docs.z.ai/release-notes/new-released) 按窗口/训练及上下文定点 | 受阻 | 没有可复查的 04-25 历史切片 |
| SRC-BYTEDANCE-SEED | [论文](https://seed.bytedance.com/en/public_papers) 与 [Research/Blog](https://seed.bytedance.com/en/research) 各查 offset 0、20、40；实到 47/52 论文、2/31 博客，按 BJT 筛日期 | 受阻 | 可得的 49 条无 04-25 命中；声明数与实得数不同，不证明全库没有该日期 |
| SRC-BAIDU-ERNIE | [官方技术博客](https://ernie.baidu.com/blog/zh/) 与 [PaddlePaddle/ERNIE](https://github.com/PaddlePaddle/ERNIE) 按训练/多模态/模型发布定点 | 受阻 | 当前博客与 repo 不代替 04-25 历史原目录 |
| SRC-XIAOMI-MIMO | [初代官方 repo](https://github.com/XiaomiMiMo/MiMo) 与 [原始报告 v1](https://arxiv.org/abs/2505.07608v1) | 不适用 | 2025 才公开；历史窗口尚无该来源 |
| SRC-MINIMAX | [英文博客](https://www.minimax.io/blog)、[中文博客](https://www.minimaxi.com/blog)、[Agent Tech Blog](https://agent.minimax.io/docs/techblog) 与 [abab6.5 具名原公告](https://www.minimax.io/news/abab65-series) | 受阻 | 04-17 的原公告不证明目标日历史覆盖 |
| SRC-ARXIV | [4 月 25 日官方 CS 公告镜像](https://web.archive.org/web/20240425235400id_/https://arxiv.org/list/cs/new) 覆盖 New/Cross/Replacements 三组尾；[主题、筛选与邻版](../_sources/daily-20240426/DISCOVERY.md) | 已检查 | 317/86/213 条为宽板，主题检索另有边界，不宣称学术全域召回 |
| 表外：[Apple Machine Learning Research](https://machinelearning.apple.com/research/visual-recognition-accuracy) | 只查 CatLIP 的作品页与作者链接；精确首版回 arXiv 原板 | 已检查 | 作者页只写 2024 年 4 月，不新增精确发布时间或一族 |

没有发生需要展开的按需触发；未扫每周来源，未使用 arXiv Catchup，暂停来源未恢复。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [XC-Cache](https://arxiv.org/html/2404.15420v1) | 2024-04-25 | 上下文长期存储从原生逐层 K/V 换为最后一层表示，解码器训练新读口；2 + 2 + 3 = 7 | 深入完成 | 整合：`INFER-KV-CACHE` [Ch45 Prefix Reuse](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#prefix-reuse) |
| [BASS](https://arxiv.org/html/2404.15778v1) | 2024-04-25 | 不同拒绝点使序列自然变长不一；只把 attention 的不规则部分与规则参数读分开执行；2 + 2 + 3 = 7 | 深入完成 | 仅报告：Ch48 一次验证内及跨请求批处理的实现边界，不额外写同 owner |
| [Gated Sparse Autoencoders](https://arxiv.org/html/2404.16014v1) | 2024-04-25 | 稀疏惩罚选择支撑，激活幅度另估；不能用正则强度替代表示校准；2 + 2 + 3 = 7 | 深入完成 | 仅报告：[Ch5 字典/读写接口](../../../../books/part-01-worldview/05-what-neural-networks-learn.md#从重构字典到读写接口) 已分开读出、重构与干预，历史训练构型不另立小节 |
| [Retrieval Heads](https://arxiv.org/html/2404.15574v1) | 2024-04-25 | 用目标复制识别 sparse retrieval heads，再以遮蔽对照核它们对读取的必要性；2 + 2 + 3 = 7 | 深入完成 | 已有覆盖：`INFER-KV-CACHE` [Ch45 Head-aware Cache](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#head-aware-cache-让保留策略服从时间责任) 已区分检索关键 head 与可压缩 head，及分类漂移和回退 |
| [CatLIP](https://arxiv.org/html/2404.15653v1) | 2024-04-25 | 从 web caption 对比配对改为 caption 派生类别学习，移走 text tower 和全局成对计算；2 + 2 + 3 = 7 | 深入完成 | 仅报告：Ch23 的对齐对象与下游读口不能变为同一合同；本文速度/识别对照不能支撑通用替代 |
| [SPARO](https://arxiv.org/html/2404.15721v1) | 2024-04-25 | 将双塔的单向量读出换成可分别读取的注意力槽，槽归一后把跨模态相似度拆成同槽比较；2 + 2 + 2 = 6 | 标准完成 | 仅报告：所测对比表征的一条读出设计，不证明各槽是可靠概念或应替换 Ch23 的通用下游接口 |
| [Dot by Dot](https://arxiv.org/html/2404.15758v1) | 2024-04-25 | 隔离中间 token 计算和人能读出的分解，构造可解但不可从字面审计的反例；3 + 1 + 3 = 7 | 深入完成 | 仅报告：Ch5/Ch8 可观察性与行为证据边界，合成压力测试不扩到部署模型 |
| [PRISM Alignment](https://arxiv.org/html/2404.16019v1) | 2024-04-25 | 将个人档案、开放对话、逐人评分和重采样绑定，测总体排序如何掩盖子人口损失；2 + 2 + 3 = 7 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 人口与行为维度](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#人口与行为维度改变时公平和偏好要重新定义) 已要求参照人口、样本与聚合协议，不改其规范 |
| [Realistic Knowledge Conflicts](https://arxiv.org/html/2404.16032v1) | 2024-04-25 | 从“模型本来就答对且文档造错”反转为“模型闭卷答错而真实证据给对事实”，再分读证失败；3 + 1 + 3 = 7 | 深入完成 | 已有覆盖：`AGENT-RAG` [Ch76 证据交付与消费](../../../../books/part-07-agent/76-rag.md#先拆开证据交付实际消费与评价人口) 已要求检索交付、正确读出和原有知识分账 |
| [BFN-Solver](https://arxiv.org/html/2404.15766v1) | 2024-04-25 | 在连续时间的分布参数状态上对接反向 SDE/DSM，表示不变也可替换离散求解器；2 + 2 + 3 = 7 | 深入完成 | 仅报告：Ch24 保“路径/目标/求解器”区分；这里是 BFN 的特定可推导等价，不和 NFDM 合写成任意交换 |
| [MalleTrain](https://arxiv.org/html/2404.15668v1) | 2024-04-25 | 在线估计伸缩收益再分配排程留下的可回收节点，不再要求用户先给扩展曲线；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch63 可回收资源与拓扑，不是 Kubernetes 调度兼容证明 |
| [Near-Optimal Wafer-Scale Reduce](https://arxiv.org/html/2404.15888v1) | 2024-04-25 | 以 PE 网格消息路径、拥塞/容量和输入尺寸共选 collective 而非一律 ring；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch36 的 collective 语义与物理算法边界；拓扑专用例 |
| [CORM](https://arxiv.org/html/2404.15949v1) | 2024-04-25 | 由近几步 query 的低注意力共识驱动丢弃，因而是弹性容量而不是硬上限；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch45 常驻、淘汰与恢复既有分工；相邻相似性是假设，不是容量授权 |
| [Wiki-LLaVA](https://arxiv.org/html/2404.15406v1) | 2024-04-25 | 把发现正确视觉实体与在其内部寻找支持段落分开验；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch76 检索级联及 candidate coverage 的实证分支 |
| [GLoD](https://arxiv.org/html/2404.15447v1) | 2024-04-25 | 全局和区域局部的 noise guidance 并非同一条件；重叠局部概念要显式覆盖 mask；2 + 1 + 2 = 5 | 标准完成 | 仅报告：Ch24 的局部条件分支，非新扩散路径 |
| [ID-Aligner](https://arxiv.org/html/2404.15449v1) | 2024-04-25 | 把同一图像的身份一致性与审美奖励分成可组合训练约束；2 + 1 + 2 = 5 | 标准完成 | 仅报告：Ch24 条件生成和偏好反馈的受限测量 |
| [ToM-LM](https://arxiv.org/html/2404.15515v1) | 2024-04-25 | 把自然语言到符号的翻译和外部模型检查切成两个可以定位失败的步骤；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch78 类型化调用；执行器真值不签自然语言到逻辑的等价 |
| [LogicBench](https://arxiv.org/html/2404.15522v1) | 2024-04-25 | 以单条推理规则切片暴露否定与评价问法造成的平均分盲区；2 + 1 + 2 = 5 | 标准完成 | 仅报告：Ch66 评价题型与可验证标签边界 |
| [Minimal Evidence Groups](https://arxiv.org/html/2404.15588v1) | 2024-04-25 | 证据组最小性与充分性不同于“每段都相关”，且可能有不止一个可用组；2 + 1 + 2 = 5 | 标准完成 | 仅报告：Ch76 用声明级支持，不采用领域科学结果 |
| [Return of EM](https://arxiv.org/html/2404.15650v1) | 2024-04-25 | QA 的 exact match 可扩为按实体类型生成等价形式，仍可核对而非黑箱 judge；2 + 1 + 2 = 5 | 标准完成 | 仅报告：Ch66 解释可核的 answer normalization，不自动扩大事实真值 |
| [KS-LLM](https://arxiv.org/html/2404.15660v1) | 2024-04-25 | 在证据文档交给生成器前用问句结构三元组筛相关句，而不是整个文档平铺；2 + 1 + 2 = 5 | 标准完成 | 仅报告：Ch76 可比评估要把生成证据与查得证据分开 |
| [ViViDex](https://arxiv.org/html/2404.15709v1) | 2024-04-25 | 把人视频中视觉可行轨迹当奖励，不直接当可执行真动作；再蒸馏模拟中成功的状态策略；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch26 的观察—控制边界；不是语言通用 VLA 或实机安全验收 |
| [Annotator-Centric Active Learning](https://arxiv.org/html/2404.15720v1) | 2024-04-25 | 选择样本与选择哪个人补标签分开，评价同时看低端逐人表现；2 + 1 + 2 = 5 | 标准完成 | 仅报告：Ch66 测量争议分布，不推断群体真值 |
| [Multimodal ICL ablative study](https://arxiv.org/html/2404.15736v1) | 2024-04-25 | 用换图/换文字与样例投票基线区分检索带来的标签优势和真实视觉利用；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch23/Ch66 视觉和文本的消费者证据分开 |
| [Language Arithmetic](https://arxiv.org/html/2404.15737v1) | 2024-04-25 | zero-shot 缺目标 adapter 时混合同源语言参数差分，不一定只选英语 proxy；2 + 1 + 2 = 5 | 标准完成 | 仅报告：Ch30 受限参数组合，不是通用跨语言 adapter 兼容 |
| [GeckOpt](https://arxiv.org/html/2404.15804v1) | 2024-04-25 | 按意图约束交给模型的工具 schema 池，不只优化目标模型内核；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch78 discovery/call 边界；工具筛选不当授权控制 |
| [From Complex to Simple](https://arxiv.org/html/2404.15846v1) | 2024-04-25 | 自动验证各约束得出逐次修补链，把失败中间版本用作偏好负样本；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch29/34 数据约束与 verifiable label 边界 |
| [Nyonic technical report](https://arxiv.org/html/2404.15702v1) | 2024-04-25 | 在线数据层使流、配比和训练执行分开，不必每次重新离线 tokenize 全库；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch27 的数据调度是受限实现；未验数据配比因果或重启等价 |
| [Storyboard20K video prior](https://arxiv.org/html/2404.15909v1) | 2024-04-25 | 把长视频布局的跨镜头对象 ID、框和人体点变成可采样中间状态，不必从像素直接扩展序列；2 + 1 + 2 = 5 | 标准完成 | 仅报告：Ch24 的生成中间载体，不是 Ch25 action-conditioned dynamics |
| [Qwen1.5-110B](https://qwenlm.github.io/blog/qwen1.5-110b/) | 2024-04-25 | 公开较大同系 base 资产与可比较的部署选择，不是假定新结构或同成本优势；1 + 2 + 2 = 5 | 标准完成 | 仅报告：Ch28/49 相同架构的容量档，短期版本事实不修改长期机制 |
| [Mamba ICL v2](https://arxiv.org/html/2402.03170v2) | 2024-04-25 | 重要修订：新增跨函数类与演示预算对照、同训练条件的分层 readout，拆开局部拟合和可迁移性；不重复评分 | 深入完成 | 仅报告：Ch22 的状态/精确位置读取边界；玩具任务不决定长输入架构选择 |

## 4. 证据与知识整合

每条链接指本次声明的版本或作者发布正文。未披露的部署精度、并发/SLO、尾延迟或多来源成本不补估（Not Disclosed）；离线评测中的真实部署 SLO 不适用。作者给的 benchmark 和硬件结果不代表本仓独立复验。

### [XC-Cache](https://arxiv.org/html/2404.15420v1)

§§2–3、4.3、5.1–5.2 / Fig. 1 / Tables 1–3、§8、附录 A/D。Llama 2 7B 主干冻结，独立编码材料；可以用冻结主干的最后层或小 Longformer，再训练插入的 cross-attention。不是复用原提示的逐层 KV；问题和答案继续使用自身的自回归 KV。Table 2 的 16-bit 是每个材料 token 静态容量假设，非实测服务 P99；三类 QA 下相对普通 ICL 改善，但 LoRA ICL 可保稍高 BERTScore，FiD 非同缓存协议。需另付编码、读口训练/投影/传输，相同原生输出、并发、SLO 未验；保原生 Prefill 回退。

### [BASS](https://arxiv.org/html/2404.15778v1)

§§3.1–3.2/Fig. 4/Alg. 1、4.1–4.3、4.6/Table 6、§7。不是跨请求候选树：每条线性序列独立接受。PAD 按最长长度补 K/V/P 并将 padding 概率归零；SPLIT 把 QK/PV GEMM 按序列发 kernel；softmax 两者按序列，投影与 FFN 仍规则批。长短差小的时候 PAD 在消融更优，SPLIT 省废乘却多 launch；大长度差是作者有条件推断。单 A100 40GB、修改 DeepSpeed、采用 INT8 线性层路径、OPT/XSum 固定 128 新 token 与 CodeGen/HumanEval 256 token 等对照，需要分首条/平均/末条完成；无多租户到达、排队尾延迟或跨硬件 SLO 证明。

### [Gated Sparse Autoencoders](https://arxiv.org/html/2404.16014v1)

v1 §§3.1–3.2/Eqs. 7–9、4.1–4.3、5.1–5.2 / Fig. 8、附录 B/H。[作者官方发布](https://deepmind.google/research/publications/88147/) 与原板一族。阈值支路选 active features，L1 作用 gate 的正预激活，幅度头不直接受该惩罚；辅助重构用冻结 decoder 副本给 gate 可导训练路径，多一次 decoder 计算。GELU-1L 和 Pythia-2.8B/Gemma-7B 的指定 MLP/attention/residual sites 以 L0 对比 loss recovered，含加宽普通 SAE、辅助梯度和权重绑定消融；手工可解释性只核有限特征，loss recovered、缩幅改善不等于单义特征、因果控制或任意规模成本优势。

### [Retrieval Heads](https://arxiv.org/html/2404.15574v1)

§§2–3、4.1–4.3/Figs. 7–9、§5。先在受控 needle 用 greedy 生成 token 与 head 的最大注意位置做复制计数，再在独立 needle 上遮蔽 top head 与随机 head，并查 ExtractQA/CoT。部分 head 随上下文激活，窗口扩展后同 head 的观察限作者模型。遮蔽伤害读取而不能独自证明充分性、所有 latent facts 或无损 KV 裁剪，不能从“head 稀少”直接拍缓存配额。

### [CatLIP](https://arxiv.org/html/2404.15653v1)

§§3.1–3.2/Figs. 2–4、4.1–4.3/Table 2、5.1–5.3、附录 A/B。[Apple 作者页](https://machinelearning.apple.com/research/visual-recognition-accuracy) 与原稿同族。词性取 noun 后映射 WordNet synset，多标签 BCE 训练 vision tower，省全局配对相似度/同步，也放弃开放文字编码读口。同 ViT-B/16 + DataComp-1.3B 组件比较，Table 2 的结果限于测试的识别任务；Fig. 1(c) 是同批设定下的预训练 GPU-hours 对照，不能将比值拆成网络同步的单一因果，也不认证图文检索。词库覆盖、样本曝光与下游 fine-tuning 要分别验。

### [SPARO](https://arxiv.org/html/2404.15721v1)

§3.2–3.3 / Eqs.1–2：每个槽以自己的可训练 query 从 token 序列读出，拼接前分别归一，使 CLIP 两塔间相似度成为对应槽相似度的均值，训练仍用整体对比目标。§4.1/表 1 在 Conceptual Captions／LAION 训练的 CLIP 上比较 CLS/EOS、全局均值与按槽读出，在相应识别与组合任务中观察改善；替换了最后块，§5.3 的部分对照也改变容量。§5.2 用固定编码器检验学到的槽遮罩及非训练任务反退。这个接口让下游能选择分组，不证明槽一一对应真实概念、可跨 checkpoint 对齐或任意指标提升；退化时保原池化与独立任务回归。

### [Dot by Dot](https://arxiv.org/html/2404.15758v1)

§§3.1–3.2、4.1–4.3/Figs. 2、4、6，§5/Table 1、§6。小 Transformer 在两类合成任务用 filler 承载中间计算；3SUM 用提供可并行 CoT 的混合监督，filler-only、序列适应型 CoT 对照不能复现同收益；2SUM Table 1 报五次初始化的最大值。只否定“更多正确回答一定来自字面可读推理”；不是实测通用 LLM 自发用 filler，也不能用可读 CoT 认证内部过程。

### [PRISM Alignment](https://arxiv.org/html/2404.16019v1)

§§3.1–3.3、4.1–4.3/Figs. 3–7、§5、附录 L/S/U/V。1500 位参与者、75 国、8011 场与 21 个模型的历史对话；调研的 stated preference 与真实交互的 contextual preference 分账；只有 US/UK 有按简化 census 构造的样本。首轮平均评价/最高评价分别定义 welfare，改变有放回的评选人口和样本规模可改变哪些模型获选及谁损失，整体均分可遮住少数子群。API 超时会改变展示集合；不能认证全球代表性、个体偏好或证明实际重新训练了 policy。

### [Realistic Knowledge Conflicts](https://arxiv.org/html/2404.16032v1)

§§3.1–3.3/Fig. 1、4.1–4.4/Tables 3、5、6、附录 C/D/G。固定模型用闭卷错误筛冲突，给含正确答案真实段落；区分正确更新、保留旧错、改成新错。Llama 2 7B/Mistral 7B/Mixtral 8×7B 这里只是 extractive QA 和 oracle passage。掩掉旧错字串可降低保留却也把一些样本移到新错、降低正确更新；加回压力条件检验 bias 不等真实噪声端到端 RAG。建诊断时同时保留错变错，不把“会改答案”当“采用证据”。

### [BFN-Solver](https://arxiv.org/html/2404.15766v1)

§§4.1–4.4、5.1–5.4 定理与条件、6.1–6.3、附录 A/B。连续状态为 posterior mean，离散例先用连续 sender 参数再映回概率；连续时间损失可重参数化为 DSM，原采样器是一阶离散化（离散例对 η/初始化与末步映射另有条件），因此可造相应概率流 ODE/SDE solver。用相同权重在 CIFAR-10/text8 比有限 NFE 的原采样器，收益随预算和采样器变，不意味着相同 wall time、任何离散扩散可互换或生产文本质量。

### [MalleTrain](https://arxiv.org/html/2404.15668v1)

§§3.1–3.4、4.1–4.3。Scavenger 先服从主调度器收回，Job Profiling Advisor 从运行进度估计吞吐/伸缩并送给 allocator，资源变化事件触发重算。Polaris A100 节点的搜索/超参等 DNN 负载才有对照；回收、重启/恢复和交换拓扑都可能吞掉收益，不能把 slack 当训练保底容量。

### [Near-Optimal Wafer-Scale Reduce](https://arxiv.org/html/2404.15888v1)

§§1.4–1.5、3、5.5–5.7、6–8。WSE 1D 以向量和 PE 数选自动生成的预序 reduction tree，通过模型及板上微基准比较已有实现；2D lower bound 仍松，最优性陈述只限 1D 给定模型，算法微基准也不是训练全步时延或跨节点 allreduce 结论。

### [CORM](https://arxiv.org/html/2404.15949v1)

§§3.1–3.3、4.1–4.2、5/5.1 Tables 1–2。近邻 query 参考最近窗口别丢新 token，在最近多步均低注意力才丢 K/V；还需记录窗口状态。LLaMA2-chat 在 LongBench 比 full 与固定预算方案，以 PG19 曲线匹配近似压缩程度，不是同水平所有请求的最坏预算。突变 query、跨层判定与 kernel cost 需重验，不能当无损、硬 HBM 配额或 batch SLO。

### [Wiki-LLaVA](https://arxiv.org/html/2404.15406v1)

§§3–4/Tables 1–3。先图片向量近邻检索百科实体，再选实体内段落作为附加上下文，对比有/无外部知识。Encyclopedic-VQA 和 InfoSeek 目录大小差异影响 recall；上游实体失配不能靠文本 reader 恢复，也非任意网络/时延保证。

### [GLoD](https://arxiv.org/html/2404.15447v1)

§§3.2–3.3、4.1–4.4/Fig. 6。预训 diffusion 不训练新权重，先合全局条件再用区域 mask 加局部差分；和独立叠加概念比较，有些局部画面更忠实。mask 对齐、噪声预测次数与条件冲突仍付费，小规模合成/编辑测试不代表任意对象绑定。

### [ID-Aligner](https://arxiv.org/html/2404.15449v1)

§§3–4，SD1.5/SDXL 上冻结主干，分别适配 LoRA 或图像 Adapter，用代理身份反馈及审美/人工偏好信号；FastComposer 提示切片和作者比较支持局部改善。识别代理受分布和身份标签影响，不代表身份认证、合规、同意或可滥用能力；不展开实操。

### [ToM-LM](https://arxiv.org/html/2404.15515v1)

§§3–4/Table 1。以配对实例微调 LLM 输出符号式，再交 SMCDEL 判定；与直答、只提示符号和直接微调比较，分报可执行率/准确率/AUC。可执行但翻译错仍会失败；约束 ToM 任务不是任意自然语言、授权或执行安全。

### [LogicBench](https://arxiv.org/html/2404.15522v1)

§§3–5/Tables 2、6–7。25 类规则跨命题、一阶、非单调逻辑；BQA 对照 MCQA 和 CoT，含否定前提的若干类别困难，固定任务口径变化也可重排序。模板数据不等真实工作流推理；基准高低不能单独归错于内部机制。

### [Minimal Evidence Groups](https://arxiv.org/html/2404.15588v1)

§§3–5、附录 A/C。候选集合以完整/部分蕴含剪枝并校最小组，WiCE 受限对照惩罚冗余组；蕴含判定器失真会剪掉合格组，参考标注不穷举所有可行证据。不把领域验证集或组合优化结果外推为科学结论。

### [Return of EM](https://arxiv.org/html/2404.15650v1)

§§3.1–3.2、4.1–4.3/Fig. 3、Limitations。与原 EM、Wikipedia 扩展和 LLM 打分比较，数字和别名的表面变体影响人与自动判据一致，NER 漏标与开放别名仍有误差；现实事实过期须重标，不该用字符串扩展纠正事实。

### [KS-LLM](https://arxiv.org/html/2404.15660v1)

§§3–4。先从问题产生三元组，再用和三元组相似的证据句补条件，与整文档/直接答等比较。WebQ、NQ 的证据由 Vicuna 13B 生成，不能作外部检索或事实正确率证据；错误三元组与漏句仍可能把答对所需证据删掉。

### [ViViDex](https://arxiv.org/html/2404.15709v1)

§§III-A–C、IV-A–D。人视频 pose 重定向得到参考，privileged state 的 RL teacher 修物理轨迹，多 teacher 成功 rollout 蒸馏无物体真状态的视觉策略；坐标变换、三类灵巧任务对照是限定仿真/对象，真实硬件安全迁移不能由此签发。

### [Annotator-Centric Active Learning](https://arxiv.org/html/2404.15720v1)

§§3.3、4.1–4.3、5.1–5.4、Limitations。对 item active sampling 之后选择 annotator，训练软分布；比较普通评价、逐人 F1/JS 和尾部切片。七类主观 NLP 任务下效率随标签池人数和分歧而变；代表性不足不能用平均分或更聪明采样补证。

### [Multimodal ICL ablative study](https://arxiv.org/html/2404.15736v1)

§§3–4.4/Figs. 2–5、§5。IDEFICS/OpenFlamingo 指定任务在 random vs RICES 检索与去/换模态下比较，部分分类易被多数标签解释，caption 加回图像仍改善，不能说所有多模态上下文图像无效。多数基线依赖目标格式和样例真实 label，跨模型/任务不能直接移阈值。

### [Language Arithmetic](https://arxiv.org/html/2404.15737v1)

§§3.1–3.2、4.1–4.4、5、8。MAD-X 同主干上合并相关语言 adapter，对比 English/related 单一代理和 direct adapter，零样本/低资源若干任务受益。有目标 adapter 时不普遍有同幅增益；语言关系、英语中心训练、模型身份和权重选择都限制迁移。

### [GeckOpt](https://arxiv.org/html/2404.15804v1)

§§1–2/Table 2/Limitations。云端 GeoLLM-Engine-5k 的 CoT/ReAct 初步对照缩小工具描述上下文、局部 token 开销下降；意图错分可能漏工具，未验代价外的全链风险、尾部时延或权限粒度。只保系统开销对照，不展开地理应用。

### [From Complex to Simple](https://arxiv.org/html/2404.15846v1)

§§3、4.1–4.3、5。用客观脚本定位 Llama 2 13B Chat 的具体失败条件，teacher 顺次修理，终版与中间错误构成训练对照；合成、外域组合与多设置数据对照支持某些约束迁移。脚本只覆盖可编程规则，不能署名任意任务正确或每次修补不破坏原约束。

### [Nyonic technical report](https://arxiv.org/html/2404.15702v1)

§§2.1–2.3/Fig. 2、2.6–2.7、3.2。Wonton 7B 的原报告描述在线 data stream、调度和并行 loader，支持 curriculum/调整数据配比；整模英文与多语分数没有隔离在线调度收益。动态重配需记录数据版本、抽样/游标与恢复流程，不能由整模结果量化节省或恢复一致。

### [Storyboard20K video prior](https://arxiv.org/html/2404.15909v1)

§§3、4.1–4.4、5.1–5.4。量化位置并与文字一起交 decoder-only 预训，支持给 synopsis 或前缀布局续写；Storyboard20K 的两套 held-out 布局/文本指标比较基线。没有直接生成完整像素、动作干预或者持久世界一致性证明。

### [Qwen1.5-110B](https://qwenlm.github.io/blog/qwen1.5-110b/)

[作者 Model Features / Model Quality 两表](https://qwenlm.github.io/blog/qwen1.5-110b/#model-quality) 和 [base 仓历史](https://huggingface.co/Qwen/Qwen1.5-110B/commits/main)。同系列 decoder、GQA、标注支持 32K；作者给 72B、Llama3-70B、Mixtral 基模以及 chat 比较，若干 base 任务退于较小模型（GPQA）或其他配置。预训练算力、数据和 serving TTFT/HBM 条件未冻结/披露；作者“主要由规模”是归因推测，不是因果。04-25 公告可证 base payload，不把折 04-26 的 Chat 上传或后来的 LICENSE 提交当日验证。

### [Mamba ICL v2](https://arxiv.org/html/2402.03170v2)

[v1](https://arxiv.org/html/2402.03170v1) 已有 skew 线性/有限 NLP 及探针；v2 §§3.1–3.2、Figs. 1–5、§4/§7 添加多种子及子空间比较、同分布函数族和示例数曲线、固定 40 个训练示例的读出对照。Mamba/S4/Transformer 在指定生成函数与偏移条件下不共享同一易学边界；探针不等真实算法，合成回归及简单 NLP 不证明通用 ICL 或任意 OOD 长上下文。

## 5. 缺口与下一步

进入表内的 31 个家族本次没有悬置的必要证据。下列历史源缺口已从候选与 Books 判断隔离，分别只在对应材料可得时定点恢复；当前不能由其宣称“全来源零遗漏”，不阻塞已执行的有界窗口。

本窗终态保留项不用于正面证据、Books 或无遗漏断言。

| 限制 | 影响与恢复条件 |
| --- | --- |
| Anthropic | 04-25 Research 历史目录缺失；有带原始发布日期的 04-25 Research/Alignment 快照或同日具名机制正文时，只比当日 Claude/解释性/可靠性切片。 |
| DeepSeek | 缺 04-25 官网历史归档；有当日官网/API release 列表或受版本约束的同日作者模型/推理说明才恢复。 |
| Moonshot/Kimi | 缺同日平台 Blog 目录正文；恢复相应历史分页或同日作者长上下文/Agent 正文后核首公开。 |
| Z.ai | 当日 Research 分页未恢复；重开条件是当日带日期的论文目录/官方 GLM 发布正文，保留与 arXiv 家族去重。 |
| Seed | 历史接口分页提前结束，缺 5 条显示论文和 29 条显示博客；只有取得完整可定位历史分页或具名同日原文后，按北京时间重查缺段，不扫非研究页面。 |
| ERNIE | 缺 04-25 技术博客或版本化正式 release 目录；恢复当日文心训练、模型或部署原件才定点补查。 |
| MiniMax | 缺 04-25 历史技术入口集合；恢复英文/中文或 Agent 的当日索引、或找到带日期的正式技术原件才重开。 |
| 腾讯混元 | 本批明确暂停；只有恢复授权并取得 04-25 历史研究页“全部”列表或具名同日原件才重开该入口，不以其他日目录替代。 |

OpenAI 04-24 相邻事件、Meta 04-18 Llama 3、Anthropic 04-26 Circuits 与 Chat 权重 04-26 BJT 是窗外或既有家族归属线索，不为本日开阻塞。原板筛选、邻版关闭与覆盖边界见[发现工作记录](../_sources/daily-20240426/DISCOVERY.md)。

## 6. 复核

复核者：`root`（未撰写原稿的独立复核角色）；`apr20_v3` 独立复核 `root` 写入的 SPARO 证据和 CatLIP 收窄部分及实际 Ch45 改动，未自审原稿。

结论：通过

核定 31 个家族的入窗、准入、证据范围和处置；29 个 arXiv 首发、1 个 Replacement 与 1 个 Qwen 官方事件，不把 DeepMind 作者页和 Gated SAE 论文重计。重开 XC-Cache、BASS、CatLIP、SPARO 的具体原文对照，核 Ch45 缓存接口及回退、Ch5/Ch66/Ch76 的采用边界；按原榜抽查普通 ASIC、领域应用、同族有限复刊与取消旧 AWQ 重计。先前只写 30 项，定点补入按槽读出的替代设计；未扩张主题或改动已有候选归属。Books 改动由非书稿作者逐条核正文，未签无损或端到端速度；V3、链接和空白校验通过。
