# Daily Research — 2023-03-17

**规范：** V3
**窗口：** 2023-03-16 ～ 2023-03-16
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-26T11:09:13+08:00

## 1. 结论

实际原榜 537 条、537 个去版本唯一 ID。13 个家族通过日级独立复核：八个首版、一次 Microsoft 365 Copilot 发布、四项重要修订；另排除四项无实质更版及一个确版撤回事件。权重位宽需连同元数据和质量一起核，重排的总体收益有难样本反侧，3D 视角采样协议更正不等于重跑实验。Books 四项已有覆盖、九项仅报告，无改动。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [同期 Research 首屏](https://web.archive.org/web/20230316024934id_/https://openai.com/research) 20 项，最上 GPT-4 后跳 01-11，当前 RSS 1,492 项裁窗 0；原榜 GPT-4 v1 对应此前同核心历史技术披露 | 已检查 | 不将先前披露重报；单一捕获不代后段完整题录 |
| SRC-ANTHROPIC | [同期原 Research](https://web.archive.org/web/20230316032318id_/https://www.anthropic.com/research)期刊列表最上 02-15，专题 2022-04-12；从日期已跳旧处停止 | 已检查 | 不代全天目录变化或 News |
| SRC-GOOGLE-AI | [Pubs 最邻](https://web.archive.org/web/20230315054859id_/https://research.google/pubs/)及[旧 DeepMind Blog 最邻](https://web.archive.org/web/20230315022311id_/https://www.deepmind.com/blog)均早于本窗；精确 CDX 均空。Research Atom 0、无下一页 | 受阻 | Blog Atom 不覆盖 Pubs 与 DeepMind；缺同窗可读正文或题录 |
| SRC-META-AI | [FAIR 同窗入口](https://web.archive.org/web/20230316144814id_/https://ai.facebook.com/research/)的所见研究日期最晚 03-08；旧题录窗内 CDX 空，Newsroom 精确窗 0 | 受阻 | 首屏有专题和部分出版条目，不代可按窗遍历的 FAIR 研究目录 |
| SRC-QWEN | [首发具名路线](https://www.alibabacloud.com/en/press-room/alibaba-cloud-unveils-new-ai-model-to-support?_p_lc=1)在 04-11 | 不适用 | 不涵盖阿里其他研究 |
| SRC-DEEPSEEK | www 精确窗 CDX 空；[可读历史根域回放](https://web.archive.org/web/20230201222427id_/http://deepseek.com/)仅 JS/cookie 中间页 | 受阻 | 无同期官网下载题录或技术正文 |
| SRC-MOONSHOT | [发行披露](https://www1.hkexnews.hk/listedco/listconews/gem/2024/1101/2024110102491.pdf#page=2)载 2023 年 4 月成立 | 不适用 | 限该机构 |
| SRC-TENCENT-HUNYUAN | 用户暂停，未访问 | 受阻 | 仅用户解除暂停后恢复 |
| SRC-ZAI | Research 精确 CDX 空；具名 ChatGLM-6B 只按先前的同期仓对同核心去重 | 受阻 | 缺同窗目录，不反推具名工件改日 |
| SRC-BYTEDANCE-SEED | [当前年回填接口](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&page_token=0&count=20&order_desc=true)默认切片四类 0；协调者另核 en-US 为 11/0/0/0、zh-CN 均 0，英文可见日期从 02-20 跳到 05-25，未见 03-16 标签 | 已检查 | 只限所查地区和语言的现行年回填，不代同期完整档案 |
| SRC-BAIDU-ERNIE | [百度具名原新闻稿](https://www.prnewswire.com/news-releases/baidu-unveils-ernie-bot-the-latest-generative-ai-mastering-chinese-language-and-multi-modal-generation-301774240.html) 14:20Z 本窗，只公开产品/演示；Blog CDX 空；原仓精确窗查询 200、空 | 受阻 | 新闻稿无可核新增模型、训练或部署证据；缺同期技术正文与目录 |
| SRC-XIAOMI-MIMO | [首款具名路线](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/0527/2025052700616.pdf#page=3)到 2025 年 | 不适用 | 限 MiMo 项目 |
| SRC-MINIMAX | [英文](https://archive.org/wayback/available?url=www.minimax.io%2Fblog&timestamp=20230316080000)、中文、Agent Blog 最近均 2026 | 受阻 | 目前缺当窗目录或具名技术原件 |
| SRC-ARXIV | [原榜头](https://web.archive.org/web/20230316003014id_/https://arxiv.org/list/cs/new) Thu 16 Mar；New 264、Cross 51、Replace 222，537 个去版本唯一；DataCite 300/300/79，共 679 个唯一 DOI | 已检查 | 宽榜主题查漏，不逐项展开；登记不代公告或版史 |
| 表外：[Microsoft](https://blogs.microsoft.com/blog/2023/03/16/introducing-microsoft-365-copilot-your-copilot-for-work/) | 具名原博客与元数据 UTC 15:00:04，当窗；仅审当时公开的 Copilot System | 已检查 | 不以预览宣称当前产品实现、隔离、效果或速度 |

原始链接、筛选停止点和独立准入见[来源记录](../_sources/daily-20230317/DISCOVERY.md)。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [R² v1](https://arxiv.org/html/2303.08253v1) | 2023-03-16 | 训练期缩小权重范围，改变下游低位质量的可行点；2 + 1 + 2 = 5 | 标准完成 | 仅报告：有限骨干与量化组合，非普适增益 |
| [Chat with the Environment v1](https://arxiv.org/html/2303.08268v1) | 2023-03-16 | 将获得缺失信息与执行任务分开；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖 `MULTIMODAL-EMBODIED-VLA` [动作可以先为取证服务](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#动作可以先为取证服务) |
| [A Comprehensive Study on PTQ for LLMs v1](https://arxiv.org/html/2303.08302v1) | 2023-03-16 | 将分组元数据计入有效位宽，再比较低位质量；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖 `INFER-GPU-MEMORY` [从逻辑字节到准入边界](../../../../books/part-05-inference-system/54-gpu-memory.md#从逻辑字节到准入边界) |
| [VideoFusion v1](https://arxiv.org/html/2303.08320v1) | 2023-03-16 | 用共享基噪声与帧残差分担时序生成并复用图像先验；2 + 2 + 2 = 6 | 标准完成 | 仅报告：原实验的有限噪声和预训练分解 |
| [Few-shot IE reranking v1](https://arxiv.org/html/2303.08559v1) | 2023-03-16 | 只把难样本和候选交给 LLM 重排，明确候选上限与收费边界；2 + 2 + 2 = 6 | 标准完成 | 仅报告：局部抽取任务，非通用重排预算 |
| [ResDiff v1](https://arxiv.org/html/2303.08714v1) | 2023-03-16 | 由 CNN 给初值，扩散只拟合条件残差；2 + 1 + 2 = 5 | 标准完成 | 仅报告：超分特定配置和受限消融 |
| [Shared Low-Rank Conformer v1](https://arxiv.org/html/2303.08343v1) | 2023-03-16 | 参数复用和低秩化解开权重容量与实际执行深度；2 + 2 + 2 = 6 | 标准完成 | 仅报告：所测 WER 与参数预算，不认证运行收益 |
| [Causal Speech Diffusion v1](https://arxiv.org/html/2303.08674v1) | 2023-03-16 | 改卷积之外需处理整段归一化的未来信息依赖；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖 `MULTIMODAL-GENERATIVE-PARADIGMS` [信号链各阶段的截止与提交](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#音频把时间推进帧内细化和播放提交分成三层) |
| [Microsoft 365 Copilot 原发](https://blogs.microsoft.com/blog/2023/03/16/introducing-microsoft-365-copilot-your-copilot-for-work/) | 2023-03-16 | 产品披露把上下文取数、模型调用和应用交付分层；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖 `AGENT-PLATFORM` [Policy 与 Agent Identity](../../../../books/part-07-agent/84-agent-platform.md#policy-与-agent-identity)，不由产品声明反填实现 |
| [DreamBooth v2](https://arxiv.org/html/2208.12242v2) | 2023-03-16 | 重要修订：首次分报该损失的类别保持与主体保真反侧；不重复评分 | 深入完成 | 仅报告：已有机制的新增局部评估 |
| [MAPL v2](https://arxiv.org/html/2210.07179v2) | 2023-03-16 | 重要修订：同视觉与映射配置的语言底座替换对任务方向不同；不重复评分 | 深入完成 | 仅报告：单种子、两种复合底座 |
| [Evaluating LLMs in Theory of Mind v3](https://arxiv.org/pdf/2302.02083v3#page=9) | 2023-03-16 | 重要修订：增加新模型在两类封闭题组的比较；不重复评分 | 深入完成 | 仅报告：有限题组且父版旧模型聚合不一致 |
| [3D-aware Text-to-3D v2](https://arxiv.org/html/2303.07937v2) | 2023-03-16 | 重要修订：COLMAP 评价相机路径的固定轴更正；不重复评分 | 深入完成 | 仅报告：协议纠错，非新的模型或实测证据 |

## 4. 证据与知识整合

### [R² v1](https://arxiv.org/html/2303.08253v1)

§2 在全精度训练损失加入每层极值、允许范围或软极值，而非量化时才裁剪；额外训练和量化流程仍收费。§3 Table 1 ImageNet-1K、MobileNet-V1 的 2-bit PACT 加 margin 正则 22.39→40.41，但同表 2-bit EWGS 加极值从 59.81 到 59.43。Table 5 MobileBERT/QNLI 只给另一个小模型例，不外推 LLM 或无需退回普通全精度训练。

### [Chat with the Environment v1](https://arxiv.org/html/2303.08268v1)

作者在部分可观测任务里把补足物体信息和完成用户任务区分；外部观察更新后才重新判断，不把模型先前的猜测当作环境状态。§4 Table II 的 text-davinci-003 在作者定义的不同描述组是 56.67% 与 90.57%，描述可分性、模型选择和任务设置均限制解释，不是同人口下纯动作消融。取得与编码新观察另花成本。Ch26 已有“动作可以先为取证服务”的分责；不采执行接口、动作实现、媒体或真实安全结论。

### [A Comprehensive Study on PTQ for LLMs v1](https://arxiv.org/html/2303.08302v1)

只采用 v1。§5 每 32 个权重还需 FP16 scale 与 bias，按作者格式增加 1 bit/weight，不含所有实际布局费用。Table 10 BLOOM-176B 测试困惑度：3-bit per-row 49.46，3-bit 分组 32 为 11.12；4-bit per-row 为 11.02。降低名义位数并缩小分组不一定优于近似存储预算的较高名义位数，也不等实机打包相同。§4 Tables 4–5 的 RTN/GPTQ 排序随模型变，既不把质量当带宽提升，也不把后版 LoRC 反写 v1。Ch54 已有完整字节、布局及实际 kernel 费用的分责。

### [VideoFusion v1](https://arxiv.org/html/2303.08320v1)

§3 每个时刻将公共基噪声与帧残差分开预测，也可从已有图像生成器初始化公共分支。§4 UCF101 无条件生成 Table 6，从无预训练到有预训练的 FVD 为 183→139；基线 VDM 的 295 不是单因素预训练对照。Table 5 中共享系数 0.25 FVD 122、0.50 为 139，而 IS 反向。双分支训练与所有去噪仍付费，不用指标取代未来状态或长期一致性的检查。

### [Few-shot IE reranking v1](https://arxiv.org/html/2303.08559v1)

§3/5 用小模型先给候选并筛选低置信样本，由 LLM 选序，不要求它从无候选的输出域重新抽取。Table 4 FewNERD 20-shot 只重排 3.3%，整体 F1 62.6→63.7，重排子集却 31.4→28.3；TACREV 100-shot 的重排比例 13.2%、方向不能类推成固定。Fig. 5 的 500 句估计比较不计小模型本地费用，API 次数、每次输入/示例长度及先筛算力要分账；该路由也修不了候选的系统性漏召回。

### [ResDiff v1](https://arxiv.org/html/2303.08714v1)

§4 先由 CNN 给重建初值（主要低频并含部分高频），扩散再对其误差求样本，频域条件保留输入相关细节，不能把残差定义当已知真高频。§5 Table 4 FFHQ，取消残差结构时 PSNR 26.73→25.49、FID 70.54→74.18；SimpleSR 换其他初值的对照另算。Table 3 固定 4× 超分仍不是各法完整预算对齐。CNN、频域模块、逐步采样与下游质量都需验，不由受限表批准端到端加速。

### [Shared Low-Rank Conformer v1](https://arxiv.org/html/2303.08343v1)

§§4–5 分开共享层、共享子模块和低秩 FFN；同一物理参数可在多个虚层反复用，容量不随执行深度等比。Table 4 同 8 物理层、rank 50、5.04M 参数，8→40 虚层时测试 WER 3.69→2.98，但从 24 增到 32 虚层测试 WER 3.23→3.25，非处处改善。Table 5 的 14M 参考测试 WER 2.53；权重省不等运算省，缺实机吞吐/能耗不能承诺端侧负载或实时性。

### [Causal Speech Diffusion v1](https://arxiv.org/html/2303.08674v1)

§2.2–2.3 把卷积因果化之外用前缀跟踪增益代替整段归一化，输出增益也是单独阶段；仍须核前处理的窗口、起始静音及输出端是否读取未来。§4 比较 500 段 blind set 的 DNSMOS 分布，另报 i7-7800X 0.89 s/frame、RTX 2080 Ti 0.02 s/frame；这是作者推断计时，非采集到交付的实时 deadline。§5 排名来自非实时赛道。Ch24 已分别验条件可见性和解码/播放路径，不取音频、不扩为实时保证。

### [Microsoft 365 Copilot 原发](https://blogs.microsoft.com/blog/2023/03/16/introducing-microsoft-365-copilot-your-copilot-for-work/)

当日公告的 Copilot System 小节把 Microsoft Graph 和工作上下文用于请求接地，由大模型生成，再在 Microsoft 365 应用里交付；更细的前后处理实现没有展开。厂商称继承使用者数据权限并且当时只在少量客户测试；这是披露的责任分配，不是权限检查、缓存隔离、所有应用行为、质量或性能的证据。相关工程约束已由 Ch84 的 policy 和 identity 承载，不把产品预览写成已验机制。

### [DreamBooth v2](https://arxiv.org/html/2208.12242v2)

只采用 [v2 §4.3/Table 3](https://arxiv.org/html/2208.12242v2#S4.T3)的新增消融：[v1](https://arxiv.org/html/2208.12242v1)已有 prior-preservation loss。相同 Imagen、15 个主体的设置中，从不加到加损失，随机类样本与指定主体的相似度 PRES 0.664→0.493，多样性 DIV 0.371→0.391，主体 DINO 却由 0.712 降到 0.684。类别不塌缩的代理不能当个体保真或人类感知质量；不取生成素材，不重收原方法。

### [MAPL v2](https://arxiv.org/html/2210.07179v2)

[v2 Table 5](https://arxiv.org/html/2210.07179v2#S4.T5)的 GPT-J、OPT-6.7B 两行固定 CC-clean、单种子、CLIP-ViT-L/14 和 Transformer mapper；换语言底座后零样本 VQAv2 33.54→23.26，而 OK-VQA 13.84→15.27，四样本 OK-VQA 又从 24.25 到 16.25。与 [v1 附录](https://arxiv.org/html/2210.07179v1#A1.T5)相比，这是底座对照，不是新映射器；参数、语料与架构同变，不拆出规模因果。

### [Evaluating LLMs in Theory of Mind v3](https://arxiv.org/pdf/2302.02083v3#page=9)

确版 PDF pp. 9–10/Fig. 3 增加 GPT-4，两类各 20 个封闭题组：transfer 100%、contents 90%；同 v3 的 text-davinci-003 为 95%、85%。[v2](https://arxiv.org/pdf/2302.02083v2#page=10)中旧模型的 transfer 却报 100%，contents 85%；未确认差异来于重新运行、数据改动还是其他原因，只用 v3 内部比较。题组和判定是作者当前协议，不一般化为真实心智、年龄或规模效应，也不抄题目。

### [3D-aware Text-to-3D v2](https://arxiv.org/html/2303.07937v2)

采用 [§5.2 协议更正](https://arxiv.org/html/2303.07937v2#S5.SS2.SSS0.Px2.p2.1)：比较 [v1 同段](https://arxiv.org/html/2303.07937v1#S5.SS2.SSS0.Px2.p2.1)，以 100 个等半径相机姿态评 COLMAP 代理时，应为相同 elevation（仰角），不是 v1 的相同 azimuth（方位角）。采样改变会影响复现该代理；26 个表行和 15 个图注相同，只能说未见报告数值更新，不能推出作者重跑、几何真值或模型改变。不重报上日 v1 的方法。

## 5. 缺口与下一步

本窗终态保留项不用于正面证据、Books 或无遗漏断言。

- OpenAI 和 Anthropic 只恢复同期首屏，待更晚同窗目录或可定日具名原件才重开。Google Pubs、DeepMind 和 FAIR 缺同期可读目录或有效分页，只用该边界内的原目录、原分页或具名确日技术原件定点重开。
- DeepSeek、Z.ai、ERNIE、MiniMax 缺同期技术目录或正文；按[实际入口和停止点](../_sources/daily-20230317/DISCOVERY.md#每日机构原入口与停止点)，以同期可读目录、官方技术原发或可确日的具名工件恢复。Hunyuan 用户暂停未访问，只在用户明确解除后恢复。

## 6. 复核

复核者：Pauli（非日报作者）

结论：通过

[日级独立终审](../_sources/daily-20230317/FINAL_INDEPENDENT.md)实际核 13 项、分层排除、原始来源停点和 Books 处置，复用[首批准入](../_sources/daily-20230317/ADMISSION_COORDINATOR.md)和 [Laplace 确版准入](../_sources/daily-20230317/REPLACE_INDEPENDENT.md)。实际正文保留 ToM 父版差异、COLMAP 固定仰角的协议纠正及 #532 确版 v2 撤回排除。V3 格式和链接校验通过，不替代语义复核。
