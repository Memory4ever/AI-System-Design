# Daily Research — 2024-05-23

**规范：** V3
**窗口：** 2024-05-22 ～ 2024-05-22
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T07:23:12+08:00

## 1. 结论

- 训练时固定跨层共享可减少 KV 驻留层数，组内仍各自产生查询、读取共享状态并算 Attention。若 KV 的生产层跨过读取层，则还要处理同 token 依赖。Ch45 补入先生产再共享的分支，保已有后生产拓扑。
- 评价控制方面，STaRK 把人工与合成查询分开；CoVR 的相似过滤能影响迁移；新数据切片、平均性能或模型更大都不能替代独立的回退、缺答案与成本检验。
- SDK 0.26.1 兼容修订和 CogVLM2 示例更新分别对应实际 package 与 main 工件。原始模型和注释里的量化选择不按本日新增。同期原榜 604 个唯一身份，经筛保留 63 个家族，29 深入、34 标准，含 16 个重要修订。一项 Books 写入已通过写后复核，整日已独立验收。

## 2. 来源覆盖

[原始来源和停点记录](../_sources/daily-20240523/SOURCE_EVIDENCE.md)与[论文定位](../_sources/daily-20240523/PAPER_NOTES.md)保留日期和抽检对象。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/)、[RSS](https://openai.com/news/rss.xml)、[API 日志](https://developers.openai.com/api/docs/changelog)、[PyPI](https://pypi.org/pypi/openai/json)。RSS 定点检查 05-20～23，版本窗按 UTC 剪裁。 | 已检查 | 新闻合作无新训练或执行机制；SDK 下一文件 1.30.2 在次日。现代 Research 和 RSS 仅覆盖可回查条目。 |
| SRC-ANTHROPIC | [News](https://www.anthropic.com/news)、[Research](https://www.anthropic.com/research)、[05-21 原文章回放](https://web.archive.org/web/20240521150211id_/https://www.anthropic.com/research/mapping-mind-language-model)、[0.26.1 差分](https://github.com/anthropics/anthropic-sdk-python/compare/v0.26.0...v0.26.1.patch)和 [PyPI](https://pypi.org/pypi/anthropic/0.26.1/json)。 | 已检查 | 0.26.1 收包兼容；Claude 3 Sonnet 解释文章和技术正文上一日实际已公开。 |
| SRC-GOOGLE-AI | [DeepMind 论文 p4](https://deepmind.google/research/publications/page/4/)、[p5](https://deepmind.google/research/publications/page/5/)、[Blog p9](https://deepmind.google/blog/page/9/)、[Research 2024](https://research.google/pubs/?category=2024)、[五月博客](https://research.google/blog/2024/05/)、[Gemini](https://ai.google.dev/gemini-api/docs/changelog)及[Vertex](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/release-notes)。 | 受阻 | LANISTR 当月技术博客与早正文同核。缺同期研究原站历史日级全集；具名版本已按原件核。 |
| SRC-META-AI | [FAIR](https://ai.meta.com/research/)、[五月工程归档](https://engineering.fb.com/2024/05/22/)、[Llama3](https://github.com/meta-llama/llama3/commits/)和 [Cookbook #531](https://github.com/meta-llama/llama-cookbook/pull/531)对照事件窗。 | 受阻 | #531 主机制前日在 PR，本窗追加文档，主支次日；工程 Composable 正文本日边界后发布。FAIR 完整日目录未恢复。 |
| SRC-QWEN | [旧博客 p7](https://qwenlm.github.io/page/7/)近邻 05-11、06-06；[Qwen1.5](https://github.com/QwenLM/Qwen1.5)过滤时重定向至 Qwen3。 | 已检查 | 原博客目标日无可见正项，迁移仓当前查询空，不据此覆盖所有旧分支。 |
| SRC-DEEPSEEK | [API](https://api-docs.deepseek.com/updates/)、[DeepSeek-V2](https://github.com/deepseek-ai/DeepSeek-V2)和 [Coder](https://github.com/deepseek-ai/DeepSeek-Coder)日期过滤。 | 已检查 | 查近邻 05-17 API，两仓目标切片为空，无新具名证据。 |
| SRC-MOONSHOT | [Kimi 更新](https://platform.kimi.com/blog/posts/changelog) 04-30→05-29、[组织](https://github.com/MoonshotAI)及 Cookbook、[旧主页回放](https://web.archive.org/web/20240524010845id_/https://www.moonshot.cn/)。 | 受阻 | 查询无日级正文，旧站两天后可回放仍是首页壳。缺当日可读原目录。 |
| SRC-TENCENT-HUNYUAN | 整源与已识别同身份维持用户停止。 | 受阻 | 恢复对应授权或提供允许处理的确切原件后定点重开。 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)、[News p3](https://www.zhipuai.cn/zh/news?page=3)、[发布说明](https://docs.z.ai/release-notes/new-released)及 ChatGLM3/CogVLM/CogVLM2 截窗。 | 受阻 | CogVLM2 确认 05-22 公共 main 工件；社区文章主体同族，Research 同期全日目录未恢复。 |
| SRC-BYTEDANCE-SEED | [Research](https://seed.bytedance.com/en/research)、[Papers](https://seed.bytedance.com/en/public_papers)，原 API 2024 type 1/2 查 0/20/40 至末页，另看[火山发行](https://docs.volcengine.com/docs/ark/model-release-announcement-2024?lang=zh)。 | 受阻 | 论文实际 47/52、Blog 2/31，需实际缺项或具日原件。 |
| SRC-BAIDU-ERNIE | [博客](https://ernie.baidu.com/blog/zh/)、[五月千帆记录](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2024年5月)、[Paddle ERNIE](https://github.com/PaddlePaddle/ERNIE/releases)和 SDK 文件。 | 受阻 | API、主仓与 SDK 核时钟，博客时期目录缺失。 |
| SRC-XIAOMI-MIMO | [MiMo](https://mimo.xiaomi.com/)和[首代论文](https://arxiv.org/abs/2505.07608v1)。 | 不适用 | 2024-05-22 早于公开建立。 |
| SRC-MINIMAX | [英文](https://www.minimax.io/blog)、[中文](https://www.minimaxi.com/blog)、[Agent](https://agent.minimax.io/docs/techblog)、[组织仓](https://github.com/MiniMax-AI)和双语 News p8–10。 | 受阻 | 双语各 6/5/0，p9 已终页；实际可见档案晚于本窗，缺历史技术目录。 |
| SRC-ARXIV | [先后原三栏](https://web.archive.org/web/20240522014003id_/https://arxiv.org/list/cs/new)、[窗尾](https://web.archive.org/web/20240522145024id_/https://arxiv.org/list/cs/new)和原公告规则、DOI、OAI。 | 已检查 | 308 New / 50 Cross / 246 Replacement，604 个独立身份。先按主题、版本、时间定点筛查。 |
| 表外：[GitHub](https://www.gharchive.org/) | 对 Llama3 branch、CogVLM2 依赖和默认加载定点的 [05-21 16Z](https://data.gharchive.org/2024-05-21-16.json.gz)、[05-22 03Z](https://data.gharchive.org/2024-05-22-3.json.gz)整档并与官方原 SHA 对照。 | 已检查 | CogVLM2 main exact public、Llama3 分支具名对象未从窗口小时找到相同公共事件。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Anthropic Python SDK v0.26.1](https://github.com/anthropics/anthropic-sdk-python/releases/tag/v0.26.1) | 2024-05-22 | 局部工具输入解析改 jiter 并统一 UTF-8 缓冲，保客户端兼容且仍按 partial 生命周期。重要修订，不重复评分 | 深入完成 | 仅报告 · Ch78 已分开生成快照与执行 |
| [CogVLM2 main 示例依赖与权重路径](https://github.com/zai-org/CogVLM2/commit/2af46662b2cad1ba0acf743a42e3b61437e2c6df.patch) | 2024-05-22 | 默认示例切换到本地模型路径并改变包依赖，须在无内部路径环境单验启动。 1+2+1=4 | 深入完成 | 仅报告 · 已公开模型的局部示例兼容 |
| [成本约束下的微服务部署](https://arxiv.org/html/2405.12311v1) | 2024-05-22 | 同时决定副本、节点组和按需／可回收资源，核对稳定性和节省是否来自同一工作点。 2+2+2=6 | 标准完成 | 仅报告 · 资源决策的实测范围 |
| [Atomic 问句索引](https://arxiv.org/html/2405.12363v1) | 2024-05-22 | 以原文局部可回答的问题作索引，另保原段作证据，并把 query 合成费用计入。 2+2+2=6 | 标准完成 | 仅报告 · 企业文档语料 |
| [ASMR 多分辨率激活共享](https://arxiv.org/html/2405.12398v1) | 2024-05-22 | 坐标分解后按复用索引缓存上层激活，单列访存和全网络 MAC。 3+2+2=7 | 深入完成 | 仅报告 · 坐标 MLP 的局部推断 |
| [离散概率输出的校准](https://arxiv.org/html/2405.12412v1) | 2024-05-22 | 在均值和方差可相同的场景用条件分布差异对照，避免只审分类置信桶。 2+2+2=6 | 标准完成 | 仅报告 · 小合成回归的人口 |
| [离线奖励学习的线性规划](https://arxiv.org/html/2405.12421v1) | 2024-05-22 | 分开用示范识别合适奖励集与用轨迹对比建约束，保留数据覆盖前提。 3+2+2=7 | 深入完成 | 仅报告 · 有限 MDP 和受测构造 |
| [不完整请求的 API 规划](https://arxiv.org/html/2405.12433v1) | 2024-05-22 | 把未赋值的动作条件显示地留进计划器，测试是否影响可规划性和依赖。 2+2+2=6 | 标准完成 | 仅报告 · 受限的预定义良性 API |
| [领域抽象与统一图优化](https://arxiv.org/html/2405.12491v1) | 2024-05-22 | 保领域表示做结构内特化，再转入共用优化器处理跨域关系。 2+2+2=6 | 标准完成 | 仅报告 · 框架移植与编译测量 |
| [RaBitQ 近邻量化](https://arxiv.org/html/2405.12497v1) | 2024-05-22 | 用随机旋转和校正构造距估计并把估计不确定度带入检索，区分召回与近似统计界。 3+2+2=7 | 深入完成 | 仅报告 · 既有 Chapter 涉及相近估计，仅留向量索引实证 |
| [AoS→SoA 数据视图](https://arxiv.org/html/2405.12507v1) | 2024-05-22 | 用显式 view 区域保原布局接口，区分布局变更收益与进入／离开区域的转换代价。 2+2+2=6 | 标准完成 | 仅报告 · 两类 pinned 测量示例 |
| [离散 SAE 回路定位](https://arxiv.org/html/2405.12522v1) | 2024-05-22 | 用激活的离散特征构造节点／边估计，再与所定义的任务反事实比对。 2+2+2=6 | 标准完成 | 仅报告 · 小机制实验的诊断范围 |
| [分布式矩阵幂的缓存阻塞](https://arxiv.org/html/2405.12525v1) | 2024-05-22 | 复用多步计算所需的局部子图缓存，同时单算 halo 与跨 rank 对齐。 2+2+2=6 | 标准完成 | 仅报告 · 稀疏科学 kernel 的可迁移内存前提 |
| [SirLLM 熵与衰减](https://arxiv.org/html/2405.12528v1) | 2024-05-22 | 固定容量时让历史项按生成时刻的熵及衰减参与保留，分别衡量新鲜度与仍有用证据。 3+2+2=7 | 深入完成 | 仅报告 · 已有淘汰策略，保三类台架 |
| [PyramidInfer](https://arxiv.org/html/2405.12532v1) | 2024-05-22 | 按不同层设保留预算，以最近 query 的注意力聚合估历史依赖，独立对比 Prefill 早压缩和 Decode 成本。 3+3+2=8 | 深入完成 | 仅报告 · 已有跨层和时间选择，保有限推断 |
| [DecoQuant 分解量化](https://arxiv.org/html/2405.12591v1) | 2024-05-22 | 把异常值较强的小因子保高精度，将较大因子压低，再用融合读取避免显式完整中间物。 3+2+2=7 | 深入完成 | 仅报告 · 已有表示压缩成本，保固定 kernel 证据 |
| [上下文内的涌现代理](https://arxiv.org/html/2405.12617v1) | 2024-05-22 | 把来自前层文本与跨层变化的测量关联拆开，较多示例后的数值变化按代理解释。 2+2+2=6 | 标准完成 | 仅报告 · 受限诊断信号 |
| [协作对话中的知识缺口探针](https://arxiv.org/html/2405.12621v1) | 2024-05-22 | 把任务提升、隐藏特征可解码和直接用标注知识的对照拆开。 2+2+2=6 | 标准完成 | 仅报告 · 良性多人任务台架 |
| [文档图像多模态早退](https://arxiv.org/html/2405.12705v1) | 2024-05-22 | 联合标定不同出口的触发阈值，单独看哪类样本早退与计算收益。 2+2+2=6 | 标准完成 | 仅报告 · 指定文档样本和出口训练口径 |
| [SPO 多维偏好](https://arxiv.org/html/2405.12739v1) | 2024-05-22 | 顺序增加一维偏好时显式保留前维的效用，分开检验每维和聚合。 3+2+2=7 | 深入完成 | 仅报告 · 有限偏好和评审协议 |
| [C3L 图文指令构造](https://arxiv.org/html/2405.12752v1) | 2024-05-22 | 增加依赖原图的正反配对，减少生成问答只读文字就能命中的捷径。 2+2+2=6 | 标准完成 | 仅报告 · 特定训练／评估分布 |
| [Grokking 的权重范数反例](https://arxiv.org/html/2405.12755v1) | 2024-05-22 | 对照先过拟合再泛化时范数可能增长的条件，不用单一标量当因果时钟。 2+2+2=6 | 标准完成 | 仅报告 · 受测训练轨迹 |
| [BIMM 分阶段视频预训练](https://arxiv.org/html/2405.12757v1) | 2024-05-22 | mask 预测先约束多种视觉特征再过渡到高级目标，对固定训练分辨率比较复杂度。 2+2+2=6 | 标准完成 | 仅报告 · 视频台架和目标组合 |
| [DisenStudio 多主体时空控制](https://arxiv.org/html/2405.12796v1) | 2024-05-22 | 给局部块分别对主体动作做条件路由，再验证空域隔离与时间一致性是否同时改善。 2+2+2=6 | 标准完成 | 仅报告 · 层级局部控制和预定义空间 |
| [CMC 联合比较检索](https://arxiv.org/html/2405.12801v1) | 2024-05-22 | 将多个待查候选一并比较而不是逐对评分，单验召回改变和 rerank 在不同候选数下成本。 3+2+2=7 | 深入完成 | 仅报告 · 检索任务族和静态候选 |
| [FAdam](https://arxiv.org/html/2405.12807v1) | 2024-05-22 | 把每参数的经验 Fisher、预条件指数和动量归一化分开检验，避免把 Adam 全流程等同自然梯度。 3+2+2=7 | 深入完成 | 仅报告 · 近似假设和有限训练对照 |
| [OpenCarbonEval 成本模型](https://arxiv.org/html/2405.12843v1) | 2024-05-22 | 区分设备开始到稳态吞吐、运行电能和设备隐含碳，再估单工作负载。 2+2+2=6 | 标准完成 | 仅报告 · 模型拟合、设备和会计边界 |
| [动量流与守恒](https://arxiv.org/html/2405.12888v1) | 2024-05-22 | 引入动量后在扩展状态里核守恒量，不能把梯度流内的同一量原样搬过去。 2+2+2=6 | 标准完成 | 仅报告 · 连续时间和有限模型对照 |
| [G-DIG 指令数据选择](https://arxiv.org/html/2405.12915v1) | 2024-05-22 | 先按验证梯度估单样本贡献，再用分组约束所选样本多样性以区分选择精度与覆盖。 2+2+2=6 | 标准完成 | 仅报告 · 特定双语和小模型预算 |
| [AoR 推理候选排序](https://arxiv.org/html/2405.12939v1) | 2024-05-22 | 固定最大采样数，按首两候选的置信边距决定是否继续计算；将筛选与采样质量分开。 2+2+2=6 | 标准完成 | 仅报告 · 指定数学题与 API 预算 |
| [激活函数的信息约束搜索](https://arxiv.org/html/2405.12954v1) | 2024-05-22 | 把边界约束和搜索目标独立于下游验证，保持同目录下不同架构的收益差异。 2+2+2=6 | 标准完成 | 仅报告 · 代表性小规模对照 |
| [EchoAlign 噪声标签](https://arxiv.org/html/2405.12969v1) | 2024-05-22 | 改样本去符合标签与直接改标签是两种有代价的选择，按歧义和质量分别对照。 2+2+2=6 | 标准完成 | 仅报告 · 特定造噪声和图像分布 |
| [Cross-Layer Attention](https://arxiv.org/html/2405.12981v1) | 2024-05-22 | 训练时让相邻层组共享首层生产的 K/V，分账共享驻留、各层查询读出与可能的跨 stage 搬运。 3+3+2=8 | 深入完成 | 整合 · INFER-KV-CACHE · [跨层共享](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#从统一跨层共享到-token--depth-自适应残差) |
| [带负动量候选的策略更新](https://arxiv.org/html/2405.12228v1) | 2024-05-22 | 同时保普通更新与动量候选，用已知价值判据决定是否采后者。 2+2+2=6 | 标准完成 | 仅报告 · 可直接求值的受控 RL |
| [Transformer 块线性近似的诊断](https://arxiv.org/html/2405.12250v1) | 2024-05-22 | 用层块局部线性分数作为可删线索，但须分开残差、替代和真实任务质量。 3+2+2=7 | 深入完成 | 仅报告 · 特定模型和训练设置 |
| [系统消息序列的诊断](https://arxiv.org/html/2405.12426v1) | 2024-05-22 | 从多段采样留下的局部事件恢复可能的消息流，区别模型推断与实际时钟和驱动因果。 2+2+2=6 | 标准完成 | 仅报告 · 有限 SoC 模拟的可见事件 |
| [对象化动力学的可迁移性](https://arxiv.org/html/2405.12615v1) | 2024-05-22 | 对同型对象复用因果结构假设，同时保破对称让跨实例行为不同的分支。 2+2+2=6 | 标准完成 | 仅报告 · 良性仿真任务和对象先验 |
| [OmniGlue 的跨域匹配](https://arxiv.org/html/2405.12979v1) | 2024-05-22 | DINOv2 引导可比区域，另以位置条件帮助匹配；区分见过和未见场景。 2+2+2=6 | 标准完成 | 仅报告 · 输入来源、配对质量、推断开销 |
| [多模态特征的互信息代理](https://arxiv.org/html/2405.12456v1) | 2024-05-22 | 面向部署输入损失，用特征间互信息观察模态重叠，另以输出指标检查收益。 2+2+2=6 | 标准完成 | 仅报告 · 匹配模型和代理失真 |
| [PhiBE 连续时间价值评估](https://arxiv.org/html/2405.12535v1) | 2024-05-22 | 估连续动力学生成元后求 Bellman 型 PDE，把采样间隔误差与折扣分别看。 3+2+2=7 | 深入完成 | 仅报告 · 有限连续过程的数学与数值测试 |
| [LDP-SGD 的置信区间](https://arxiv.org/html/2405.12553v1) | 2024-05-22 | 保相邻优化状态的时间相关性，避免把逐步加噪样本当独立观测。 2+2+2=6 | 标准完成 | 仅报告 · 形式隐私与统计区间分开 |
| [Mamba in Speech](https://arxiv.org/html/2405.12609v1) | 2024-05-22 | 将双向 SSM 装在算子内部或外部，分开比较实时率、训练和识别。 2+2+2=6 | 标准完成 | 仅报告 · 只保 exact v1 语音任务 |
| [文本条件下的数值预测分布](https://arxiv.org/html/2405.12856v1) | 2024-05-22 | 将逐点独立边缘采样与顺序联合采样分开，查看文本条件是否改变拟合。 2+2+2=6 | 标准完成 | 仅报告 · 采样样本和状态顺序有限 |
| [Chiplet Cloud 的成本模型修订](https://arxiv.org/html/2307.02666v4) | 2024-05-22 | 扩展设计空间并改报 TCO 估算，按工作点、人群和成本假定分账。 重要修订，不重复评分 | 深入完成 | 仅报告 · 部署成本来自仿真和价格估算 |
| [CoVR 的图像迁移反证](https://arxiv.org/html/2308.14746v2) | 2024-05-22 | 视觉配对过滤越严格，并不必然改善跨检索域的迁移。 重要修订，不重复评分 | 深入完成 | 仅报告 · 配对构造与单路特征代理 |
| [FedLPA 的近似优化成本](https://arxiv.org/html/2310.00339v3) | 2024-05-22 | 给出近似全局层后验的迭代数选择，保精度改善和成本增加可不同步。 重要修订，不重复评分 | 深入完成 | 仅报告 · 仅受测 FL 近似及数据域 |
| [Neural Bounding 的谨慎早停](https://arxiv.org/html/2310.06822v3) | 2024-05-22 | 给已学边界增加有限经验对照，分开误判与每类精细相交代价。 重要修订，不重复评分 | 深入完成 | 仅报告 · 限定训练几何与有限采样 |
| [GPU 编程模型的可移植性对照](https://arxiv.org/html/2402.08950v3) | 2024-05-22 | 区分 API 可移植、相同任务量的执行效率、实际代码移植和优化工时。 重要修订，不重复评分 | 深入完成 | 仅报告 · 代理工作负载和版本／设备矩阵 |
| [HyperMoE 的规模和额外工作](https://arxiv.org/html/2402.12656v3) | 2024-05-22 | 在相同活跃专家时也需计生成专家权重的开销，新增较大底座的训练与推理比较。 重要修订，不重复评分 | 深入完成 | 仅报告 · 专家迁移、工作点不外推 |
| [可动参考策略的控制组](https://arxiv.org/html/2404.09656v2) | 2024-05-22 | 增加相同基座和偏好数据上的 IPO、KTO 参照及降低 DPO beta 的核对。 重要修订，不重复评分 | 深入完成 | 仅报告 · 评价器和强超参数依赖 |
| [STaRK 人工问句的检验](https://arxiv.org/html/2404.13207v2) | 2024-05-22 | 用匹配半结构知识库的人工问句对照同族合成问题，观察排序与绝对值能否共用。 重要修订，不重复评分 | 深入完成 | 仅报告 · 固定库结构与抽样比例 |
| [SAMI 的新模型与留出原则](https://arxiv.org/html/2404.14313v2) | 2024-05-22 | 把已训练原则、留出原则和答复长度所致的胜率差分开。 重要修订，不重复评分 | 深入完成 | 仅报告 · 评审器和训练配置边界 |
| [监督式不确定性评估的版本对照](https://arxiv.org/html/2404.15993v2) | 2024-05-22 | 额外模型与可观测层级不同的比较不代替未经标注域的校准。 重要修订，不重复评分 | 深入完成 | 仅报告 · 仅新被测对象的测量 |
| [EnCodecMAE 的 ASR 反面](https://arxiv.org/html/2309.07391v2) | 2024-05-22 | 补语言模型开关与 ASR 误差对照，区分通用声学表示与专门 ASR 预训。 重要修订，不重复评分 | 深入完成 | 仅报告 · 条件任务和外部解码器 |
| [边云训练早退的扩面](https://arxiv.org/html/2303.02384v4) | 2024-05-22 | 增加 Tiny ImageNet 工作点，保表中实测 epoch 用时与模型化延迟的区别。 重要修订，不重复评分 | 深入完成 | 仅报告 · 同架构、网络和训练开销边界 |
| [密态决策树的计算代价](https://arxiv.org/html/2310.13140v3) | 2024-05-22 | 新增运行时分析，区分原语基准、完整训练的实测与外推。 重要修订，不重复评分 | 深入完成 | 仅报告 · 仅防御隐私和特定密态计算 |
| [FANS 采样收敛的证据](https://arxiv.org/html/2402.08845v2) | 2024-05-22 | 用不同参考样本数对照归因稳定性，将估计的必要性与因果证据分开。 重要修订，不重复评分 | 深入完成 | 仅报告 · 指定图像分类器与干预代理 |
| [Single Image Unlearning: Efficient Machine Unlearning in Multimodal Large Language Models](https://arxiv.org/html/2405.12523v1) | 2024-05-22 | 多模态行为消退将目标图像识别与文字和无关任务保留分开验。2+2+2=6 | 标准完成 | 仅报告 |
| [CustomText: Customized Textual Image Generation using Diffusion Models](https://arxiv.org/html/2405.12531v1) | 2024-05-22 | 把字形布局、外观迁移和小字恢复作为三种独立接口。2+2+2=6 | 标准完成 | 仅报告 |
| [Context-Enhanced Video Moment Retrieval with Large Language Models](https://arxiv.org/html/2405.12540v1) | 2024-05-22 | 把外部视觉语义编码和文本条件下的视频上下文融合分开对照。2+2+2=6 | 标准完成 | 仅报告 |
| [Text-Video Retrieval with Global-Local Semantic Consistent Learning](https://arxiv.org/html/2405.12710v1) | 2024-05-22 | 用可学习共享查询对齐视频和文本的全局／局部语义。2+2+2=6 | 标准完成 | 仅报告 |
| [An Empirical Study and Analysis of Text-to-Image Generation Using Large Language Model-Powered Textual Representation](https://arxiv.org/html/2405.12914v1) | 2024-05-22 | 外部文本编码先对齐，再更新扩散骨干与美学后续。2+2+2=6 | 标准完成 | 仅报告 |
| [Automatic Generation and Evaluation of Reading Comprehension Test Items with Large Language Models](https://arxiv.org/html/2404.07720v2) | 2024-05-22 | 修订 §4.5 纠正阅读评估中有文本／无文本条件的反置。重要修订，不重复评分 | 深入完成 | 仅报告 |

## 4. 证据与知识整合

### [Anthropic Python SDK v0.26.1](https://github.com/anthropics/anthropic-sdk-python/releases/tag/v0.26.1)

[版本差分](https://github.com/anthropics/anthropic-sdk-python/compare/v0.26.0...v0.26.1.patch)保原逐 block 部分 JSON 模式。0.26.0 要求相应 pydantic-core 的 from_json，具名 [#510](https://github.com/anthropics/anthropic-sdk-python/pull/510)将解析器换成直接 jiter、要求 >=0.1.0,<1。字串片段逐个编码 UTF-8 后进 bytes 缓冲，仍用 allow_partial=True；已处理值可能没封口，不是 schema 或动作授权验收。此前 PR 打开早于本窗，合并 05-21T16:24:04Z，首个 [PyPI 文件](https://pypi.org/pypi/anthropic/0.26.1/json) 17:06:35.958488Z，本次只采用该版本兼容增量，沿旧家族不再评分。未以代码差分声称真实混装环境已经测试。

### [CogVLM2 main 示例依赖与权重路径](https://github.com/zai-org/CogVLM2/commit/2af46662b2cad1ba0acf743a42e3b61437e2c6df.patch)

精确 main PushEvent 38590325619 时间 05-22T03:10:31Z，head 2af46662b2ca、parent fcacac9477f6，见[原事件回执](../_sources/daily-20240523/SOURCE_EVIDENCE.md#机构和工程窗证明)。diff 把基本 CLI 的仓库 ID 改成固定本地绝对路径，并改变 OpenAI 依赖最低版本、补 einops、sse-starlette 及 bitsandbytes 等。读静态代码便可确认默认外部部署需要另改模型路径。4-bit、低 CPU 内存选项是注释，CPU/GPU 实际可用性和 serving 吞吐未运行核验。同族原模型早公开，本次不计模型训练机制或权重发布。

### [成本约束下的微服务部署](https://arxiv.org/html/2405.12311v1)

[原榜 New #21](https://web.archive.org/web/20240522014003id_/https://arxiv.org/list/cs/new#item21)，精确 `2405.12311v1`。§§III–IV 先共同选择微服务所需资源与机器供应，再在给定集群和负载比较部署费用、SLO、资源调度。现货价格、可回收性及 autoscaler 的响应时间都会改变可行解；不能套成 LLM 线上吞吐或通用价格倍率。

### [Atomic 问句索引](https://arxiv.org/html/2405.12363v1)

[原榜 New #38](https://web.archive.org/web/20240522014003id_/https://arxiv.org/list/cs/new#item38)，精确 `2405.12363v1`。§§3.1–3.3/4–5 用同语料比较原 chunk、扩大表示及局部问句生成，评审问答准确与检索口径。所用的生成器、索引用文本、证据回接和内部测试语料共同限制结论，对未覆盖的原文不授回答权限。

### [ASMR 多分辨率激活共享](https://arxiv.org/html/2405.12398v1)

[原榜 New #50](https://web.archive.org/web/20240522014003id_/https://arxiv.org/list/cs/new#item50)，精确 `2405.12398v1`。§§3.1–3.3/Fig.1 让分辨率层级的粗位置与细位置信息分开调制；粗元组相同可共享部分前段激活。§4/Fig.2/Table 1 比较 MAC 与参数预算，后段仍逐点运行，缓存需与查询布局及内存共同核算。图像拟合与其他信号的结果不证明动态无规律输入或 GPU 端到端同倍率加速。

### [离散概率输出的校准](https://arxiv.org/html/2405.12412v1)

[原榜 New #54](https://web.archive.org/web/20240522014003id_/https://arxiv.org/list/cs/new#item54)，精确 `2405.12412v1`。§§3.1–3.2、4/Figs.1–4 对比 ECE 与基于核的条件最大均值差别，参数化离散计数和模型在局部输入上需估测。样本、核选择及输入覆盖改变诊断，固定均值也不能说明尾部可用。此处只取基准设计边界。

### [离线奖励学习的线性规划](https://arxiv.org/html/2405.12421v1)

[原榜 New #59](https://web.archive.org/web/20240522014003id_/https://arxiv.org/list/cs/new#item59)，精确 `2405.12421v1`。§§3.1–3.3、4.1–4.2/Theorems 1–2/Fig.1，把离线示范约束改写为可行奖励集，另以轨迹成对偏好建优化并适用不同泛化论证。先核覆盖和奖励不可识别性；不同样本量对 occupancy 的误差不证明真实人偏好或可部署策略。

### [不完整请求的 API 规划](https://arxiv.org/html/2405.12433v1)

[原榜 New #65](https://web.archive.org/web/20240522014003id_/https://arxiv.org/list/cs/new#item65)，精确 `2405.12433v1`。§§2–4 先以 PDDL 定义 API 动作及所需字段，将请求映射成 ASP 表达再在规划模型中解析依赖；§5 的生成题库把原意、缺参和实际计划区分。预设 schema、可建模状态与良性内部任务是先验；静态可计划不证明调用合法或已经执行。

### [领域抽象与统一图优化](https://arxiv.org/html/2405.12491v1)

[原榜 New #98](https://web.archive.org/web/20240522014003id_/https://arxiv.org/list/cs/new#item98)，精确 `2405.12491v1`。§§3.1–4.4/Tables 2–3 将领域专用算子抽象和后续统一图分层，不要求前端直接展开为单个硬件 IR。比较设备性能和功能覆盖需核 lowering、算子/数据移动、工具链支持，样本中的优化不能保证新 DSL 或任意 GPU 有完整覆盖。

### [RaBitQ 近邻量化](https://arxiv.org/html/2405.12497v1)

[原榜 New #101](https://web.archive.org/web/20240522014003id_/https://arxiv.org/list/cs/new#item101)，精确 `2405.12497v1`。§§3.1–3.3、Theorem 3.2/Fig.1 说明归一后旋转、二值化和 query 内积校正；§§4–5 中对比检索成本与召回，估计界有随机性、维度和 norm 范围，压低带宽不授排序逐个一致。Ch45 的低精度估计读出已有对应边界，此处只保数据库评价，不能替代 KV 或 ANN 部署验证。

### [AoS→SoA 数据视图](https://arxiv.org/html/2405.12507v1)

[原榜 New #106](https://web.archive.org/web/20240522014003id_/https://arxiv.org/list/cs/new#item106)，精确 `2405.12507v1`。§§3.1–4 用标注围出的 data views 把一致性责任和布局转换交给编译阶段，维持外部原结构的接口。§5 比较选取区域的访问模式和转换开销，CPU 结构体及内存访存案例不能推出通用跨算子融合或 GPU 系统收益。

### [离散 SAE 回路定位](https://arxiv.org/html/2405.12522v1)

[原榜 New #115](https://web.archive.org/web/20240522014003id_/https://arxiv.org/list/cs/new#item115)，精确 `2405.12522v1`。§§3.1–3.2、4.1–4.3/Figs.1–3 按任务构造匹配对，在选定模型中以 SAE 最强特征离散化，再评回路恢复。以作者定义的已知电路、行为和确定的干预比较阈值敏感性；离散 SAE 和所设阈值的效用局限于受测语言模型，不能证明某一特征在自由分布下必要。

### [分布式矩阵幂的缓存阻塞](https://arxiv.org/html/2405.12525v1)

[原榜 New #118](https://web.archive.org/web/20240522014003id_/https://arxiv.org/list/cs/new#item118)，精确 `2405.12525v1`。§§3–6/Figs.2、4 按稀疏依赖分层阻塞并单列跨 rank halo；需要决定哪些区域可本地推进，再把边界计算、重复工作及等待计入总账。只保对分布式 kernel 的局部性条件与实测机器，不采用物理模拟应用结论。

### [SirLLM 熵与衰减](https://arxiv.org/html/2405.12528v1)

[原榜 New #119](https://web.archive.org/web/20240522014003id_/https://arxiv.org/list/cs/new#item119)，精确 `2405.12528v1`。§§3.2–3.3/Figs.1、3–4 在固定起始窗口和上限下，局部压力触发按 token 熵筛选；以衰减给新输入争取槽位。§4–5 比对几类对话状态与 few-shot，熵不是未来 query 的相关性，衰减也可能删掉低频旧事实。现 Ch45 已有逐项保留和优先级边界，本例不增加新书段。

### [PyramidInfer](https://arxiv.org/html/2405.12532v1)

[原榜 New #122](https://web.archive.org/web/20240522014003id_/https://arxiv.org/list/cs/new#item122)，精确 `2405.12532v1`。§§3.1–3.2/Figs.3–5 观察不同层与近查询下的 pivotal context，§4.1/Fig.6 与 §5 分别评层预算和效率。早压缩可能影响后续关联，注意权重与任务正确性也不同；Appendix A.1 保 selection 及存取开销。不能用工作点的批量/吞吐说明固定并发延迟或峰值总显存。Ch45 已包含选择粒度与昂贵召回的联合验收。

### [DecoQuant 分解量化](https://arxiv.org/html/2405.12591v1)

[原榜 New #144](https://web.archive.org/web/20240522014003id_/https://arxiv.org/list/cs/new#item144)，精确 `2405.12591v1`。§3.1–3.2/Figs.2–3 对矩阵重新分组为张量后分解，较小含异常的一因子以高精度保留；较大低比特因素在所述 kernel 中反量化后与小因子重构。§4/Tables 1–2 和效率节区分 KV、权重、一般 activation；分解成本、在线 tile 及 HBM 工作集须单验，不能从容量比推服务收益。Ch45 现有低秩与展开成本足以承接。

### [上下文内的涌现代理](https://arxiv.org/html/2405.12617v1)

[原榜 New #152](https://web.archive.org/web/20240522014003id_/https://arxiv.org/list/cs/new#item152)，精确 `2405.12617v1`。§§3.1–3.3/Fig.1 定义各层条件下的信息进展代理，§§4.1–4.2/Fig.2/Table 1 比不同 shot、提示和任务准确。测量依层熵估计及模型，分段增长可用于研究观测，不能证明相变，也未断定其因果增强真实能力。

### [协作对话中的知识缺口探针](https://arxiv.org/html/2405.12621v1)

[原榜 New #154](https://web.archive.org/web/20240522014003id_/https://arxiv.org/list/cs/new#item154)，精确 `2405.12621v1`。§§3–5/Figs.1–3/Tables 1–3 在 MindCraft 判断自己/同伴缺少的计划知识，让旧模型、新图模型、ToM probe 与真值输入各有参照。预测探针和用显式知识影响任务是不同证据，不能推出一般心智读出或隐藏信息权限。

### [文档图像多模态早退](https://arxiv.org/html/2405.12705v1)

[原榜 New #188](https://web.archive.org/web/20240522014003id_/https://arxiv.org/list/cs/new#item188)，精确 `2405.12705v1`。§§3.1–3.3/4/Figs.2–5 用冻结／共同优化等出口训练设置比较 Gate 和 Ramp，后测校准和跨出口阈值。相同平均计算可有不同难例错误；在线批处理和分类分布迁移未验证。

### [SPO 多维偏好](https://arxiv.org/html/2405.12739v1)

[原榜 New #208](https://web.archive.org/web/20240522014003id_/https://arxiv.org/list/cs/new#item208)，精确 `2405.12739v1`。§§4.1–4.2/Fig.1、§5 Tables 1–3 以隐式奖励建当前维和旧维保留目标，分修改后各维较独立的样本与原始偏好。Fig.2 的效用乘积依赖尺度和权重；每维及顺序要另量测，选出的应答分与安全授权无关。

### [C3L 图文指令构造](https://arxiv.org/html/2405.12752v1)

[原榜 New #214](https://web.archive.org/web/20240522014003id_/https://arxiv.org/list/cs/new#item214)，精确 `2405.12752v1`。§§3.1–3.4/Fig.2 先挑与像素关联的内容，再以对照修正生成问答范式。§§4.2–4.4/Tables 1–2 比基础训练、架构交叉和若干组件，相关性筛选和更换生成数据共变，自动评审不代替新的真实图像依赖。

### [Grokking 的权重范数反例](https://arxiv.org/html/2405.12755v1)

[原榜 New #215](https://web.archive.org/web/20240522014003id_/https://arxiv.org/list/cs/new#item215)，精确 `2405.12755v1`。§§3–4/Figs.1–4/Table 1 用 MNIST 配置与修改后的同类轨迹比较，另看 dropout、绝对权重熵和近似回路复杂度。相关测量不构成足够条件，分开优化器/数据/正则与新任务的变化。

### [BIMM 分阶段视频预训练](https://arxiv.org/html/2405.12757v1)

[原榜 New #217](https://web.archive.org/web/20240522014003id_/https://arxiv.org/list/cs/new#item217)，精确 `2405.12757v1`。§§3.1–3.3/Fig.2、§4/Tables 1–4 先以多个低高阶目标形成监督，再比较下游视频/单图以及成本。不能仅因生物类比判原因，目标来源、数据、硬件及输入分辨率为受限条件。

### [DisenStudio 多主体时空控制](https://arxiv.org/html/2405.12796v1)

[原榜 New #233](https://web.archive.org/web/20240522014003id_/https://arxiv.org/list/cs/new#item233)，精确 `2405.12796v1`。§§3.2–3.3/Figs.2–4、§4.2–4.3 用同一 AnimateDiff 基底对比全混合提示和空间分路，附录另保手工区域及局部交互限制。各区对语义主体的身份与动作重叠不保证；只报告良性视频设置。

### [CMC 联合比较检索](https://arxiv.org/html/2405.12801v1)

[原榜 New #237](https://web.archive.org/web/20240522014003id_/https://arxiv.org/list/cs/new#item237)，精确 `2405.12801v1`。§§3.1–3.4/Figs.1–2 将 query、多个 candidate 的表示放入共同评分上下文；§4/Tables 1–2、5 与 App.E.3–E.6 看 ZeSHEL/AIDA 的召回与排序，以及不同检索器、候选规模和难负例。query 和候选个数、上下文预算与 cross-encoder 台架决定优势；不替代真实企业检索质量。

### [FAdam](https://arxiv.org/html/2405.12807v1)

[原榜 New #241](https://web.archive.org/web/20240522014003id_/https://arxiv.org/list/cs/new#item241)，精确 `2405.12807v1`。§§3.2–3.4/4/Fig.1/Appendix B 先说明对角与经验估计假设，再比较倒数与平方根、epsilon、动量和裁剪。Fig.1(a) 是 1B 的 FAdafactor 与 Adafactor，ASR 路径是另外对照。数据似然的定义、稀有或连续标签和额外调参使该论文不能推出普遍加速或等同全 Fisher。

### [OpenCarbonEval 成本模型](https://arxiv.org/html/2405.12843v1)

[原榜 New #250](https://web.archive.org/web/20240522014003id_/https://arxiv.org/list/cs/new#item250)，精确 `2405.12843v1`。§§2.1–2.4/Figs.2–3 与 §§3–4/Tables 1–2 以实际或可估吞吐、负载和折旧构造工况。设备名合并和样本仍有离散，电网与生命周期会计条件改变结果，不能把模型或特定地区预测当组织碳核证。

### [动量流与守恒](https://arxiv.org/html/2405.12888v1)

[原榜 New #269](https://web.archive.org/web/20240522014003id_/https://arxiv.org/list/cs/new#item269)，精确 `2405.12888v1`。§§2.1–2.4/4 与 Theorems 2.1、4.1、4.3，连续动力学用位置和速度的扩展相空间。Figs.1–2 分有限步长、不同动量和误差，线性网络或特定几何保证不授离散优化器/大模型同样不变量。

### [G-DIG 指令数据选择](https://arxiv.org/html/2405.12915v1)

[原榜 New #278](https://web.archive.org/web/20240522014003id_/https://arxiv.org/list/cs/new#item278)，精确 `2405.12915v1`。§§3.1–3.2/Fig.1、§5 Fig.2/Tables 1–2 在 Zh→En/De→En 比随机、关掉 diversity 和其他打分器。梯度相似只对应受选验证集与模型，增添分组、代理计算和实际训练 token 的成本必须另计。

### [AoR 推理候选排序](https://arxiv.org/html/2405.12939v1)

[原榜 New #288](https://web.archive.org/web/20240522014003id_/https://arxiv.org/list/cs/new#item288)，精确 `2405.12939v1`。§§4.1–4.2/Figs.2–4、§5/Tables 1–2 先比较多数投票错误时已有正确候选的比例，再用评审置信排序和边距继续采样。评分开销、共因错误及上限仍存在，不把评估自信当答案真实或用户外部执行许可。

### [激活函数的信息约束搜索](https://arxiv.org/html/2405.12954v1)

[原榜 New #295](https://web.archive.org/web/20240522014003id_/https://arxiv.org/list/cs/new#item295)，精确 `2405.12954v1`。§§4.1–4.4 将激活后信息统计用于筛函数，构造局部调整的 ReLU；§5 的 CIFAR、ViT/ImageNet与少量语言微调对比使用不同训练设置。代理熵和高斯近似不证明最优，不能把单一基线改参数等同结构普适结论。

### [EchoAlign 噪声标签](https://arxiv.org/html/2405.12969v1)

[原榜 New #302](https://web.archive.org/web/20240522014003id_/https://arxiv.org/list/cs/new#item302)，精确 `2405.12969v1`。§§3、4.1–4.3/Figs.1–3 分开有多种合理解释的样本及外部修改，再由修改前后的特征差筛选。§5/Tables 1–3 看人工注入和 CIFAR-10N，不认修改生成的新实例为真实世界原标注，也不由精度推出所有噪声都可恢复。

### [Cross-Layer Attention](https://arxiv.org/html/2405.12981v1)

[原榜 New #308](https://web.archive.org/web/20240522014003id_/https://arxiv.org/list/cs/new#item308)，精确 `2405.12981v1`。§§2.2–2.3/Figs.1–2 原生分组，仍保各层 Q 与各自 Attention；早层先有当前 token 的 K/V，可在组内保因果对角。§§3.2–3.3/Figs.3–4 只验证 1B/3B 模型组合，原文报告驻留节省不等于内核重复读减少；跨 pipeline stage 需传状态或重排，不能无训练替换。已进入 Ch45 的原生深度共享段并与顶层生产的对角处理分开。

### [带负动量候选的策略更新](https://arxiv.org/html/2405.12228v1)

[原榜 New #1](https://web.archive.org/web/20240522014003id_/https://arxiv.org/list/cs/new#item1)，精确 `2405.12228v1`。§III-B/Alg.3 用候选与原策略的价值优劣决定是否接受，§IV/Figs.1–7 小 bandit 和五状态五动作 MDP 比不同初始化与动量系数。价值比较与轨迹估计成本是关键限制，不把图上收敛或精确模型假设推广到环境未知的随机 rollout。

### [Transformer 块线性近似的诊断](https://arxiv.org/html/2405.12250v1)

[原榜 New #8](https://web.archive.org/web/20240522014003id_/https://arxiv.org/list/cs/new#item8)，精确 `2405.12250v1`。§§3.1–3.2 定义近似分数并单列有无 residual，§§4–5/Figs.4–8 对照预训加正则、线性 probe 及删层后任务和困惑度。选层分数及删后质量并不同义，受规模/任务和训练费用限制；不保证整个 Transformer 可改为线性或一般剪枝等价。

### [系统消息序列的诊断](https://arxiv.org/html/2405.12426v1)

[原榜 New #61](https://web.archive.org/web/20240522014003id_/https://arxiv.org/list/cs/new#item61)，精确 `2405.12426v1`。§§III–V/Figs.1–3、5–6 从带来源和目的的消息轨迹提取类型、局部支持度与多候选次序，和文档的流程片段及 AutoModel 对比。观测未覆盖协议、重采样或同名消息时可出现假邻接，GEM5 显式 trace 不代真实生产链验证。

### [对象化动力学的可迁移性](https://arxiv.org/html/2405.12615v1)

[原榜 New #150](https://web.archive.org/web/20240522014003id_/https://arxiv.org/list/cs/new#item150)，精确 `2405.12615v1`。§§4.1–4.5 将对象属性依赖和同类型实例共享结构分开，后者可按实际关系解除；§§5.2–5.5 分结构恢复、下一状态、与规划结合及对象数量变化。评估的真实结构和实例由作者模拟设定，不能推任意环境下从被动观测恢复因果或现实动作安全。

### [OmniGlue 的跨域匹配](https://arxiv.org/html/2405.12979v1)

[原榜 New #307](https://web.archive.org/web/20240522014003id_/https://arxiv.org/list/cs/new#item307)，精确 `2405.12979v1`。§§3.1–3.3/Figs.2–3 保基础视觉描述的区域引导、keypoint 位置信息与匹配描述的分工；§4.1–4.3 比固定同类对照及多个未训练域。不同 backbone 和图像尺度共变的比较不能单独解释能力，仍需独立测姿态、匹配失败和全路径成本。[CVPR 正式记录](https://openaccess.thecvf.com/content/CVPR2024/html/Jiang_OmniGlue_Generalizable_Feature_Matching_with_Foundation_Model_Guidance_CVPR_2024_paper.html)为后到渠道。

### [多模态特征的互信息代理](https://arxiv.org/html/2405.12456v1)

[原榜 Cross #332](https://web.archive.org/web/20240522014003id_/https://arxiv.org/list/cs/new#item332)，精确 `2405.12456v1`。§§II–IV/Figs.1–7 的 InfoMeter 用可逆变换和熵估计比较图像/LiDAR 特征，另按已知输入变换及遮挡流程观测任务变化。合成新像素可能产生隐含伪影，估测 MI 与任务正确率不等价，不能证明趋于因果贡献或部署上删除模态的可靠性。

### [PhiBE 连续时间价值评估](https://arxiv.org/html/2405.12535v1)

[原榜 Cross #335](https://web.archive.org/web/20240522014003id_/https://arxiv.org/list/cs/new#item335)，精确 `2405.12535v1`。§§3.1–3.2/Theorems 3.1–3.4、§4 用固定离散观测近似连续生成元，再用 Galerkin 路线做无模型估计；§5 分确定和随机动力学仿真。误差保证以平滑性、有限采样条件和基函数可近似为前提，不授任意 POMDP 或高维连续控制保证。

### [LDP-SGD 的置信区间](https://arxiv.org/html/2405.12553v1)

[原榜 Cross #336](https://web.archive.org/web/20240522014003id_/https://arxiv.org/list/cs/new#item336)，精确 `2405.12553v1`。§§2–3/Theorems 3.1–3.2 为局部差分隐私的迭代状态引入分块 multiplier bootstrap；§4/Fig.1/Tables 1–2 比分位和回归的覆盖与区间宽度。取长度、噪声机制、步长及渐近假设都可能影响覆盖，区间改善不提高或认证隐私预算。

### [Mamba in Speech](https://arxiv.org/html/2405.12609v1)

[原榜 Cross #342](https://web.archive.org/web/20240522014003id_/https://arxiv.org/list/cs/new#item342)，精确 `2405.12609v1`。§§3.1–3.2/Figs.1–2 分内部／外部双向和替换一部分 attention 的条件。§§5.1–5.2/Tables 1–2 分受测语音增强的质量与 RTF，另保 ASR 的语料及模型比较。真实在线因果要求不允许从双向窗口直接外推。05-22 12:51Z 提交的后序 v2 未据对象时间回填本窗。

### [文本条件下的数值预测分布](https://arxiv.org/html/2405.12856v1)

[原榜 Cross #348](https://web.archive.org/web/20240522014003id_/https://arxiv.org/list/cs/new#item348)，精确 `2405.12856v1`。§§2–3/Figs.1–4 区分边缘和自回归依赖；§§4–5/T1 与 Fig.9 比有限数值任务、固定坐标/变文本情景，分别记录 MAE 与 NLL。输入排序、合理尺度、样本数量和来源均影响估计；不能从文本改变分布推出事实校准或对更高维的预测可信度。

### [Chiplet Cloud 的成本模型修订](https://arxiv.org/html/2307.02666v4)

[原榜 Replacement #385](https://web.archive.org/web/20240522014003id_/https://arxiv.org/list/cs/new#item385)，精确 `2307.02666v4`。[v3](https://arxiv.org/html/2307.02666v3) 已有片上存储与 ASIC 集群对照，本文 v4 §§4.1–4.3、5.1–5.2/Figs.8–9 将硬件搜索和软件映射分开扫描 context、batch 和 pipeline，§6.1 修改与 A100/TPUv4 的最优成本点。两个版本的最大倍率分别受模型、电力/成本、硬件模拟和负载假设影响，不可视作已建系统或同工况速度进步。

### [CoVR 的图像迁移反证](https://arxiv.org/html/2308.14746v2)

[原榜 Replacement #395](https://web.archive.org/web/20240522014003id_/https://arxiv.org/list/cs/new#item395)，精确 `2308.14746v2`。[v1](https://arxiv.org/html/2308.14746v1) 已有视频片段合成配对、原域与图像迁移对照。v2 Apps.C.4–C.6/Tables A.6–A.7 以固定训练 iter 比较视觉相似阈值，以及动态与静态筛样。提高同训练域接近度却使指定图像检索变差；原数据和阈值、片段取帧以及 CLIP 特征决定范围，不代表所有图像／视频迁移。

### [FedLPA 的近似优化成本](https://arxiv.org/html/2310.00339v3)

[原榜 Replacement #405](https://web.archive.org/web/20240522014003id_/https://arxiv.org/list/cs/new#item405)，精确 `2310.00339v3`。[v2](https://arxiv.org/html/2310.00339v2) 已有用层级 block-diagonal 经验 Fisher 估计局部后验和一轮聚合。v3 App.M.12/Table 22 独立比较迭代次数、评估指标和计算时间，FMNIST 的十客户端与三 seeds 限范围。作者该设置中近似迭代时间近线性，不等总体带宽、隐私保证或任意大型联邦模型可行。

### [Neural Bounding 的谨慎早停](https://arxiv.org/html/2310.06822v3)

[原榜 Replacement #410](https://web.archive.org/web/20240522014003id_/https://arxiv.org/list/cs/new#item410)，精确 `2310.06822v3`。[v2](https://arxiv.org/html/2310.06822v2) 已有非对称目标、几类几何及速度表；v3 §3.3/§4 Fig.7 给可提前跳过的学习查询，Fig.13 补另一神经场实验。在代表形状和查询中对误报与精细判断总成本付账，文末仍没有无漏报的算法保证。只报告良性图形预测，不以零观测错误覆盖别的几何或安全检验。

### [GPU 编程模型的可移植性对照](https://arxiv.org/html/2402.08950v3)

[原榜 Replacement #469](https://web.archive.org/web/20240522014003id_/https://arxiv.org/list/cs/new#item469)，精确 `2402.08950v3`。[v2](https://arxiv.org/html/2402.08950v2) 已用平台效率调和平均和多个 kernel。v3 §§V–VIII/Figs.2–4 扩大移植及实测讨论，新增可检查的优化分支和 profile 对照（例 barrier warp stalls），安装、编译与各编程模型的本地版本保分列。测试限定代理和已移植的路径，不能用一项 kernel 表或汇总分代表全体 GPU 的架构优劣。

### [HyperMoE 的规模和额外工作](https://arxiv.org/html/2402.12656v3)

[原榜 Replacement #471](https://web.archive.org/web/20240522014003id_/https://arxiv.org/list/cs/new#item471)，精确 `2402.12656v3`。[v2](https://arxiv.org/html/2402.12656v2) 已有未选专家搬到超网络的机制及较小 Switch/GPT 模型。v3 §4.4.3/Table 4 补 DeepSeekMoE 16B 在 Open-Platypus 微调、用 MMLU 评价的任务对照。§4.4.5/Table 5 是独立速度设置，训练／推理均慢于该表的 MoE 参照，指标不和 Table 4 的 16B 微调合并。不能只按稀疏路由数宣称等实际 FLOPs/延迟；方法收益和附加开销随任务和生成结构改变。

### [可动参考策略的控制组](https://arxiv.org/html/2404.09656v2)

[原榜 Replacement #509](https://web.archive.org/web/20240522014003id_/https://arxiv.org/list/cs/new#item509)，精确 `2404.09656v2`。[v1](https://arxiv.org/html/2404.09656v1) 已有 TR-DPO 软／硬更新与 Pythia 评价。v2 §§4.2–4.4/Fig.6/Table 1、App.C 将更新参考推广到 IPO/KTO，补降低 beta 的固定参考对照。折算 KL、响应长度、成本和偏好后方可比较；所测自动评者或任务的差距不变成通用人偏好。

### [STaRK 人工问句的检验](https://arxiv.org/html/2404.13207v2)

[原榜 Replacement #512](https://web.archive.org/web/20240522014003id_/https://arxiv.org/list/cs/new#item512)，精确 `2404.13207v2`。[v1](https://arxiv.org/html/2404.13207v1) 有用人评查合成查询质量，但没有 v2 §2.6/Table 6 的独立人工查询构造与 §3/Tables 7–8 独立分数。趋势相关和绝对难度不是一回事，且高成本方法部分只取 10% 数据。实体／关系抽样和查询构作决定范围；规模小，不能替代真实流量评测。

### [SAMI 的新模型与留出原则](https://arxiv.org/html/2404.14313v2)

[原榜 Replacement #515](https://web.archive.org/web/20240522014003id_/https://arxiv.org/list/cs/new#item515)，精确 `2404.14313v2`。[v1](https://arxiv.org/html/2404.14313v1) 已有 Mistral/Mixtral 和不同写规则模型。v2 §4.3/Fig.5/App.A.6 用 Llama 3 70B 和更多摘要原则补 train/test 分层；§4.1/App.A.5 另列长度分层前后的闲谈结果。用同评审协议看特定原则和含长度反面，不能泛化任何价值目标、规则正确性或越过政策约束。

### [监督式不确定性评估的版本对照](https://arxiv.org/html/2404.15993v2)

[原榜 Replacement #519](https://web.archive.org/web/20240522014003id_/https://arxiv.org/list/cs/new#item519)，精确 `2404.15993v2`。[v1](https://arxiv.org/html/2404.15993v1) 已有 black/grey/white-box、跨主题移用及 MMLU 分布。v2 §4.1 的实验设置和 §4.2 Table 1 新列 LLaMA3-8B。独立数据上的阈值校准在 v1 已有，只采用新模型的人口。改拿更多语言模型特征需要访问权限与在域标注，AUROC 只说明排序、不能当作数值校准或任意模型迁移；只保新增测量。

### [EnCodecMAE 的 ASR 反面](https://arxiv.org/html/2309.07391v2)

[原榜 Replacement #402](https://web.archive.org/web/20240522014003id_/https://arxiv.org/list/cs/new#item402)，精确 `2309.07391v2`。[v1](https://arxiv.org/html/2309.07391v1) 已在指定 HEAREval 任务测试遮蔽输入预测 codec 目标。v2 §4/Table 2 新增 SUPERB ASR 的有／无语言模型 WER，另保不同数据配比、模型大小及 HuBERT、Wav2Vec 参照。在作者 ASR 设定仍落后专用自监督模型，不能用一般音频平均或语音数据增加证明 ASR 均优。

### [边云训练早退的扩面](https://arxiv.org/html/2303.02384v4)

[原榜 Replacement #374](https://web.archive.org/web/20240522014003id_/https://arxiv.org/list/cs/new#item374)，精确 `2303.02384v4`。[v3](https://arxiv.org/html/2303.02384v3) 已有 early exit 与 CIFAR-10 的拆分及字节量。v4 §IV/Figs.4、6–9/Tables I–II 扩到 Tiny ImageNet 并给同两骨干及链路算例与设备试验。架构不同，压传比例、分割层训练状态和实际 3G/4G 网络各影响成本；仅比较给定训练设置，不能外推边缘普遍可用。

### [密态决策树的计算代价](https://arxiv.org/html/2310.13140v3)

[原榜 Replacement #415](https://web.archive.org/web/20240522014003id_/https://arxiv.org/list/cs/new#item415)，精确 `2310.13140v3`。[v2](https://arxiv.org/html/2310.13140v2) 有基础加密比较示意和样本，本版 v3 Tables 3–5/Figs.2–6 分开明密比较、输入位数和决策树按深度、样本及特征的资源量。要把密文宽度、操作数、规模及已有模型假设单列；有限测量与外推不能保证任意深度运行，更不代表其余系统层没有信息暴露。

### [FANS 采样收敛的证据](https://arxiv.org/html/2402.08845v2)

[原榜 Replacement #468](https://web.archive.org/web/20240522014003id_/https://arxiv.org/list/cs/new#item468)，精确 `2402.08845v2`。[v1](https://arxiv.org/html/2402.08845v1) 已有干预归因与 CIFAR/MNIST 对照，v2 新增 Fig.6 在样本规模 20、200、2000 下的收敛对照，原效率结果移至 Fig.7。新增证据只约束所受测估计的样本与质量，合成 perturbation 不能推出任意观测的真实因果或替代控制。

### [Single Image Unlearning: Efficient Machine Unlearning in Multimodal Large Language Models](https://arxiv.org/html/2405.12523v1)

[原榜 New #116](https://web.archive.org/web/20240522014003id_/https://arxiv.org/list/cs/new#item116)，精确 `2405.12523v1`。§§3–6/Tables 1–3 对 token 与词表分别掩蔽 KL，分开单目标的一图训练、未见目标图像与保留任务，并另评 20 个概念共同设置。只采用指定模型中的目标识别与效用测量，不能验证参数信息彻底删除或未经验证的条件下不可恢复。 仅报告。

### [CustomText: Customized Textual Image Generation using Diffusion Models](https://arxiv.org/html/2405.12531v1)

[原榜 New #121](https://web.archive.org/web/20240522014003id_/https://arxiv.org/list/cs/new#item121)，精确 `2405.12531v1`。§§2.1–2.2/Figs.3–4、7/Tables 1–3 使用字形和外观掩码，另与字符图条件控制改进小字。训练条件模块时固定一致性 decoder。CTW 的图像重建与 OCR、SmallFontSize 的 EasyOCR 是不同评价对象。字符指标不保证整图自然或任意语言形状。 仅报告。

### [Context-Enhanced Video Moment Retrieval with Large Language Models](https://arxiv.org/html/2405.12540v1)

[原榜 New #125](https://web.archive.org/web/20240522014003id_/https://arxiv.org/list/cs/new#item125)，精确 `2405.12540v1`。§§III、IV-E/Tables 4–6 在 QVHighlights 视频片段检索比较 VideoChat、LLaVA 与图像字幕及 VQF 等消融，区分文本增强上下文与时间边界输出。检索分数仅限所测设置，额外提取、视频编码和训练成本独计。UWA 目录与 arXiv 是同一身份，05-21 是原提交日期，非另一个独立早技术发布。 仅报告。

### [Text-Video Retrieval with Global-Local Semantic Consistent Learning](https://arxiv.org/html/2405.12710v1)

[原榜 New #192](https://web.archive.org/web/20240522014003id_/https://arxiv.org/list/cs/new#item192)，精确 `2405.12710v1`。§§III、IV-C/Tables 3–5 在固定 CLIP ViT-B/32 比较共享与不共享、全局和局部并行组件，以双向召回和固定 RTX 4090 测试集时间计。后归一化、基础编码器、帧数与硬件仍决定质量及成本，不用单套速度替代其它尺寸。 仅报告。

### [An Empirical Study and Analysis of Text-to-Image Generation Using Large Language Model-Powered Textual Representation](https://arxiv.org/html/2405.12914v1)

[原榜 New #277](https://web.archive.org/web/20240522014003id_/https://arxiv.org/list/cs/new#item277)，精确 `2405.12914v1`。§§3.2–3.3、4.3/Table 2/App.Table A1 先只训练 adapter 对齐冻结 CLIP 的表示，再训练扩散条件化及单列美学继续训练，对实际中英文数据、预算和不同指标分别比较。FID 与 CLIP 对齐度及最终文本忠实性各自验证，不能由小样本代理保证新语言。 仅报告。

### [Automatic Generation and Evaluation of Reading Comprehension Test Items with Large Language Models](https://arxiv.org/html/2404.07720v2)

[原榜 Replacement #506](https://web.archive.org/web/20240522014003id_/https://arxiv.org/list/cs/new#item506)，精确 `2404.07720v2`。[v1](https://arxiv.org/html/2404.07720v1) §4.5 的叙述把有正文标为猜测、无正文标为理解。[v2](https://arxiv.org/html/2404.07720v2) 调回有正文理解、无正文时猜测的定义，与原 App.A prompt、§4.4 及 Fig.2 的读数角色一致。只核条件身份和两组分母，两组条件名称的修正未产生新实验、未证明判官或跨语指标普适。 仅报告。

## 5. 缺口与下一步

以下缺口为本窗终态保留项，现证不用于候选、Books 或无遗漏断言。达到条件后只重开相关范围。

- 腾讯混元整源及已识别同身份维持停止。用户恢复对应授权或提供明确允许处理的确切原件时定点重开。
- Google Research/DeepMind、Meta FAIR、Moonshot、智谱、百度 Blog、MiniMax 未有可覆盖本日时段的同期完整日级技术目录。精确恢复条件是同域历史公开导航能导向具名正文，或作者版正文与足以限定北京时间自然日的公开原始证据。Seed 另缺 52 个列名中的 5 篇、31 个 Blog 中的 29 条，需要原接口完整目录或等价原件。
- DIAMOND [2405.12399v1](https://arxiv.org/html/2405.12399v1)的同族早稿 [bAXmvOLtjA](https://openreview.net/forum?id=bAXmvOLtjA)仅返回浏览器验证页，已停访问。Wednesday New #51 证实 arXiv v1 在本窗，作者明确源自 2023 年稿；待可处理的旧精确正文时只对读良性视觉游戏和固定历史条件下的独立证据，不把当前 v1 当同族首次公开。
- Meta Llama3 的局部 assert 分支只证已存在 Git 对象，未找到能定时主支或此前公开的证据。收到具名 PR 时点/公共事件且能绑定对应 head 时才比较兼容增量。
- 窗外交接：Meta Composable Data Management 的文章、Cookbook #531 后到 main、OpenAI SDK 1.30.2 与 Cohere Aya 23 均属 BJT 05-23（下一日报按真实角色检查）。不占本窗候选。

## 6. 复核

复核者：/root/weekly_org（非作者）
结论：通过

复解 3 份窗口 Wednesday 原榜，604 个唯一身份与分组位置相同。校对 63 项实际表－证据配对，含 41 New、5 Cross、15 Replacement 和 2 项工程原件，逐项验证 61 个序号链接与精确论文身份。重算 DataCite 的 760 个登记和 358 个交集、OAI 353 条和 327 个交集，并复验五条 Cross 的前后界。目录历史缺口维持在 §5。未把邻日目录或 2023 同族早稿视作本日证据。

对 Anthropic jiter 差分、CogVLM2 public Push/补丁、深读原件和关闭样本复核。复审 R374/385/395/402/405/410/415/468/469/471/506/509/512/515/519 的前后版与本日增量，确认 R506 只是条件纠错。对代表性标准样本及作者定点新增的 N116/N121/N125/N192/N277 直接对照原方法、评价条件和限制。复核到 CogVLM2 的具体兼容变化，采用原 4 分、加深其受影响路径。Phi-3 Vision 旧发布角色和本窗拼写修订单独核实。独立复核没有复跑模型或全量复审领域外材料。

- 首批的 CLA、局部诊断、候选代表排除及 Anthropic SDK 家族角色已由 `/root` 独立校准。
- Ch45 的 CLA 仅增一段和 source marker `SF-2024-ARXIV-2405-12981`，写前与写后均由 `/root` 独立核本日实际磁盘；前后邻段保原有训练混合、顶层生产机制，Git index 对象 `bc8b61d6cc2aa49b42e8bc162303fe19cd09c763` 保全。
- 独立重跑 V3、63 项证据配对与 61 项精确原榜位置、Markdown、本地链接与锚点以及 Git 双侧空白检查。实盘 Ch45 仍能定位本日唯一 marker，已有暂存对象未变。
