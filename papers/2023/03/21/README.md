# Daily Research — 2023-03-21

**规范：** V3
**窗口：** 2023-03-20 ～ 2023-03-20
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-26T11:15:49+08:00

## 1. 结论

原榜 481 条、481 个去版本唯一 ID；13 个首版及六项重要修订完成审阅并通过日级独立复核，两项无实质更版关闭。Treeformer 的新实测显示短序列未省时而较长序列受益；RGBD2 的最佳指导强度依可见视角与质量目标而变。TypeT5 已有同核心早稿，不作为本窗首发。Books 两项已有覆盖、17 项仅报告，无修改。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | 当前 RSS 1,492 条，pubDate 裁窗无；Research 同窗精确 CDX 空，[实际最近原页](https://web.archive.org/web/20230321152022id_/https://openai.com/research)越窗；GPTs are GPTs 原发早于窗 | 受阻 | 缺同期 Research 题录，RSS 不代全部 |
| SRC-ANTHROPIC | 精确窗 Research CDX 空，[最近原回放](https://web.archive.org/web/20230320182750id_/https://www.anthropic.com/research) 18:27:50Z 越右界 | 受阻 | 缺同窗原目录或带日期的具名稿 |
| SRC-GOOGLE-AI | 原 Atom 0、无 next；[Pubs 后邻](https://web.archive.org/web/20230321082017id_/https://research.google/pubs/)与旧 DeepMind 前邻均窗外，Pubs 确名载荷回放又跳 03-22 UTC | 受阻 | Blog 不代两历史目录；回放不证窗内题录 |
| SRC-META-AI | Newsroom 原窗 0，新旧 FAIR CDX 空，[实际 FAIR 最近首页](https://web.archive.org/web/20230319134849id_/https://ai.facebook.com/research/)早于左界 | 受阻 | 缺可定窗的 FAIR 目录或同期分页 |
| SRC-QWEN | [具名路线首发](https://www.alibabacloud.com/en/press-room/alibaba-cloud-unveils-new-ai-model-to-support?_p_lc=1)在 04-11 | 不适用 | 不涵盖阿里其他研究 |
| SRC-DEEPSEEK | www CDX 空；[近邻根域](https://web.archive.org/web/20230201222427id_/http://deepseek.com/)实物只给 JS/cookie 中间页 | 受阻 | 缺同窗官网技术目录或具名原文 |
| SRC-MOONSHOT | [发行披露](https://www1.hkexnews.hk/listedco/listconews/gem/2024/1101/2024110102491.pdf#page=2)载 2023 年 4 月成立 | 不适用 | 限该机构 |
| SRC-TENCENT-HUNYUAN | 用户暂停，未访问 | 受阻 | 仅用户解除暂停后恢复 |
| SRC-ZAI | Research CDX 200 空，最近 2026-06-28；之前的 ChatGLM-6B 具名发布不回填 | 受阻 | 缺原 Research 目录 |
| SRC-BYTEDANCE-SEED | [现行年回填接口](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&page_token=0&count=20&order_desc=true)四类 HTTP 200、0、无下一页 | 已检查 | 仅现行可见回填，不代表历史全量或其他语言/地区 |
| SRC-BAIDU-ERNIE | Blog CDX 空，近邻 2025；[定窗原仓](https://api.github.com/repos/PaddlePaddle/ERNIE/commits?since=2023-03-19T16%3A00%3A00Z&until=2023-03-20T15%3A59%3A59Z&per_page=100) 200 空数组 | 受阻 | 只约束仓查询分支，缺同期技术 Blog 或原发 |
| SRC-XIAOMI-MIMO | [首款具名路线](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/0527/2025052700616.pdf#page=3)到 2025 年 | 不适用 | 限 MiMo |
| SRC-MINIMAX | [英文](https://archive.org/wayback/available?url=www.minimax.io%2Fblog&timestamp=20230320080000)、中文、Agent Blog 近邻均在 2026 | 受阻 | 缺同窗目录或具名技术正文 |
| SRC-ARXIV | [原榜](https://web.archive.org/web/20230320002621id_/https://arxiv.org/list/cs/new) Mon 20 Mar，New 241、Cross 47、Replace 193，481 个唯一；DataCite 注册辅助 300/300/15，共 615 DOI | 已检查 | 主题查漏非全文遍历；登记不证明更版或覆盖 |

见[当窗路线、版差与停止位置](../_sources/daily-20230321/DISCOVERY.md)；不以近邻捕获日期代来源窗。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [HIVE v1](https://arxiv.org/html/2303.09618v1) | 2023-03-20 | 给指令编辑另用人为偏好拟合并单独评估；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限编辑偏好、非一般奖励保证 |
| [KD-NAS v1](https://arxiv.org/html/2303.09639v1) | 2023-03-20 | 搜索学生架构时同时消费教师代理和设备时延；2 + 2 + 2 = 6 | 标准完成 | 仅报告：固定编码器及 NLI 搜索成本与测台 |
| [SUD² v1](https://arxiv.org/html/2303.09642v1) | 2023-03-20 | 用扩散先验在训练阶段提供去噪监督而非部署时重采样；2 + 2 + 2 = 6 | 标准完成 | 仅报告：少配对、受限图像支持的恢复协议 |
| [ElasticViT v1](https://arxiv.org/html/2303.09730v1) | 2023-03-20 | 约束超网相邻采样以降低子网目标冲突；2 + 2 + 2 = 6 | 标准完成 | 仅报告：ImageNet 和指定端侧设备的局部调参 |
| [SRFormer v1](https://arxiv.org/html/2303.09735v1) | 2023-03-20 | 重排空间和通道以扩大窗口，不沿用原稠密成本；2 + 1 + 2 = 5 | 标准完成 | 仅报告：超分预算与评价形状，不证执行加速 |
| [Sparse Visual Domain Prompts v1](https://arxiv.org/html/2303.09792v1) | 2023-03-20 | 稀疏占位让密集预测保留更多输入并分开适配反馈；2 + 2 + 2 = 6 | 标准完成 | 仅报告：目标域适配协议与像素占位对照 |
| [FreeDoM v1](https://arxiv.org/html/2303.09833v1) | 2023-03-20 | 用任务已有读出器计算预测干净状态的条件能量；2 + 2 + 2 = 6 | 标准完成 | 仅报告：普通条件的采样开销与代理边界 |
| [DiffusionRet v1](https://arxiv.org/html/2303.09867v1) | 2023-03-20 | 联合建模保留对比监督，另以异域检索检验排序；2 + 2 + 2 = 6 | 标准完成 | 仅报告：三组检索协议，不证 OOD 检测 |
| [GlueGen v1](https://arxiv.org/pdf/2303.10056v1#page=4) | 2023-03-20 | 用平行数据学习表示桥，不假设新编码器可直插旧生成器；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖 `MULTIMODAL-REPRESENTATION` [对齐不是把向量拉近这么简单](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#对齐不是把向量拉近这么简单) |
| [Learning-Accumulation-Ensemble v1](https://arxiv.org/html/2303.10070v1) | 2023-03-20 | 把在线适配、累积状态和集成读出分责；2 + 2 + 2 = 6 | 标准完成 | 仅报告：持续分类和受测 PEFT 配置 |
| [Dynamic UTD v1](https://arxiv.org/html/2303.10144v1) | 2023-03-20 | 用随采样刷新但不回训的留出序列调每单位数据更新数；2 + 2 + 2 = 6 | 标准完成 | 仅报告：模拟世界模型预算，不采普适调参规则 |
| [CoDEPS v1](https://arxiv.org/html/2303.10147v1) | 2023-03-20 | 以有容量的回放和伪标签域混合保留感知状态；2 + 1 + 2 = 5 | 标准完成 | 仅报告：静态评测序列下分割与深度反侧 |
| [CoVIO v1](https://arxiv.org/html/2303.10149v1) | 2023-03-20 | 分开估计与适配并计回放有限容量；2 + 2 + 2 = 6 | 标准完成 | 仅报告：普通序列状态估计，非闭环验证 |
| [Temporal Attention Unit v2](https://arxiv.org/html/2206.12126v2) | 2023-03-20 | 重要修订：新增静态和动态分支的去除消融；不重复评分 | 深入完成 | 仅报告：两项任务上的局部拆解 |
| [Treeformer v2](https://arxiv.org/html/2208.09015v2) | 2023-03-20 | 重要修订：实际时间对照量出长序列收益和短序列反侧；不重复评分 | 深入完成 | 已有覆盖 `MODEL-SELF-ATTENTION` [稀疏匹配布局与 kernel](../../../../books/part-02-model/14-self-attention.md#稀疏匹配特征需要能消费该布局的-kernel) |
| [TabLLM v2](https://arxiv.org/html/2210.10723v2) | 2023-03-20 | 重要修订：增加普通表格的多提示方差检查；不重复评分 | 深入完成 | 仅报告：局限在此提示族与数据 |
| [RGBD2 v2](https://arxiv.org/html/2212.05993v2) | 2023-03-20 | 重要修订：按输入稀疏率分别比较颜色和几何的引导反侧；不重复评分 | 深入完成 | 仅报告：稀疏设置与代理不支持通用引导选择 |
| [Tune-A-Video v2](https://arxiv.org/html/2212.11565v2) | 2023-03-20 | 重要修订：新量化代理与相同问题的人评，不再只看定性；不重复评分 | 深入完成 | 仅报告：两种评价的有限差分 |
| [Erasing Concepts v2](https://arxiv.org/html/2303.07345v2) | 2023-03-20 | 重要修订：普通风格目标变化与非目标变化分列；不重复评分 | 深入完成 | 仅报告：旧方法的新切片不构成安全保证 |

## 4. 证据与知识整合

### [HIVE v1](https://arxiv.org/html/2303.09618v1)

§§3–4 用 1.32M 指令图像对做编辑训练，另收 3.6K 图像–指令对标注候选排序，独立人评为 200 张真实图的 1,000 对指令；合成评价不混作真实人评。Fig. 6b 报在作者对比中加入反馈比无反馈多 10.8% 的偏好票，不能作任务准确率；Fig. 10 的两种奖励损失在人评上接近。样本/生成、奖励拟合和偏好复核皆有成本；只是有限编辑偏好，不采素材或事实性外推。

### [KD-NAS v1](https://arxiv.org/html/2303.09639v1)

§§3–4 在 mini-KD 代理集衡量 BERT 教师迁移并按 A100 查表约束时延，25 个 episode、每回合 30 个候选的搜索成本与后续蒸馏分开。Table 2 Arch1 对 Base 在 V100 都为 9.10 ms，CPU 却从 17.12 增到 23.82 ms；Arch3 与两者又是不同规模和设备折中。Table 3 的 MNLI 代理搜索结果不能当最终 GLUE 同人口，更不等 LLM 解码；下游评价只含实际列出的任务，不能扩大为全部 GLUE。

### [SUD² v1](https://arxiv.org/html/2303.09642v1)

§3 用扩散先验给缺配对的恢复器训练提供去噪目标，并保留少量真实配对；最终部署的是确定性恢复网络，不是每次从扩散采样。仅用普通去雾 §4.2/Fig. 8：五对配对、200 张目标未配对及另 20,000 张干净卧室图用于该路线的先验；作者报告中位 LPIPS 相比 supervised 低约 17%。比较不能把不同训练资料扁平化为只改损失，先验覆盖、制备和弱域内监督皆收费，不能从卧室去雾外推一般逆问题。

### [ElasticViT v1](https://arxiv.org/html/2303.09730v1)

§4 按复杂度相邻采样，并关注已表现较好的子网再分配训练，不等对所有模型完全独立搜索。Table 3 ImageNet 100 MFLOPs 时邻近采样 73.2，附加 multiple-min 降为 72.8，再加性能感知后 73.8；Table 4 梯度余弦提高不单独证明最终准确。Table 2 的 Pixel1/4/6 比较按组，不跨设备当同买单。超网训练、硬件实测和子网搜索都计费，MFLOPs 只描述算量。

### [SRFormer v1](https://arxiv.org/html/2303.09735v1)

§3 把部分空间 token 混入通道再压缩 K/V，在窗口范围和局部细节之间重分成本。Table 1 Urban100，SwinIR 窗 16×16 为 33.40、3,441G MACs；SRFormer 24×24 为 33.51、2,741G，Manga109 同两行却 39.53 对 39.49。ConvFFN 与窗口是不同变量，搬移、映射和实际执行未知；不以低 MAC 代峰值显存、实机时延或文本 attention 成本。

### [Sparse Visual Domain Prompts v1](https://arxiv.org/html/2303.09792v1)

§3 Table 1 的 Cityscapes→ACDC-Rain 在所提放置/更新关闭时比较占位，整图 62.6（无）、62.3（稠密）、64.7（稀疏）。§3.5–3.6 完整方法另加 EMA 教师、伪标签与按样本选择；§4.1 的单程 TTA 没有源域数据、目标域数据在测试只访问一次，持续序列是另场景。提示占位、教师/增强和在线更新有额外费用；不保证每个部署请求都适合更新或真实闭环安全。

### [FreeDoM v1](https://arxiv.org/html/2303.09833v1)

§4.1 用扩散状态预测的干净结果交给时间无关的普通条件读出器，再把距离梯度用于当前采样，不另训每个时间相关读出器。§4.2/Fig. 3 将额外反复采样集中在容易改变语义的中段；这是作者的受限观测，不等同预算下普遍更优。能量梯度、额外去噪和普通条件的代理偏差仍各收费；没有采用人身条件、受保护素材、操作附件或通用速度主张。

### [DiffusionRet v1](https://arxiv.org/html/2303.09867v1)

§3 在相似度分布上做生成建模仍使用区分式监督，采样成本另算。Table 4 中 MSRVTT→DiDeMo 的 R@1 为 33.2，与重实现 CLIP4Clip 的 31.8 比较；转 LSMDC 是 17.1 对 15.3，不把这两组当同种域变化。§4.3 的 50 步是在其消融里较好，并非检索全链 SLO；附加编码、索引、候选和生成步骤要一起算，不以检索排序外推成 OOD 检测或校准。

### [GlueGen v1](https://arxiv.org/pdf/2303.10056v1#page=4)

确版 HTML 没完整结构，以 v1 PDF pp. 4–8/Fig. 3、Table 3 为准。对应输入的平行数据用于学表示转换，token/样本对齐和分布对齐并行约束；直接替换编码器没有该合同。英语的 decoder 联合微调路线与用既有生成器接受新编码的路线要分账；多语报告与翻译系统的对照是有限 CLIP 代理，不等所有语言、模态与输入都可直插。作者训练 GlueNet 报 0.5–5 A100 GPU-days，不含额外 decoder 更新。Ch23 已区分表示桥及训练、消费侧边界，不采媒体。

### [Learning-Accumulation-Ensemble v1](https://arxiv.org/html/2303.10070v1)

§4.2 让在线小模块学习新输入，累积副本保留历史状态，读出可联合；代价是更新、两份状态和额外读出。ImageNet-R Adapter10 的 Table 3，对比含学习与累积但不集成和三项齐全，最终 A10 72.80→72.45，逐任务均值 78.63→79.07。不同类序的三次试验不足以保证长期无遗忘，不能用均值提高抹掉最终阶段反侧。

### [Dynamic UTD v1](https://arxiv.org/html/2303.10144v1)

§3.3 每隔一段互动收一份不参与训练的验证序列，按相邻世界模型验证损失调每环境步的更新次数；DreamerV2 实验用 IUTD（UTD 的倒数）。[§4.1/Fig. 3 对应段](https://arxiv.org/html/2303.10144v1#S4.SS1.p2.1)所报平均 IUTD 5.84 对默认 5，属于 DeepMind Control 的 10 环境、200 万帧实验，不是 Atari100k 的 IUTD，也非逐时匹配。Fig. 2 的 Atari100k 另汇总 26 个游戏。样本效率不证明等墙钟或等更新；验证序列占环境交互预算，损失趋势不保证控制回报或真实应用。

### [CoDEPS v1](https://arxiv.org/html/2303.10147v1)

只核普通视觉序列中的回放容量、伪标签域混合及汇总。§4 Table VI 同为容量 300、Protocol 2，带多样性相较随机 mIoU 48.78→49.91，而深度 RMSE 5.27→5.57；两项评估不能合成“更鲁棒”。更新、缓存与伪标签劣化另计，不消费主动控制或道路安全的实现与证据。

### [CoVIO v1](https://arxiv.org/html/2303.10149v1)

原文把状态估计与后台适配分开，并保有限回放，异步结构不等已量产实时。§4 Table 6 增加更新循环从 5 到 6，序列 04 的平移误差 2.11→1.98，而序列 06 为 2.13→2.15；Table 3 的新域适配与旧域保持是两次人口比较。未由这组序列认证端侧实时、闭环与安全；缓存、更新核及估计输出的新旧状态均需单独验。

### [Temporal Attention Unit v2](https://arxiv.org/html/2206.12126v2)

[Table 6](https://arxiv.org/html/2206.12126v2#S4.T6)增去静态与去动态两个工作点：Moving MNIST 全部 19.8、去 SA 23.2、去 DA 22.4，去 DA 与完整的报告 FLOPs 都是 15.96G。v1 已有全量与去 DDR，且 TrafficBJ 更名后的 Table 3 旧数不变；不能把新观察当新模块、通用帧预测或延迟结论。

### [Treeformer v2](https://arxiv.org/html/2208.09015v2)

新增 [Table 4](https://arxiv.org/html/2208.09015v2#S4.T4)：单线程 Xeon P-8136、batch 1、8 heads、隐宽 768、只跑 attention，1,024 长度 TF-A 113 ms 对普通 108 ms，4,096 时 549 对 1,830 ms。分桶、gather 和实际乘法都影响工作点；不由这个 CPU 实验替 GPU、端到端服务或质量保证。Ch14 已规定稀疏布局须有实际可消费的 kernel，不为此历史对照改书。

### [TabLLM v2](https://arxiv.org/html/2210.10723v2)

新增 [Table 11](https://arxiv.org/html/2210.10723v2#S7.T11)只用普通公开表格：Bank 零样本选定提示 AUC 0.63、五提示均值 0.64；California 0.61 对 0.59。两处跨提示 SD 均 0.01，提示各自先汇总五 seed，不能当同一提示的种子方差。未重报原序列化机制、医疗评价或通用提示稳定性。

### [RGBD2 v2](https://arxiv.org/html/2212.05993v2)

[Table 3](https://arxiv.org/html/2212.05993v2#S5.T3)新增稀疏率和指导强度的对照：5% 可见视角中 β=1→2，颜色 PSNR 14.6→14.5，mesh CD 1058→1562；50% 可见视角中 CD 100→87.2。几何、颜色和输入稀疏度是不同约束，不能签固定强度。Table 1 把训练、每场景优化、单视角渲染拆账且后端不同，不合成通用速度倍率。

### [Tune-A-Video v2](https://arxiv.org/html/2212.11565v2)

新增 [Table 1](https://arxiv.org/html/2212.11565v2#S5.T1)把帧一致与文本对齐分开。文本对齐的 CLIP 分数对 Plug-and-Play 是 27.58 对 27.56，作者以 42 个素材视频的 140 条编辑提示做二择人评（每条 5 人，多数票），本方法 76.43% 对 23.57%。CLIP 和人评不能互换，也不是 140 个独立真实轨迹；比较方法训练/输入与执行费用不同，不重报单样本机制或取媒体。

### [Erasing Concepts v2](https://arxiv.org/html/2303.07345v2)

只采用 [附录 D.1 普通风格汇总](https://arxiv.org/html/2303.07345v2#A4.T1)新分开期望变化和旁侧变化的 LPIPS，例如所列一行 0.37 对 0.21。对应两群图像比较，距离不是识别成功率或保证某类行为已消失，也不能用较低旁侧距离认证其它输出无损。无共享书稿改动，未采用其它内容、素材或操作实现。

## 5. 缺口与下一步

本窗终态保留项不用于正面证据、Books 或无遗漏断言。

- OpenAI/Anthropic 与 FAIR 需可落窗的原 Research 题录或具名可定日原发；Google Pubs 需同期可读原载荷，DeepMind 需同期标题目录或确日技术原件，外侧原件不提供正面覆盖。
- DeepSeek、Z.ai、ERNIE 与 MiniMax 的原入口及停止点见[发现记录](../_sources/daily-20230321/DISCOVERY.md#每日机构取源)，仅凭同期目录、确版原发或有足够身份的原仓公告定点重开。腾讯混元用户暂停未访问，只在用户解除暂停后恢复。

## 6. 复核

复核者：当前对话主执行（非日报作者）

结论：通过

[日级独立终审](../_sources/daily-20230321/FINAL_INDEPENDENT.md)实核 19 个家族、分层排除、来源停止点与 Books 处置，读回 Dynamic UTD 的环境归属纠正。复用[首批准入和早稿独核](../_sources/daily-20230321/ADMISSION_COORDINATOR.md)及 [Replace 独立准入](../_sources/daily-20230321/REPLACE_ADMISSION_INDEPENDENT.md)。V3 格式与链接校验通过，不替代语义复核。
