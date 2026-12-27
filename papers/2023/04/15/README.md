# Daily Research — 2023-04-15

**规范：** V3
**窗口：** 2023-04-14 ～ 2023-04-14
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-25T11:45:39+08:00

## 1. 结论

4 月 14 日 arXiv 三段实榜及 12 个候选家族已独立复核。Google 车队披露把真实部署数据、可控训练环境和受控回测分开；本窗 AutoBound 博客不重复计算早论文和软件。保留三条限定反例：GPU 作业 trace 不等生产节能、PEFT 参数量不等激活成本、改进布局检出不自动改进全图观感。本次无 Books 写入。

## 2. 来源覆盖

[证据范围与原始参数](../_sources/daily-20230415/DISCOVERY.md)按整个北京自然日，只认明示来源和恢复边界。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [News RSS](https://openai.com/news/rss.xml) 1492 项本窗 0；Research 顶层 CDX 本窗无捕获。 | 受阻 | News 不能代替同期 Research。 |
| SRC-ANTHROPIC | Research 固定入口同窗 CDX 空。 | 受阻 | 缺原始档或具名可日证材料。 |
| SRC-GOOGLE-AI | [精确 Blogger Atom](https://www.blogger.com/feeds/8474926331452026626/posts/default?published-min=2023-04-13T16:00:00Z&published-max=2023-04-14T16:00:00Z&max-results=50)两项；已读车队和 AutoBound、DeepMind 两个同期顶层及 [Publications 首屏](https://web.archive.org/web/20230413235439id_/https://www.deepmind.com/research/publications)。 | 受阻 | Google Publications CDX 空；DeepMind Publications 首屏 12 个下载链接均老 arXiv ID，仍有 Next，不能代同日完整目录。 |
| SRC-META-AI | [旧目录捕获](https://web.archive.org/web/20230414084957id_/https://research.facebook.com/publications/)实读首屏 5 卡与 Load More。 | 受阻 | 可见卡标称 6 月，不能用未来日标或首屏断定本窗；仍需具名原文时标。 |
| SRC-QWEN | 官方主页本窗精确 CDX 空；[通义具名首发原稿](https://www.alibabacloud.com/en/press-room/alibaba-cloud-unveils-new-ai-model-to-support?_p_lc=1)明标北京 04-11，不在本窗。 | 受阻 | 具名去重仅限该公告，缺同期技术原件或目录。 |
| SRC-DEEPSEEK | 官方主页本窗精确 CDX 空。 | 受阻 | 缺同期模型资料索引；不宣布组织零事件。 |
| SRC-MOONSHOT | Kimi 博客本窗精确 CDX 空。 | 受阻 | 缺同期可检索模型线档。 |
| SRC-TENCENT-HUNYUAN | 用户暂停，未访问。 | 受阻 | 仅解除暂停后定点重开。 |
| SRC-ZAI | Research 顶层本窗 CDX 空；[默认主支提交索引](https://api.github.com/repos/zai-org/ChatGLM-6B/commits?since=2023-04-13T16%3A00%3A00Z&until=2023-04-14T15%3A59%3A59Z&per_page=100) 200 空。[INT8 仓确切历史](https://huggingface.co/api/models/THUDM/chatglm-6b-int8/commits/main)实见窗内上传；仓页及 tree 精确 CDX 空。 | 受阻 | 04-14 字段只证明上传对象，不证明可公开访问、版本性能或首次。 |
| SRC-BYTEDANCE-SEED | [2023 年档 API](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&page_token=0&count=20&order_desc=true)的 `x-tt-locale` US/CN × 论文/博客 11/0/0/0，无下一页；`PublishDate` 北京本窗 0，邻界 02-20、05-25。 | 已检查 | 只核当前按年目录，不当同期全集。 |
| SRC-BAIDU-ERNIE | 文心博客顶层本窗 CDX 空。 | 受阻 | 非当日全档。 |
| SRC-XIAOMI-MIMO | [公司披露](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/0527/2025052700616.pdf#page=3)首开源 MiMo 推理模型为 2025-04。 | 不适用 | 只指该注册模型线。 |
| SRC-MINIMAX | 英文博客精确 CDX 200 空，中文仍 TLS 失败。 | 受阻 | 需同期目录或具名作者原文。 |
| SRC-ARXIV | [原始实榜](../_sources/daily-20230415/20230414.arxiv.20230414021604.html.gz) Fri 14 Apr，281 New / 48 Cross / 167 Replace，单页。题摘主题、确版与早源冲突见[当日记录](../_sources/daily-20230415/DISCOVERY.md)。 | 已检查 | 仅限约定主题及实际核定的修订，不作全类或全源无遗漏断言。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [AGIEval: A Human-Centric Benchmark for Evaluating Foundation Models](https://arxiv.org/html/2304.06364v1) | 2023-04-14 | 用真实公开试题对照任务与提示协议，而非凭人工构造题代理全部能力；2+2+2=6 | 标准完成 | 仅报告：混合试题人群、污染和题型代表性有界 |
| [Energy-Efficient GPU Clusters Scheduling for Deep Learning](https://arxiv.org/html/2304.06381v1) | 2023-04-14 | 作业吞吐/能耗建模与重分配一起优化 JCT 和预算；2+2+2=6 | 标准完成 | 仅报告：负载 trace 和模拟能量费用不代表生产收益 |
| [Efficient Multimodal Fusion via Interactive Prompting](https://arxiv.org/html/2304.06306v1) | 2023-04-14 | 把可训练交互置于深层，使早层无需回传；2+2+2=6 | 标准完成 | 仅报告：训练显存收益和推理成本、融合质量分开 |
| [Why Existing Multimodal Crowd Counting Datasets Can Lead to Unfulfilled Expectations in Real-World Applications](https://arxiv.org/html/2304.06401v1) | 2023-04-14 | 按可见度重分人口，检测热图单支对融合的依赖；2+1+2=5 | 标准完成 | 仅报告：数据集偏差诊断，不判一般场景融合无用 |
| [Lossless Adaptation of Pretrained Vision Models For Robotic Manipulation](https://arxiv.org/html/2304.06600v1) | 2023-04-14 | 旁路 adapter 保留冻结读口同时给控制消费者任务增量；2+2+2=6 | 标准完成 | 仅报告：保留权重不是各任务行为不退化 |
| [DiffFit: Unlocking Transferability of Large Diffusion Models via Simple Parameter-Efficient Fine-Tuning](https://arxiv.org/html/2304.06648v1) | 2023-04-14 | 在 diffusion backbone 只更新 bias 等小子集与通道缩放，核基座成本与 transfer；2+2+2=6 | 标准完成 | 仅报告：高分辨率适配的预训成本不可隐去 |
| [Diagnostic Benchmark and Iterative Inpainting for Layout-Guided Image Generation](https://arxiv.org/html/2304.06671v1) | 2023-04-14 | 以数目、位置、大小和形状 OOD 诊断布局条件，比较逐对象重画；2+2+2=6 | 标准完成 | 仅报告：检测条件、图像观感和循环成本需分验 |
| [Verbs in Action: Improving verb understanding in video-language models](https://arxiv.org/html/2304.06708v1) | 2023-04-14 | 造同时保名词而换动词的难负例，训练流改动与评价族分开；2+2+2=6 | 标准完成 | 仅报告：校准、合成代价与常规任务反侧 |
| [What does CLIP know about a red circle? Visual prompt engineering for VLMs](https://arxiv.org/html/2304.06712v1) | 2023-04-14 | 修改图上引用标记而保全图，区分条件选择与裁切；2+1+2=5 | 标准完成 | 仅报告：同模型/协议的标记性能不普适 |
| [Expressive Text-to-Image Generation with Rich Text](https://arxiv.org/html/2304.06720v1) | 2023-04-14 | 从富文本解耦区域、视觉样式和 token 强度；2+1+2=5 | 标准完成 | 仅报告：现有扩散注意图/代理不保证每个局部条件都真 |
| [Robotic deep RL at scale: Sorting waste and recyclables with a fleet of robots](https://research.google/blog/robotic-deep-rl-at-scale-sorting-waste-and-recyclables-with-a-fleet-of-robots/) | 2023-04-14 | 具名原始披露把仿真、教室、部署和回流变成可比较的数据角色；2+2+2=6 | 深入完成 | 仅报告：受控成功率与现场污染不共分母，未给安全结论 |
| [Learning Controllable 3D Diffusion Models from Single-view Images](https://arxiv.org/html/2304.06700v1) | 2023-04-14 | 用扩散分布对既有三维生成器的潜变量施加条件，保单视图训练和新视图验收的区别；2+2+2=6 | 标准完成 | 仅报告：单视图受限的先验驱动渲染不认证几何，暂无稳定新 Book 约束 |

## 4. 证据与知识整合

### [AGIEval: A Human-Centric Benchmark for Evaluating Foundation Models](https://arxiv.org/html/2304.06364v1)

v1 §§2–3 / Tables 1–3：取中英文人类考试、分选择与填空，并分别给直接与 CoT 提示。Table 2 的 GPT-4 直接 56.4、CoT 58.4 是所列任务平均，GK-Math-Cloze 16.1→15.3，非每题类都增益。人类平均 67、top 91 的基准不能认定为同一时间/样本个体对照；公开题泄漏、解码与题型不同均须隔离，不用考试概括整体智能。

### [Energy-Efficient GPU Clusters Scheduling for Deep Learning](https://arxiv.org/html/2304.06381v1)

v1 §§4–6 / Table 2、trace 实验：采每作业在不同设备数和频率的吞吐/能耗，调度时联合分配并缓解拓扑碎片；作业迁移或资源变动不是零费用。GPT2 模型表中吞吐/能耗 MAPE 0.021/0.068，1901 作业 trace 的平均 JCT 改进上界 1.57–3.39× 属模拟与具体比较，不用作生产节电或单次训练时间承诺。不同集群大小令优势改变，预测误差和配额会移到服务路径。

### [Efficient Multimodal Fusion via Interactive Prompting](https://arxiv.org/html/2304.06306v1)

v1 §§3–4 / Tables 2–3：单模态早层冻结且无待更新提示，只把跨模态提示及投影置于深几层；前向早层保留，反向不跨全部层。P-LateConcat 与 PMF 训练/推理内存分别 30.82/3.43 与 12.84/4.08 GB，PMF 的更新参数反更大（2.5 vs 0.3M）。不能从少训练激活推推理更省，也不能把多任务宏平均当同协议部署。

### [Why Existing Multimodal Crowd Counting Datasets Can Lead to Unfulfilled Expectations in Real-World Applications](https://arxiv.org/html/2304.06401v1)

v1 §§4–6 / Tables 1–2：在有光/夜间人口检查光学、热图及简单双支，热图容易主导某些数据集。Drone-RGBT 上 RGB-only MAE 10.40、late fusion 7.01、deep 7.20，夜间单热在作者条件可更优；两数据集条件不同，部署须固定对齐与传感器覆盖。不能把这项受限诊断改写成隐私或真实部署证据。

### [Lossless Adaptation of Pretrained Vision Models For Robotic Manipulation](https://arxiv.org/html/2304.06600v1)

v1 §§3–4 / Table 2：带状态的旁路 adapter 消费前训练视觉表示，区别全参、冻结直读和适配；所谓 lossless 是可保留原参数路径，非最终操作等价。NFNet Metaworld 0.44/0.82/0.94、Franka Kitchen 0.12/0.39/0.42 对应冻结/适配/全参。训练数据、相机和动作协议都限制结论；不能批准任何未知环境或实际机器人安全。

### [DiffFit: Unlocking Transferability of Large Diffusion Models via Simple Parameter-Efficient Fine-Tuning](https://arxiv.org/html/2304.06648v1)

v1 §§3–4 / Tables 1–4：冻结多数 DiT 参数、对少量 affine/bias/嵌入和通道缩放调参；分辨率迁移可调整位置编码。IN512 作者表 DiT-XL/2 3.04 FID 和 1733 GPU days，DiffFit 3.02、51 GPU days 外另计 950 所用基座。Food-101 Full FT 23.08、DiffFit 同 IN256 19.50、加位置处理 19.10，但协议只限该训练与下游；不许把参数量减少写成采样快或前置训练是零。

### [Diagnostic Benchmark and Iterative Inpainting for Layout-Guided Image Generation](https://arxiv.org/html/2304.06671v1)

v1 §§3–5 / Tables 2–3、6：不同 OOD 轴分测，逐对象 inpaint 并保已完成的上下文，让布局控制变成序列而非一次多对象生成。LayoutBench 平均 AP/AP50 LDM 9.9/29.0、IterInpaint 36.5/64.1，但 shape 单项只 2.4/7.9，CLEVR FID 3.4→12.7。控制增益、填充次序、额外采样和图像整体质量分开，不拿探测器替人评。

### [Verbs in Action: Improving verb understanding in video-language models](https://arxiv.org/html/2304.06708v1)

v1 §§3–4 / Tables 1–3：用同主题、动词不同的困难负例训练视语匹配，并用词频重权降低模型靠词频猜。未校准训练 Verb H 80.5、K400 54.5，校准为 78.0/55.8、普通基线 69.9/55.6。制造负例、标注正确性与数据量不同，不能推“懂动作”或所有检索配置都提高。

### [What does CLIP know about a red circle? Visual prompt engineering for VLMs](https://arxiv.org/html/2304.06712v1)

v1 §§3–4 / Tables 1–3：在原图上加入一个局部引用标记，保持模型权重，并保裁切消上下文对照。CUB 标记消融中圆的均值 33.5、最佳 46.5，颜色/厚度本身也敏感。视觉标记选择有开发验证成本，不能由顶配得分证明所有模型看见边界、同坐标移植成功或信息真实。

### [Expressive Text-to-Image Generation with Rich Text](https://arxiv.org/html/2304.06720v1)

v1 §§3–4 / 服务端骨干固定的图示和区域 CLIP 对照：富文本标签分到颜色、字号/词强度和风格短语；用原 prompt 的注意图定位并改局部引导，不把整段富文本扁平成全局风格。区域指标按注意图 mask 后与局部 prompt 算 CLIP 分，既有自选区域局限；额外颜色引导、分支条件和采样费用不能省略，未证明相邻区域互不干扰。

### [Robotic deep RL at scale: Sorting waste and recyclables with a fleet of robots](https://research.google/blog/robotic-deep-rl-at-scale-sorting-waste-and-recyclables-with-a-fleet-of-robots/)

报告依据当期作者页及 Atom；[当前项目 PDF](https://rl-at-scale.github.io/assets/rl_at_scale.pdf)与晚一些的 [arXiv v1](https://arxiv.org/html/2305.03270v1)仅帮助识别方法和采样条件，不补当日精确字节。作者分手写启动、仿真、教室和部署回流，以 23 台车覆盖三个办公楼的 30 废物站；教室约 540k、部署约 32.5k trials。教室复刻测试的末期约 84% 平均准确率与真现场错桶污染不是同一量尺。部署分布、试错、人工准备、标注与维护均有成本，样本回流不是随机化的独立验证或现实安全保证。

### [Learning Controllable 3D Diffusion Models from Single-view Images](https://arxiv.org/html/2304.06700v1)

v1 §§3–4 / Appendix D Table 4：用预训三维 GAN 定义样本空间，在其潜变量上建有条件扩散，将单图条件和后续不同视点渲染分开。ShapeNet-Chairs 对单视图 Opt. W+，PSNR 19.30→20.16、FID 12.70→9.76；有多视图监督的 3DiM FID 6.57 更好而 PSNR 17.05，且训练监督不同。单视图输入能条件化不等恢复未观测真实几何，先验制备、扩散条件、渲染与失配回退仍付费。

## 5. 缺口与下一步

- **本窗终态保留项：** [SeerNet](https://arxiv.org/html/2304.06393v1)有 [IJCV 同名同机制早源](https://link.springer.com/article/10.1007/s11263-023-01783-0)，只列 04-13 日期，无可定北京日的首公开时刻，期刊正文具体差额未复原；有可校时的期刊原件或可审新增版本才定点重开，不以 DOI 创建时间替代。ChatGLM INT8 只在找到同期可读仓快照或版本发布正文时定点重开。其余缺日档机构仅在同期可按日期检查的正文、目录或具名事件到手后定点重开；混元仅解除暂停后定点重开。上述保留项不用于正面证据、Books 或无遗漏断言。

## 6. 复核

复核者：主协调（非本日报作者）
结论：通过

[整日独立回执](../_sources/daily-20230415/FINAL_INDEPENDENT.md)核日期、路径与三段 496 项原榜，复读 12 项确版和车队作者当窗材料、具名排除与版本差、机构与首公开保留项，并确认没有本次 Books 写入。
