# Daily Research — 2024-05-29

**规范：** V3
**窗口：** 2024-05-28 ～ 2024-05-28
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T08:18:33+08:00

## 1. 结论

- SpinQuant 将两组旋转学习、折叠路径和仍须在线的变换分开；实际受测量化器约束进入 Ch49。有限定点 SSM 补进 Ch22 的是受限两层构造、可覆盖的状态和合法下一符号判准。CacheBlend 的上游状态与 chunk 接边界已由 Ch45 承载。
- CogVLM2 本日 main 修订有精确的公开 Push，实际变化在量化、输入构建和微调评估接口。Vertex 两个生成字段只保本次渠道角色。Qwen #407 的文档主线采用及 iVideoGPT 初始 README 均有独立日期，但没有须在本窗重评的同族正文。
- 直接 arXiv Tuesday 合表未恢复。两页共 1661 个去重 DOI，其中 1583 个的可复算 arXiv v1 日期界限全在 BJT 05-28，来源主题内 741 个。候选表有 75 家族（16 深入、58 标准、1 关闭），含 2 个重要修订不重复评分；2 处实际 Books 写后回读、1 处已有覆盖。终态来源缺口单列，整日独立验收通过。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [News RSS](https://openai.com/news/rss.xml)、[精确新闻](https://openai.com/index/openai-board-forms-safety-and-security-committee/) 日期及 05-28 10:54:50Z 首存档，另查 [API](https://developers.openai.com/api/docs/changelog) 与 wheel | 已检查 | 安全委员会为治理事件，未见当日技术报告角色。RSS 与当前目录只覆盖可见项。 |
| SRC-ANTHROPIC | [News 原目录回放](https://web.archive.org/web/20240527170036id_/https://www.anthropic.com/news) 与 [同日 04:28:18Z 原目录](https://web.archive.org/web/20240528042818id_/https://www.anthropic.com/news) 均返回正文，及 [平台版本史](https://platform.claude.com/docs/en/release-notes/overview) 05-10→05-30、Python wheel | 已检查 | 两份捕获的首批文章链接相同，最近 Golden Gate 为较早同角色。只覆盖所见原档时点及平台历史。 |
| SRC-GOOGLE-AI | [Research 2024-05](https://research.google/blog/2024/05) 的 USER-LLM 与 05-29 邻条，[DeepMind 出版 p4](https://deepmind.google/research/publications/page/4/) 与 [Blog p9](https://deepmind.google/blog/page/9/)，Gemini 与 [Vertex](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/release-notes#May_28_2024) SDK/渠道分开 | 已检查 | 05-28 Vertex 有具体请求字段；USER-LLM Google Research 入口同 02 月原论文核心。只覆盖可见历史段。 |
| SRC-META-AI | [Research](https://ai.meta.com/research/)、[Engineering May](https://engineering.fb.com/2024/05/) 、News 回放回退到 05-27 15:03:26Z，Llama 3 / Recipes 两 main 日查为零 | 受阻 | 目标原 News 目录未恢复。精确 SpinQuant 论文走 SRC-ARXIV；不推完整发布面。 |
| SRC-QWEN | [Blog p7](https://qwenlm.github.io/page/7/) 的 06-06→05-11，p8 越过上界，Qwen-VL master 和 Qwen 历史仓 main | 已检查 | #407 合并 BJT 05-28，首公开 PR BJT 05-14；只是同文档改动进入主线，已关。 |
| SRC-DEEPSEEK | [历史 DeepSeek-V2 main 回放](https://web.archive.org/web/20240528120559id_/https://github.com/deepseek-ai/DeepSeek-V2) HTTP 200，[官方 API](https://api-docs.deepseek.com/updates/) 05-17 邻条，V2/Coder/MoE 三 main 当窗空 | 已检查 | 只覆盖指定分支和通道；05-24 Lite 描述修复已归前日。 |
| SRC-MOONSHOT | [公开平台历史](https://platform.kimi.com/blog/posts/changelog) 04-30→05-29，Cookbook/网站 master 当窗空 | 已检查 | 当前 changelog 为平台字段；05-29 日级条目不提前，相邻网站史存档检索受限。 |
| SRC-TENCENT-HUNYUAN | 已生效的全来源停止 | 受阻 | 未访问。仅用户明确解除或提供精确原件与授权才重开。 |
| SRC-ZAI | [官方 Research](https://www.zhipuai.cn/zh/research)、[发布说明](https://docs.z.ai/release-notes/new-released) 可见历史偏晚，ChatGLM3 / GLM-4 / CogVideo main 当窗空；CogVLM2 原 main+公开 Push | 受阻 | 2024-05 研究目录缺历史页。已定证 05-28 CLI 和 fine-tune 修订，未将其外推为全来源。 |
| SRC-BYTEDANCE-SEED | [Public Papers](https://seed.bytedance.com/en/public_papers) 2024 官方 API 偏移 0/20/40/60、blog 同期入口，decoupleQ main 空；实际论文 47、博客 2 | 受阻 | 目录声明 52/31，后段缺。05-28 标签下 228、76 的原文当日资格单列 §5。 |
| SRC-BAIDU-ERNIE | [ERNIE 技术博客](https://ernie.baidu.com/blog/zh/) 与[模型历史](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj) 05-24→05-29，release/v1.5 和 qianfan PyPI | 已检查 | 仅覆盖可见指定分支/平台字段；没有本日候选。 |
| SRC-XIAOMI-MIMO | [官方 MiMo 首页](https://mimo.xiaomi.com/) 可见公开资料始于 2025 年 | 不适用 | 本日项目角色未见，不将后到资料倒填。 |
| SRC-MINIMAX | [中站](https://www.minimaxi.com/blog)、[英站](https://www.minimax.io/blog) 对应目录 API p8–10 查到有效列表末尾 | 受阻 | 可见历史早界为中文 2024-10、英文 2025-02；缺 2024-05 正式目录，不据此断零。本文 TransNormerLLM 是原署名团队论文。 |
| SRC-ARXIV | [旧原榜末档](https://web.archive.org/web/20240528023255id_/https://arxiv.org/list/cs/new)、[后日原榜](https://web.archive.org/web/20240529015410id_/https://arxiv.org/list/cs/new)、当窗 DataCite 2 页与 OAI 本日 set=cs，精确 v1 或 v2 原件 | 受阻 | 缺内部标 Tuesday 05-28 的官方 New/Cross/Replacement 合表。已完成 1661 DOI 去重与受限日期复算，不将 818 OAI 当作本日原榜。 |
| 表外：[GitHub public events](https://www.gharchive.org/) | [03 时段](https://data.gharchive.org/2024-05-28-3.json.gz) 与 [02 时段](https://data.gharchive.org/2024-05-28-2.json.gz) 加 [06 时段](https://data.gharchive.org/2024-05-28-6.json.gz) 实解，前两小时共 362532 行，各到 EOF | 已检查 | 只为已具名的 CogVLM2、iVideoGPT、Qwen 和 CAL 具名身份，不是对 GitHub 全平台扫描。 |
| 表外：[PyPI 发布索引](https://pypi.org/) | [OpenAI](https://pypi.org/pypi/openai/json)、[Anthropic](https://pypi.org/pypi/anthropic/json)、[Google](https://pypi.org/pypi/google-generativeai/json)、[Qianfan](https://pypi.org/pypi/qianfan/json) 按精确 upload_time_iso_8601 查窗 | 已检查 | 四项目均无本次首发文件；不替代 API 独立发布。 |
| SRC-OPENREVIEW | 原日路由已有停止的 Google OpenReview 入口，未触发其他独立身份 | 未触发 | 不尝试原决策停止的入口、镜像或同身份替代。 |

[来源原件与停止位置](../_sources/daily-20240529/SOURCE_EVIDENCE.md) · [精确论文与日期](../_sources/daily-20240529/PAPER_NOTES.md)

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [CogVLM2：CLI 量化与会话入口修订](https://github.com/zai-org/CogVLM2/commit/2d58b1d144988dc0270de39b7af3476adb840c6c) | 2024-05-28 | 当前公开 main 差额涉及模板、量化配置传递及评估输出，三者分别核。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [Vertex Gemini：请求端生成惩罚字段](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/release-notes#May_28_2024) | 2024-05-28 | 本日公开的是 Vertex Gemini 请求可见字段，属局部接口增量。 1 + 2 + 1 = 4 | 已关闭 | 仅报告 |
| [音乐生成的掩码长度与文本条件](https://arxiv.org/html/2405.15863v1) | 2024-05-28 | 让条件质量与提示信息有可辨的控制。 2 + 2 + 1 = 5 | 标准完成 | 仅报告 |
| [按下游选相容的低秩基](https://arxiv.org/html/2405.15877v1) | 2024-05-28 | 比较同 rank 下实际作用的方向。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [HySynth：用语言模型先验为文法求解排序](https://arxiv.org/html/2405.15880v1) | 2024-05-28 | 生成先验只影响搜索顺序，最终判定仍由 verifier。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [双向扩散状态空间的视觉扫描](https://arxiv.org/html/2405.15881v1) | 2024-05-28 | 非因果视觉 scan 的双侧访问不移给自回归 Decode。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [DBIM：保持边缘的非 Markov 扩散桥](https://arxiv.org/html/2405.15885v1) | 2024-05-28 | 分开扩散桥的训练假设与 sampling path。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [统计理论中多头多层路径的组合](https://arxiv.org/html/2405.15926v1) | 2024-05-28 | 将任务下路径交互与单独贡献分开。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [从 residual 读出潜在过程的信念几何](https://arxiv.org/html/2405.15943v1) | 2024-05-28 | 下一步分数不足时单独验被编码的历史统计。 3 + 2 + 2 = 7 | 深入完成 | 仅报告 |
| [SIMA：从视觉反馈构造自改进数据](https://arxiv.org/html/2405.15973v1) | 2024-05-28 | 将训练偏好构造与独立视觉评价分开。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [并行扩散采样的近似固定点预算](https://arxiv.org/html/2405.15986v1) | 2024-05-28 | 用状态和并行预算换少轮次。 3 + 2 + 2 = 7 | 深入完成 | 仅报告 |
| [PTQ4DiT：校准不同扩散步的显著通道](https://arxiv.org/html/2405.16005v1) | 2024-05-28 | 时间步与通道应协同绑定到校准。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [VideoStreaming：长视频的递推视觉记忆](https://arxiv.org/html/2405.16009v1) | 2024-05-28 | 固定 LLM 输入无法独自限制总空间与编码成本。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [MoEUT：跨深度共享专家而保分组状态](https://arxiv.org/html/2405.16039v1) | 2024-05-28 | 区分层共享与每次递归实际使用的专家支持。 3 + 2 + 2 = 7 | 深入完成 | 仅报告 |
| [SPP：适配后仍符合剪枝布局](https://arxiv.org/html/2405.16057v1) | 2024-05-28 | 把 adapter 合并后的物理稀疏作为验收。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [关键点式逐级推理蒸馏](https://arxiv.org/html/2405.16064v1) | 2024-05-28 | 监督目标的粒度需与独立终点比较。 2 + 2 + 1 = 5 | 标准完成 | 仅报告 |
| [DynRefer：区域对照中的动态分辨率](https://arxiv.org/html/2405.16071v1) | 2024-05-28 | 为目标区域分配视觉工作量，不必扩大全图。 2 + 2 + 1 = 5 | 标准完成 | 仅报告 |
| [PiToMe：谱先验减少 token 合并误删](https://arxiv.org/html/2405.16148v1) | 2024-05-28 | 只用两 token 相似度时易误删小而稀有的表示。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [RAG 稀疏上下文选择的证据分母](https://arxiv.org/html/2405.16178v1) | 2024-05-28 | 上下文删减和召回本身应单独验。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [FastQuery：压缩加密嵌入表的通信](https://arxiv.org/html/2405.16241v1) | 2024-05-28 | 通信预算应和固定协议角色、低位误差共验。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [ConStat：污染诊断的参照题集和模型族](https://arxiv.org/html/2405.16281v1) | 2024-05-28 | 污染诊断需要参照分布，原榜分数不充分。 3 + 2 + 2 = 7 | 深入完成 | 仅报告 |
| [生成置信度与同答概率的一致性](https://arxiv.org/html/2405.16282v1) | 2024-05-28 | 分开置信表达、内部一致性和准确率。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [TURNIP：在固定依赖下允许 I/O 调度可变](https://arxiv.org/html/2405.16283v1) | 2024-05-28 | 分离图的合法依赖与 I/O 就绪时钟。 3 + 3 + 2 = 8 | 深入完成 | 仅报告 |
| [SLoPe：双向稀疏和延后 adapter](https://arxiv.org/html/2405.16325v1) | 2024-05-28 | 把双向算子资格、稀疏损失和延迟适配分开。 3 + 3 + 2 = 8 | 深入完成 | 仅报告 |
| [反向 transition kernel 的可替换生成预算](https://arxiv.org/html/2405.16387v1) | 2024-05-28 | 将反向核与模型参数、测试时钟分别冻结。 2 + 2 + 1 = 5 | 标准完成 | 仅报告 |
| [多 reference 偏好训练的权重选择](https://arxiv.org/html/2405.16388v1) | 2024-05-28 | 参考策略的异质性须从训练目标权重里可见。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [SpinQuant：以目标量化器训练正交坐标](https://arxiv.org/html/2405.16406v1) | 2024-05-28 | 同样的未量化函数不决定旋转对具体低位链的适用性。 3 + 3 + 2 = 8 | 深入完成 | 整合 `INFER-TENSORRT-LLM` · [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md#量化前先诊断分布保持代数等价不等于保持量化结果) |
| [张量注意力的梯度计算边界](https://arxiv.org/html/2405.16411v1) | 2024-05-28 | 近似梯度的复杂度与数据幅值和误差同时变化。 2 + 2 + 3 = 7 | 深入完成 | 仅报告 |
| [高斯混合下扩散 score 的光滑性](https://arxiv.org/html/2405.16418v1) | 2024-05-28 | 写误差界时声明噪声日程与生成数据假设。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [CacheBlend：跨块 KV 只复用未修复位置](https://arxiv.org/html/2405.16444v1) | 2024-05-28 | 同时验收内容修复与存取调度，命中不足以证明状态等价。 3 + 3 + 2 = 8 | 深入完成 | 已有覆盖 `INFER-KV-CACHE` · [Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#任意-chunk-复用必须先修复-position-与-conditioning-seam) |
| [Preference Matching：RLHF 偏好分布塌缩](https://arxiv.org/html/2405.16455v1) | 2024-05-28 | 区分匹配异质偏好与平均得分最大化。 3 + 2 + 2 = 7 | 深入完成 | 仅报告 |
| [门控线性 RNN 的隐式 Attention 权重](https://arxiv.org/html/2405.16504v1) | 2024-05-28 | 按输入量化递推读取的历史影响。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [LoQT：低位底座周期吸收子空间更新](https://arxiv.org/html/2405.16528v1) | 2024-05-28 | 低位底座可迭代改写，但重编码是独立训练代价。 3 + 2 + 3 = 8 | 深入完成 | 仅报告 |
| [I2VEdit：首帧编辑和后续运动条件](https://arxiv.org/html/2405.16537v1) | 2024-05-28 | 在作者短视频编辑里，修改首帧与保存源片运动需分别核对。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Cocktail：混合人写与生成文档的检索测试](https://arxiv.org/html/2405.16546v1) | 2024-05-28 | 把生成文档当作检索语料变化，固定正例定义和文档构成后再对照。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [在线模型选择的质量成本反馈](https://arxiv.org/html/2405.16587v1) | 2024-05-28 | 路由分数只近似各候选的效用，比较时计入探测开销。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [视觉 Mamba 和线性注意力的状态分解](https://arxiv.org/html/2405.16605v1) | 2024-05-28 | 从共同线性状态式看门与遗忘的作用，再实测视觉结构差额。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [张量编译候选与计算图的交叉注意力](https://arxiv.org/html/2405.16623v1) | 2024-05-28 | 延时预测显式把实现候选与计算图配对，保留搜索和真机测时。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [TRAC：持续强化学习的参数更新步长](https://arxiv.org/html/2405.16642v1) | 2024-05-28 | 将额外步长机制与基础优化器分开，局部评估任务切换中的更新。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [微调 MoE 的专家剪除](https://arxiv.org/html/2405.16646v1) | 2024-05-28 | 专家剪除的有效性随微调分布、门和保留个数而变化。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [冻结语言模型的非原生模态对齐](https://arxiv.org/html/2405.16700v1) | 2024-05-28 | 冻结 LLM 可借映射消费若干非原生输入，外部编码条件仍需保留。 2 + 2 + 1 = 5 | 标准完成 | 仅报告 |
| [可解释嵌入的问答式坐标](https://arxiv.org/html/2405.16714v1) | 2024-05-28 | 将嵌入轴绑定可读问题仍需验证回答与判别器。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [注意力层中关系和感知通道拆分](https://arxiv.org/html/2405.16727v1) | 2024-05-28 | 把事物属性和可比较关系分路线，再检验二者组合的必要性。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [线性探针再微调的核近似](https://arxiv.org/html/2405.16747v1) | 2024-05-28 | 线性探针作为微调初值时，已有置信与后续可改变表示要分开验。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [DMPlug：扩散反演中的轨迹约束](https://arxiv.org/html/2405.16749v1) | 2024-05-28 | 让候选来自冻结生成轨迹，再对观测残差优化，依赖对退化算子的定义。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [稀疏梯度估计与零阶查询](https://arxiv.org/html/2405.16805v1) | 2024-05-28 | 减少探测调用的前提是目标梯度可稀疏近似，重建仍耗资源。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [上下文示例的仿真域偏移适应](https://arxiv.org/html/2405.16819v1) | 2024-05-28 | 在有明确定义的源目标关系时，测试 Transformer 能否从上下文适配。 2 + 2 + 1 = 5 | 标准完成 | 仅报告 |
| [Transformer 内部优化的模型内诊断](https://arxiv.org/html/2405.16845v1) | 2024-05-28 | 在可控序列上测模型是否形成隐式更新与其训练条件。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [EM 蒸馏中的单步扩散目标](https://arxiv.org/html/2405.16852v1) | 2024-05-28 | 把教师分布校正与学生生成更新分开，比较固定一步效果。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [有辅助分布的扩散迁移](https://arxiv.org/html/2405.16876v1) | 2024-05-28 | 扩散迁移须同时验源样本带来的统计收益和偏差。 2 + 2 + 1 = 5 | 标准完成 | 仅报告 |
| [口头不确定度与模型内在分布](https://arxiv.org/html/2405.16908v1) | 2024-05-28 | 让模型说出不确定度仍须独立对精确概率语义及准确率。 3 + 2 + 2 = 7 | 深入完成 | 仅报告 |
| [语种组成与视觉语言表示迁移](https://arxiv.org/html/2405.16915v1) | 2024-05-28 | 多语增加的效用随基础数据和视觉任务改变，需匹配语料预算。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [VoCoT：中间推理位置的视觉绑定](https://arxiv.org/html/2405.16919v1) | 2024-05-28 | 把中间步骤连回区域，使视觉证据可查而不认证因果正确。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [认知可读性与答案表达的层差](https://arxiv.org/html/2405.16964v1) | 2024-05-28 | 中间表示可以读到的信号与最终回答表现分别度量。 2 + 2 + 1 = 5 | 标准完成 | 仅报告 |
| [离散扩散的二元翻转预测](https://arxiv.org/html/2405.17035v1) | 2024-05-28 | 把离散更新写成逐位置的分类预测，记录更新耦合和执行预算。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [SelfCP：冻结模型的上下文压缩](https://arxiv.org/html/2405.17052v1) | 2024-05-28 | 压缩首先改变接收端读入的表示，不能把外部正文截断率当任务成功率。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Langevin 采样的 Poisson 中点近似](https://arxiv.org/html/2405.17068v1) | 2024-05-28 | 以随机中点重排漂移求值预算，只在原分析条件下读收敛。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [长度及随机设置造成的输出相变](https://arxiv.org/html/2405.17088v1) | 2024-05-28 | 所见相变是规定输出统计量的阈值诊断。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [扩散桥自编码的双端表示](https://arxiv.org/html/2405.17111v1) | 2024-05-28 | 桥的端点用于约束可读表示和重建，各任务单独验。 2 + 2 + 1 = 5 | 标准完成 | 仅报告 |
| [CLAQ：极低位量化的列和行预算](https://arxiv.org/html/2405.17233v1) | 2024-05-28 | 报告精度分配与表示混合的局部样本，不免部署成本。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [表格 ICL 的类别和任务先验](https://arxiv.org/html/2405.17248v1) | 2024-05-28 | 类别分布与训练任务先验共同决定可复现范围。 2 + 2 + 1 = 5 | 标准完成 | 仅报告 |
| [GenWarp：语义特征作为视角变换补全条件](https://arxiv.org/html/2405.17251v1) | 2024-05-28 | 已知几何支持的特征变换与不可见内容的生成须分开验。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [人类反馈下的 prompt 搜索预算](https://arxiv.org/html/2405.17346v1) | 2024-05-28 | 都在固定候选/反馈预算下对比同一优化问题。 2 + 2 + 1 = 5 | 标准完成 | 仅报告 |
| [动态 rank 分配的 DoRA](https://arxiv.org/html/2405.17357v1) | 2024-05-28 | 在同一低秩额度下比较 rank 转移过程而非只看总秩。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [POMDP 中历史聚合与训练状态](https://arxiv.org/html/2405.17358v1) | 2024-05-28 | 有限观测下必须对照是否需要完整历史及状态估计误差。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [受限单层解码器的循环等价与防御验证](https://arxiv.org/html/2405.17361v1) | 2024-05-28 | 按精确架构和保证对象处理等价，可验证范围有限。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [完美拟合后表征如何继续变化](https://arxiv.org/html/2405.17377v1) | 2024-05-28 | 相同训练损失下，方向和类间结构可保留阶段信息。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [MindMerger：多语推理的语义映射](https://arxiv.org/html/2405.17386v1) | 2024-05-28 | 固定语言、题型和题目难度下检查映射是否保留语义条件。 2 + 2 + 1 = 5 | 标准完成 | 仅报告 |
| [有限定点 SSM 的表达性刻画](https://arxiv.org/html/2405.17394v1) | 2024-05-28 | 把代数可表达性、有限精度和合法下一 token 的任务分开。 3 + 3 + 2 = 8 | 深入完成 | 整合 `MODEL-LONG-CONTEXT` · [Ch22](../../../../books/part-02-model/22-long-context.md#从固定动力学走向选择性与耦合) |
| [数位位置嵌入与 Transformer 加法](https://arxiv.org/html/2405.17399v1) | 2024-05-28 | 改变数位对齐后重新测长位数进位，不能只看参数或更长位置表。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [重分配扩散训练时间步的计算](https://arxiv.org/html/2405.17403v1) | 2024-05-28 | 训练分配随噪声级而变，报告作者受测的迭代与指标目标。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Matryoshka 多模态模型的可变视觉 token](https://arxiv.org/html/2405.17430v1) | 2024-05-28 | 一套模型支持多个视觉 token 数，测不同任务在每档预算的退化。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [TransNormerLLM：Lightning Attention 进入整体模型](https://arxiv.org/html/2405.17381v1) | 2024-05-28 | 仅审本版整体模型改动与受测部件，块状线性注意力沿用旧一方证据。 3 + 2 + 2 = 7 | 深入完成 | 仅报告 |
| [NV-Embed：池化读出与检索训练阶段](https://arxiv.org/html/2405.17428v1) | 2024-05-28 | 池化和训练流水各有消融，模型榜分不能单证任何机制。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Transformers as Decision Makers：补充离线条件与分布外界限](https://arxiv.org/html/2310.08566v2) | 2024-05-28 | 修订明确学习保证和可表达性分别依赖哪些分布条件。 重要修订，不重复评分 | 深入完成 | 仅报告 |

## 4. 证据与知识整合

### [CogVLM2：CLI 量化与会话入口修订](https://github.com/zai-org/CogVLM2/commit/2d58b1d144988dc0270de39b7af3476adb840c6c)

GH Archive 当窗 public Push 38758184422（05-28 03:18:14Z）绑定 main，代码对象 03:18:10Z 单独记录。#49 已有 4/8 位入口，当前 CLI 显式传对应 BitsAndBytesConfig，text-only 交 build_conversation_input_ids 后解，跳过特殊 token。fine-tune 默认 prompt/answer 512/512→128/128，pad 2306→2303，移除 evaluation 的 generated ROUGE 而保 loss。只采静态路径；模型权重入口、显存和训练效果按原家族版本。

### [Vertex Gemini：请求端生成惩罚字段](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/release-notes#May_28_2024)

Vertex 一方 05-28 条目直接列 frequencyPenalty 和 presencePenalty。前者处理随重复出现次数累积的倾向，后者基于已出现；请求控制与生成质量分开。05-24 GA 条目、后续 Gemini Developer API 客户端支持是版本或通道角色，保本日源的日期级口径和适用路由。未测取值边界、特定模型行为及其他地区。

### [音乐生成的掩码长度与文本条件](https://arxiv.org/html/2405.15863v1)

精确 `2405.15863v1`，当窗 arXiv 角色由提交队列与 [同一 DOI 登记](https://api.datacite.org/dois/10.48550/arxiv.2405.15863) 联合限定。§§3–6/Tables1–2。先在离散音码上比较文本标签与描述，再按含质量表示的条件进行迭代 unmask，分别报告生成与描述贴合。作者训练使用的带评分曲目和生成任务限制结论，音码解码成本独立。

### [按下游选相容的低秩基](https://arxiv.org/html/2405.15877v1)

精确 `2405.15877v1`，当窗 arXiv 角色由提交队列与 [同一 DOI 登记](https://api.datacite.org/dois/10.48550/arxiv.2405.15877) 联合限定。§§3–4.4。面向目标任务选一组从原权重分解产生的基，数学和普通代码任务分别与常规低秩表示比较。有限模型与任务选择的结果不表示所有基可复用，训练和额外储存都计。

### [HySynth：用语言模型先验为文法求解排序](https://arxiv.org/html/2405.15880v1)

精确 `2405.15880v1`，当窗 arXiv 角色由提交队列与 [同一 DOI 登记](https://api.datacite.org/dois/10.48550/arxiv.2405.15880) 联合限定。§§3–4/Figs2–3。给普通程序合成固定 DSL，将语言模型采样转成文法产生式统计，对枚举候选赋权，按既定可执行约束验证。统一搜索预算下小任务有效，typed grammar 覆盖和最终 correctness 各有条件。

### [双向扩散状态空间的视觉扫描](https://arxiv.org/html/2405.15881v1)

精确 `2405.15881v1`，当窗 arXiv 角色由提交队列与 [同一 DOI 登记](https://api.datacite.org/dois/10.48550/arxiv.2405.15881) 联合限定。§§3.1–3.4/4.1–4.3、Tables1–2。图像和视频生成用双向选择性 scan 覆盖单方向盲区，输入尺寸增加时对照 DiT 的参数、FID 与算量。属于 Mo、Tian 的独立稿，和 .14224 的 U 形骨干身份分开。原吞吐与生成质量仍按所测。

### [DBIM：保持边缘的非 Markov 扩散桥](https://arxiv.org/html/2405.15885v1)

精确 `2405.15885v1`，当窗 arXiv 角色由提交队列与 [同一 DOI 登记](https://api.datacite.org/dois/10.48550/arxiv.2405.15885) 联合限定。§§3–4、Table1/Fig1。以成对端点构造替代中间路径，在解析桥的相应边缘下复用已训 denoiser，支持确定与随机步进。图像修复和翻译有局部步数对照，shared marginals 不意味联合路径或任意步长近似等价。

### [统计理论中多头多层路径的组合](https://arxiv.org/html/2405.15926v1)

精确 `2405.15926v1`，当窗 arXiv 角色由提交队列与 [同一 DOI 登记](https://api.datacite.org/dois/10.48550/arxiv.2405.15926) 联合限定。§§2–4。对简化多层 attention 路径建立统计量，在 HMM 序列和 one-shot 图像分类中比较路径干预。简化网络和任务结构限定归因，不能直接解释真实大模型单头的因果贡献。

### [从 residual 读出潜在过程的信念几何](https://arxiv.org/html/2405.15943v1)

精确 `2405.15943v1`，当窗 arXiv 角色由提交队列与 [同一 DOI 登记](https://api.datacite.org/dois/10.48550/arxiv.2405.15943) 联合限定。§§2.1–2.3/3.1–3.3/4.4。生成数据来自显式 HMM，prefix 给潜状态后验。线性读出匹配 simplex，另用下一 token 预测很接近而潜状态不同的受控情形。只支持该生成过程的线性信息和相关几何，未证任意自然语言模型使用同一坐标。

### [SIMA：从视觉反馈构造自改进数据](https://arxiv.org/html/2405.15973v1)

精确 `2405.15973v1`，当窗 arXiv 角色由提交队列与 [同一 DOI 登记](https://api.datacite.org/dois/10.48550/arxiv.2405.15973) 联合限定。§§3–4/Tables1–3。同图生成多答，用已有模型的对照评价构造偏好，消融不同自改进配方。幻觉、理解和训练集分别读，judge 与自生成样本的误差可能相关，作者分数不能直接代替图像事实。

### [并行扩散采样的近似固定点预算](https://arxiv.org/html/2405.15986v1)

精确 `2405.15986v1`，当窗 arXiv 角色由提交队列与 [同一 DOI 登记](https://api.datacite.org/dois/10.48550/arxiv.2405.15986) 联合限定。§§2.3/3.1–3.2/§4。允许多个时间位置并行更新，以受限 stochastic process 或 probability-flow ODE 定点逼近。理论复杂度依误差假设和可用并行算力，实测模型和加速不能脱离总计算、迭代收敛与中间态。

### [PTQ4DiT：校准不同扩散步的显著通道](https://arxiv.org/html/2405.16005v1)

精确 `2405.16005v1`，当窗 arXiv 角色由提交队列与 [同一 DOI 登记](https://api.datacite.org/dois/10.48550/arxiv.2405.16005) 联合限定。§§4.1–4.3/5.2–5.3、Tables1–3。统计去噪时刻的通道排名稳定性，按时间校准并在两侧平衡通道。ImageNet 256/512 W4A8 和局部消融限该 guidance、quantizer；未证在线 kernel 收益或其他步进同益。

### [VideoStreaming：长视频的递推视觉记忆](https://arxiv.org/html/2405.16009v1)

精确 `2405.16009v1`，当窗 arXiv 角色由提交队列与 [同一 DOI 登记](https://api.datacite.org/dois/10.48550/arxiv.2405.16009) 联合限定。§§3.1–3.4/4.2、Tables2–4。连续 clip 带前段视觉记忆继续编码，再按当前问题从保留记忆中选固定数输入 LLM。最终视觉 token cap 与总扫描、历史保存的预算不同，原训练方式和实际问答各自对照。

### [MoEUT：跨深度共享专家而保分组状态](https://arxiv.org/html/2405.16039v1)

精确 `2405.16039v1`，当窗 arXiv 角色由提交队列与 [同一 DOI 登记](https://api.datacite.org/dois/10.48550/arxiv.2405.16039) 联合限定。§§2.1–2.4/3/5、Table2。共享层权重并将 FFN/self-attention 子操作分成专家，比较 layer grouping 改变容量与梯度传播，归一、路由和大小有联动。语言建模的参数、算量和迁移分别读。

### [SPP：适配后仍符合剪枝布局](https://arxiv.org/html/2405.16057v1)

精确 `2405.16057v1`，当窗 arXiv 角色由提交队列与 [同一 DOI 登记](https://api.datacite.org/dois/10.48550/arxiv.2405.16057) 联合限定。§§3–4.2–4.4。对已剪枝模型按结构支持学习更新，合并时检查稀疏布局并以同研究不同稀疏率对照。布局可供适配 kernel，未保证实际训练吞吐或所有下游不退。

### [关键点式逐级推理蒸馏](https://arxiv.org/html/2405.16064v1)

精确 `2405.16064v1`，当窗 arXiv 角色由提交队列与 [同一 DOI 登记](https://api.datacite.org/dois/10.48550/arxiv.2405.16064) 联合限定。§§3/4.3、Tables1–2。从 teacher 轨迹提取关键监督，逐级训练 student，另验原完整链和最终任务。数学与普通问题只在给定 teacher／答案协议比较，轨迹摘取未验证任意外部事实。

### [DynRefer：区域对照中的动态分辨率](https://arxiv.org/html/2405.16071v1)

精确 `2405.16071v1`，当窗 arXiv 角色由提交队列与 [同一 DOI 登记](https://api.datacite.org/dois/10.48550/arxiv.2405.16071) 联合限定。§§3–4.2。给同一区域不同粒度视觉输入和动态条件，区域引用或识别评价分别绑定图像基准，裁剪输入和传统全图 patch 数分开。不能仅凭参考任务结果批准所有图像场景。

### [PiToMe：谱先验减少 token 合并误删](https://arxiv.org/html/2405.16148v1)

精确 `2405.16148v1`，当窗 arXiv 角色由提交队列与 [同一 DOI 登记](https://api.datacite.org/dois/10.48550/arxiv.2405.16148) 联合限定。§§3.1–3.3/4.1–4.5。对表示图的近邻密度赋能量，优先处理冗余簇并维持代表信息，图粗化谱关系有限制。视觉问答、检索与分类各报压缩/质量，排名和其他序列任务开销独立。

### [RAG 稀疏上下文选择的证据分母](https://arxiv.org/html/2405.16178v1)

精确 `2405.16178v1`，当窗 arXiv 角色由提交队列与 [同一 DOI 登记](https://api.datacite.org/dois/10.48550/arxiv.2405.16178) 联合限定。§§3/4.1–4.2/5.3–5.5、Tables1–2。先用问题与文档证据相关性确定可抽稀片段，实证分别测已删信息、答案质量与评价器对人差异。接近的回答分不能认证所需信息无遗漏。

### [FastQuery：压缩加密嵌入表的通信](https://arxiv.org/html/2405.16241v1)

精确 `2405.16241v1`，当窗 arXiv 角色由提交队列与 [同一 DOI 登记](https://api.datacite.org/dois/10.48550/arxiv.2405.16241) 联合限定。§§2.2–2.4/4.2–4.3/5、Table2。按协议同态打包和低位嵌入分组减少传输，端点所见、粒度误差与重构成本分别限定。只保私密查询的防守目标及所测配置，无部署或普适隐私承诺。

### [ConStat：污染诊断的参照题集和模型族](https://arxiv.org/html/2405.16281v1)

精确 `2405.16281v1`，当窗 arXiv 角色由提交队列与 [同一 DOI 登记](https://api.datacite.org/dois/10.48550/arxiv.2405.16281) 联合限定。§§2.1–2.2/3/4.2–4.4、Table4。用参考模型学出主任务和派生参照任务的预期关系，再判断被测模型是否只在主数据异常好。合成污染与真实模型相关性分开，数据偏移也可形成类似残差，不能认证训练历史。

### [生成置信度与同答概率的一致性](https://arxiv.org/html/2405.16282v1)

精确 `2405.16282v1`，当窗 arXiv 角色由提交队列与 [同一 DOI 登记](https://api.datacite.org/dois/10.48550/arxiv.2405.16282) 联合限定。§§3.3/4/5.2、Table1。分别比较话语或评分和模型回答概率、正确率的相关性，保每个设置的信心输入和答案概率口径。消融只支持给定题集，表达的高置信不能成 correctness。

### [TURNIP：在固定依赖下允许 I/O 调度可变](https://arxiv.org/html/2405.16283v1)

精确 `2405.16283v1`，当窗 arXiv 角色由提交队列与 [同一 DOI 登记](https://api.datacite.org/dois/10.48550/arxiv.2405.16283) 联合限定。原 Methods 的调度、依赖图和 offload 小节及作者 Runtime Evaluation。CPU 与 GPU 中间态按依赖关系提前加载或释放，调度顺序可变以吸收执行时间变化，实际读取仍等待 readiness。CPU RAM、HBM、传输量和被测模型分别结算。

### [SLoPe：双向稀疏和延后 adapter](https://arxiv.org/html/2405.16325v1)

精确 `2405.16325v1`，当窗 arXiv 角色由提交队列与 [同一 DOI 登记](https://api.datacite.org/dois/10.48550/arxiv.2405.16325) 联合限定。§§2.1–2.4/3.1–3.2、Tables3–4。稀疏权重的 forward 与 backward 视图各处理，并结算重排、转换与延后训练的低秩补偿。BERT/作者 LLM 的质量、显存和真实算子各核；不是所有参数及梯度都具同一 2:4 原生路径。

### [反向 transition kernel 的可替换生成预算](https://arxiv.org/html/2405.16387v1)

精确 `2405.16387v1`，当窗 arXiv 角色由提交队列与 [同一 DOI 登记](https://api.datacite.org/dois/10.48550/arxiv.2405.16387) 联合限定。§§3–5。以固定扩散模型构造不同反向 transition 的快采样，控制各步噪声和目标约束，同基准比较生成和 NFE。有限 steps 不证明任意 schedule 或目标分布一致。

### [多 reference 偏好训练的权重选择](https://arxiv.org/html/2405.16388v1)

精确 `2405.16388v1`，当窗 arXiv 角色由提交队列与 [同一 DOI 登记](https://api.datacite.org/dois/10.48550/arxiv.2405.16388) 联合限定。§§3.3–3.4/4.5。复用多个 reference 的序列分数并给样本分配权重，对照单 reference 或多次重复训练。额外评分、权重选择和模型人群分别限制；指标改善不能直接证明全部细分偏好获得长期维护。

### [SpinQuant：以目标量化器训练正交坐标](https://arxiv.org/html/2405.16406v1)

精确 `2405.16406v1`，当窗 arXiv 角色由提交队列与 [同一 DOI 登记](https://api.datacite.org/dois/10.48550/arxiv.2405.16406) 联合限定。§§2.2/3.1–3.2/Fig4/§4.3.1 Table2。冻结底座并在 WikiText2 校准旋转，Residual R1 与每头 Value 到输出 R2 可折入，R3/R4 保固定在线变换。随后用 GPTQ 量化权重时，学习旋转只开 activation/KV 的 16-4-KV 对照优于同时启用低位权重的 4-4-KV，对比仍以同 W4A4 eval 为准。Ch49 新段只吸收这条选择条件。 实际 Ch49 给两组可学习可折叠旋转，保 R3/R4 固定在线位置。§4.3.1 Table2 的 WikiText2 校准是 16-4-KV 路径与 4-4-KV 比较，之后再做 GPTQ，评估 W4A4/KV16 或 4；本证只在原 LLaMA 配置。

### [张量注意力的梯度计算边界](https://arxiv.org/html/2405.16411v1)

精确 `2405.16411v1`，当窗 arXiv 角色由提交队列与 [同一 DOI 登记](https://api.datacite.org/dois/10.48550/arxiv.2405.16411) 联合限定。§§3–6。利用高阶 tensor-attention 的代数结构给近似梯度算法，复杂度依赖元素有界和误差条件，hardness 给另一幅值范围的反侧。浮点实现、内存和 GPU 时间不会单由理论阶决定。

### [高斯混合下扩散 score 的光滑性](https://arxiv.org/html/2405.16418v1)

精确 `2405.16418v1`，当窗 arXiv 角色由提交队列与 [同一 DOI 登记](https://api.datacite.org/dois/10.48550/arxiv.2405.16418) 联合限定。§§2–4。将 score/Hessian 变化绑到 mixture 的成分及各时间的方差，不将全程 Lipschitz 视为同一常数。原解析和小模型条件不能认证训练后的非高斯得分。

### [CacheBlend：跨块 KV 只复用未修复位置](https://arxiv.org/html/2405.16444v1)

精确 `2405.16444v1`，当窗 arXiv 角色由提交队列与 [同一 DOI 登记](https://api.datacite.org/dois/10.48550/arxiv.2405.16444) 联合限定。§§3.2–3.3/4.2–4.3 Figs6–9/§5/§7。单独构造 chunk 的 KV 缺前文条件，RoPE 对齐不恢复内容。全算首层后依 KV/attention 偏差排序，在存活支集中逐层缩小，加载与修复可在依赖和时限允许时重叠。§5.1 不等式与 4K Llama-7B、15%、3ms compute/16ms NVMe load 例不自洽，按实测例及独立质量条件保范围。Ch45 已承载跨块依赖、full prefill fallback 和逐层存活约束。 §4/Figs6–9 是 KV 差异估计及逐层复用的实证，观察表格受 prefill、加载与复算重叠控制。v1 的 compute/load 不等式与数值叙述有张力，以原图时序和可重叠成本分项，不据有争议等式计算端到端收益。Ch45 现有上游状态、position / conditioning seam 与全量回退边界已经覆盖设计。

### [Preference Matching：RLHF 偏好分布塌缩](https://arxiv.org/html/2405.16455v1)

精确 `2405.16455v1`，当窗 arXiv 角色由提交队列与 [同一 DOI 登记](https://api.datacite.org/dois/10.48550/arxiv.2405.16455) 联合限定。§§2/3.1–3.4/4–5。区分选最常见答案与匹配分布，并推导在相应偏好及策略条件下的正则，保作者有限模拟和模型样本。不同人群与任务效用不可互换，entropy 增加不保证所有偏好被保住。

### [门控线性 RNN 的隐式 Attention 权重](https://arxiv.org/html/2405.16504v1)

精确 `2405.16504v1`，当窗 arXiv 角色由提交队列与 [同一 DOI 登记](https://api.datacite.org/dois/10.48550/arxiv.2405.16504) 联合限定。§§3.1–3.3、Tables1/3–4。将若干类型递推展开成过去位置的系数，比较输入相关遗忘和读出在视觉统计中的角色。展式来自固定输入，不能读取任意新 query 或认证内部贡献因果。

### [LoQT：低位底座周期吸收子空间更新](https://arxiv.org/html/2405.16528v1)

精确 `2405.16528v1`，当窗 arXiv 角色由提交队列与 [同一 DOI 登记](https://api.datacite.org/dois/10.48550/arxiv.2405.16528) 联合限定。§§2.1/3.2–3.3/4.1–4.3、Table2。按定点全梯度构造低秩基，短周期更新后融合并补偿地再压 NF4，需要偶发高精度梯度、SVD 和格式更新。DeBERTa、生成预训和显存实验分别比无量化、GaLore 或 QLoRA，限受测硬件/预算。

### [I2VEdit：首帧编辑和后续运动条件](https://arxiv.org/html/2405.16537v1)

精确 `2405.16537v1`，当窗 arXiv 角色由提交队列与 [同一 DOI 登记](https://api.datacite.org/dois/10.48550/arxiv.2405.16537) 联合限定。§3 的起始帧改写与 motion adapter/特征复用分工，§4 做结构与时序对照；遮挡、长窗口和较大运动下仍可能形成冲突。

### [Cocktail：混合人写与生成文档的检索测试](https://arxiv.org/html/2405.16546v1)

精确 `2405.16546v1`，当窗 arXiv 角色由提交队列与 [同一 DOI 登记](https://api.datacite.org/dois/10.48550/arxiv.2405.16546) 联合限定。§§3–5 区分不同比例和生成模型，比较检索器偏好及 RAG 表现。标注和语料生成选择是比较条件；文档获得较高排序与证据更可靠仍需分别核对。

### [在线模型选择的质量成本反馈](https://arxiv.org/html/2405.16587v1)

精确 `2405.16587v1`，当窗 arXiv 角色由提交队列与 [同一 DOI 登记](https://api.datacite.org/dois/10.48550/arxiv.2405.16587) 联合限定。§§3–5 以奖励模型近似候选输出价值，分别检验选择成本与最终质量；路由错误、评分成本、服务负荷和新模型加入的成本另验。

### [视觉 Mamba 和线性注意力的状态分解](https://arxiv.org/html/2405.16605v1)

精确 `2405.16605v1`，当窗 arXiv 角色由提交队列与 [同一 DOI 登记](https://api.datacite.org/dois/10.48550/arxiv.2405.16605) 联合限定。§§3–5 从线性注意力形式分离门、遗忘及网络布局，在视觉基准做组件对照；理论形式与实际块性能的比较条件不同。

### [张量编译候选与计算图的交叉注意力](https://arxiv.org/html/2405.16623v1)

精确 `2405.16623v1`，当窗 arXiv 角色由提交队列与 [同一 DOI 登记](https://api.datacite.org/dois/10.48550/arxiv.2405.16623) 联合限定。模型与实验分开描述计算图表示、候选配置的相互条件、固定 benchmark 下的延时预测；跨硬件和未见图的推广须复测，未将代理排序当编译验证。

### [TRAC：持续强化学习的参数更新步长](https://arxiv.org/html/2405.16642v1)

精确 `2405.16642v1`，当窗 arXiv 角色由提交队列与 [同一 DOI 登记](https://api.datacite.org/dois/10.48550/arxiv.2405.16642) 联合限定。§§3–5 在已有基础优化器更新之上引入以参考参数为中心的标量无参更新及多尺度聚合；只采普通仿真环境的固定协议，不把单组稳定解释成通用遗忘保证。

### [微调 MoE 的专家剪除](https://arxiv.org/html/2405.16646v1)

精确 `2405.16646v1`，当窗 arXiv 角色由提交队列与 [同一 DOI 登记](https://api.datacite.org/dois/10.48550/arxiv.2405.16646) 联合限定。方法和实验区分微调目标任务下的专家身份与训练出的门，并报告剪除后的任务结果；理论依赖文中数据与网络条件，服务端收益另核。

### [冻结语言模型的非原生模态对齐](https://arxiv.org/html/2405.16700v1)

精确 `2405.16700v1`，当窗 arXiv 角色由提交队列与 [同一 DOI 登记](https://api.datacite.org/dois/10.48550/arxiv.2405.16700) 联合限定。§§3–5 区分映射或外模态编码的投入与冻结文本骨干，可迁移表现局限作者输入构造和任务；语义对齐和 tokenizer / 接口兼容分别核验。

### [可解释嵌入的问答式坐标](https://arxiv.org/html/2405.16714v1)

精确 `2405.16714v1`，当窗 arXiv 角色由提交队列与 [同一 DOI 登记](https://api.datacite.org/dois/10.48550/arxiv.2405.16714) 联合限定。§§2–4 把描述具体属性的问题用作坐标并由 LM 生成、判别；作者任务比较可解释特征和下游效用。问题或判别的偏差随表示传递。

### [注意力层中关系和感知通道拆分](https://arxiv.org/html/2405.16727v1)

精确 `2405.16727v1`，当窗 arXiv 角色由提交队列与 [同一 DOI 登记](https://api.datacite.org/dois/10.48550/arxiv.2405.16727) 联合限定。方法和合成任务明确分开对象属性与关系的读出；设计比标准注意力在作者任务中表现不同，无法用关系数据的已知生成机制代表普通语言。

### [线性探针再微调的核近似](https://arxiv.org/html/2405.16747v1)

精确 `2405.16747v1`，当窗 arXiv 角色由提交队列与 [同一 DOI 登记](https://api.datacite.org/dois/10.48550/arxiv.2405.16747) 联合限定。理论及实验区分只更新探针与随后开启骨干，对应梯度和分布条件有别。核近似及作者实验不认证远离初始点时测出的现实变化。

### [DMPlug：扩散反演中的轨迹约束](https://arxiv.org/html/2405.16749v1)

精确 `2405.16749v1`，当窗 arXiv 角色由提交队列与 [同一 DOI 登记](https://api.datacite.org/dois/10.48550/arxiv.2405.16749) 联合限定。§§3–5 把正向观测拟合和隐变量经扩散采样器可生成分开，比较多个普通图像反问题与执行成本；测量模型、初始化和不良局部解依旧是约束。

### [稀疏梯度估计与零阶查询](https://arxiv.org/html/2405.16805v1)

精确 `2405.16805v1`，当窗 arXiv 角色由提交队列与 [同一 DOI 登记](https://api.datacite.org/dois/10.48550/arxiv.2405.16805) 联合限定。§§2–4 把函数值探测当压缩测量并按稀疏先验重建估计。批次、噪声、查询数和重建开销均需比较；非稀疏目标不能套同样保证。

### [上下文示例的仿真域偏移适应](https://arxiv.org/html/2405.16819v1)

精确 `2405.16819v1`，当窗 arXiv 角色由提交队列与 [同一 DOI 登记](https://api.datacite.org/dois/10.48550/arxiv.2405.16819) 联合限定。§§2–4 以带分布变化的示例/查询设置形成对照，区分上下文适应、训练任务先验和一般参数微调；作者生成域的效果不可外推任意目标偏移。

### [Transformer 内部优化的模型内诊断](https://arxiv.org/html/2405.16845v1)

精确 `2405.16845v1`，当窗 arXiv 角色由提交队列与 [同一 DOI 登记](https://api.datacite.org/dois/10.48550/arxiv.2405.16845) 联合限定。§§2–5 固定合成生成过程，分开对隐状态可读结果、训练尺度变化和普通测试表现；学习出的内部趋势来自作者构造，不等价于生产模型稳定执行显式优化。

### [EM 蒸馏中的单步扩散目标](https://arxiv.org/html/2405.16852v1)

精确 `2405.16852v1`，当窗 arXiv 角色由提交队列与 [同一 DOI 登记](https://api.datacite.org/dois/10.48550/arxiv.2405.16852) 联合限定。§§3–4 把学生与教师边缘分布的匹配写为交替更新，比较作者规定的图像生成与一步预算；教师近似、噪声估计和误差仍单独计。

### [有辅助分布的扩散迁移](https://arxiv.org/html/2405.16876v1)

精确 `2405.16876v1`，当窗 arXiv 角色由提交队列与 [同一 DOI 登记](https://api.datacite.org/dois/10.48550/arxiv.2405.16876) 联合限定。设定、理论和模拟分别区分源数据规模、源目标接近性与目标 score 适配；风险界限于明确统计假设，其他分布可负迁移。

### [口头不确定度与模型内在分布](https://arxiv.org/html/2405.16908v1)

精确 `2405.16908v1`，当窗 arXiv 角色由提交队列与 [同一 DOI 登记](https://api.datacite.org/dois/10.48550/arxiv.2405.16908) 联合限定。§§2–5 固定模型和问答样本，分开直接概率与语言表达的不同读数并看跨题稳定性；输出语气、可报告校准和实际正确率不是同一指标。

### [语种组成与视觉语言表示迁移](https://arxiv.org/html/2405.16915v1)

精确 `2405.16915v1`，当窗 arXiv 角色由提交队列与 [同一 DOI 登记](https://api.datacite.org/dois/10.48550/arxiv.2405.16915) 联合限定。§§3–5 在作者数据构成和视觉模型上比较训练语言多样性、规模/分布控制与多任务结果，数据质量及各语种覆盖仍可驱动差异。

### [VoCoT：中间推理位置的视觉绑定](https://arxiv.org/html/2405.16919v1)

精确 `2405.16919v1`，当窗 arXiv 角色由提交队列与 [同一 DOI 登记](https://api.datacite.org/dois/10.48550/arxiv.2405.16919) 联合限定。§§3–4 把指向视觉区域的中间对象绑定到后续推理，数据生成与评价分开；局部指认质量独立于最终回答，受选区/标签误差影响。

### [认知可读性与答案表达的层差](https://arxiv.org/html/2405.16964v1)

精确 `2405.16964v1`，当窗 arXiv 角色由提交队列与 [同一 DOI 登记](https://api.datacite.org/dois/10.48550/arxiv.2405.16964) 联合限定。方法和实验比较在若干层训练探针的可读 signal 及最终输出对齐。探针数据、提示和回答正确率需拆开，无由可读性证明生成过程采用相同读出。

### [离散扩散的二元翻转预测](https://arxiv.org/html/2405.17035v1)

精确 `2405.17035v1`，当窗 arXiv 角色由提交队列与 [同一 DOI 登记](https://api.datacite.org/dois/10.48550/arxiv.2405.17035) 联合限定。§§2–4 以离散单元的翻转过程建模生成，分类所需的是相应局部概率，作者只测特定符号/图像分布、时间步与模型。

### [SelfCP：冻结模型的上下文压缩](https://arxiv.org/html/2405.17052v1)

精确 `2405.17052v1`，当窗 arXiv 角色由提交队列与 [同一 DOI 登记](https://api.datacite.org/dois/10.48550/arxiv.2405.17052) 联合限定。§§3–5 压缩模型和接收端复用冻结主体及专门读入接口，训练映射保留任务相关状态；长任务信息损失和额外编码预算都受实验限制。

### [Langevin 采样的 Poisson 中点近似](https://arxiv.org/html/2405.17068v1)

精确 `2405.17068v1`，当窗 arXiv 角色由提交队列与 [同一 DOI 登记](https://api.datacite.org/dois/10.48550/arxiv.2405.17068) 联合限定。理论将漂移中点近似与随机调度误差分开，看定量假设和扩散实验；分布误差界、函数调用以及实际时间分开。

### [长度及随机设置造成的输出相变](https://arxiv.org/html/2405.17088v1)

精确 `2405.17088v1`，当窗 arXiv 角色由提交队列与 [同一 DOI 登记](https://api.datacite.org/dois/10.48550/arxiv.2405.17088) 联合限定。§§2–4 在作者规定的测量定义和模型输出采样中看温度、长度等变化，区分输出统计与可用质量；不同 tokenizer、采样/样本量下边界需重验。

### [扩散桥自编码的双端表示](https://arxiv.org/html/2405.17111v1)

精确 `2405.17111v1`，当窗 arXiv 角色由提交队列与 [同一 DOI 登记](https://api.datacite.org/dois/10.48550/arxiv.2405.17111) 联合限定。§§3–5 把原输入和可学习编码的转换与条件生成联系；样本重建、编辑和迁移分别读并保留生成器选择依赖。

### [CLAQ：极低位量化的列和行预算](https://arxiv.org/html/2405.17233v1)

精确 `2405.17233v1`，当窗 arXiv 角色由提交队列与 [同一 DOI 登记](https://api.datacite.org/dois/10.48550/arxiv.2405.17233) 联合限定。§§3–4 比较特殊权重/保留集合和其余低位量化的误差预算，固定模型任务读质量。存储、解包、解码 kernel 与硬件的真实变速另计。

### [表格 ICL 的类别和任务先验](https://arxiv.org/html/2405.17248v1)

精确 `2405.17248v1`，当窗 arXiv 角色由提交队列与 [同一 DOI 登记](https://api.datacite.org/dois/10.48550/arxiv.2405.17248) 联合限定。方法训练时定义上下文标签和查询，并对照一般迁移与类别数/表格生成条件；作者测试的任务族和监督供给限制外推。

### [GenWarp：语义特征作为视角变换补全条件](https://arxiv.org/html/2405.17251v1)

精确 `2405.17251v1`，当窗 arXiv 角色由提交队列与 [同一 DOI 登记](https://api.datacite.org/dois/10.48550/arxiv.2405.17251) 联合限定。§§3–4 明确可变换的位置与遮挡、边界不确定处的生成补全。在作者新视角任务看结果并保近视角上限，无完整 3D 一致承诺。

### [人类反馈下的 prompt 搜索预算](https://arxiv.org/html/2405.17346v1)

精确 `2405.17346v1`，当窗 arXiv 角色由提交队列与 [同一 DOI 登记](https://api.datacite.org/dois/10.48550/arxiv.2405.17346) 联合限定。方法和实验固定普通任务和候选权重，分开人评查询、代理判断与最终选择；候选池、噪声和人力不共享，历史数据不会自动可比。

### [动态 rank 分配的 DoRA](https://arxiv.org/html/2405.17357v1)

精确 `2405.17357v1`，当窗 arXiv 角色由提交队列与 [同一 DOI 登记](https://api.datacite.org/dois/10.48550/arxiv.2405.17357) 联合限定。§§3–4 训练中动态调整各模块低秩成分，比较固定参数额度与多任务结果。环境变化和 rank 策略需单验；与 2402.09353 的权重大小方向分解为不同方法。

### [POMDP 中历史聚合与训练状态](https://arxiv.org/html/2405.17358v1)

精确 `2405.17358v1`，当窗 arXiv 角色由提交队列与 [同一 DOI 登记](https://api.datacite.org/dois/10.48550/arxiv.2405.17358) 联合限定。理论和普通仿真环境把隐状态信念的可预测性与回报结果分开，有限上下文/数据作用不同；不向部署策略或实体任务推广。

### [受限单层解码器的循环等价与防御验证](https://arxiv.org/html/2405.17361v1)

精确 `2405.17361v1`，当窗 arXiv 角色由提交队列与 [同一 DOI 登记](https://api.datacite.org/dois/10.48550/arxiv.2405.17361) 联合限定。只用结构等价和防御证明：§§3–5 的单层条件下由两层循环计算实现同输出，再讨论限定输入集的验证边界；扰动/攻击再现不纳入。

### [完美拟合后表征如何继续变化](https://arxiv.org/html/2405.17377v1)

精确 `2405.17377v1`，当窗 arXiv 角色由提交队列与 [同一 DOI 登记](https://api.datacite.org/dois/10.48550/arxiv.2405.17377) 联合限定。理论/作者实验分开训练误差已零或趋零时，与现存层表示/方向的后续变化。文章依赖训练目标、参数及阶段，不把拟合充分当泛化。

### [MindMerger：多语推理的语义映射](https://arxiv.org/html/2405.17386v1)

精确 `2405.17386v1`，当窗 arXiv 角色由提交队列与 [同一 DOI 登记](https://api.datacite.org/dois/10.48550/arxiv.2405.17386) 联合限定。方法/实验区分保留原多语表示和映射给冻结模型，测作者题型、语系、用量，比直接翻译或仅接口切换更细；外推成本另核。

### [有限定点 SSM 的表达性刻画](https://arxiv.org/html/2405.17394v1)

精确 `2405.17394v1`，当窗 arXiv 角色由提交队列与 [同一 DOI 登记](https://api.datacite.org/dois/10.48550/arxiv.2405.17394) 联合限定。§3/Thm3.4：固定小数位且整数位不受限、输入相关的非负对角模型下，两层结构判准 star-free 语言的合法下一符号集合；写入和保持需要受控状态转移。严格偏序与可读出范围不同于真实训练。§4 有符号构造中原文同时声称初值零与乘法交替，按零初值实际不能交替，隔离该句。 原 Chapter 已承载正对角有限精度与 parity 例的区别，本次只增加两层覆盖/保持、Thm3.4 所要求的语言标注及模型条件。原写 e0=0 与“之后交替”的词句未作为写入证据。

### [数位位置嵌入与 Transformer 加法](https://arxiv.org/html/2405.17399v1)

精确 `2405.17399v1`，当窗 arXiv 角色由提交队列与 [同一 DOI 登记](https://api.datacite.org/dois/10.48550/arxiv.2405.17399) 联合限定。§§2–5 明确指数位置/两操作数相同数位绑定的输入构造和长度外推；设计内对照、数据规模、窗口/块和通用算术能力分别归因。

### [重分配扩散训练时间步的计算](https://arxiv.org/html/2405.17403v1)

精确 `2405.17403v1`，当窗 arXiv 角色由提交队列与 [同一 DOI 登记](https://api.datacite.org/dois/10.48550/arxiv.2405.17403) 联合限定。§§3–4 先观察训练步/噪声级梯度行为再调采样和预算。特定图像设置的收敛对照与采样时间节省不是同一测量。

### [Matryoshka 多模态模型的可变视觉 token](https://arxiv.org/html/2405.17430v1)

精确 `2405.17430v1`，当窗 arXiv 角色由提交队列与 [同一 DOI 登记](https://api.datacite.org/dois/10.48550/arxiv.2405.17430) 联合限定。§§3–4 在同视觉/语言模型的嵌套预算下训练和评估不同长度，可保留高价视觉路径；文本理解、细粒度定位、实际 kernel 用时和高段质量需分别验。

### [TransNormerLLM：Lightning Attention 进入整体模型](https://arxiv.org/html/2405.17381v1)

精确 `2405.17381v1`，当窗 arXiv 角色由提交队列与 [同一 DOI 登记](https://api.datacite.org/dois/10.48550/arxiv.2405.17381) 联合限定。01 月 [Lightning Attention-2 初稿](https://arxiv.org/html/2401.04658v1) 已给块内因果与跨块递推的 kernel，复用旧机制。当前 §4/Fig3 与 §5/Tables3–8 对 TNL 位置处理、decay 温度及门做模型级对照，分别看 Fig5 中 7B A100 80G 各自选批的服务数据。Table6/7 的小差异限制设计普适性；不同 batch 的整体吞吐不单归因 kernel。

### [NV-Embed：池化读出与检索训练阶段](https://arxiv.org/html/2405.17428v1)

精确 `2405.17428v1`，当窗 arXiv 角色由提交队列与 [同一 DOI 登记](https://api.datacite.org/dois/10.48550/arxiv.2405.17428) 联合限定。§§3–5 比较 latent attention pooling 与 EOS/均值，区分去因果掩码的对比过程、两阶段训练和解码式底座；保 Table 的局部检索/非检索权衡。本 v1 Table1 的 05-22 只记榜面评估角色，HF v1 历史收到 HTTP 401 后停止，只用当窗论文的机制与对照。

### [Transformers as Decision Makers：补充离线条件与分布外界限](https://arxiv.org/html/2310.08566v2)

[当窗精确 v2 回放](https://web.archive.org/web/20240528024728id_/https://arxiv.org/abs/2310.08566)。前版 [精确正文](https://arxiv.org/html/2310.08566v1) 已足以隔离增量。精确 v1 已有 §3/4 的学习与可表达界、§5 及附录的已有实验。v2 新 Appendix A 把 Theorem6 在预训分布上匹配专家的保证与 Theorems8/10/12 对整个输入空间的存在构造分开。原作者另记早期实验中移奖励分布或增回合长度易失配，未给足独立对照只作定性界限。分布比可随时域增大且不受有限样本保证，不能把存在构造当部署策略。

## 5. 缺口与下一步

本窗终态保留项仅记其核验局限。这些保留项不用于正面证据、Books 或无遗漏断言。恢复原件后定点重开对应身份、来源或贡献。

- 缺内部署名 Tuesday 28 May 的 [arXiv 合表侧证](../_sources/daily-20240529/SOURCE_EVIDENCE.md#arxiv-原始公告与有限补证)。原目录与分区档、官方 OAI 和 DataCite 均已使用。凡可按精确 v1 同日日期联合约束确认者已证，78 条超出约束及未知 New/Cross/Replacement 角色另外保留；当收到精确原公告或影响判定的历史可见原件，只重开有关候选。具名 CLARINET `2405.15784` 与 HexGen `2311.11514`、MemoryLLM `2402.04624`、IntactKV `2403.01241` 的精确日期边界在论文侧。不会据这样的名单计零。
- Meta 的 News、Z.ai 2024-05 的原 Research 及 MiniMax 2024-05 技术档未恢复；当日静态仓、小范围版本记录与后来的相邻目录只限定已检部分。需要原始带日期的历史目录、对应正文或边界明确的首公开记录。腾讯混元全源保持用户停止，其他访问已停的具名身份按原停点。
- Seed 论文与博客可见比目录声明分别少 5/29。其 05-28 档分别命名 [3DitScene 2405.18424v1](https://arxiv.org/abs/2405.18424v1) 与 [CAL 2405.17871v1](https://arxiv.org/abs/2405.17871v1)。精确 v1 提交是 05-28T17:59:01Z、06:44:13Z，当前检到的 3DitScene 项目页面没有当日正文时间，CAL 仓库创建 `05-28T02:57:06Z`、随后对象和 README 均已固定；具名 02/03/06Z 公开事件未证该仓的时点。需可证当日的一方原正文/精确 SHA 制品，或接回其真实 arXiv 公告归属日。未把目录名义日、对象创建或预印本提交混成首发。
- NV-Embed 的 HF v1 历史收到 HTTP 401，停止该入口。只对当窗精确论文新增的池化和对照作证；早公开工件的确认须来自受许可的精确作者公开事件。

## 6. 复核

复核者：/root（非本日作者）

结论：通过

- Ch49 `INFER-TENSORRT-LLM` 的 SpinQuant 经 /root 精确 v1 与实际写前/写后复核通过。仅位宽相关小节多一段和 source-family，原前后旋转与固定在线路径保留，工作树 `6dab7924…→b595d8de…`，既有暂存对象 `5310537d…` 未变。
- Ch22 `MODEL-LONG-CONTEXT` 的有限定点 SSM 经 /root 写前/写后复核通过。实际只在有限精度的已有讨论后补两层 write/hold、模型类前提及 Thm3.4 的合法下一符号读出；原浮点/奇偶段保持，工作树 `af765c67…→fce62646…`，暂存 `15e61393…` 未变。
- CacheBlend 复用 Ch45 已有的 chunk position 与 conditioning seam 论证。其它候选的 Books 处置逐条保存在正文。
- 独立复算 DataCite 两页 1,661 个唯一身份，关系字段 client 全为 `arxiv.content`、状态 findable。用每条精确 `Submitted v1` 与 `registered` 及适用的官方时钟复得 1,583 个同日区间、78 个未能由该证据定在本窗的身份，正文以这个约束可用的 v1 均能回查。左控正文内标 May 27，右控内标 May 29，未拿时间邻接重建缺失 Tuesday 原榜。核同榜 `Updated` 的字段权限和 §5 指定重开位置。
- 独立复核候选与正文 75 对、16 深入/58 标准/1 关闭。定点对读 2310.08566 的真实 v2 同期回放和前后版分布条件、CogVLM2 主线公开事件及量化/输入改动、Vertex 官方日志的具名接口及同族早到工件。核代表性排除、机构原件隔离和 Books 实盘记录。V3、本地链接、Git 工作树与索引空白检查通过。
