# Daily Research — 2023-04-07

**规范：** V3
**窗口：** 2023-04-06 ～ 2023-04-06
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-25T11:52:02+08:00

## 1. 结论

北京 04-06 的官方 arXiv 原榜共 443 条，20 个候选家族均完成证据审阅和独立复核。视频预训须分原始观测与派生 caption；动作训练目标、采样步和闭环成功不能互替；感知指纹相同是跨切分污染信号，不等于字节相同。ChatGLM 一组公开更新改变 scorer、历史索引及 token 边界，不将其解释为测得生成质量提升。SAM 已在前一北京日获证，不重列首发。Ch17、Ch27 的论证已覆盖两项长期约束，无书稿写入。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [04-06 04:49:27Z Research index](https://web.archive.org/web/20230406044927id_/https://openai.com/research)实读 20 卡，最新 03-17；另一 CDX 捕获指向同一 digest。[News RSS](https://openai.com/news/rss.xml)1,492 项按 pubDate 换算北京，本窗 0。 | 已检查 | 所见 Research index 与 News，不代所有入口。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)本窗精确 CDX `[]`。 | 受阻 | 缺同期可解析目录或具名发布。 |
| SRC-GOOGLE-AI | [Google Research Atom](https://blog.research.google/feeds/posts/default?published-min=2023-04-05T16%3A00%3A00Z&published-max=2023-04-06T16%3A00%3A00Z&max-results=50)本窗 0；Google Pubs 与 DeepMind Research 精确 CDX `[]`。 | 受阻 | 博客不代两家同期论文目录。 |
| SRC-META-AI | [Newsroom 日期 API](https://about.fb.com/wp-json/wp/v2/posts?after=2023-04-05T00:00:00&before=2023-04-07T23:59:59&per_page=100&_fields=link,date_gmt,title)的唯一选举资讯早于窗；旧 FAIR 精确 CDX `[]`。SAM 与前一日公开的同家族事件作定点对读。 | 受阻 | 旧 FAIR 目录不可得，Newsroom 与 SAM 定点不补目录缺口。 |
| SRC-QWEN | [Qwen Blog](https://qwenlm.github.io/)本窗精确 CDX `[]`。 | 受阻 | 缺当日第一方题录。 |
| SRC-DEEPSEEK | [官方主页](https://www.deepseek.com/)本窗精确 CDX `[]`。 | 受阻 | 缺当日同期研究入口。 |
| SRC-MOONSHOT | [Kimi Blog](https://platform.kimi.com/blog)本窗精确 CDX `[]`。 | 受阻 | 缺可裁窗发布。 |
| SRC-TENCENT-HUNYUAN | 用户暂停，不访问原入口或替代入口。 | 受阻 | 仅用户恢复后重开。 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)精确 CDX `[]`；捕获 Git 图 20 项，三个公共 main 推送已核到实际变更，见[同日证据](../_sources/daily-20230407/DISCOVERY.md#本窗机构与同家族材料)。 | 受阻 | 具名代码对照不代同期机构发布；下载中的尾段截断不作零匹配依据。 |
| SRC-BYTEDANCE-SEED | [2023 年档](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&page_token=0&count=20&order_desc=true)四切片 11/0/0/0、无下一页，按 PublishDate 本窗 0。 | 已检查 | 限可见官方年档各分组。 |
| SRC-BAIDU-ERNIE | [旧博客](https://ernie.baidu.com/blog/zh/)精确 CDX `[]`；本窗捕获 legacy Git 图 0。 | 受阻 | 未取得同期技术博客目录或具名公告。 |
| SRC-XIAOMI-MIMO | [集团披露](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/0527/2025052700616.pdf#page=3)的 MiMo 正式技术线始自 2025-04。 | 不适用 | 不覆盖其他小米研究。 |
| SRC-MINIMAX | 中、英文官方技术 Blog 本窗精确 CDX `[]`。 | 受阻 | 缺同期可解析目录。 |
| SRC-ARXIV | [官方原榜](https://web.archive.org/web/20230406010002id_/https://arxiv.org/list/cs/new)实际为 225 New／33 Cross／185 Replace，[留存原件](../_sources/daily-20230407/20230406.arxiv.20230406010002.html.gz)。DataCite 3 页/629 条只辅助定位。 | 已检查 | [非作者准入](../_sources/daily-20230407/ADMISSION_INDEPENDENT.md)只检约定主题，不以宽榜或注册量充作候选数或无遗漏证明。 |

未触发其他按需来源，未扫周频来源。

## 3. 候选与判断

入表为 15 项首版、1 个具名交付家族、4 项重要修订。[原始记录](../_sources/daily-20230407/DISCOVERY.md)与[独立准入回执](../_sources/daily-20230407/ADMISSION_INDEPENDENT.md)保留版本号、原位置、代表性排除与专题边界。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Effective Theory of Transformers at Initialization](https://arxiv.org/html/2304.02034v1) | 2023-04-06 | 不同参数组的初始化、梯度和学习率分别随宽深缩放；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`MODEL-TRANSFORMER-LAYER` [Ch17 归一化位置与宽深联合验证](../../../../books/part-02-model/17-transformer-layer.md#从-pre-norm-到可控-post-norm问题不只在-norm-的位置) |
| [Self-supervised Multimodal Representation without Aligned Video and Text](https://arxiv.org/html/2304.02080v1) | 2023-04-06 | 用针对可见帧的派生 caption 替 ASR 伪配对，检验图／视频混合；2 + 2 + 2 = 6 | 标准完成 | 仅报告：保 teacher、时序解读、混合预算与既有视觉底模条件 |
| [Dynamic Attention Maintenance](https://arxiv.org/html/2304.02207v1) | 2023-04-06 | 固定 Q 的单元素 K/V 更新与选择单输出的普通维护模型；2 + 1 + 2 = 5 | 标准完成 | 仅报告：限制操作接口，不把抽象结果移给 token 追加或内核 |
| [ERRA](https://arxiv.org/html/2304.02251v1) | 2023-04-06 | 高层动作语言取回执行反馈，重新生成下一技能；2 + 2 + 2 = 6 | 标准完成 | 仅报告：普通物件操作的仿真对照及泛化反侧，不授真实安全 |
| [Efficient Deduplication and Leakage Detection](https://arxiv.org/html/2304.02296v1) | 2023-04-06 | 分开原感知指纹命中和增强后命中，用明确分母检查跨切分泄漏；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`TRAIN-DATA` [Ch27 近重复、暴露分母与跨切分污染](../../../../books/part-04-training-system/27-data.md#去重为什么改变梯度而不只是节省磁盘) |
| [BESO](https://arxiv.org/html/2304.02532v1) | 2023-04-06 | 固定学到的条件 score，再选动作采样预算与噪声；2 + 2 + 2 = 6 | 标准完成 | 仅报告：普通仿真步数、成功率和延迟须分别结算 |
| [Generative Novel View Synthesis](https://arxiv.org/html/2304.02602v1) | 2023-04-06 | 把共享隐式 3D 表示作为各查询视图的 2D 去噪条件；2 + 2 + 2 = 6 | 标准完成 | 仅报告：已知相机、感知品质与距离真值分别评价 |
| [ENTL](https://arxiv.org/html/2304.02639v1) | 2023-04-06 | 同因果序列中给预测、定位与模仿不同条件可见性；2 + 2 + 2 = 6 | 标准完成 | 仅报告：模拟导航与独立读头，不签真实可执行因果或安全 |
| [ViT 检测训练与推理边界](https://arxiv.org/html/2304.02186v1) | 2023-04-06 | 把固定模型的框架和精度实测放进同一工作点比较；2 + 1 + 2 = 5 | 标准完成 | 仅报告：T4 与指定模型的精度/格式切片，不采用部署结果 |
| [CDD-ICM](https://arxiv.org/html/2304.02192v1) | 2023-04-06 | 动作文本与上一幅共同作为条件，另验组合损失与迭代误差；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限基准与教师真图对照，不给无损编辑 |
| [Document-level Machine Translation](https://arxiv.org/html/2304.02210v1) | 2023-04-06 | 条件解释、对比选择与最终译文并不等价；2 + 1 + 2 = 5 | 标准完成 | 仅报告：指定语言、体裁和读出尺度，不外推为普遍篇章能力 |
| [ParroT](https://arxiv.org/html/2304.02426v1) | 2023-04-06 | 将人评较好／较差译文与错误标签作为不同监督；2 + 2 + 2 = 6 | 标准完成 | 仅报告：联合训练、Alpaca 和提示预算的边界，非消除错误的保证 |
| [句嵌入随机投影压缩](https://arxiv.org/html/2304.02481v1) | 2023-04-06 | 分开二值表示的空间收益与分类／直接相似度退路；2 + 1 + 2 = 5 | 标准完成 | 仅报告：普通语言特征的存储测量，不作加密或不可逆性结论 |
| [MMVC](https://arxiv.org/html/2304.02273v1) | 2023-04-06 | 按残差密度切换块级熵编码并连同模式地图付费；2 + 1 + 2 = 5 | 标准完成 | 仅报告：有界码率／质量和码流开销，不推普通模型生成或线上成本 |
| [GP 自蒸馏](https://arxiv.org/html/2304.02641v1) | 2023-04-06 | 以前一轮后验替代下一轮先验与只拟合点输出的区别；2 + 1 + 2 = 5 | 标准完成 | 仅报告：指定普通 GP 假设，不泛化到 LLM 训练 |
| [ChatGLM P-Tuning 当窗公开更新](https://github.com/zai-org/ChatGLM-6B/blob/fd3d40fa9f90194b2fa754d9e0c5ac66ce33b817/ptuning/main.py) | 2023-04-06 | scorer、给定历史后的样本配对和 tokenizer 边界均关系到评价兼容；2 + 2 + 2 = 6 | 深入完成 | 仅报告：同一历史工件的静态变化；Ch66 已单独版本化 scorer，未实跑 |
| [Undivided Attention v2](https://arxiv.org/html/2012.11881v2) | 2023-04-06 | 重要修订：新增 EWT 依存探针补充 QA 以外的读出；不重复评分 | 深入完成 | 仅报告：句法可读性与最终任务准确率不可互代 |
| [Diffusion Schrödinger Bridge v5](https://arxiv.org/html/2106.01357v5) | 2023-04-06 | 重要修订：理想 IPF 的联合 TV 收敛由单列假设变为条件结论；不重复评分 | 深入完成 | 仅报告：理论精确迭代边界，不给近似网络有限步收敛 |
| [XKD v4](https://arxiv.org/html/2211.13929v4) | 2023-04-06 | 重要修订：普通音频/画面与联合读出分项支持共享模型边界；不重复评分 | 深入完成 | 仅报告：文本核有限线性评估，不采音乐或未知场景 |
| [MAGVIT v2](https://arxiv.org/html/2212.05199v2) | 2023-04-06 | 重要修订：修正复现说明中的 target 和条件掩码归属；不重复评分 | 深入完成 | 仅报告：旧数学目标未改，不据措辞更正推作者实验错误 |

## 4. 证据与知识整合

### [Effective Theory of Transformers at Initialization](https://arxiv.org/html/2304.02034v1)

v1 Part I §§1、3 与 Part II §1：先在残差 Attention/MLP 架构按宽度控制前向预激活，再以分组梯度尺度设计更新；初始化下的期望、主阶宽度展开和实际有限宽训练不是同一保证。ViT 比较中非均匀 neural-tangent 学习率减少部分训练尖峰；这只是指定训练系统与参数表。Ch17 的 Keel 与相邻联合形状段已要求把宽深比例、残差、归一化与学习率联合设计，且固定形状假设不能推出真实训练动态；当前有限实验不改该约束。

### [Self-supervised Multimodal Representation without Aligned Video and Text](https://arxiv.org/html/2304.02080v1)

v1 §§3–5/Tables 1–2：用若干静帧的图像 caption 构造视频文字监督，以 TimeSformer/OPT-1.3B 和分离时空 cross-attention 消费。在 MSR-VTT 用图像＋视频预训比各单路约多 4 CIDEr-D；ASR 路线在所报切片最弱，但视频与图像批大小约差八倍，视觉塔预先也读过视频数据。冻结视觉网络的比较仍弱于其他工作；不称不需对齐监督、上游只有图像或保证时序理解。

### [Dynamic Attention Maintenance](https://arxiv.org/html/2304.02207v1)

v1 Definition 1.2 的主问题固定 Q，每次只改已存在 K/V 矩阵一个元素、查询一个输出坐标。延迟批量更新改善的是该抽象接口的更新—查询取舍；条件结果有其专用假设。它不包含整 token append、sequence growth、paged KV、HBM 访问或真实 decode 时延，不能替这些路径下结论。

### [ERRA](https://arxiv.org/html/2304.02251v1)

v1 §§III–IV：高层按当前状态产动作语言，低层只执行当前技能，下一轮重新读反馈。仿真长任务的 Infer-all 与 ERRA 分别 Plan `55/91%`、Task `46/81%`；低层完全执行已被计入 Plan 的理想假设，不能当实际完成，且去触觉也改变输入权限。新名词与动词同时变时规划有明显反退；只保留普通物体仿真和传感条件。

### [Efficient Deduplication and Leakage Detection](https://arxiv.org/html/2304.02296v1)

v1 §§3–4/Table 2：原验证集 60,317 张中 56,368 张（93.45%）在训练侧有同感知指纹；按训练集分母是另一个比例，旋转及翻转再匹配也有独立分母。匹配表示感知指纹相同而非文件逐字节相同。重新划分也改变样本人口；不作通用重打分或其他任务性能结论。Ch27 已区分精确与近重复、训练暴露和 benchmark overlap，并在多模态去重中要求复查跨载荷关联，阈值命中本身不授权保留或删除；此数据集的比例不改变该论证。

### [BESO](https://arxiv.org/html/2304.02532v1)

v1 §§III–V：离线从普通轨迹学条件动作 score，推理只换求解器／采样预算。Relay Kitchen 与 Block-Push 用 20 seeds 比较，三步是作者这些仿真可用点；同 BESO 比采样器时 Heun 的高阶不自动占优，随机性与步数能改变结果。外层交互、策略刷新、控制器及实际墙钟须另验；不是现实执行许可。

### [Generative Novel View Synthesis](https://arxiv.org/html/2304.02602v1)

v1 §§3–4/Table 1：构造共享的隐式 3D 特征、按给定相机渲染条件，再给二维扩散模型；去几何条件的 FID `16.68`，full `6.47`，但回归 PixelNeRF 的 PSNR `23.2` 仍高于 full `20.7`。遮挡区可多解，已给相机不代表模型估出了标定，图像质量亦非独立几何或数量真值。

### [ENTL](https://arxiv.org/html/2304.02639v1)

v1 §§3–5：交替空间及时序注意力，未来帧由动作与当前观测条件化；定位和模仿头使用各自允许的历史。PointNav 1M frames 与更多数据且有 depth 的 PPO 不等数据或传感权限；定位或未来帧的单项效果不能授权部署、真实因果或预测状态冒充环境观测。

### [ViT 检测训练与推理边界](https://arxiv.org/html/2304.02186v1)

v1 §4.4/Table 9：作者同 T4 配置比较 PyTorch／TensorRT 的 FP32 `187/148 ms` 与 FP16 `98/62 ms`；仅用框架计时替代引擎并不成立。配置、形状、精度和闭源数据固定于该试验，不采所谓 63% 总体宣传，不作实际车载部署保证。

### [CDD-ICM](https://arxiv.org/html/2304.02192v1)

v1 §§3/4.5/Table 2：每轮联合前图和修改文字，辅助目标与额外 guidance 分开。CoDraw F1 `89.05`、去 ICM `75.86`、去 ICM Guidance `87.69`；这些开关还改变训练或计算路径。用每轮真图代替自产前图的 oracle `92.51`，不证明真实多轮能避免误差积累。

### [Document-level Machine Translation](https://arxiv.org/html/2304.02210v1)

v1 Tables 4/7–8：约定篇章译文上，自动 d-BLEU 与真人判断可反向；对比选择的部分现象 GPT-4 仍低于 DocRepair，母语者各读 100 个样例时，解释对与选择对不是同一事件。保语言对、体裁、模型版本、输入长度和人评耗费；解释不证模型正确利用上下文的因果。

### [ParroT](https://arxiv.org/html/2304.02426v1)

v1 §§2、4/Tables 3–4：对同源句引入人评排位以及标出错误处的较差译文，推理可附错误级别条件。无 hint 在少量方向略好，“no error”在所测数据提高部分指标但仍有命名实体翻译错误；模型另训 Alpaca 和常规双语样本，不能都归到错误标签。不混后续版本的 API 说明。

### [句嵌入随机投影压缩](https://arxiv.org/html/2304.02481v1)

v1 §§2–4：随机投影符号位作为线性分类的输入，英文/德文若干任务各重训线性头；直接以压缩嵌入比较句子相似性是另一任务、损失不同。理论存储仅按每分量位数计，不是实际索引格式或传输时间；不作加密、不可逆性或统一语义保真主张。

### [MMVC](https://arxiv.org/html/2304.02273v1)

v1 §§3、4.3/Tables 2–3：按预测残差稀疏度选择 dense 或 sparse 码路，把密度地图和模式号算进码率。Kinetics 约 0.165 bpp 下报告的额外 `23.9%` 限多预测模式共同启用的工作点，不能归为普遍同画质或无解码开销。保同码率的 PSNR/MS-SSIM 分治，不取实际示例媒体。

### [GP 自蒸馏](https://arxiv.org/html/2304.02641v1)

v1 §§3–5：点预测成为下轮伪标签仍在原 Gaussian prior 下重新拟合；保完整后验则将前次条件均值与协方差进入下一先验。回归的指定 Gaussian 噪声情况才解析，分类还要近似后验；原观测再次参与不等新增独立数据。限普通 GP 回归和分类下的结果，不外推神经网络可靠性。

### [ChatGLM P-Tuning 当窗公开更新](https://github.com/zai-org/ChatGLM-6B/blob/fd3d40fa9f90194b2fa754d9e0c5ac66ce33b817/ptuning/main.py)

三次[实际公共主线](../_sources/daily-20230407/DISCOVERY.md#本窗机构与同家族材料)中，`28241161681` 改句 BLEU smoothing；`28248183137` 能拼历史，但 eval 非空历史可把外层样本索引遮盖，训练目标索引不从该处分支；`28251775362` 调 tokenizer 构造边界，不能假定对已含特殊 token 的输入完全等价。现有 Ch66 明定评分版本与评估单位，不另立机制。原件只支持静态行为，不证已运行评估或增强多轮能力。

### [Undivided Attention v2](https://arxiv.org/html/2012.11881v2)

Replace #264。先前版已有删 BERT 中间层的预训练／微调配对，新版 §4.4 增 EWT 依存 UAS。读得出指定句法关系和保住问答分数是两个实验，不由探针或旧时差推出任意 LLM 可删这些层。

### [Diffusion Schrödinger Bridge v5](https://arxiv.org/html/2106.01357v5)

Replace #268。v4 §3.4 将联合迭代的 TV 收敛作为条件；v5 对理想连续迭代在 A1 等条件下给出相应结论，用以识别目标桥。不把条件从原定理删除，也不借此认证有限步近似训练、算法速度或成像质量。

### [XKD v4](https://arxiv.org/html/2211.13929v4)

Replace #335。v4 Table 8 显式分报画面、音频和联合的线性读出，Kinetics-Sound 同联合评价 `81.2/78.8`（分支／共享），不因共享参数直接批准无损。仅核文本证据及这些数据／模型，未听媒体，不采用音乐。

### [MAGVIT v2](https://arxiv.org/html/2212.05199v2)

Replace #352。v1 Eq. 3–4 已以干净 `z_i` 为重建监督；v2 §3 修正 input/target 文字并明确被选 supervoxel 覆盖已有条件时沿用条件 token、否则用 `[MASK]`。仅承认读法影响另行复现，不声称改变了作者训练目标、已知旧结果作废或结果提升。未将术语换名、已有原表或当天 SAM 纸本重复计入。

## 5. 缺口与下一步

**本窗终态保留项。** §2 未恢复的目录不用于正面证据、Books 或无遗漏断言。取得裁到 UTC 04-05 16:00 至 04-06 16:00（右端不含）的第一方原件或具名公开事件，才定点重开对应机构；混元仅用户撤销暂停后重开。

## 6. 复核

复核者：主协调，非本日报作者

结论：通过

[独立准入](../_sources/daily-20230407/ADMISSION_INDEPENDENT.md)与[整日独立复核](../_sources/daily-20230407/FINAL_INDEPENDENT.md)核对当窗原榜与机构范围、20 项的实际证据和处置、四个修订的前版差额。复查具名影响及代表性排除，不宣称全榜逐项核验。Ch17、Ch27 的覆盖已按回执定位，未改 Books。
