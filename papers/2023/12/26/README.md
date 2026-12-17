# Daily Research — 2023-12-26

**规范：** V3
**窗口：** 2023-12-25 ～ 2023-12-25
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-09T22:19:56+08:00

## 1. 结论

本窗已恢复同期 arXiv CS 榜。首批独立校准覆盖 14 项，其中 13 项进入确版证据审阅；加上 Qwen GPTQ 产物交付与 YAYI 2 的 arXiv 技术报告事件，共 15 项均经独立复核。InternVL 已证本窗 arXiv 公告，但早期制品与首正文分开，放在 §5。主对话完成三处 Books 整合，非作者写后通过。

较明确的系统取舍有两个：上下文对比解码用额外模型前向换取局部事实性；图文训练数据即使图文相似度很高，也可能只是重复图里的文字。图像、视频推理的算子占比对文本推理优化的迁移提出了另一个实际边界，不能把样本配置当成通用性能排序。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/) 现站、12-24～25 exact CDX 200 空、官方 RSS 1,450 条按 BJT 无 12-25 条目 | 受阻 | RSS 非同期完整索引，缺当日目录或具名原件 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research) 现站和旧路由 exact CDX 复取 200 空 | 受阻 | 无当期可读 Research 日档 |
| SRC-GOOGLE-AI | Google 当日 09:00:32Z Publications 200 真回放，十二月博客无此日；DeepMind 出版第 7 页同日 GenCast 主任务范围外 | 受阻 | 同日快照不是逐日名录，不外推整天 |
| SRC-META-AI | 现目录第 9 页、12-11 Audiobox 正例；旧 Research 和 Blog exact CDX 复取 200 空 | 受阻 | 缺 12-25 的 Research 日档 |
| SRC-QWEN | 主支 #863、Qwen-VL 主支 MathVista 文档订正、Qwen 72B-Chat 工件版本 12 条切片 | 已检查 | 具名发布已判，旧官博历史目录不作全量断言 |
| SRC-DEEPSEEK | Coder 主支、67B-Chat/Coder 33B Instruct 两工件履历按 UTC 窗口无项 | 受阻 | 只证上述渠道，旧 Research 日档无法替代 |
| SRC-MOONSHOT | 现 Platform Blog 与官方仓，旧官网 exact CDX 复取 200 空；后来的平台公测不是当日证据 | 受阻 | 缺可读时期目录或具名 12-25 技术原件 |
| SRC-TENCENT-HUNYUAN | 按授权保留暂停，未访问 | 受阻 | 不恢复暂停来源 |
| SRC-ZAI | ChatGLM3/CogVLM 可读分支近邻为 BJT 12-26；本窗 CogAgent 只见论文修订致谢，有确版反证 | 受阻 | 已判具名修订；缺历史 Research 全目录 |
| SRC-BYTEDANCE-SEED | 官方年切 US 头实读 11/12，最新 12-12；CN 这次仍未返回对象 | 受阻 | 缺剩余论文实体、可核中文及历史博客记录 |
| SRC-BAIDU-ERNIE | 千帆日志在 12-26 后跳到 12-21；ERNIE 分支日切无项、旧博客 exact CDX 复取 200 空 | 受阻 | 平台表不作同期 ERNIE Research |
| SRC-XIAOMI-MIMO | [小米官方里程碑](https://tech.mi.com/opensource) 标 MiMo 首个推理模型为 2025-04 | 不适用 | 该来源在本窗未出现 |
| SRC-MINIMAX | 当前中英文 Blog 与旧中文 Blog exact CDX 复取 200 空 | 受阻 | 缺具名 12-25 原件或可读目录 |
| SRC-ARXIV | [同期实榜与主题筛选](../_sources/daily-20231226/DISCOVERY.md)：两份序号/ID 相同，1–510，无下页；12 类主题、四个具名替换；DataCite 772 个登记只作辅助 | 已检查 | 仅证实际公告和有界主题覆盖；两条首正文归属在 §5 隔离 |
| SRC-OPENREVIEW | 具名 Hazards 同核心原文为 10-23，支持本窗去重 | 已检查 | 只核对应论文，不扫描整会 |
| 补检：[Wayback CDX](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&matchType=exact&from=20231225&to=20231225&output=json&filter=statuscode:200) | 已重放 03:02、05:02、15:48 UTC 原榜 | 已检查 | 仅已恢复的对应一期 CS 公告，不外推其他分类 |

按需入口只跟随已出现的事件。OpenReview 已为 Hazards 恢复到窗外同核心正文，具体日期去重见发现记录；未借此全扫会议。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Parrot Captions Teach CLIP to Spot Text](https://arxiv.org/html/2312.14232v1) | 2023-12-25 | 据配对文字重合验证 CLIP 过滤捷径；3+2+2=7 | 深入完成 | 整合：`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#表示生产者的目标与来源) |
| [Context-aware Decoding Replication](https://arxiv.org/html/2312.14335v1) | 2023-12-25 | 将 CAD 复现扩展到问句摘要并测成本；2+1+2=5 | 标准完成 | 仅报告：复现的限定成本与质量证据 |
| [Understanding the Regularity of Self-Attention with Optimal Transport](https://arxiv.org/html/2312.14820v1) | 2023-12-25 | 区分有界输入、顺序遮罩与可变长度下注意力正则性；3+1+3=7 | 深入完成 | 整合：`MODEL-SELF-ATTENTION` [Ch14](../../../../books/part-02-model/14-self-attention.md#mask-定义哪些边可以存在) |
| [Pangu-Agent](https://arxiv.org/html/2312.14878v1) | 2023-12-25 | 区分结构化推理组件与决策适配；2+2+2=6 | 标准完成 | 仅报告：受限任务，没有证明独立构件的迁移性 |
| [WaveCoder](https://arxiv.org/html/2312.14187v1) | 2023-12-25 | 数据构造和检查分责、覆盖四类代码任务；2+1+2=5 | 标准完成 | 仅报告：未分离筛样、合成和判别贡献 |
| [BIPIA](https://arxiv.org/html/2312.14197v1) | 2023-12-25 | 外部内容和授权指令混淆的防御证据；2+2+2=6 | 深入完成 | 已有覆盖：`PLATFORM-SECURITY` [Ch72](../../../../books/part-06-ai-infrastructure/72-security.md#从资产与信任边界开始)；模型输出与工具返回不获调用授权 |
| [Deep de Finetti](https://arxiv.org/html/2312.14226v1) | 2023-12-25 | 以可交换合成数据和自然语料 probe 分辨主题读出；2+1+3=6 | 标准完成 | 仅报告：probe 可读不证真实模型计算等于该估计器 |
| [VCoder](https://arxiv.org/html/2312.14233v1) | 2023-12-25 | 接入显式感知模态与可核评价；2+2+2=6 | 标准完成 | 仅报告：同源标签下的局部对照 |
| [Generative AI Beyond LLMs](https://arxiv.org/html/2312.14385v1) | 2023-12-25 | 测出图像/视频推理的调优优先级不直接继承文本；2+2+3=7 | 深入完成 | 仅报告：Ch24 已有跨负载成本分工，保单一出处的受限反例 |
| [Non-Denoising Forward-Time Diffusions](https://arxiv.org/html/2312.14589v1) | 2023-12-25 | 通过前向桥混合构造目标边际；3+1+3=7 | 深入完成 | 整合：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#flow-matching先指定概率路径再学习移动方向) |
| [Reasons to Reject?](https://arxiv.org/html/2312.14591v1) | 2023-12-25 | 用含局部归因的反馈决定选择性训练；2+2+2=6 | 标准完成 | 仅报告：反馈、标注与评价协议共同变化 |
| [Turbulence](https://arxiv.org/html/2312.14856v1) | 2023-12-25 | 同题模板实例的局部通过断点对均分构成反证；2+2+3=7 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 模板参数与判分](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#自适应出题同时改变测试人口反馈权限与停止规则) |
| [NPHardEval](https://arxiv.org/html/2312.14890v1) | 2023-12-25 | 复杂度与实例难度分层、自动验证和刷新；2+2+2=6 | 标准完成 | 仅报告：动态框架不保证未泄漏或普适难度刻度 |
| [Qwen GPTQ #863](https://github.com/QwenLM/Qwen/pull/863) | 2023-12-25 | 增加对话校准到低比特制品的交付路径，仍依赖匹配 loader；2+2+1=5 | 深入完成 | 仅报告：Ch49 已有校准、数值产物与消费条件，特定交付不需写书 |
| [YAYI 2 arXiv 技术报告事件](https://arxiv.org/html/2312.14862v1#S2.SS4.SSS3) | 2023-12-25 | 以训练前的文件索引频次与设备分派表达数据配比；2+2+2=6 | 标准完成 | 仅报告：Ch27 已覆盖数据配比与实际优化权重；不计为已证全球首次公开 |

## 4. 证据与知识整合

### [Parrot Captions Teach CLIP to Spot Text](https://arxiv.org/html/2312.14232v1)

§4 的 OCR 对 LAION-2B 做分布分析；§5.1 比较去图内文字前后的 CLIP 相似度，§6.1–6.2、表 2 和图 6–7 进一步用不同训练子集区分“图中有字”和“caption 复述图中字”。3M/12M 子集、OpenCLIP ViT-B/RN50、8×A100；图 6 是从 caption 词表取词的合成读出对照，图 7 是同一 LAION-2B 来源的验证切片，独立任务族是 DataComp 38 项。在含图内文字的子集中，高文字重合与较强 OCR、较弱零样本迁移在特定对照中并存，不是每个阈值指标都单调；含字但 CoTR=0 接近随机训练基线。不能用“有文字”直接判坏，也不能忽略擦除或筛选改变了图像分布。未运行代码。

[Ch23 表示生产者的目标与来源](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#表示生产者的目标与来源)在 Web-DINO 后补「筛选分数可能奖励嵌字重合」，保持 OCR/非 OCR 独立读出和去字改分布限制；主对话写入，非作者[写后核验](../_sources/daily-20231226/BOOKS_POST.md)通过。

### [Context-aware Decoding Replication](https://arxiv.org/html/2312.14335v1)

§2 比较带证据和不带证据的 next-token 条件分布；抵消后一项的部分权重不是增加一次检索或事实校验。§3–4 在新闻和问句摘要用多个不超过 11B 的模型比较事实性与 ROUGE；质量并非每个模型、数据集和超参都同时获益。CNN/DailyMail 的速度示例为单 RTX 3090、CUDA 12.1、PyTorch 2.1.0、FP16、batch 1，由 0.042 增至 0.077 秒/token（分开前向）；不外推其他并发和 SLO。Ch20 已解释多条件 logits 与附带的两份状态成本；这里保留新评价分布和单卡复现证据，不改书。

### [Understanding the Regularity of Self-Attention with Optimal Transport](https://arxiv.org/html/2312.14820v1)

§2、§3.2–3.4、§4 区分等权 token 矩阵、可变支持的概率测度和 masked 的位置条件运输。一般有界支持 `W_p` 结果可定义无序测度输入；masked 的有限条件距离要求两侧位置边际相同，不能授任意插删 token 的有限界。快速增长的下界另要求单头设定维数相合、V 为恒等且 K 与 Q 的指定乘积对称。放大输入半径与增加 token 数不同，§4 的有限长度现象也不是生产错误界。Ch14 已实写比较口径，未改原固定形状因果检查；[写后核验](../_sources/daily-20231226/BOOKS_POST.md)通过。

### [Pangu-Agent](https://arxiv.org/html/2312.14878v1)

§2–3 分离推理函数结构与可训练策略；§4.1 同类结构换提示已有明显差异，OpenChat-3.2 上 ReAct 平均低于 few-shot；自一致性例另付五次提示且并非所有答案可投票。§4.2 的可训练对照以 ALFWorld/BabyAI 轨迹为支持，跨域训练没有给定能生成所有任务的成功轨迹；附录 C 的某些多 Agent 设置反而降低表现。依据仅支持具体适配条件，不据此批准开放环境任务可靠性。

### [WaveCoder](https://arxiv.org/html/2312.14187v1)

§2.2、§3、§4.3：先从开放代码选原料，再由生成器按四类任务转换并作判别筛选。20K CodeOcean 以多个基座作 SFT；§4.3 对 CodeAlpaca 有相同小样本预算设定，满量 20K 则换全量微调。图 1(a) 与 §4.3 括号里列出的部分成对数字与文字“全部更好”不宜直接并用；表 3 的自报基线也混有 greedy 与多样本预算法。保留流程与局部受测收益，不给出统一胜率或单独判别器因果。Ch29 已区分任务课程、老师生成、过滤和独立功能验证，不写入未分离的机制收益。

### [BIPIA](https://arxiv.org/html/2312.14197v1)

仅采用 §VI–VII 防御边界：黑盒对照未完全消除所测风险，并引入额外 prompt 成本；白盒对照需再训练，效用可有退化。评价是合成、有限模板和简化多轮对照，不覆盖真实长程工具工作流，不能由样本内低风险代替部署授权或推断生产风险。Ch72 已明确区分主体与在主体间流动的数据，并禁止模型文本继承调用者权限。不保留攻击输入、构造、复现或规避细节。

### [Deep de Finetti](https://arxiv.org/html/2312.14226v1)

§3–4、表 1–3：合成语料以已知 LDA 主题混合为真值，自回归和 BERT probe 随任务难度表现不同；直接监督的词向量模型可更强。自然对照为 20Newsgroups 与 WikiText-103、20/100 主题、真实预训练与随机 GPT-2；目标是另拟合 LDA 的主题，不是真实自然文本经过同生成过程的证明。有限结论是标签相关潜在结构可线性读出，不声称实际使用该算法解决下游任务。

### [VCoder](https://arxiv.org/html/2312.14233v1)

§3.1–3.3、§4.1–4.2 表 1–2、§6：固定 LLaVA-1.5 组件，为 OneFormer 分割或单目深度输出加专用投影；比较仅数据微调、soft prompt 和 RGB control，在 COST 验证上比较计数及相对排序。COST 使用同族感知模型产生参考计数/排序，仍需要独立真实标注校验教师误差；图像与新增视觉 token、外部感知和数据制备均有成本。只报告受控对象感知结果，不采通用图像理解或真实物理深度结论。

### [Generative AI Beyond LLMs](https://arxiv.org/html/2312.14385v1)

§III–VI：单 A100 80GB 推理 profile，八个 workload 含文本参照及图像、视频路线。Make-A-Video 的图 11 报 temporal attention 时间约为 spatial 的 2 倍、FLOPs 约为 1/9；引言方向不一致，以图和小节为准。图 12 的低局部性只见于部分 kernel／层级，不等于整个 L2 回退；固定空间和 head 宽的 dense 时间注意力计数按帧数平方，不把图 13 的措辞当作指数公式。不把训练 FSDP、服务 SLO 或生产成本叠入该 profile；[Ch24 性能段](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#文本图像和视频为何不能共享一套性能结论)已有非文本负载的成本差别，这里仅报告，不写书。

### [Non-Denoising Forward-Time Diffusions](https://arxiv.org/html/2312.14589v1)

§3–6 先指定端点耦合并混合相应扩散桥，再按当前状态条件平均桥漂移，构造一个前向 SDE。附录 A 的强解、密度、前向 PDE 与极限交换等条件下，只保证各时刻边际相同，不保证原端点耦合、完整路径联合律，或学习漂移与 Euler 离散误差。§7／8 只是离散混合与带结构协方差的例子。Ch24 已写随机前向构造的边界，保留原 CFM 与反向扩散论证；独立[写后核验](../_sources/daily-20231226/BOOKS_POST.md)通过。

### [Reasons to Reject?](https://arxiv.org/html/2312.14591v1)

§4、§5.1–5.3、表 5 和 7：将判断内容用于定位 token，再对保留/不宜内容施加不同训练目标。1,317 条离线判断和以当前模型输出重新标注的在线循环不同；AlpacaEval 原 LLaMA2-chat 基线 81.09、离线 CUT 87.24，在线第 1、4、5 轮分别为 89.81、91.36、90.61。对 DPO，用相同响应身份但重做诊断式 judgment，且 DPO 由 4,000 响应构造 4,972 偏好对；同响应身份不等于同反馈预算。CUT 在 AlpacaEval 有收益但排序类指标可持平或退步。不能据生成评价宣布语言反馈普遍优于奖励。Ch31 已解释监督信号的粒度、人工/自动标注与效用回归的区别；新增对照局限留日报。

### [Turbulence](https://arxiv.org/html/2312.14856v1)

§II–IV 定义固定参数化测试与带参考解的随机差分 oracle；不同实例保留同一任务模板，CorrSc 在实例与重复调用两个维度求平均。§IV-A 用 60 个 Python 模板各 100 个实例，GPT-4／GPT-3.5／Command／CodeLlama-7B、13B（后两者为本地 4-bit），每种模型以 0 及各自默认温度测试五轮，共 300,000 响应。各配置共用实例生成随机种子，但默认温度不相同，五轮不是五个独立题族或训练 seed。

§IV-C/Fig. 5 的 CodeLlama-7B、温度 0 中，某模板参数 51 在五次都通过，换 56 五次都失败；它说明本 oracle 和生成预算内的局部断点，不能宣布数学上零成功概率或诊断内部推理因果。Fig. 6 把题族完全通过/失败与局部持续、非持续失败分开；温度变化有模型反例。§VI 的有限语言、模板与 oracle 限制仍在，不外推生产代码可靠性或成本。Ch66 已明确同逻辑模板的允许 slots、reference/parser 与实际尝试分母须绑定，不用总分、采样后错率或单配置替代长期可靠性；此例仅提供早期实证，不需改书。

### [NPHardEval](https://arxiv.org/html/2312.14890v1)

§3–5、§6.1：9 个任务各 100 实例并分 10 档，自动生成和验证；P/NP-complete/NP-hard 是所选问题的形式分类，实例难度由各自生成器定义，不能把某个短实例当复杂度下界。按实例更新与判分可以减少固定题泄漏风险，但文中设计/局部结果不证明刷新日志完整、基准独立或已消除污染。

### [Qwen GPTQ #863](https://github.com/QwenLM/Qwen/pull/863)

12-25 10:58:54Z 公开 PR、12:24:58Z 合并。[确版三文件](https://github.com/QwenLM/Qwen/commit/ea86f6136a0432ed82933fda88a5aea76757ef11.patch)给 Qwen 对话模板生成有长度限制的 `input_ids` 和 `attention_mask` 校准样本，以既有 AutoGPTQ 量化并输出 safetensors 与 tokenizer；脚本不训练 LoRA。文档要求先合并 LoRA，准备相配的模型／生成配置及 loader 所找的权重文件名；这部分不是脚本自动兼容。另 [AutoGPTQ #495](https://github.com/AutoGPTQ/AutoGPTQ/pull/495) 当窗未合，不能认为 Docker 默认依赖带了兼容修正。未运行，未证明产物可加载或量化后精度、吞吐；[Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md#quantized-artifact-的-portability-必须包含-scale-semantics-与-kernel-path)已有产物和消费路径分别验收，因此只记版本交付。

### [YAYI 2 arXiv 技术报告事件](https://arxiv.org/html/2312.14862v1#S2.SS4.SSS3)

§2.4.3 将语料配比前移：预建全局文件索引，按索引出现频次表达静态与动态内容的权重，训练前把文件分给 GPU，而不是仅凭文件集合身份推断用量。索引频次不等步级有效 token、损失权重或恢复后全序重放；未给匹配预算下从本机制单独产生的收敛、吞吐或幻觉效果。作为此日可审技术报告证据，与 [Ch27 的配比不等监督权重](../../../../books/part-04-training-system/27-data.md#数据分布就是优化权重)一致，不写 Books。#286 实榜和两条 README 公开推送确认本窗有 arXiv 报告事件；1 月补记所指 12-22 不能证明同版早发或绝无早发，不重计模型首发，全球首正文归属见 §5。

## 5. 缺口与下一步

本窗无未处理的可执行事项；以下为**本窗终态保留项**，不用于正面证据、不进入 Books，不支撑无遗漏断言或性能、安全保证。取得各项所列恢复材料后，只定点重开受影响的归属判断或来源行。
- **隔离首正文归属：** InternVL 已证新榜 #40，[迁站博客](https://internvl.github.io/blog/2023-12-12-InternVL-1.0/) 页眉 12-12，12-22～23 制品只证权重与用法；有可靠日期的早期同核心正文或作者档案才重开 §3，不支撑候选数与 Books。YAYI 2 只计本日报的 arXiv 公告及技术证据，1 月补记的 12-22 无可复算同版正文；可核的同期正文、历史快照或解释此版公开时间的官方说明到达时，才重开首正文归属。
- **机构外部保留：** OpenAI、Anthropic、Google、Meta 缺可读逐日目录或带时钟的具名正文，恢复时只重开相应源。Qwen、DeepSeek、智谱的具名工件不替旧 Research；Moonshot、MiniMax 只在取得同期技术目录或具名发布后重开。Seed 年表差一条且缺 CN/博客实体，限恢复官方实体；Baidu 只在取得同期文心 Research 时重开，不使用千帆空日或分支切片证明无活动。均不参与 Books 或无遗漏推断；混元继续暂停。

## 6. 复核

复核者：Codex `01a25b22-0d3a-7032-a3dc-dc7be61cbeec`（非日报作者、非本日报 Books 写入者）

结论：通过

- 来源：核 BJT 12-25 左右界、同期名义日程、两份同序实榜的 New/Cross/Replace 段和停止点，以及补检中实际使用的 12 类主题范围。510 条是 CS 实榜宽集合，772 个 DOI 只作发现，不将其写成逐篇复核或全部公开来源。机构 exact CDX 复取 HTTP 200 空，只证明指定路径无捕获；Google 当日重放只有通用出版页。未恢复的当期目录按 §5 隔离。
- 证据：[独立校准](../_sources/daily-20231226/CALIBRATION.md)和[首批 13 项确版复核](../_sources/daily-20231226/EVIDENCE_REVIEW.md)已吸收勘误。BIPIA 仅证明其简化多轮设定内的防御结果；CUT v1 表 5 已区分原模型 81.09、离线 87.24、在线第 1/4/5 轮 89.81/91.36/90.61。增量复核 Qwen #863 的公共 PR、指定提交及下游未合入约束，YAYI 2 的新榜 #286、作者仓库同期公开推送及 §2.4.3；只收两项确证事件，不声称运行或全球首正文已证。
- 排除：抽检综述、领域应用、早发 Hazards 和四个具名 arXiv 替换；Qwen-VL-Plus 的当窗推送只确认 README 订正，不能采改后的分数。InternVL 已见当窗榜和更早权重，但缺可核早期同核心正文，不计为确定的本窗首次。其余未落入相关主题或触发信号的宽列表不逐项复核。
- Books：[三处独立实际写后](../_sources/daily-20231226/BOOKS_POST.md)通过；其余候选不改书，按 §3、§4 所列现有章节或证据边界收口。以本文件复跑 V3，并检查 Markdown 相对文件和工作树空白差异；结构校验不替代上述复核。
