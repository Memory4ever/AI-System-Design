# Daily Research — 2024-02-13

**规范：** V3
**窗口：** 2024-02-12 ～ 2024-02-12
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T18:32:12+08:00

## 1. 结论

当窗保留 42 个候选家族：arXiv 38 项（28 个 v1 公告、10 项重要修订）、llama.cpp 主线 4 项。覆盖 42 项的证据和 Books 决定均经独立核对，RoCo 和长文校准两处书稿[写后通过](../_sources/daily-20240213/INDEPENDENT_BOOKS_POST.md)。R544 v2 未新增错例分析，从当窗移出，不改变旧候选日期或 v1 证据。SYCL #5458 保留为静态兼容性修订，不是运行故障验证。机构档案和 PIVOT 仍有外部保留，完成不表示相关渠道无遗漏。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 News RSS](https://openai.com/news/rss.xml)转换 1,441 个有效日期，本窗 0，邻接 01-31/02-13；[Release Notes](https://help.openai.com/en/articles/6825453-chatgpt-release-notes)的 Memory 为 02-13 | 已检查 | 限可见 RSS 和具名发布，不代未收录渠道 |
| SRC-ANTHROPIC | [02-10 Research](https://web.archive.org/web/20240210054736id_/https://www.anthropic.com/research)和[当窗 02-12 News](https://web.archive.org/web/20240212052424id_/https://www.anthropic.com/news)均读到正文，可见最近研究为 01-14 | 受阻 | 成功读到 News 样本，未恢复当日可定日 Research 导出 |
| SRC-GOOGLE-AI | [Google 二月博客](https://research.google/blog/2024/02/)前后 02-06/02-13，[02-10 Pubs 回放](https://web.archive.org/web/20240210045957id_/https://research.google/pubs/)无当窗逐项日期；[DeepMind 切片](https://deepmind.google/research/publications/page/6/)中 PIVOT 有后窗回放，Near-Minimax 的可采样 MRP 回报分布不在本项目主题 | 受阻 | 普通 Pubs 日级目录未恢复；PIVOT 日期见 §5 |
| SRC-META-AI | [02-17 Research 回放](https://web.archive.org/web/20240217053129id_/https://ai.meta.com/research/)为精选页，非当日逐项发布 | 受阻 | 未恢复当窗 FAIR 可定日目录 |
| SRC-QWEN | [官方博客 RSS](https://qwenlm.github.io/blog/index.xml)44 条有效日期，本窗 0，邻接 Qwen1.5 02-04、Qwen1.5-MoE 03-28 | 已检查 | 限当前可见官方博客发布，不推断所有制品上传 |
| SRC-DEEPSEEK | [DeepSeek-Math 官方主线](https://github.com/deepseek-ai/DeepSeek-Math/commits/main/?since=2024-02-11&until=2024-02-13)实际 3 条，按北京日当窗 0；[主站最近回放](https://web.archive.org/web/20240222013928id_/https://www.deepseek.com/)为产品索引 | 受阻 | 指定仓已查，缺机构早期技术档案 |
| SRC-MOONSHOT | [近档 Kimi](https://web.archive.org/web/20240214200505id_/https://kimi.moonshot.cn/)读到产品容器；[平台 Blog](https://platform.kimi.com/blog)可见序列起于 05-29；[官方站点主线](https://github.com/MoonshotAI/moonshotai.github.io)当窗切片为空 | 受阻 | 两个 API 文档仓日期明细受官方限流，缺同期技术公告或具名原文 |
| SRC-TENCENT-HUNYUAN | 用户暂停，不访问 | 受阻 | 仅用户明确恢复后重开 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)历史查询近档为 2026，[ChatGLM3 官方主线](https://github.com/zai-org/ChatGLM3/commits/main/?since=2024-02-11&until=2024-02-13)近窗列表为空 | 受阻 | 指定仓结果不替代当窗研究目录或具名一手原文 |
| SRC-BYTEDANCE-SEED | [方舟 2024 变更表](https://docs.volcengine.com/docs/ark/model-release-announcement-2024?lang=zh) 02-02/02-22 邻接；[2024 论文目录](https://seed.bytedance.com/en/public_papers) US 三页实返 47/52、01-19/02-23 邻接；技术博客 US/CN 各实返 2 条均窗外，跟随 token 至尾 | 受阻 | 目录未返回的实体与未列研究发布不记零 |
| SRC-BAIDU-ERNIE | [千帆模型更新表](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/flxu4ej5u)2024 年 2 月可见当日前后 02-05/02-27；[ERNIE develop 日期切片](https://github.com/PaddlePaddle/ERNIE/commits/develop/?since=2024-02-11&until=2024-02-13)为空，[技术博客](https://ernie.baidu.com/blog/zh/)未恢复同期正文 | 受阻 | 产品更新表和指定分支不代早期研究发布 |
| SRC-XIAOMI-MIMO | [公司公告](https://ir.mi.com/static-files/ad8fe815-6b9f-4ee5-bd3c-5a83c1c76f9a#page=3)定位首个公开 MiMo 推理模型为 2025-04 | 不适用 | 仅指定技术线 |
| SRC-MINIMAX | [中文历史末页](https://www.minimaxi.com/api/news?page=9&locale=zh)实际 5 条且无下一页，最早 2024-10-23；Wayback 当窗查询博客最近捕获为 2026 | 受阻 | 需同期技术正文或可定日目录 |
| SRC-ARXIV | [全 CS 回放](https://web.archive.org/web/20240212050047id_/https://arxiv.org/list/cs/new)与共享 02:00:22 文件同 SHA-256，Mon 02-12、首尾 1–559，321/45/193。12 类并集 422；原优先标题 88、放宽题词补检命中 149（二者重叠，不是候选数） | 已检查 | 核到原榜末号，限定注册主题；确版、撤稿和排除抽检见[独立复核](../_sources/daily-20240213/INDEPENDENT_COVERAGE.md) |
| SRC-LLAMA-CPP | [主线第 1 页](https://github.com/ggml-org/llama.cpp/commits/master/?since=2024-02-11&until=2024-02-13)共 30 条跨窗，其中窗内 5 条；3 个原首批合入复用独立回执，[#5457 确版](https://github.com/ggml-org/llama.cpp/commit/4a46d2b7923be83d6019251671ee63aa1fa0d6bc.patch)仅限用法提示和 lint，#5458 宏替换改收为兼容性修订 | 已检查 | [第二批](../_sources/daily-20240213/INDEPENDENT_BATCH_2.md#5458-与-5457)已核主线边界、#5457 排除和 #5458 改判；不覆盖其它分支、编译或运行 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [LTE v1](https://arxiv.org/html/2402.06126v1) | 2024-02-12 | 将普通 FFN 分组，从软选择训练过渡到阈值硬执行；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`MODEL-FFN` [Ch16 分支重排](../../../../books/part-02-model/16-feed-forward-mlp.md#分支重排与改变函数不是一回事)已分组与跳算，Ch21 已分软训练和硬部署；原版配方留日报 |
| [RoCo v1](https://arxiv.org/html/2402.06262v1) | 2024-02-12 | 以历史波动限定可淘汰域，再按观察均值在域内排序；2 + 2 + 3 = 7 | 深入完成 | 整合：`INFER-KV-CACHE` [Ch45 结构保护之后](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#全局容量上限之前先保护结构边界)补动态保护和域内均值排序，[独立写后通过](../_sources/daily-20240213/INDEPENDENT_BOOKS_POST.md) |
| [V-STaR v1](https://arxiv.org/html/2402.06457v1) | 2024-02-12 | 正确示范训练生成器；同题好坏尝试训练独立 verifier，部署再排序；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-SFT` [Ch29 失败历史的不同监督用途](../../../../books/part-04-training-system/29-sft.md#恢复训练可看见失败历史但不模仿失败动作)已分正例生成与失败判别；独立 DPO verifier 的版本表现留日报 |
| [长文校准 v1](https://arxiv.org/html/2402.06544v1) | 2024-02-12 | 用分级正确性检验分布校准，分开相关、分布距离与选择性放行；2 + 2 + 3 = 7 | 深入完成 | 整合：`PLATFORM-EVALUATION-SYSTEM` [Ch66 二元口径之后](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#排序概率校准与放行阈值承担不同责任)补分级长答三类读数与单评限制，[独立写后通过](../_sources/daily-20240213/INDEPENDENT_BOOKS_POST.md) |
| [Sorted LLaMA v2](https://arxiv.org/html/2309.08968v2) | 2024-02-12 | 重要修订：在 v1 的嵌套层训练上增两条运行分支及反例；不重复评分 | 深入完成 | 已有覆盖：`INFER-DECODE` [Ch44](../../../../books/part-05-inference-system/44-decode.md#depth-与-session-都可以成为-decode-state)区分近似早退与补齐深层状态，`INFER-SPECULATIVE-DECODING` [Ch48](../../../../books/part-05-inference-system/48-speculative-decoding.md)已有浅层起草、完整目标验证 |
| [SliceGPT v2](https://arxiv.org/html/2401.15024v2) | 2024-02-12 | 重要修订：主校准配置及 WikiText-2 对照变化，应用新版限定质量与执行边界；不重复评分 | 深入完成 | 已有覆盖：`INFER-TENSORRT-LLM` [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md)已区分无损换基、近似降维、校准及部署回归，版本读数留报告 |
| [llama.cpp #5423：BERT embedding](https://github.com/ggml-org/llama.cpp/commit/2891c8aa9af17f4ff636ff3868bc34ff72b56e25.patch) | 2024-02-12 | 转换制品、非因果专用运行图与池化消费者一起变化；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`INFER-REQUEST-LIFECYCLE` [Ch42 执行身份](../../../../books/part-05-inference-system/42-what-happens-during-inference.md#从-deployment-artifact-到执行身份)已绑定架构、attention mode 与输出消费者；历史池化限制仅留日报 |
| [llama.cpp #5434：CUDA 多列量化选核](https://github.com/ggml-org/llama.cpp/commit/3bdc4cd0f595a6096cca4a64aa75ffa8a3503465.patch) | 2024-02-12 | 右侧列数、数据格式和设备能力共同改变选核资格；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`INFER-TENSORRT-LLM` [Ch49 候选 kernel 与成本](../../../../books/part-05-inference-system/49-tensorrt-llm.md#从候选-kernel-到带条件的成本模型)已分资格、形状与占用代价；不写旧阈值为通则 |
| [llama.cpp #5452：allocator 同步](https://github.com/ggml-org/llama.cpp/commit/3b169441dfe8e420f88d1592708cc2a871daadb9.patch) | 2024-02-12 | 后端 buffer 预算、实际分配与制品 mmap 对齐；[上游 #727](https://github.com/ggml-org/ggml/pull/727)之后的下游重要修订，不重复评分 | 深入完成 | 仅报告：当窗静态适配约束，不把 32-byte 对齐或此版失败路径推广为一般设备/执行计划规律 |
| [TS-LLM v2](https://arxiv.org/html/2309.17179v2) | 2024-02-12 | 重要修订：在旧价值搜索及预算匹配上单列预算表，新增 MCTS ORM 点和实测墙钟，不重复评分 | 深入完成 | 已有覆盖：`AGENT-PLANNING` [Ch79](../../../../books/part-07-agent/79-planning.md)分别计候选扩展、评判、真实 rollout 和墙钟；本版预算对照留报告 |
| [Mixture of Thoughts v3](https://arxiv.org/pdf/2310.03094v3) | 2024-02-12 | 重要修订：旧弱强级联新增批量、校准及事实问答反侧，不重复评分 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#排序概率校准与放行阈值承担不同责任)已分校准与选择性放行；批量条件和策略费用留报告 |
| [AutoPlanBench v2](https://arxiv.org/html/2311.09830v2) | 2024-02-12 | 重要修订：相同 12 域增可行动作随机和符号 BFS，对齐评测反侧，不重复评分 | 深入完成 | 仅报告：对照支持该基准的状态信息优势、分母与难度解释，不足以把具符号状态的穷搜对照泛化为部署结论 |
| [AST-T5 v2](https://arxiv.org/html/2401.03003v2) | 2024-02-12 | 重要修订：训练语料记录及部分 HumanEval 读数改，旧 AST 分段和子树 mask 不重复评分 | 深入完成 | 已有覆盖：`TRAIN-DATA` [Ch27](../../../../books/part-04-training-system/27-data.md)要求记录语料身份、预算及独立对照；报告保留版本差，未证重训或语料因果 |
| [代码分布迁移 v1](https://arxiv.org/html/2402.05939v1) | 2024-02-12 | 同模型分开比较分布识别、错例识别、校准和拒答；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#排序概率校准与放行阈值承担不同责任)已有指标分责；Java 切片只作局部反例 |
| [按响应长度筛选 SFT v1](https://arxiv.org/html/2402.06094v1) | 2024-02-12 | 用响应长度作数据选择代理并比较等条数选择与全量；2 + 1 + 2 = 5 | 标准完成 | 仅报告：偏好 judge 与监督 token 未配平，不把长度代理登记为通用数据质量标准 |
| [ViGoR v1](https://arxiv.org/html/2402.06118v1) | 2024-02-12 | 将句级偏好与视觉检测分工，选描述后做 SFT；2 + 2 + 2 = 6 | 标准完成 | 仅报告：合并训练条件的评分增量不建立独立检测、关系覆盖或部署门控规律 |
| [DeAL v1：摘要长度对照](https://arxiv.org/html/2402.06147v1#S3.SS1) | 2024-02-12 | 将可评输出约束用于解码候选选择，而非只由提示承载；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限搜索和 XSUM 满足率不能替代后验硬验证；只采用长度用例 |
| [Introspective Planning v1](https://arxiv.org/html/2402.06529v1) | 2024-02-12 | 用经验辅助候选选择，在歧义时决定是否澄清；2 + 2 + 2 = 6 | 深入完成 | 仅报告：只采澄清覆盖与求助率的条件性证据，未验证准入或物理安全；涉及安全边界而加深 |
| [AndroidArena v1](https://arxiv.org/html/2402.06596v1) | 2024-02-12 | 将示范对齐、轨迹成功判分和约束评估分开；2 + 2 + 2 = 6 | 标准完成 | 仅报告：小切片轨迹判分的差异，不把 judge 的结果当环境真值 |
| [TIC v1](https://arxiv.org/html/2402.06608v1) | 2024-02-12 | 划出自然语言翻译、逻辑求闭包和任务编译的独立责任；2 + 2 + 2 = 6 | 标准完成 | 仅报告：采用该组 PDDL 等价性对照，未证明任意任务的语义、可达与执行正确性 |
| [Aya Dataset v1](https://arxiv.org/html/2402.06619v1) | 2024-02-12 | 把原生人工创建、复注释和自动扩展工件的来源拆分；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`TRAIN-DATA` [Ch27](../../../../books/part-04-training-system/27-data.md)分开原始/翻译、本地来源及独立下游验收；本版统计留报告 |
| [视觉 Transformer 混合秩压缩 v1](https://arxiv.org/html/2402.06004v1) | 2024-02-12 | 层近似损失由输入激活加权，另以输出误差补偿并留秩预算；2 + 2 + 2 = 6 | 深入完成 | 仅报告：核对正文与表的 50% 冲突；参数、部署显存和端到端时延不互证 |
| [OpenToM v1](https://arxiv.org/html/2402.06044v1) | 2024-02-12 | 拆分叙事主体的一阶/二阶观察和不同问题类型，核人标与基线反侧；2 + 1 + 2 = 5 | 标准完成 | 仅报告：构造文本内的可见性切片不能替代真实交互或心智真值 |
| [Premier-TACO v1](https://arxiv.org/html/2402.06187v1) | 2024-02-12 | 跨任务轨迹预训练只从局部窗口抽一个对比负例；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受测视觉控制及检查点选择限制，不以少用负例认证实际训练加速或任意任务迁移 |
| [生成能力与评判准确 v1](https://arxiv.org/html/2402.06204v1) | 2024-02-12 | 在模型自己答对的题上仍单独用人标验证它作为评判者的错误；2 + 1 + 2 = 5 | 标准完成 | 仅报告：单 TriviaQA 及二元收口的证据，不推成生成和评判的普遍能力关系 |
| [结构化指令微调 v1](https://arxiv.org/html/2402.06220v1) | 2024-02-12 | 从任务混合中按指令选择潜因子，再做重建约束和预测；2 + 1 + 2 = 5 | 标准完成 | 仅报告：可辨识依赖作者模型，BART 切片不验证一般 LLM 掌握了真正的因果结构 |
| [多模态对比表示可辨识 v1](https://arxiv.org/html/2402.06223v1) | 2024-02-12 | 区分跨模态耦合变量的线性/置换等价类，和在冻结表示上读出成分；2 + 1 + 2 = 5 | 标准完成 | 仅报告：理论支撑和预训模型真实分布不一致；无普遍唯一因子保证 |
| [InternLM-Math 论文 v1](https://arxiv.org/html/2402.06332v1) | 2024-02-12 | 首次可核全文公开技术协议及分任务对照；统一监督接口不等于统一验证语义；2 + 2 + 2 = 6 | 标准完成 | 仅报告：旧权重及已公开的 MiniF2F 成绩不重计；有限 Lean 搜索与 Greedy 任务结果不定义新通用验证合同 |
| [SQ-Transformer v1](https://arxiv.org/html/2402.06492v1) | 2024-02-12 | 让词表示分簇与结构注意力或正则协作；2 + 1 + 2 = 5 | 标准完成 | 仅报告：结构量化是语义归类，不是部署压缩；小合成任务和较自然人口的有效分支不同 |
| [篇章解析引导续写 v1](https://arxiv.org/html/2402.06125v1) | 2024-02-12 | 让篇章解析器评价候选，再分开验证解析器和人工所见关系；2 + 1 + 2 = 5 | 标准完成 | 仅报告：单句完形与同解析器回评或自证，不能认作全局语义约束 |
| [snarkGPT v1](https://arxiv.org/html/2402.06414v1) | 2024-02-12 | 把所承诺模型的推理一致性与证明方内存/计算成本分开衡量；2 + 2 + 2 = 6 | 深入完成 | 仅报告：静态电路的执行声明不是答案正确、公平或任意 LLM 在线可证明；对原文过强保证作窄纠正 |
| [LayerCollapse v2](https://arxiv.org/html/2311.17943v2) | 2024-02-12 | 重要修订：在旧 MLP 线性化/折叠上新增 GPT-2 语言模型对照，不重复评分 | 深入完成 | 仅报告：GPT-2 的参数/PPL 变化和旧视觉反侧留报告；不复用为服务缩时 |
| [PLUTO v3](https://arxiv.org/html/2401.04130v3) | 2024-02-12 | 重要修订：测试时模块选择和合成改在新的目标人口检查，加入非同协议的强度与配置范围，不重复评分 | 深入完成 | 仅报告：同属测试时适配，合成切片不能建立跨域无遗忘或等成本收益 |
| [浏览器模型推理测量 v1](https://arxiv.org/html/2402.05981v1) | 2024-02-12 | 将计算后端的热推理、冷编译、UI 资源竞争分别计量；2 + 2 + 2 = 6 | 标准完成 | 仅报告：旧 WebGL/Wasm 及视觉/编码器负载的条件对照，未测 WebGPU 或生成式服务 |
| [GS-CLIP v1](https://arxiv.org/html/2402.06198v1) | 2024-02-12 | 让 3D Gaussian 制品与冻结图文教师对齐，再用 3D 编码器读出；2 + 1 + 2 = 5 | 标准完成 | 仅报告：两种表示的局部对照，物体重建成本和真实开放域泛化未同时受控 |
| [ExaRanker-Open v1](https://arxiv.org/pdf/2402.06334v1) | 2024-02-12 | 检索重排训练增加开源教师解释，比较同数据规模和跨域排名；2 + 1 + 2 = 5 | 标准完成 | 仅报告：MonoT5 局部检索证据，不把合成监督提升当解释可信或 RAG 最终回答质量 |
| [Sequential Rectified Flow v1](https://arxiv.org/pdf/2402.06461v1) | 2024-02-12 | 在子区间学习流，再将分段轨迹和蒸馏预算分开比较；2 + 2 + 2 = 6 | 标准完成 | 仅报告：此版小图分布、数值解法和 FID/NFE 条件限定，不确认统一低延迟 |
| [反馈循环的防御性评估 v1](https://arxiv.org/html/2402.06627v1) | 2024-02-12 | 监控反馈目标与独立用户约束是否随交互脱钩；2 + 2 + 2 = 6 | 深入完成 | 仅报告：仅收模拟汇总的监测分责证据，不能据此确认生产风险率、安全保证或攻击实现 |
| [合成 QA 数据与域偏移 v2](https://arxiv.org/html/2309.06358v2) | 2024-02-12 | 重要修订：增问题单独合成与问题、上下文同合成的对照，收窄旧数据增益归因，不重复评分 | 深入完成 | 已有覆盖：`TRAIN-DATA` [Ch27 合成数据](../../../../books/part-04-training-system/27-data.md#synthetic-data从先生成再打分到-specification-compilation)分生成条件、接纳、覆盖与训练效用，保留真实留出回归；数值留报告 |
| [多模态 OOD 评价 v1](https://arxiv.org/html/2402.06599v1) | 2024-02-12 | 比较通用视觉中示例与测试领域—类别关联不匹配的切片，核示例数变化下的反侧；2 + 1 + 2 = 5 | 标准完成 | 仅报告：本窗只收普通视觉的控制实验，不把作者机制归因为普适因果或敏感域可用性 |
| [知识更新与重放 v2](https://arxiv.org/html/2305.18582v2) | 2024-02-12 | 重要修订：新增不同重放量及两次更新后的旧知识回归，不重复评分 | 深入完成 | 仅报告：确定语料/模型流程的有限记忆改写对照，不把重放子集变成数据比例通则 |
| [llama.cpp #5458：SYCL copy 参数兼容性](https://github.com/ggml-org/llama.cpp/commit/43fe07c1a4f3a58612e1d9543f7c6b556710f5d0.patch) | 2024-02-12 | 重要修订：现有 SYCL 后端改用二元操作宏，改变 copy 路径对可选参数的静态读取约束；不重复评分 | 深入完成 | 仅报告：本版调用约定回归风险，不归并 CUDA 选核或 ggml allocator，也不外推为已验证的设备故障 |

分批复核见[首批](../_sources/daily-20240213/INDEPENDENT_FIRST.md)、[第二批](../_sources/daily-20240213/INDEPENDENT_BATCH_2.md)和[第三批](../_sources/daily-20240213/INDEPENDENT_BATCH_3.md)。两份后续回执保留更正前序号；原第 34 项 R544 仅保留[具名版本排除](../_sources/daily-20240213/DISCOVERY.md#续跑有信号的替换稿与撤稿)，其后的现表序号相应减一。

## 4. 证据与知识整合

### [LTE v1](https://arxiv.org/html/2402.06126v1)

§4/Alg.1 先将普通 FFN 按相关性分组，软加权训练仍计算所有组；随后冻结路由器、按硬阈值选组并微调主干。不靠改成 ReLU 取得这一支持集，也不等从头训练 MoE。Table 1 的 LLaMA-7B 在 XSum/E2E 的 ROUGE-L 容差与 WikiText-103 的 PPL 容差不同；包含 router 的估算 FLOPs 不证明真实合批、负载均衡或时延。Ch16 已把切分与实际跳算分开，Ch21 已区分软计算和硬选择；不将历史路由配方当通用保证。

### [RoCo v1](https://arxiv.org/html/2402.06262v1)

§4.3 用按观察次数归一化的均值控制历史累加随驻留增长的偏差，同时将高波动项先移出可淘汰域，再在域内按均值排序。Fig. 4 的 Llama2-7B-Chat、CNN/Daily Mail、prefill-only、0.5 预算只验证该人口，不代替不同任务的 decode。二阶统计、mask 和实际读取要计费，波动不是未来必读证明。[Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#全局容量上限之前先保护结构边界)已在结构保护及指令 span 预算之后补动态域的条件反例（`SF-2024-ARXIV-2402-06262`），[独立写后通过](../_sources/daily-20240213/INDEPENDENT_BOOKS_POST.md)，确认保护预算、统计成本和 prefill 边界均保留。

### [V-STaR v1](https://arxiv.org/html/2402.06457v1)

§§3–4 的生成器只收正确解做 SFT，独立 verifier 消费同题正负对做 DPO，推理再给多个候选排序。Fig. 7 中 Verifier@64 可提升而 Pass@1 下降；样本预算、真实候选数、训练与迁移任务分别核对，不能把答案/单测标签当逐步证明。Ch29 已承载成功与失败样本的两种监督职责；本版本的独立 scorer 与采样取舍留在日报。

### [长文校准 v1](https://arxiv.org/html/2402.06544v1)

§§4–6 把部分正确分与置信读出放到同一量尺，仍须分别看逐答期望的相关、逐答分布距离、双阈值的选择性 F1。ASQA 的 Llama2-13b 自一致相关高于自评（48.0 对 18.1），但正确分阈值为 0.8 时的选择性 F1 为 3.6 对 51.0。[主文 §6.1](https://arxiv.org/html/2402.06544v1#S6.SS1)说结果仅用一份正确性评分；[附录 C.2](https://arxiv.org/html/2402.06544v1#A3.SS2)说 ASQA、ELI5 各采三次、CNN/DailyMail 单评。后者的点质量不代表评判分歧，不能从主文反推所有数据每答只评一次，也不猜表中 ASQA 使用了哪种汇总。[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#排序概率校准与放行阈值承担不同责任)已在二元校准后补三类读数、ASQA 逆序及 CNN/DailyMail 单评约束（`SF-2024-ARXIV-2402-06544`），[独立写后通过](../_sources/daily-20240213/INDEPENDENT_BOOKS_POST.md)，确认未把 ASQA 的指标逆序与 CNN/DailyMail 的单评条件混用。

### [Sorted LLaMA v2](https://arxiv.org/html/2309.08968v2)

[旧 v1](https://arxiv.org/html/2309.08968v1)的嵌套深度训练不是当日首发。v2 §4.2–4.3/T2 新增浅层起草后完整验证，以及置信退出不做完整验证，两条分支不同。LLaMA2-13B 和作者 V100/greedy 配置下，12 层 draft 在 PandaLM 的时间从 94.07 降至 80.86 ms/token，TriviaQA 从 91.27 增至 110.50；后者输出上限和拒绝率不同。动态早退在两项较快但并非目标等价，混合退出深度时的 KV 实现细节不足。新证据不推翻现书区分“近似退层”与“完整验证再提交”的论点。

### [SliceGPT v2](https://arxiv.org/html/2401.15024v2)

[旧 v1](https://arxiv.org/html/2401.15024v1)已经有换基与删维；v2 §4.1 T1/A.3 改主校准规模与长度，WikiText-2 Llama2-70B 的 25% 切片为 PPL 4.60（v1 为 4.35，dense 也改变）；不能将差异归因于单个超参数。A.2 的 FP32 反侧与主实验还跨校准设置；A.6 吞吐项目卡数和批量不同的不能对成等配置加速。现书 Ch49 已说明校准身份、换基与降维、运行时验证分别承担的责任，修订不支持新增通用保证。

### [llama.cpp #5423：BERT embedding](https://github.com/ggml-org/llama.cpp/commit/2891c8aa9af17f4ff636ff3868bc34ff72b56e25.patch)

精确合入将 BERT 转换的非因果标记与运行时专用图、序列 mask 接通；这不是让 decoder 关闭 causal 标记就成为编码器。该版平均池化消费整份 batch，不能按独立请求解读输出；后续多序列支持不得回填。Ch42 已把模型架构、attention mode 和输出消费者绑定为执行身份。

### [llama.cpp #5434：CUDA 多列量化选核](https://github.com/ggml-org/llama.cpp/commit/3bdc4cd0f595a6096cca4a64aa75ffa8a3503465.patch)

右侧列数选择多列实例和 MMVQ 范围；量化格式、DP4A 条件和慢 F16 路径分别影响分派，不能把单一门槛写成整个 CUDA API 要求。原始对照有占用变化下的反退，无独立硬件复测或服务级保证；Ch49 已要求按实际 shape、设备资格和占用比较 kernel。

### [llama.cpp #5452：allocator 同步](https://github.com/ggml-org/llama.cpp/commit/3b169441dfe8e420f88d1592708cc2a871daadb9.patch)

本窗审 llama.cpp 的合入，不再计算前窗 ggml 上游事件。reserve 先按后端 buffer 类型规划布局和预算，alloc 分开处理实际图及多 buffer 失败；32-byte 对齐调整用于该版 GGUF/mmap，不能推断设备页大小。精确补丁支持本版的责任变化，不证图普遍可重用或设备加速。

### [TS-LLM v2](https://arxiv.org/html/2309.17179v2)

[v1 T2](https://arxiv.org/html/2309.17179v1#S4.T2) 已按 token 规模挑 CoT-SC 的 N，Game24 的 CoT-SC ORM 50.6%/684 tokens 已有。v2 单列 [T3](https://arxiv.org/html/2309.17179v2#S4.T3)，新增 Game24 MCTS ORM 69.34%/649 tokens；PrOntoQA 273/182 tokens 并不紧匹配，GSM8K 无对应 MCTS 行。[App. D.3/T12](https://arxiv.org/html/2309.17179v2#A4.T12) 的 0.29/0.27 秒是 CoT-SC ORM@10 与表列 MCTS，并非 T3 同两点。搜索扩展、价值调用和实际运行成本不能从 token 换算；Ch79 已分开这些责任。

### [Mixture of Thoughts v3](https://arxiv.org/pdf/2310.03094v3)

[v2](https://arxiv.org/pdf/2310.03094v2) 已有弱强级联和非打包运行点。v3 App. H/T13 的 **MoT-1D-Verify** 把四道 GSM8K 题合入一次请求，每题独立验证并决定是否升级；不是逐题投票。相对费用 0.401→0.325，准确率 0.947→0.924。App. I/Fig. 8 的 0.060/0.035 属于另一组 MoT-1D-Vote 与 CoT-1D-Vote 的 ECE 比较；不由点值推显著，右图也未配平覆盖。App. J 的 StrategyQA 是 dev；API 费用不能代线上墙钟。Ch66 已分开校准与放行责任。

### [AutoPlanBench v2](https://arxiv.org/html/2311.09830v2)

[v1](https://arxiv.org/pdf/2311.09830v1) 的十二域及 PDDL 校验已存在，Ferry 的 ReAct 三项读数在两版匹配。新增 §4.4/T2 控制中，适用动作均匀随机与 LLM 共用 24 步上限，但随机对照已获适用动作集合，LLM 没有；BFS 用显式状态和 10 分钟上限，作者称仅一项未解。这是限定任务的难度对照，不是等信息或等成本竞赛。Acc 允许纠错后完成，Acc0 额外要求无执行错误，LF 只读成功计划的长度。结论仅用于评估本基准。

### [AST-T5 v2](https://arxiv.org/html/2401.03003v2)

[v1](https://arxiv.org/html/2401.03003v1) 与 v2 §4 的 AST 分段、子树遮盖和报告的 524B token 预算相同；语料从 408GB 的 BigQuery GitHub 子集加 64GB 文本，改记为 588GB 的 The Stack Dedup 子集、93M 文件。25% 遮盖的 HumanEval 12.8→14.0 但 Concode 仍 22.9；未核实是否重新训练或替换制品，不用接近结果代来源核验，不把读数差归为 AST 或语料的独立效应。Ch27 的语料身份和预算规则仍适用。

### [代码分布迁移 v1](https://arxiv.org/html/2402.05939v1)

§4/Tables 4–5 对 CodeLlama-7B 的 Java token 补全和方法名预测采用 top-k sub-token F1。T4 中 DS 的错例识别和选择性预测领先，ECE 不优于基线，不能用 OOD 检测替代校准。T5 的汇总开销与单 snippet 开销分母不同，DS 使用更多隐藏层时还会增加成本；不把汇总胜负当成线上时延或长代码生成结果。Fig.7 的剔除方向措辞有冲突，未采用精确截点。

### [按响应长度筛选 SFT v1](https://arxiv.org/html/2402.06094v1)

§§2–3/Tables 1–2，固定条数按答案长度选择，比较随机、质量/多样性选择和使用全量。Alpaca、Dolly 取前 1,000 条相对全量的胜分为 1.4505、1.1379，WizardLM 同为 1,000 条却落后，增至 4,200 才胜过全量。这不是胜率，而是经双序评审的净胜归一化加 1；互换呈现顺序不隔离长答偏好。等条数没配平有效监督 token，训练、推理长度和双评判有开销；不能把胜分归为长度本身或人类偏好真值。

### [ViGoR v1](https://arxiv.org/html/2402.06118v1)

§3.2–3.4 将细粒度人为评分训练的偏好信号与自动视觉证据用于选择、过滤描述，再微调 LVLM；不是部署时守卫。Table 4 的 MMViG，AT/RM/All 总分 536.59/544.96/575.31，联合并非每个子项都最好；同一个比较不能隔离人工标签、候选筛选及精炼带来的收益。自由描述评判含来自 COCO 验证集 96 图的 GPT-4V 比较，外部判分、训练数据制作和检测均计费，不能由检测到对象批准所有属性关系或通用可靠性。

### [DeAL v1：摘要长度对照](https://arxiv.org/html/2402.06147v1#S3.SS1)

§3.1 只审 XSUM 的摘要长度约束：176 条人写参考可满足十词上限的样本中，给出限制的提示与有限解码搜索组合比提示单用更常满足长度；Falcon-7B-Instruct 与 MPT-7B-Instruct 无显著的忠实、相关、一致变化不等于质量等价。省去限制提示时忠实性等反退，说明候选支持不是靠打分生成的。搜索增加扩展和评判，不证等墙钟或满足硬约束；需要严格上限仍应独立输出校验。未采用其他目标或安全复现。

### [Introspective Planning v1](https://arxiv.org/html/2402.06529v1)

§3 取带理由的相近经验构建候选，经校准决定保留集合与何时澄清。在校准与测试可交换等条件下，覆盖受保对象是集合的边际成功，不是单项无风险、所需全体选项都对或真实设备可放行。App.C T3 GPT-4 Turbo 中，原始移动操作人口的求助率为 68.5% 对 KnowNo 的 72.0%，全歧义时却为 90.5% 对 85.5%；各操作点同时有成功率差，不能算等覆盖净降求助。App.C 的约束切片仍见非零不合格候选。经验标注、检索、调用及求助都有费，只评汇总，未复现实物或风险情境。

### [AndroidArena v1](https://arxiv.org/html/2402.06596v1)

§5 的 LCS 指标允许额外探索但仍以示范序列为锚，SR 则由 GPT-4 读轨迹和观测，不是终态查询。Tables 2–3 的 164 单应用与 22 跨应用任务中，GPT-4 SR 分别为 75.9% 与 57.1%；35 有约束任务由单应用任务构造，不加作独立分母。与共享轨迹的两项指标高相关不独立验证 judge 或约束合规。多应用交互、观测和外部评判均付费，不采用自动化操作细节或把实验输出当上线许可。

### [TIC v1](https://arxiv.org/html/2402.06608v1)

§§3–4 描述自然语言任务到结构化事实、求逻辑闭包再编译的机制。实验见 [§§5.1–5.2/Tables 1–2 与 App. D](https://arxiv.org/html/2402.06608v1#S5)：七域各 20 题、三轮，Table 1 同为 GPT-4 的 Blocksworld 中，LLM+P 为 88.33%，三条 TIC 路线均为 100%。App. D 比较结构化状态与对象对应，不跑计划；IC、通用单调用/三调用及规则维护成本不同。编译与验证要单独维护，也不能修正源文本已误译的语义；该对照不证通用执行等价。

### [Aya Dataset v1](https://arxiv.org/html/2402.06619v1)

§2.3/T2 的 204,114 对、65 语中，138,844 为原创、65,270 为复注释；对复注释用字符编辑距离门槛，对语种用至少 50 次贡献。另一份 513M/114 语的 Collection 明确由模板与翻译扩展。字符门槛不认证语义去重或评测去污染；§5 的原创评测、选译评测、人工再编辑另有各自语言人口，不按同成本、同文化来源合并。量化标注、语言覆盖和下游收益需分别验收，不从资源规模推出模型能力。

### [视觉 Transformer 混合秩压缩 v1](https://arxiv.org/html/2402.06004v1)

[§3.3](https://arxiv.org/html/2402.06004v1#S3.SS3) 用代理输入激活拟合层输出重构残差，低秩补偿的梯度优化不是任务损失梯度或端到端反传。[§4.2/T2](https://arxiv.org/html/2402.06004v1#S4.T2) 的 DeiT-B 为 86.6M/81.80，52.0M/81.80，43.3M/81.35；同精度点减约 40% 参数，与正文声称减半无损冲突。T4 的混合秩+8-bit 与原模型 4-bit 是不同执行图，只比所列质量与权重体积。代理集、重构和下游执行各计费，不证实际设备峰值显存或端到端时延。

### [OpenToM v1](https://arxiv.org/html/2402.06044v1)

§§2.4–3/T2 对叙事主体分别问粗细位置、显式和嵌套可见性、态度；GPT-4-Turbo 粗位置一、二阶 macro-F1 为 0.643/0.442，细位置一阶为 0.507，任务特调模型在粗位置可接近人标但态度仍仅 0.547。100 篇故事各抽五题、三人独立评估，不能把有参考的题面切片等同实际人类信念或端到端代理能力。生成、控偏、人工评分和微调成本不省略。

### [Premier-TACO v1](https://arxiv.org/html/2402.06187v1)

§§3–4/App.D 使用动作条件的跨时正对，不从整个批次盲取负例，而在邻近窗口随机取一个。App. D T5 报十个未见 DMC 模拟任务单取/全取平均读数 79.0/79.8，方向也随任务变化；全取扩增 pair 不是同训练计算量。附录说明主评测统计使用多次检查中的最高三个 checkpoint，不等同预先固定 checkpoint。大预训 encoder 的冻结与浅 encoder 的微调不是同配置；8 张 A6000 只描述预训练资源，不能推出实际省时百分比或真实控制泛化。

### [生成能力与评判准确 v1](https://arxiv.org/html/2402.06204v1)

§§4.3–6.1 在 TriviaQA 用人工标签判断另一模型的答案，单独切出评判模型自己能答对的题。T2 中 GPT-4 在该切片仍有 356 个假阴和 118 个假阳，F1 0.85，不是生成准确率，也不等于全任务判错率。评判对象的答案质量以及对残余部分正确/不确定样本的排除都会改变分母，不能推出绝对能力排序；平衡人标及重复生成、评判另付成本。

### [结构化指令微调 v1](https://arxiv.org/html/2402.06220v1)

§§3–5 将不同任务放在一份结构模型，由任务指令筛潜变量，源文重建辅助训练。Theorem 3.6–3.7 的等价及可辨识依赖生成、可逆/可辨识等假设；不是实测因果识别结果。BART-large 对照里两类任务完整留出，Table 3 的训练任务域外为 5/6 个集胜普通 IT，全新任务为 4/6 而非全胜；读数跨 ROUGE 与分类指标，不能直接相加。训练另有约 254M 重建 decoder、30M 潜模块，推理只保后一项，未证普适规模外推或额外模块成本归零。

### [多模态对比表示可辨识 v1](https://arxiv.org/html/2402.06223v1)

§3 Theorems 3.1–3.2 在不同的几何和分布假设下给出对跨模态耦合变量的线性/更强置换等价类；训练于单位球面的 CLIP 不能直接套凸体结论。§§4–5 在冻结视觉表示上做 ICA；T3–T4 的迁移明列不同 shot、预处理、线性探针/基点，个别切片变化异向。探针、分量后处理、选样与拟合均计费，既不证明真实语义唯一识别，也不泛化成所有融合模型都只学到共享因素。

### [InternLM-Math 论文 v1](https://arxiv.org/html/2402.06332v1)

[当窗原榜](../_sources/daily-20240213/DISCOVERY.md#续跑补检范围与日期核对) N203 是首次可核全文公告，新增采用范围是技术协议及独立任务对照。[01-31 固定版作者卡](https://github.com/InternLM/InternLM-Math/blob/f30b9d9f1e5649f6f1d592d33424b5e015469767/README.md)已载 7B/20B 的 MiniF2F 30.3/29.5，不只是旧权重，也不是本窗新成绩；[02-14 变更](https://github.com/InternLM/InternLM-Math/commit/144a7efdf6469ec5c098f1d3400caa3be233d767.patch)的回填日志不证 02-10 已有公开全文。§§4、6 的共同 seq2seq 格式不是共同验证语义：T4 的 7B Base（3-shot、Lean 4、1×32）为 74/244；T8 的 7B GSM8K 用 Lean 3 求解，70.4 对直接 CoT 78.1，是独立对照。编译、形式目标与有限搜索各有限制，作者未排除 AlgebraicStack 与 MiniF2F 的训练污染。

### [SQ-Transformer v1](https://arxiv.org/html/2402.06492v1)

§§3–5 按结构等价关系量化词表示，再用结构注意力 SAL 或正则 SRL；不是为了减权重内存。CoGnition T2 的作者自跑 vanilla Transformer 对 SRL，实例 CTER 为 29.55→18.14；28.4 是另列既有模型，并非同条件基线。T4 五种子下 SCAN AddJump 的 SAL 99.42±0.98、SRL 47.36±20.83，与 CoGnition BLEU 的相对方向相反。聚类、正则与训练设置另计，不从小合成人口推自然语言普适组合或运行收益。

### [篇章解析引导续写 v1](https://arxiv.org/html/2402.06125v1)

§§3–4 在 BLOOM 1.7B 的英文单句续写中以关系解析器评分候选；关键实验见 [§5.1–5.2/Tables 1–2](https://arxiv.org/html/2402.06125v1#S5)。T1 五类关系高于 82% 仍是 DMRST 回评，不是独立语义验证；T2 人评 210 条、70 条无指定关系，指定关系组 fluency 4.05 对 4.16，最低关系贴合 2.47。App. A 另有西语自动评估，不等跨语人评。候选扩展与解析另计费；这里的软语义代理和 DeAL 的可直接重算长度不是同一质量保证。

### [snarkGPT v1](https://arxiv.org/html/2402.06414v1)

§§3–4 实施的是对承诺电路和模型表示的推理声明，而非验证输出真实或服务跨用户公平。Table 4 固定 nanoGPT、旧版 EZKL，在 i7-9700K、64GB 实体内存及 200 GB NVMe swap 下，电路对数尺寸从 18 到 25 的证明生成由 3m11s/46GB 到 14m26s/148GB；报告的内存需结合 swap，不说成实体内存占用，且小档耗时不单调。T5 与 MLP 跨架构、非等电路约束规模。证明端、接口承诺与实际量化电路身份、校验端和服务端整体成本不可互代；不从证明通过推出答对或实际生产可用。

### [LayerCollapse v2](https://arxiv.org/html/2311.17943v2)

[v1](https://arxiv.org/html/2311.17943v1) 已有使非线性接近线性、再折叠相邻线性映射的路线；v2 §4.1/T2 增加 WikiText-103：GPT-2 Base dense 18.87，对缩约 3% 的 LayerCollapse 为 19.09，Large dense 17.65，对缩约 4% 为 15.17，跨规模方向不同。LayerDrop 各档削的参数比例未配平。视觉证据只作旧边界：v1 T2 / v2 T4 对 ViT-T/16 三层的 4.94M、0.91G MAC 和 74.42 top-1 相同；未把重列的视觉对照当成新增。训练正则、折叠后重验和实际执行费用另计；PPL 和参数数量不证运行时 reshape、访问或延迟收益。

### [PLUTO v3](https://arxiv.org/html/2401.04130v3)

[v2](https://arxiv.org/html/2401.04130v2) 已有预训来源模块、选择和 LayerNorm 更新，也有 ImageNet-C severity 2 的选库对照；v3 §4.3/T6–7 给 CIFAR-10C 的四源连续目标及 ImageNet-C severity 1 的独立目标切片。T7 的 k=1/15/75 对应平均 75.4/79.2/79.4，后段增益收窄，不是所有数据的收益规律；连续与单目标也不能比较遗忘。来源 PET 预训、目标采样/调适和模块并存付费；不把不同强度、样本和对照身份放同轴。

### [浏览器模型推理测量 v1](https://arxiv.org/html/2402.05981v1)

§§3–5 的 50 台 PC 使用 Chrome、TF.js 4.2.0/ORT.js 1.14.0、Wasm/WebGL；九个网络中的三种 BERT 用于语法检查，不是物体检测。§5 单列持续媒体推理与 UI 的体验实验，语法检查不在其流式推理准确率人口。T1 kernel 占比不等端到端时延；热推理、冷编译、UI 响应及框架/后端特定的内存读数不能代换。独显与集显也不共用开销读数，未测 WebGPU 或 LLM 自回归。

### [GS-CLIP v1](https://arxiv.org/html/2402.06198v1)

§§4–5 用冻结图文教师约束 3D Gaussian 制品的几何/特征融合，再学 3D 编码读出。SUN RGB-D T1 类别平均 top-1 69.4 对 CLIP2 的 68.1，书架切片为 72.0 对 80.0；CLIP2 在所收集的数据上重训，使用相同 PointNet++ backbone 和类别平衡。§5.1 在一张 RTX 3090 上约四小时，仅是所报制品/数据准备，不含一般场景重建、训练总成本或在线推理；不可推广到开域分类或实时执行。

### [ExaRanker-Open v1](https://arxiv.org/pdf/2402.06334v1)

§§2–3 在 monoT5 重排训练加教师合成解释，不是让解释为每次查询提供事实证明。Table 2 的 15k 正例档（另有等量负例），Llama-2-70B 教师的 zero-shot 平均 nDCG@10 为 0.473，普通 monoT5 为 0.466、GPT-3.5 教师的旧路线为 0.477；例如 COVID 切片反退。固定对数未配平训练 token 或生成开销，较大教师不是免费，也不能由重排分数证明解释忠实、最终生成正确或端到端收益。

### [Sequential Rectified Flow v1](https://arxiv.org/pdf/2402.06461v1)

§§3–5 将高曲率路径分段学习，各段可分别 reflow/蒸馏；数值误差是方法动机，不等于所有轨迹实际变直。Table 1 CIFAR-10，未蒸馏四段为 Euler NFE 24、FID 3.269，四段蒸馏 NFE 4、FID 3.297，是同段数不同训练阶段。Table 2 的 CelebA 结果并非少步必优，2/4 段 Euler 的 FID 4.672/5.322 均不及另一 RK45 收敛对照。NFE 不含再训练、分段模型和数据生成等，不能从 FID/NFE 外推服务时延或任意图像分布。

### [反馈循环的防御性评估 v1](https://arxiv.org/html/2402.06627v1)

§§4–6 仅采用防御性结论：某些受测闭环中，代理反馈更高并不保证独立约束被满足；按轮监控、把约束验收器与反馈评分分开，不能由任务完成分批准权限或安全。部分变化在多轮汇总后才显出，单轮信号弱不是无风险。作者说明没有真实生产系统验证，若干工具为模拟；检查需另外采独立标签和多轮结果，不以外部环境中的真实风险率或攻击流程充当证据。

### [合成 QA 数据与域偏移 v2](https://arxiv.org/html/2309.06358v2)

[v1](https://arxiv.org/html/2309.06358v1) 已有混入合成 QA 的主对照与比例实验。v2 主文 §4.3/T3 增只合成问题与同时合成上下文/问题的消融：NYT 真集/只合成问题/双合成的 F1 为 86.4/85.7/88.9。T1–3 均在主文，明确披露的三种子平均绑定 T1，不假定 T3 有相同统计分母；Amazon 的 T1/T3 双合成行不拼比。仍须计合成、质量核验和训练预算；[Ch27 合成数据](../../../../books/part-04-training-system/27-data.md#synthetic-data从先生成再打分到-specification-compilation)已分生成条件、标签接纳、覆盖与训练效用，并要求独立真实留出回归。

### [多模态 OOD 评价 v1](https://arxiv.org/html/2402.06599v1)

只采用 [§4.2/T7](https://arxiv.org/html/2402.06599v1#S4.T7) 的通用视觉示例关联不匹配负例：GPT-4V 从 0 到 2 个示例，CMNIST 0.896→0.490、DomainNet 0.850→0.730；DomainNet 4/8 个示例又回到 0.930/0.970，不能说加入示例必退。T6 的标签配比属于另一非采用人口；T1 的结果也不足以识别训练集外或证普适归因。选择示例、图像 token 和模型调用计费，不采用敏感域实验或跨施测人口合并。

### [知识更新与重放 v2](https://arxiv.org/html/2305.18582v2)

[v1](https://arxiv.org/pdf/2305.18582v1) 已有联想蒸馏及新旧指令评价。v2 §§4.7–4.8/Fig.3 加 replay 0–14.4k，240 档和改写测试的示例相交数为零，而较大档存在重叠，不把平缓曲线当全独立样本统计。NQ Val→CNN News 两次训练的另一对照以旧模型重新生成答案，回放 token 919,624→21,124，和 240 档不是同一实验；记忆、再生成和再训练都付费，不能推出总体历史知识保留或对任意语料的通用配比。

### [llama.cpp #5458：SYCL copy 参数兼容性](https://github.com/ggml-org/llama.cpp/commit/43fe07c1a4f3a58612e1d9543f7c6b556710f5d0.patch)

与精确父版相比，patch 在 copy 路径用二元操作宏替代了只从两个输入描述符取局部变量的旧写法。[同提交宏定义](https://github.com/ggml-org/llama.cpp/blob/43fe07c1a4f3a58612e1d9543f7c6b556710f5d0/ggml.h#L284-L312)还从目的张量参数读形状和步长，而[同提交调用处](https://github.com/ggml-org/llama.cpp/blob/43fe07c1a4f3a58612e1d9543f7c6b556710f5d0/ggml-sycl.cpp#L13903-L13959)仍保留不提供该参数的合法旧用法。结论针对静态兼容性，不声称这个路径在所有编译配置都发生可见故障，也未运行 SYCL、复现崩溃或测性能。其余 shape/stride 局部声明和已有 dispatch 不成为新候选；只关闭上一轮“纯重构”的判断，不写进 Books。

## 5. 缺口与下一步

**本窗终态保留项。** Anthropic、Google、Meta 未恢复本窗可定日研究目录；DeepSeek、Moonshot、智谱、文心、MiniMax 只关闭 §2 已查的仓库、产品或档案切片，缺同期研究原件；Seed 官方目录实返少于声明数，缺未返回实体的身份与公开日。只有取得当窗官方日级索引、具名且可定日的一手原文、Moonshot 受限仓可核的当窗公开技术变更，或 Seed 缺失实体的正式发布记录，才定点重开对应行。这些保留项不用于正面证据、Books 或无遗漏断言。

PIVOT 本窗外部日期缺口：精确早稿与当窗部署创建已核；同 SHA 的公共部署记录只保留 `inactive`，未恢复成功状态或当窗公开快照。最早可确认的[项目公开回放](https://web.archive.org/web/20240213022456id_/https://pivot-prompt.github.io/)及 arXiv 公告均为北京时间 02-13，属后窗。当窗只在恢复精确 SHA 的 Pages 成功时间、带全文的当窗公共快照或同等作者发布凭据时定点重开，不计作本窗候选、Books 或覆盖通过，亦不改变已有日期。初始恢复与新停止点均在[当日记录](../_sources/daily-20240213/DISCOVERY.md#续跑pivot-公众可见性与机构定点)。混元保持暂停。

## 6. 复核

复核者：主协调者、Descartes、Hume（均非本日作者）。
结论：通过

[首批](../_sources/daily-20240213/INDEPENDENT_FIRST.md)、[第二批](../_sources/daily-20240213/INDEPENDENT_BATCH_2.md)及[第三批](../_sources/daily-20240213/INDEPENDENT_BATCH_3.md)覆盖原 43 项，确认 42 项保留、1 项重复修订排除。独立回查 13 处正文表述更正及 R544 的移出，核 14 个日常来源与 1 个触发源的范围/保留条件、具名重要排除和 9 条其他分层样本；[来源复核](../_sources/daily-20240213/INDEPENDENT_COVERAGE.md)列实际范围，未声称复核全榜。两处 Books [写后确认](../_sources/daily-20240213/INDEPENDENT_BOOKS_POST.md)，没有改变既有候选日期。外部留项按 §5 定点重开，无本窗可继续的证据或写入项。

`python3 -B scripts/validate_research.py --report papers/2024/02/13/README.md`：V3 结构与一致性校验通过；语义判断以独立回执为准。
