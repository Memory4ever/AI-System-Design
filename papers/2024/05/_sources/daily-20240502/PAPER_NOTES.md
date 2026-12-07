# 论文精确版本、公告和筛选判定

[回日报](../../02/README.md) · [原始来源](SOURCE_EVIDENCE.md)

## 入选原件

原榜位置都是北京时间 05-01 的同一历史单页，全量入口和公告演算见来源记录。v1 归论文公开角色。历史版本差额另行见报告。

| 原榜位置 | 精确作者正文 | 本次比较 |
| --- | --- | --- |
| New #18 | [Credible, Unreliable or Leaked?: Evidence Verification for Enhanced Automated Fact-checking 2404.18971v1](https://arxiv.org/html/2404.18971v1) | 将引用源可信度、可核证据与事后 fact-check 标签泄漏分开，避免事后判定被当作发生前证据。原件 149,390 bytes，SHA256 `1cf1b54ebbe6cf53cb2674f3d23fd0cb238e7ac3e30421e3346242163eda8c49`。 |
| New #26 | [Markovian Agents for Truthful Language Modeling 2404.18988v1](https://arxiv.org/html/2404.18988v1) | 把可见推理轨迹变成接收模型唯一可读的历史接口，使轨迹是否携带解题信息可被干预检验。原件 319,189 bytes，SHA256 `9dc1a0d1a4a18172c524c2bb37e8856af5e8dba89b8d1a96990d0b4a13a1b075`。 |
| New #43 | [A Framework for Real-time Safeguarding the Text Generation of Large Language 2404.19048v1](https://arxiv.org/html/2404.19048v1) | 将可替换外部 validator 置于解码候选接受之前，并分别测验证调用、生成质量与防御边界。原件 314,777 bytes，SHA256 `66bf1a95336430b9777e8bd2a4ff71230d8551cc6c4b68b336be2abeb37c6762`。 |
| New #46 | [Plan of Thoughts: Heuristic-Guided Problem Solving with Large Language Models 2404.19055v1](https://arxiv.org/pdf/2404.19055v1) | 用模型的状态评价作为在线树搜索启发式，替换固定宽度或深度的计划展开。原件 398,416 bytes，SHA256 `0e4e895e3c284db7bda6a33a2e6ed8955a029b6f2977441fb3de8def43e51886`。 |
| New #51 | [HELPER-X: A Unified Instructable Embodied Agent to Tackle Four Interactive Vision-Language Domains with Memory-Augmented Language Models 2404.19065v1](https://arxiv.org/html/2404.19065v1) | 分别比较按任务检索提示与跨任务共享样例，检验原工具接口能复用到哪些互动任务。原件 638,179 bytes，SHA256 `b0d80da4cb74bbbb1839b13d7a561019813c78e126934458ba9747b9592633fb`。 |
| New #77 | [Accelerating Production LLMs with Combined Token/Embedding Speculators 2404.19124v1](https://arxiv.org/html/2404.19124v1) | 以 target 末隐藏状态与上一草稿 token 一起决定后继草稿，改变独立预测头的条件连接。原件 117,757 bytes，SHA256 `efcf0832aa111b2503429fa85ac464039dc9a5d71e28c3ed11bb020c012842da`。 |
| New #79 | [Q-GroundCAM: Quantifying Grounding in Vision Language Models via GradCAM 2404.19128v1](https://arxiv.org/html/2404.19128v1) | 用峰值命中之外的不确定性、区域比率等检查定位图，避免不同归因图被单个 point 分数排序。原件 200,318 bytes，SHA256 `085c86c5bfe6c5449f0bc8b0eec32c0ff7f3d2d50ddff8e51f080c1802b9f2e1`。 |
| New #81 | [Integrating Present and Past in Unsupervised Continual Learning 2404.19132v1](https://arxiv.org/html/2404.19132v1) | 将当前数据的学习、历史特征稳定与跨阶段判别给不同投影空间，检验单空间冲突。原件 625,926 bytes，SHA256 `c2936cab557650c82a2a8b9522c3ccfd22ac89bb9074c7ce21cea4450906024c`。 |
| New #99 | [Explicit Correlation Learning for Generalizable Cross-Modal Deepfake Detection 2404.19171v1](https://arxiv.org/html/2404.19171v1) | 将音画匹配信号与单模态表观特征拆开，用跨来源评价测合成检测器的迁移边界。原件 131,403 bytes，SHA256 `bc9ea09e946f9bda12379d74700bd2c66ef32f1b98ef735ce061e8e6468f06aa`。 |
| New #104 | [MACO: Exploring GEMM Acceleration on a Loosely-Coupled Multi-core Processor 2404.19180v1](https://arxiv.org/html/2404.19180v1) | 把 GEMM 数据分块、精度模式与多核调度写入有限 tile 指令接口，观察计算与数据流耦合。原件 106,818 bytes，SHA256 `df1c87d55352b58f6ed333f7c461f1bf5a702b5bf2494b6fb0ea600b0f2740ff`。 |
| New #113 | [AdaOper: Energy-efficient and Responsive Concurrent DNN Inference on Mobile Devices 2404.19209v1](https://arxiv.org/html/2404.19209v1) | 用运行时能耗估计选择局部算子分割，分别核对异构并发的时延和整机能耗。原件 42,361 bytes，SHA256 `42fd30c391eee2fc7a8c287baa22f807c83b0525d302bf834118623c2f2dd566`。 |
| New #122 | [Espresso: Robust Concept Filtering in Text-to-Image Models 2404.19227v1](https://arxiv.org/html/2404.19227v1) | 把生成器保留与下游概念识别分开，对比防御成功和正常概念误拒的取舍。原件 804,675 bytes，SHA256 `76dca02d0d394c07aa6f056ca7d2a5b350e51d17146b0df998e562201ad16c0d`。 |
| New #123 | [Understanding Multimodal Contrastive Learning Through Pointwise Mutual Information 2404.19228v1](https://arxiv.org/html/2404.19228v1) | 用对称对比目标的理想 PMI 最优相似度推导下游线性读出条件，并比较非线性集合核。原件 685,192 bytes，SHA256 `862d4518d555150d78cd1c4b1f9d2a5221e3518a194e3c35ecaeb111cdb10c1a`。 |
| New #124 | [GRAMMAR: Grounded and Modular Evaluation of Domain-Specific Retrieval-Augmented Language Models 2404.19232v1](https://arxiv.org/html/2404.19232v1) | 以同一 SQL 语义生成多种措辞，把知识缺口与检索／生成鲁棒性拆开评估。原件 219,992 bytes，SHA256 `d3b25565b04a1f9366e86ccd9535412a366dafa1cd4d39a7353e33308c83bb21`。 |
| New #131 | [HydraLoRA: An Asymmetric LoRA Architecture for Efficient Fine-Tuning 2404.19245v1](https://arxiv.org/html/2404.19245v1) | 在异质适配数据上用共享输入因子 A、分支输出因子 B 与软路由限制更新族。原件 230,763 bytes，SHA256 `8cc6dabb3b45803f0fd84c8bf0c39910bbf11567ff1d5b744f231ce62d5a8a0a`。 |
| New #134 | [Transition Rate Scheduling for Quantization-Aware Training 2404.19248v1](https://arxiv.org/html/2404.19248v1) | 以离散权重跨格占比反馈潜变量步长，使学习率计划和实际整数权重变动分开可测。原件 505,232 bytes，SHA256 `24e6263300ec0d0ddc9d9c0cecc39060179674e79dfc4fb1fb732e7b331e96c7`。 |
| New #144 | [High dimensional analysis reveals conservative sharpening and a stochastic edge of stability 2404.19261v1](https://arxiv.org/html/2404.19261v1) | 将 full-batch Hessian 最大特征值边界与小批 SGD 二阶矩稳定性分开。原件 655,379 bytes，SHA256 `9829f7968c907063184367278c365b382dab49bb2d2a914da3fab0401021d51a`。 |
| New #146 | [DiffuseLoco: Real-Time Legged Locomotion Control with Diffusion from Offline Datasets 2404.19264v1](https://arxiv.org/html/2404.19264v1) | 多技能离线扩散策略用动作窗口和滞后观察适配实测控制，并报告动作频率与重规划成本。原件 334,203 bytes，SHA256 `8839f07d72afa4f0211941e3c6fb086f207a720d734b74bc751b06e22d1bccb0`。 |
| New #156 | [Approximate Nearest Neighbour Search on Dynamic Datasets: An Investigation 2404.19284v1](https://arxiv.org/html/2404.19284v1) | 把动态索引更新批量和频率加入近似检索评估，并反证静态性能排序直接适用。原件 286,267 bytes，SHA256 `a12af91e5f4b368bd4aabe047ecff5d8e16755c6205772f5783152d5c6d8d044`。 |
| New #158 | [Revisiting the Adversarial Robustness of Vision Language Models: a Multimodal Perspective 2404.19287v1](https://arxiv.org/html/2404.19287v1) | 把单模态防御的作用域与图文联合变化分开测，测训练约束对干净和扰动表现的不同影响。原件 328,425 bytes，SHA256 `29438c4bcbf65463dba03b4a27831a48323d768630ef998d14f8cbea84a59f8b`。 |
| New #160 | [On Improving the Algorithm-, Model-, and Data- Efficiency of Self-Supervised Learning 2404.19289v1](https://arxiv.org/html/2404.19289v1) | 单增强实例辨识更正历史特征更新，再用分布平方根目标增强稀疏刷新下的局部学习信号。原件 383,208 bytes，SHA256 `d2e6380c66a3fc323fc376e4148d0f07f31c5e8ed872498fc6f302836be50b62`。 |
| New #177 | [Knowledge Distillation vs. Pretraining from Scratch under a Fixed (Computation) Budget 2404.19319v1](https://arxiv.org/html/2404.19319v1) | 把 teacher 前向计进预算后，区分普通蒸馏、高级中间监督和重复数据下的蒸馏收益。原件 136,246 bytes，SHA256 `fbf79bd4cfd16e2a4ac4332105101ff59062c32439010619aa955678ea1a262d`。 |
| New #182 | [Fusing Depthwise and Pointwise Convolutions for Efficient Inference on GPUs 2404.19331v1](https://arxiv.org/html/2404.19331v1) | 用融合减少 depthwise 与 pointwise 之间写回 HBM，但须重新检验片上访存与重复计算。原件 231,100 bytes，SHA256 `b8840f83c429c4a270676f82bc0a6c75147498f4310895addc427b6ae80af048`。 |
| New #184 | [StablePT: Towards Stable Prompting for Few-shot Learning via Input Separation 2404.19335v1](https://arxiv.org/html/2404.19335v1) | 将 hard prompt/输入在冻结 encoder 编码、soft prompt 作查询，再分别看模板与初始化对小样本的方差。原件 343,014 bytes，SHA256 `a38a0b33b705b91e2a77e6e9ec4d70676c1c68226f10b6609ef04cba64218186`。 |
| New #218 | [Countering Reward Over-optimization in LLM with Demonstration-Guided Reinforcement Learning 2404.19409v1](https://arxiv.org/html/2404.19409v1) | 用示范的奖励读出定义目标误差，改变 RL 对可被无限放大的单代理分数的追求。原件 337,949 bytes，SHA256 `b51f4fc890fec7b2c1adb608087f3463b56f62a88ed9a9d05f200bf5f2c378b0`。 |
| New #227 | [Lancet: Accelerating Mixture-of-Experts Training via Whole Graph Computation-Communication Overlapping 2404.19429v1](https://arxiv.org/html/2404.19429v1) | 把 MoE 重叠扩展到同图 non-MoE 计算和反向权重梯度，联合检查 partition 合法性和 collective 时序。原件 220,169 bytes，SHA256 `ba59813309229bae6a80eea9f9dbc7419b27245d5160857d5fc6fbd60f468866`。 |
| New #230 | [Can Large Language Models put 2 and 2 together? Probing for Entailed Arithmetical Relationships 2404.19432v1](https://arxiv.org/html/2404.19432v1) | 把孤立数字事实、世界真值关系和使用模型自身数字所得的一致性分账。原件 92,280 bytes，SHA256 `b7022b722293cdb0b29cc2d286a6a0cc966766ed88c6bc9b589954b4f5610aee`。 |
| New #247 | [TwinDiffusion: Enhancing Coherence and Efficiency in Panoramic Image Generation with Diffusion Models 2404.19475v1](https://arxiv.org/html/2404.19475v1) | 将当前重叠一致性与邻近非重叠区域的边界优化连起来，并错开各步裁剪以填大 stride 的间隙。原件 185,944 bytes，SHA256 `d420017d725d6a457003487d335ac43b9ec49ad681118c04c18f18e5102de30a`。 |
| New #259 | [A Unified Theory of Exact Inference and Learning in Exponential Family Latent Variable Models 2404.19501v1](https://arxiv.org/html/2404.19501v1) | 用观测似然对数正规化项在隐充分统计量上的仿射形式，确定何时可保同族先验和后验。原件 771,265 bytes，SHA256 `b42d01c4befaebe476f5b20dea8774dede747e1b02dfae3b72957793a9786790`。 |
| New #285 | [Extending Llama-3's Context Ten-Fold Overnight 2404.19553v1](https://arxiv.org/html/2404.19553v1) | 用少量合成长序列延伸特定 Llama-3-8B-Instruct，分别查长检索和短问答回归。原件 59,339 bytes，SHA256 `4cb613083a747a44481676b66f54f0ee773c5653e18eaadf7056d7ffa8b27dec`。 |
| New #288 | [RepEval: Effective Text Evaluation with LLM Representation 2404.19563v1](https://arxiv.org/html/2404.19563v1) | 把 LLM 生成质量判别变成取 layer/位置与小样本投影问题，验证逐指标评分能否脱离提示输出。原件 196,763 bytes，SHA256 `94d61d01b30afde6486e386fea831cd35a66df0e9a0a0bb47ecda747a650b757`。 |
| New #321 | [SpComm3D: A Framework for Enabling Sparse Communication in 3D Sparse Kernels 2404.19638v1](https://arxiv.org/html/2404.19638v1) | 先定位被消费的数据单位，再分别结算稀疏通信载荷、索引和打包成本。原件 270,587 bytes，SHA256 `e8f73ebe71c3fe0463774aefe7d2152c80e7f3eb8bb609092d7cd30647e35ced`。 |
| New #344 | [GS-LRM: Large Reconstruction Model for 3D Gaussian Splatting 2404.19702v1](https://arxiv.org/html/2404.19702v1) | 从 2–4 张已知位姿图直接用像素级 Gaussian 读出物体与场景，减少显式三维中间状态的依赖。原件 215,196 bytes，SHA256 `98dcb06d2f74bb99841fab6ed3da895c50c2b4de1ff5ca42e579b205b3c02f08`。 |
| New #345 | [When to Retrieve: Teaching LLMs to Utilize Information Retrieval Effectively 2404.19705v1](https://arxiv.org/html/2404.19705v1) | 把是否查外部上下文变成可训练且可计价的动作，并比较问题流行度规则与同模型固定路由。原件 160,977 bytes，SHA256 `db000a1c719cab69cd7096e86716d541a72151b549bbb5a9f53101dba317174d`。 |
| New #359 | [Iterative Reasoning Preference Optimization 2404.19733v1](https://arxiv.org/html/2404.19733v1) | 用当轮政策生成带正确性差的成对轨迹，再将 chosen NLL 加到相对偏好目标约束绝对概率。原件 145,747 bytes，SHA256 `f466456840951b53dbd03d3c5141a2695b9181c44b82917817d503c0b904bf40`。 |
| New #361 | [Better & Faster Large Language Models via Multi-token Prediction 2404.19737v1](https://arxiv.org/html/2404.19737v1) | 为同一因果前缀增加不同 horizon 的独立目标并逐头回收词表张量，拆开训练监督与推理提交。原件 457,094 bytes，SHA256 `ad7f5d9206a6f08e427cc9b43845703d3d93bf96416b88f3f49b600713685d27`。 |
| New #370 | [DOCCI: Descriptions of Connected and Contrasting Images 2404.19753v1](https://arxiv.org/html/2404.19753v1) | 用相近画面的区别性长描述让语料和评价都覆盖关系、计数与局部细节。原件 236,842 bytes，SHA256 `886bc0740c7b345aa37d783352ea1b1c69183f5fb1874fd6b3550774a3a495fe`。 |
| New #372 | [KAN: Kolmogorov-Arnold Networks 2404.19756v1](https://arxiv.org/html/2404.19756v1) | 首次列入本窗 arXiv 正文的可检验内容是把可训练非线性移到每条输入输出边，并量化小数据拟合与复杂度。原件 719,212 bytes，SHA256 `715af7d4e9959829d6e87046bbe45064eef325b346d520485f0a0d56844b5a2e`。 |
| New #373 | [Invisible Stitch: Generating Smooth 3D Scenes with Depth Inpainting 2404.19758v1](https://arxiv.org/html/2404.19758v1) | 用老视角已构建深度作为新视角 completion 的条件，并把生成几何质量单独放到有真值的测试里。原件 177,478 bytes，SHA256 `aedd9438ee0f220e91dedd55472ab1b45a2e51c80d671106afd2e1f5619ee2a1`。 |
| New #374 | [MotionLCM: Real-time Controllable Motion Generation via Latent Consistency Model 2404.19759v1](https://arxiv.org/html/2404.19759v1) | 将潜空间动作一致性蒸馏和空间轨迹控制分开学习，比较质量、控制误差与一步延迟。原件 336,184 bytes，SHA256 `b6aee88a35d4a4a12443370e1e0c21ab892faea83f5e814f2bbca4b38d19c6ba`。 |
| New #375 | [Lightplane: Highly-Scalable Components for Neural 3D Fields 2404.19760v1](https://arxiv.org/html/2404.19760v1) | 将射线上离散采样的实际中间量受控留存或重算，同时暴露 Render 与 Splatter 两种方向的梯度边界。原件 351,884 bytes，SHA256 `0c664d7631adf11493243f03b1b60de9c9e46e79faf1ea2bd20cb8c2674c7f9a`。 |
| Replacement #466 | [Towards Accurate Post-training Quantization for Diffusion Models 2305.18723v4](https://arxiv.org/html/2305.18723v4) | Diffusion PTQ v3→v4 补充 timestep 主动采样校准策略的解释和与随机／启发式比较，重新限定分组误差。 [前版](https://arxiv.org/html/2305.18723v3)。原件 356,017 bytes，SHA256 `3752be3c6320537c485859082b2fcee781cb17fd03bd6558ab9144240fb094d6`。 |
| Replacement #489 | [ComPile: A Large IR Dataset from Production Sources 2309.15432v2](https://arxiv.org/html/2309.15432v2) | ComPile 增添公开子集的筛选、体积与去重依赖边界，区分不可当成公开现货的全构建量。 [前版](https://arxiv.org/html/2309.15432v1)。原件 222,516 bytes，SHA256 `adc0cbeec0419fe022d64c816b18d5e2e3b70392296f4f6abae457d34fdf2129`。 |
| Replacement #498 | [CacheGen: KV Cache Compression and Streaming for Fast Language Model Serving 2310.07240v5](https://arxiv.org/html/2310.07240v5) | CacheGen v4→v5 把 H2O/LLMLingua 也量化后重作比较，收窄带宽和首 token 结论。 [前版](https://arxiv.org/html/2310.07240v4)。原件 275,368 bytes，SHA256 `abc817673092a32557a4e6d4c86c5d9495d79d78e411428c084a35274a7a3756`。 |
| Replacement #525 | [SimAC: A Simple Anti-Customization Method for Protecting Face Privacy against Text-to-Image Synthesis of Diffusion Models 2312.07865v2](https://arxiv.org/html/2312.07865v2) | 在原防护核心之上增充适用性、图像质量和身份保护有效性不能同单项分数替代的实验讨论。 [前版](https://arxiv.org/html/2312.07865v1)。原件 417,015 bytes，SHA256 `88497d5ac8aa6cbfb8882273ccc7e6eface0a1e5ee509e27c627fcc6859c8e85`。 |
| Replacement #555 | [Do Diffusion Models Learn Semantically Meaningful and Efficient Representations? 2402.03305v2](https://arxiv.org/html/2402.03305v2) | 将二维扩散玩具任务的因子化失败从无条件结论收窄为小架构和训练人口下的解释。 [前版](https://arxiv.org/html/2402.03305v1)。原件 139,309 bytes，SHA256 `fbad320020cab72bf9f19b1a66b4264172e26f0b3f3dc53211e80316dbd6d51b`。 |
| Replacement #609 | [Inference-Time Rule Eraser: Distilling and Removing Bias Rules to Mitigate Bias in Deployed Models 2404.04814v2](https://arxiv.org/html/2404.04814v2) | 追加训练人口失衡程度的防御对照和重复统计，检验旧修正的成功是否依赖单一基座分布。 [前版](https://arxiv.org/html/2404.04814v1)。原件 552,516 bytes，SHA256 `45fb5ea9215e4ab51d6cd127c6140860bbd2b041a5130e1df6eec809e3cf0785`。 |
| Replacement #632 | [Evidence from counterfactual tasks supports emergent analogical reasoning in large language models 2404.13070v2](https://arxiv.org/html/2404.13070v2) | 增加不同底座训练数据截止期、替代字母表及无工具条件对照，收窄对反事实类比的解释。 [前版](https://arxiv.org/html/2404.13070v1)。原件 126,012 bytes，SHA256 `c0c07d25b7aaf3db4c49529bb6a8c7920ec812606d446878e4c9450c05abf9e4`。 |
| Replacement #641 | [How Far Are We to GPT-4V? Closing the Gap to Commercial Multimodal Models with Open-Source Suites 2404.16821v2](https://arxiv.org/html/2404.16821v2) | 对已有多模态报告补 OCR 比较行和多图对话的定性原件，明确训练单图与测试多图区别。 [前版](https://arxiv.org/html/2404.16821v1)。原件 496,301 bytes，SHA256 `025793011bda9aa9540d4fa3ef874e2c101f716e0c9e3937eaf9e85e4a398e21`。 |
| 表外作者项目 | [05-01 原项目页](https://web.archive.org/web/20240501082459id_/https://storydiffusion.github.io/)及同日 Methods 两图 | 作者图证和展示。非完整实验。 |

## 排除、修订信号和边界复查

| 原始身份 | 理由 |
| --- | --- |
| New #2 2404.18933、Cross #380 2404.18981、#387 2404.19116 | 医疗预测、定位、药物研究等宽类命中，未提供本主线有证的可转移机制。 |
| New #23 2404.18978、#49 2404.19063 | 教育文字环境及金融问答套件有特定工作点。前者在题摘中使用反馈和模型，未给出超出该教学台架的控制改变。后者分任务收集和排名，未给协议盲点的因果对照。 |
| New #118 2404.19221 | 原榜标 2023 CoRL Workshop 同核，定点身份和应用机制没有足以改变当日角色的新内容。 |
| New #94 2404.19159、#103 2404.19178 | 语言资源/模型共同变化与人类阅读计时相关分别属于数据和心理语言学局部；不以人体指标相关推出新主干统一优劣。 |
| New #112 2404.19205 | 真实/渲染表格及 QA 有新数据，但金融单位被从 relaxed 指标排除，人工与生成混合也改变比较。检查 §2 与真实/合成说明后不把比赛排序当稳健性增量。 |
| New #24 2404.18982、#61 2404.19094 | 前者用作者自设的言语和视觉说明题评估解释性表现，原稿的任务结果与一般因果正确性之间未建立独立验证。后者用当前模型做符号函数发现，属于当前暂缓的 AI for Science，未发现独立系统增量。 |
| New #165 [Octopus v4](https://arxiv.org/html/2404.19296v1) | [当日以前原模型卡](https://huggingface.co/NexaAIDev/Octopus-v4/blob/4a0a5dfd1210bed225cd732ec5b48f15a7755ff2/README.md) 04-30T05:30:10Z，已有同一 v4 功能 token、3B 主节点和 MMLU。原权重提交 98fae23ee0343a8ff554b1f89ce4f71797f4b653 更早在 04-29T19:24:39Z。论文扩图中主从节点和传输例子，§4 仍以同核心被选模型、MMLU 为主，无跨设备开销/多步授权的独立对照。仅记录后到版本。 |
| Replacement #544 [CKA v4](https://arxiv.org/html/2401.11824v4) | 精确 v3→v4 差异为署名单位、版本戳和附表引用字样。核心表、方法及性能未变，既有证据不重复计。 |
| New #156 2404.19284 | 同日纳入。更新频率是影响 RAG 索引选择的真反证，对照近似召回、查询和可比更新，不把此工作一并排除为普通 ANN 分类。 |
| New #207 2404.19382、#224 2404.19420、#295 2404.19582、#302 2404.19597、#323 2404.19640 | 身份与防御相关性检查。中心以攻击或规避为目的，关闭操作层，不提取、复写或测试攻击流程。 |
| New #150 2404.19276、#316 2404.19630、#349 2404.19713 | 特殊无人机探测、天气预测、临床模拟不进入主线证据。系统类比不构成新材料。 |
| New #251 2404.19484、#353 2404.19719 | 前者短文的计算拟合没有把模型容量、样本预算和重复数的混杂清开，不能据图 1 改写 compute optimal。后者的 NTK/μP 是教学推导，未给替代结论或新独立定量检验。 |
| New #253 2404.19486 | 只查防御条件。分类保真结果与实际隐私泄漏认证不同。切片与随机排列后的受测任务保持，不能证明主体不可重识别，原文实际风险和主线证据不足。 |
| New #279 2404.19543、#332 2404.19664 | RAG/RAU 与通用机器人视频学习综述，仅分类和已有方法跨度，不将汇总当本日新设计对照。 |
| New #347 2404.19708 | 只核可靠性口径。相关性与特定人评不能把局部稳定诊断当真实概率或可靠性保证。主动诱导行为不处理。 |
| Cross #394 2404.19230、#419 2404.19739 | 医药化学/分子生成支线，同时保留原榜 Cross 角色。无相关主线判定，也不作双用途实现。 |
| Replacement #511 2311.07614v3、#530 2312.12135v2 | 当窗作者撤回，原榜明示改研究方向和因基本结果需更正。两版本均不入选、评分或进入 Books。 |
| Replacement #636 2404.15206v2 | 最新官方 v3 撤回且公开说明需补实验确认旧核心主张。对读 v1→v2 的公式分拆支持方法文本变化，中心一致性主张失去依据，未为旧版本保留正结论。 |
| Replacement #566 2402.12147v3、#570 2402.12712v3、#615 2404.07017v3 | 准入信号定点读两版。分别是致谢伙伴、项目资助与版本封面／录用更新，方法和相应同表数据保持。 |
| Replacement #573 2402.14846v3、#580 2402.18012v2 | v2→v3、v1→v2 清洗全文文本各仅版本戳差异。保前公开核心及具体不判断新闻用语。 |
| Replacement #605 2404.02113v2、#616 2404.07544v2、#647 2404.17918v2、#657 2404.18533v2 | 作者等贡献说明、删除一段引用语病、GitHub 目标路径和版本戳是实际差异。后代版本不能反推当日新增。 |
| Replacement #596 2403.10731v2、#648 2404.18081v2 | 主要变化为引用排版和作者／机构标注，原对照或 ComposerX 音乐代理流程未实质提升。 |
| Replacement #631 2404.12994v2 | 对读用户反馈评估段及相同测试。主要移动实际例子到在线附录并明确把标注任务分配给 LLM 取决于任务，没有改变本版本可支持的实验。 |
| Replacement #664 2404.18848v2 | §4.2 增补对联邦设置与参数容量的解释，模型和任务表继续同一结论。未据未隔离的解释自证改用该拆法或新稳定约束。 |
| Anthropic Team/iOS、Seed DINOISER 原目录、OpenAI 五条关联卡 | 在日期角色上分别是本日普通产品包装、2023 已有机制目录复用和日级时间冲突。身份及时间证据见 [来源附录](SOURCE_EVIDENCE.md)。 |

其余宽表按标题明确无关、仅应用或同核二次挂载过滤。上表的样本覆盖主要主题与撤回/防御/改判的具体边界，未把其余明确范围外标题声称为独立全文审阅。未恢复全量当期机构日目录。
