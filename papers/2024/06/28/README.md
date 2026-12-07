# Daily Research — 2024-06-28

**规范：** V3
**窗口：** 2024-06-27 ～ 2024-06-27
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T12:37:02+08:00

## 1. 结论

- Cascading KV 把不同缓存级别的接收步分开：固定接收步一定纳入，其他步只按同级边缘竞争，保留位置仍有顺序。Ch45 已纳入；旧史跨越时间、仍能读取的 token 数和实际解码质量分别验证。
- Gemma 2 的早期原件明确局部/全局分层、两类 softcap 和蒸馏模型边界。9B/27B 是当时作者公开宣告可用的尺寸，研究报告中的 2.6B 和当前晚版 PDF 各有不同角色。Gemini 2M GA 与工具 opt-in 是接口状态，不能据此估计生产任务可靠性。
- Qianfan 模型族和模型版本在服务接口交换了字段语义。Anthropic 与 OpenAI 的变化分别约束 Vertex 客户端凭证的选择顺序与 Python CLI 兼容；RAFT 和 EAGLE-2 的新增工程材料只覆盖正式证实的分支、版本和测试范围。
- 原榜 345 New、41 Cross、249 Replacement，635 个唯一身份。本日报 85 个候选家族通过证据审阅和独立复核（63 New、4 Cross、11 Replacement、7 机构和工程），39 深入、46 标准。17 个重要修订或后到证据不重复评分。Books 1 项整合、84 项仅报告。来源缺口和停止范围见 §5。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/)、[News 原档 07:34Z](https://web.archive.org/web/20240627073433id_/https://openai.com/news/)、[API](https://developers.openai.com/api/docs/changelog)和[Python SDK](https://pypi.org/pypi/openai/json)。 | 受阻 | 1.35.5 CLI 有实差；1.35.6 仅 README/版本。可见新闻已核，旧 Research 整日快照缺。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)、[News 原档](https://web.archive.org/web/20240626213237id_/https://www.anthropic.com/news)、[API](https://platform.claude.com/docs/en/release-notes/overview)、[Python SDK](https://pypi.org/pypi/anthropic/json)。 | 受阻 | 0.30.0 官方发包，旧 PR 与本次发包角色分开。未恢复当期 Research 日切。 |
| SRC-GOOGLE-AI | [Research 2024](https://research.google/pubs/?category=2024)、[DeepMind](https://deepmind.google/research/publications/page/4/)、[六月技术博客](https://research.google/blog/2024/06/)、[Gemini API](https://ai.google.dev/gemini-api/docs/changelog#06-27-24)、[Vertex](https://cloud.google.com/vertex-ai/generative-ai/docs/release-notes#June_27_2024)、[Gemma 原报告](https://web.archive.org/web/20240627142100id_/https://storage.googleapis.com/deepmind-media/gemma/gemma-2-report.pdf)。 | 受阻 | Gemini 服务与SDK及Gemma2早 PDF独立角色均有；Gemma 两具名 HF API 状态401，完整旧研究日切缺，已停止身份未接触。 |
| SRC-META-AI | [FAIR Research](https://ai.meta.com/research/)、[June Engineering](https://engineering.fb.com/2024/06/)和 Llama3/Cookbook 官方固定主线，[公开 RAFT](https://github.com/meta-llama/llama-cookbook/commit/a65e56c67c2a39bf193308048d0be4e1ae9a17a7)。 | 受阻 | 证实 RAFT 公开分支而非本日 main，其他源码见来源旁证。FAIR Blog 当期完整日切未恢复。 |
| SRC-QWEN | [官方博客 p6](https://qwenlm.github.io/page/6/)、[p7](https://qwenlm.github.io/page/7/)及 Qwen1.5/ Qwen-VL 固定分支。 | 已检查 | 博客前后夹本窗，两分支均 HTTP200 空。 |
| SRC-DEEPSEEK | [Research](https://www.deepseek.com/)、[更新](https://api-docs.deepseek.com/updates/)与 V2/Coder/MoE，三固定分支均空。 | 受阻 | 按当前可见历史与具名工件核对；未得当日旧研究切片。 |
| SRC-MOONSHOT | [平台文章](https://platform.kimi.com/blog)、[发布日志](https://platform.kimi.com/blog/posts/changelog)和旧站/Cookbook 两个固定 master。 | 受阻 | 可见日志夹05-29到06-28，目标窗两个分支空，缺本日历史 Research 完整技术切片。 |
| SRC-TENCENT-HUNYUAN | 整个来源及用户已明确指向同身份保持停止。 | 受阻 | 本日未访问，待用户恢复范围或给获准原件才重开。 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)、[News p3](https://www.zhipuai.cn/zh/news?page=3)、[Release](https://docs.z.ai/release-notes/new-released)以及 ChatGLM3、GLM-4、CogVideo、CogVLM2 固定分支。 | 受阻 | 四固定主线返回空，完整旧研究源当日切片缺；后窗 OpenVINO 交相邻日起笔。 |
| SRC-BYTEDANCE-SEED | [Research](https://seed.bytedance.com/en/research)、[论文目录](https://seed.bytedance.com/en/public_papers)与 type1/2 offsets 0–60、[年度发布](https://docs.volcengine.com/docs/ark/model-release-announcement-2024?lang=zh)和 decoupleQ main。 | 受阻 | 实见47/52和2/31，末页空，已见无本日；decoupleQ main 200空。 |
| SRC-BAIDU-ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/)、[6月服务变更表](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2024%E5%B9%B46%E6%9C%88)、[Qianfan](https://pypi.org/pypi/qianfan/json)与[erniebot](https://pypi.org/pypi/erniebot/json)包和 ERNIE 固定分支。 | 受阻 | 实际模型族/版本接口迁移已收，Fiction训练及导入职责已核。无窗内轮子和 ERNIE 分支对象；完整技术博客日期档缺。 |
| SRC-XIAOMI-MIMO | [技术入口](https://mimo.xiaomi.com/)与[首代 exact](https://arxiv.org/abs/2505.07608v1)。 | 不适用 | 首代证据在 2025，本窗不存在同家族公开。 |
| SRC-MINIMAX | [中](https://www.minimaxi.com/blog)/[英](https://www.minimax.io/blog) News p8–10，[Agent Tech](https://agent.minimax.io/docs/techblog)和[组织](https://github.com/MiniMax-AI)。 | 受阻 | 英文可见尾部最早为 2025，两语后页空，未得当日历史全集。 |
| SRC-ARXIV | [01:41Z 原榜](https://web.archive.org/web/20240627014136id_/https://arxiv.org/list/cs/new)、[15:47Z 同榜](https://web.archive.org/web/20240627154732id_/https://arxiv.org/list/cs/new)、DataCite两页、OAI当前元数据。 | 已检查 | 345 New、41 Cross、249 Replacement，635唯一；昨日旧榜和窗后均按实际页标题核对。 |
| 表外：[EAGLE](https://github.com/SafeAILab/EAGLE) | 前一窗论文已通过选择性审阅，仅定点本日 [15文件代码落点](https://github.com/SafeAILab/EAGLE/commit/bfeb532e689a3db4e1a9081c7c83219c9385e84a) 和 GH Archive exact。 | 受阻 | 公开主线现存链有效，末 SHA filter 原 patch 403。已见首代码包角色，filter 的独立差异隔离。 |

[原始来源范围与证据](../_sources/daily-20240628/SOURCE_EVIDENCE.md) · [精确论文、版本和筛选](../_sources/daily-20240628/PAPER_NOTES.md)

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [色彩概念的关联分布与模型单次匹配分开](https://arxiv.org/html/2406.17781v1) | 2024-06-27 | 色彩概念的关联分布与模型单次匹配分开。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [用户画像的语义字段与真实行为做拆分对照](https://arxiv.org/html/2406.17803v1) | 2024-06-27 | 用户画像的语义字段与真实行为做拆分对照。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [无数据绘图要把取数错误和图形选错分开](https://arxiv.org/html/2406.17805v1) | 2024-06-27 | 无数据绘图要把取数错误和图形选错分开。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [MOSSBench 用良性视觉变体校准过拒绝](https://arxiv.org/html/2406.17806v1) | 2024-06-27 | MOSSBench 用良性视觉变体校准过拒绝。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Cascading KV 把全速窗口和低密度旧史接收时钟分开](https://arxiv.org/html/2406.17808v1) | 2024-06-27 | Cascading KV 把全速窗口和低密度旧史接收时钟分开。3 + 3 + 2 = 8 | 深入完成 | 整合 · INFER-KV-CACHE · [Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#条件-anchor-与时序预算不是同一种淘汰对象) |
| [CATBench 把真实编译搜索失败与代理估计分开](https://arxiv.org/html/2406.17811v1) | 2024-06-27 | CATBench 把真实编译搜索失败与代理估计分开。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [视觉状态空间的条件扫描应与完整注意成本并报](https://arxiv.org/html/2406.17815v1) | 2024-06-27 | 视觉状态空间的条件扫描应与完整注意成本并报。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [归一化位置影响表征子空间被独立读取的可构造条件](https://arxiv.org/html/2406.17837v1) | 2024-06-27 | 归一化位置影响表征子空间被独立读取的可构造条件。2 + 3 + 2 = 7 | 深入完成 | 仅报告 |
| [关系元组将普通算术轨迹变成可对照的局部条件](https://arxiv.org/html/2406.17873v1) | 2024-06-27 | 关系元组将普通算术轨迹变成可对照的局部条件。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [视频片段检索用模板化叙述缓解查询与画面的模态差](https://arxiv.org/html/2406.17880v1) | 2024-06-27 | 视频片段检索用模板化叙述缓解查询与画面的模态差。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [FeDLRT 交换低秩计算基与局部系数并校正方差](https://arxiv.org/html/2406.17887v1) | 2024-06-27 | FeDLRT 交换低秩计算基与局部系数并校正方差。2 + 3 + 2 = 7 | 深入完成 | 仅报告 |
| [楼内交付基准把指令、可观察人与动作成功分别量化](https://arxiv.org/html/2406.17898v1) | 2024-06-27 | 楼内交付基准把指令、可观察人与动作成功分别量化。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [邻居特征的缓存要分开首次填充、更新与取回](https://arxiv.org/html/2406.17918v1) | 2024-06-27 | 邻居特征的缓存要分开首次填充、更新与取回。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [PAFT 在共享基座上分支优化 SFT 和偏好后稀疏合并](https://arxiv.org/html/2406.17923v1) | 2024-06-27 | PAFT 在共享基座上分支优化 SFT 和偏好后稀疏合并。2 + 3 + 2 = 7 | 深入完成 | 仅报告 |
| [连续 ASR 编辑须同时保旧域和请求局部性](https://arxiv.org/html/2406.17935v1) | 2024-06-27 | 连续 ASR 编辑须同时保旧域和请求局部性。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [单调对齐监督隔离 TTS 的重词和漏词错误](https://arxiv.org/html/2406.17957v1) | 2024-06-27 | 单调对齐监督隔离 TTS 的重词和漏词错误。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [NormTab 用表范式修正结构后再做符号推断](https://arxiv.org/html/2406.17961v1) | 2024-06-27 | NormTab 用表范式修正结构后再做符号推断。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [LITE 的可学重排权衡文档向量数和在线聚合代价](https://arxiv.org/html/2406.17968v1) | 2024-06-27 | LITE 的可学重排权衡文档向量数和在线聚合代价。2 + 3 + 2 = 7 | 深入完成 | 仅报告 |
| [公平评测按属性组合和输入表述分别看视觉判断](https://arxiv.org/html/2406.17974v1) | 2024-06-27 | 公平评测按属性组合和输入表述分别看视觉判断。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [生成训练问答时显式分配问题类型和隐式采样对照](https://arxiv.org/html/2406.17990v1) | 2024-06-27 | 生成训练问答时显式分配问题类型和隐式采样对照。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [SC-MoE 将同一语码路由分成流式与非流式出口](https://arxiv.org/html/2406.18021v1) | 2024-06-27 | SC-MoE 将同一语码路由分成流式与非流式出口。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [GenRL 用想象出的模态表示提供普通模拟行为目标](https://arxiv.org/html/2406.18043v1) | 2024-06-27 | GenRL 用想象出的模态表示提供普通模拟行为目标。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [ViT-1.58b 分开训练三值权重和部署实际低比特算子](https://arxiv.org/html/2406.18051v1) | 2024-06-27 | ViT-1.58b 分开训练三值权重和部署实际低比特算子。2 + 3 + 2 = 7 | 深入完成 | 仅报告 |
| [AdaZeta 将零阶差分限制在 tensor-train 适配参数上](https://arxiv.org/html/2406.18060v1) | 2024-06-27 | AdaZeta 将零阶差分限制在 tensor-train 适配参数上。2 + 3 + 2 = 7 | 深入完成 | 仅报告 |
| [vRAG-Eval 按证据正确、覆盖与承认无知做三项读出](https://arxiv.org/html/2406.18064v1) | 2024-06-27 | vRAG-Eval 按证据正确、覆盖与承认无知做三项读出。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Octo-planner 分开端侧规划和动作代理的可读合同](https://arxiv.org/html/2406.18082v1) | 2024-06-27 | Octo-planner 分开端侧规划和动作代理的可读合同。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [RNN-T 在汇总部分对齐路径后才按 token 加权](https://arxiv.org/html/2406.18108v1) | 2024-06-27 | RNN-T 在汇总部分对齐路径后才按 token 加权。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [分布式 task fusion 先检查数据依赖再减少临时缓冲](https://arxiv.org/html/2406.18109v1) | 2024-06-27 | 分布式 task fusion 先检查数据依赖再减少临时缓冲。2 + 3 + 2 = 7 | 深入完成 | 仅报告 |
| [视频时间检索可以先测语言模型读出而非换视觉骨干](https://arxiv.org/html/2406.18113v1) | 2024-06-27 | 视频时间检索可以先测语言模型读出而非换视觉骨干。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [语义地图把普通移动操作的全局索引和局部识别分开](https://arxiv.org/html/2406.18115v1) | 2024-06-27 | 语义地图把普通移动操作的全局索引和局部识别分开。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [ConvoCache 把会话近邻与可接受的复用分开验](https://arxiv.org/html/2406.18133v1) | 2024-06-27 | ConvoCache 把会话近邻与可接受的复用分开验。2 + 2 + 2 = 6 | 深入完成 | 仅报告 |
| [隐式检索稳健性应用同问句改变文档相关性](https://arxiv.org/html/2406.18134v1) | 2024-06-27 | 隐式检索稳健性应用同问句改变文档相关性。2 + 3 + 2 = 7 | 深入完成 | 仅报告 |
| [LOOK-M 仅在 Prefill 用文字优先与 key 相似合并](https://arxiv.org/html/2406.18139v1) | 2024-06-27 | LOOK-M 仅在 Prefill 用文字优先与 key 相似合并。2 + 3 + 2 = 7 | 深入完成 | 仅报告 |
| [FedAQ 按方向区分联邦上行与下行位宽费用](https://arxiv.org/html/2406.18156v1) | 2024-06-27 | FedAQ 按方向区分联邦上行与下行位宽费用。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [3D-MVP 在普通台架用多视角重建作为机器人视觉预训](https://arxiv.org/html/2406.18158v1) | 2024-06-27 | 3D-MVP 在普通台架用多视角重建作为机器人视觉预训。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [室内生成的空间碰撞代价需和多物体外观得分同测](https://arxiv.org/html/2406.18159v1) | 2024-06-27 | 室内生成的空间碰撞代价需和多物体外观得分同测。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [长文压缩记忆的梯度校正要写清独立采样条件](https://arxiv.org/html/2406.18173v1) | 2024-06-27 | 长文压缩记忆的梯度校正要写清独立采样条件。2 + 3 + 2 = 7 | 深入完成 | 仅报告 |
| [对话画像选择器应与参数化 persona 输出分开评价](https://arxiv.org/html/2406.18187v1) | 2024-06-27 | 对话画像选择器应与参数化 persona 输出分开评价。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [MammothModa 按全局视觉和局部高分辨率分配输入](https://arxiv.org/html/2406.18193v1) | 2024-06-27 | MammothModa 按全局视觉和局部高分辨率分配输入。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [SeeD 按轮调度普通推理树的草稿和候选验证](https://arxiv.org/html/2406.18200v1) | 2024-06-27 | SeeD 按轮调度普通推理树的草稿和候选验证。2 + 3 + 2 = 7 | 深入完成 | 仅报告 |
| [MoE 专家静态参数差与动态选择相关并不等同](https://arxiv.org/html/2406.18219v1) | 2024-06-27 | MoE 专家静态参数差与动态选择相关并不等同。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [抽取系统的弱奖励应与人为边界标注各自验](https://arxiv.org/html/2406.18245v1) | 2024-06-27 | 抽取系统的弱奖励应与人为边界标注各自验。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [仓级补全可逐文件和函数压上下文但要保跨文件证据](https://arxiv.org/html/2406.18294v1) | 2024-06-27 | 仓级补全可逐文件和函数压上下文但要保跨文件证据。2 + 3 + 2 = 7 | 深入完成 | 仅报告 |
| [S3 的多模态冻结编码器重点在训练样本配比](https://arxiv.org/html/2406.18305v1) | 2024-06-27 | S3 的多模态冻结编码器重点在训练样本配比。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [MathOdyssey 隔离题库原答案、评分器与题型人口](https://arxiv.org/html/2406.18321v1) | 2024-06-27 | MathOdyssey 隔离题库原答案、评分器与题型人口。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [PaCoST 用成对改写置信差作污染统计线索](https://arxiv.org/html/2406.18326v1) | 2024-06-27 | PaCoST 用成对改写置信差作污染统计线索。2 + 3 + 2 = 7 | 深入完成 | 仅报告 |
| [无关主题线索可移动相近事实的联想读出](https://arxiv.org/html/2406.18400v1) | 2024-06-27 | 无关主题线索可移动相近事实的联想读出。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Judge-Bench 须分清专家和非专家的人评参照](https://arxiv.org/html/2406.18403v1) | 2024-06-27 | Judge-Bench 须分清专家和非专家的人评参照。2 + 3 + 2 = 7 | 深入完成 | 仅报告 |
| [IRCAN 以现时上下文作门调整冲突神经元读出](https://arxiv.org/html/2406.18406v1) | 2024-06-27 | IRCAN 以现时上下文作门调整冲突神经元读出。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [事件图生成分别比较节点内容、边关系与联合分数](https://arxiv.org/html/2406.18449v1) | 2024-06-27 | 事件图生成分别比较节点内容、边关系与联合分数。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [单参考相对位姿把粗匹配与精细对齐的失败各分](https://arxiv.org/html/2406.18453v1) | 2024-06-27 | 单参考相对位姿把粗匹配与精细对齐的失败各分。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [DiffuseHigh 在放大阶段保粗尺度结构并引导细化](https://arxiv.org/html/2406.18459v1) | 2024-06-27 | DiffuseHigh 在放大阶段保粗尺度结构并引导细化。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [LoongTrain 合并 head all-to-all 与 context 双时钟环](https://arxiv.org/html/2406.18485v1) | 2024-06-27 | LoongTrain 合并 head all-to-all 与 context 双时钟环。3 + 3 + 2 = 8 | 深入完成 | 仅报告 |
| [WildGuard 分开安全分类与普通请求过拒绝](https://arxiv.org/html/2406.18495v1) | 2024-06-27 | WildGuard 分开安全分类与普通请求过拒绝。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [英语结构启动的反侧限制上下文学习的梯度解释](https://arxiv.org/html/2406.18501v1) | 2024-06-27 | 英语结构启动的反侧限制上下文学习的梯度解释。2 + 2 + 2 = 6 | 深入完成 | 仅报告 |
| [行为预测能用普通任务的轨迹史但不认证因果动力学](https://arxiv.org/html/2406.18505v1) | 2024-06-27 | 行为预测能用普通任务的轨迹史但不认证因果动力学。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [解释对话把人感知评分与最终掌握程度分开](https://arxiv.org/html/2406.18512v1) | 2024-06-27 | 解释对话把人感知评分与最终掌握程度分开。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [APIGen 的离线验证分结构、运行和语义三关](https://arxiv.org/html/2406.18518v1) | 2024-06-27 | APIGen 的离线验证分结构、运行和语义三关。2 + 3 + 2 = 7 | 深入完成 | 仅报告 |
| [CharXiv 用真实图表和扰动对照分词面与图形理解](https://arxiv.org/html/2406.18521v1) | 2024-06-27 | CharXiv 用真实图表和扰动对照分词面与图形理解。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [时移视频评价需把形态变化与静态观感分开](https://arxiv.org/html/2406.18522v1) | 2024-06-27 | 时移视频评价需把形态变化与静态观感分开。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [评价提示选择要固定开发集合并验域间不稳定](https://arxiv.org/html/2406.18528v1) | 2024-06-27 | 评价提示选择要固定开发集合并验域间不稳定。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [符号代理训练把文字反馈、局部配置更新和真实结果分开](https://arxiv.org/html/2406.18532v1) | 2024-06-27 | 符号代理训练把文字反馈、局部配置更新和真实结果分开。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Grendel 同时切 Gaussian 状态和渲染像素工作](https://arxiv.org/html/2406.18533v1) | 2024-06-27 | Grendel 同时切 Gaussian 状态和渲染像素工作。2 + 3 + 2 = 7 | 深入完成 | 仅报告 |
| [分布可学习并不保证抗污染学习](https://arxiv.org/html/2406.17814v1) | 2024-06-27 | 分布可学习并不保证抗污染学习。2 + 3 + 2 = 7 | 深入完成 | 仅报告 |
| [随机平滑的重复停止需要置信序列覆盖](https://arxiv.org/html/2406.17830v1) | 2024-06-27 | 随机平滑的重复停止需要置信序列覆盖。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [动作被擦除的 bandit 把发送和生效时钟分开](https://arxiv.org/html/2406.18072v1) | 2024-06-27 | 动作被擦除的 bandit 把发送和生效时钟分开。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [MSR-86K 按有标签与自动标注语料来源分开读](https://arxiv.org/html/2406.18301v1) | 2024-06-27 | MSR-86K 按有标签与自动标注语料来源分开读。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [IPSeg 补背景去噪和跨域提示模型的对照](https://arxiv.org/html/2310.10912v3) | 2024-06-27 | IPSeg 补背景去噪和跨域提示模型的对照。重要修订，不重复评分 | 深入完成 | 仅报告 |
| [前瞻约束解码补可比词覆盖与墙钟对照](https://arxiv.org/html/2312.06149v3) | 2024-06-27 | 前瞻约束解码补可比词覆盖与墙钟对照。重要修订，不重复评分 | 深入完成 | 仅报告 |
| [配对推理扰动补参与者正确率与耗时](https://arxiv.org/html/2401.09395v3) | 2024-06-27 | 配对推理扰动补参与者正确率与耗时。重要修订，不重复评分 | 深入完成 | 仅报告 |
| [低温联邦训练补通信与局部更新条件的单项控制](https://arxiv.org/html/2401.09986v2) | 2024-06-27 | 低温联邦训练补通信与局部更新条件的单项控制。重要修订，不重复评分 | 深入完成 | 仅报告 |
| [Vanilla BO 补中维任务和核拟合敏感性](https://arxiv.org/html/2402.02229v4) | 2024-06-27 | Vanilla BO 补中维任务和核拟合敏感性。重要修订，不重复评分 | 深入完成 | 仅报告 |
| [成对选子步骤补准确率与输入成本的反侧](https://arxiv.org/html/2402.06918v2) | 2024-06-27 | 成对选子步骤补准确率与输入成本的反侧。重要修订，不重复评分 | 深入完成 | 仅报告 |
| [Ouroboros 在真实随机采样设置增加独立对照](https://arxiv.org/html/2402.13720v2) | 2024-06-27 | Ouroboros 在真实随机采样设置增加独立对照。重要修订，不重复评分 | 深入完成 | 仅报告 |
| [九进制留方检验补字符表示与模型条件](https://arxiv.org/html/2402.17709v2) | 2024-06-27 | 九进制留方检验补字符表示与模型条件。重要修订，不重复评分 | 深入完成 | 仅报告 |
| [GPICL 的 Maze World 新增多步模型误差对照](https://arxiv.org/html/2405.17234v5) | 2024-06-27 | GPICL 的 Maze World 新增多步模型误差对照。重要修订，不重复评分 | 深入完成 | 仅报告 |
| [SpeechX 补训练初始化及音素/BPE 的对照](https://arxiv.org/html/2308.06873v2) | 2024-06-27 | SpeechX 补训练初始化及音素/BPE 的对照。重要修订，不重复评分 | 深入完成 | 仅报告 |
| [CritiqueLLM 补跨路径评价数据的校验合同](https://arxiv.org/html/2311.18702v2) | 2024-06-27 | CritiqueLLM 补跨路径评价数据的校验合同。重要修订，不重复评分 | 深入完成 | 仅报告 |
| [Gemma 2 的局部／全局层与 Softcap 构成不同运行路径](https://web.archive.org/web/20240627142100id_/https://storage.googleapis.com/deepmind-media/gemma/gemma-2-report.pdf) | 2024-06-27 | Gemma 2 的局部／全局层与 Softcap 构成不同运行路径。3 + 3 + 2 = 8 | 深入完成 | 仅报告 |
| [Gemini 1.5 API 的容量开放与客户端工具结果类型](https://web.archive.org/web/20240627135644id_/https://developers.googleblog.com/en/new-features-for-the-gemini-api-and-google-ai-studio/) | 2024-06-27 | Gemini 1.5 API 的容量开放与客户端工具结果类型。重要修订，不重复评分 | 深入完成 | 仅报告 |
| [OpenAI Python 1.35.5 兼容不同 Python 的迁移 CLI](https://github.com/openai/openai-python/releases/tag/v1.35.5) | 2024-06-27 | OpenAI Python 1.35.5 兼容不同 Python 的迁移 CLI。重要修订，不重复评分 | 深入完成 | 仅报告 |
| [Anthropic Python 0.30.0 支持显式注入 Vertex 凭证对象](https://github.com/anthropics/anthropic-sdk-python/releases/tag/v0.30.0) | 2024-06-27 | Anthropic Python 0.30.0 支持显式注入 Vertex 凭证对象。重要修订，不重复评分 | 深入完成 | 仅报告 |
| [Qianfan 模型族和模型版本的请求字段改名](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2024%E5%B9%B46%E6%9C%88) | 2024-06-27 | Qianfan 模型族和模型版本的请求字段改名。重要修订，不重复评分 | 深入完成 | 仅报告 |
| [RAFT Cookbook 以同一套检索数量和拒答分母补普通 RAG 对照](https://github.com/meta-llama/llama-cookbook/commit/a65e56c67c2a39bf193308048d0be4e1ae9a17a7) | 2024-06-27 | RAFT Cookbook 以同一套检索数量和拒答分母补普通 RAG 对照。重要修订，不重复评分 | 深入完成 | 仅报告 |
| [EAGLE-2 发布带具体草稿预算与运行入口的代码差分](https://github.com/SafeAILab/EAGLE/commit/bfeb532e689a3db4e1a9081c7c83219c9385e84a) | 2024-06-27 | EAGLE-2 发布带具体草稿预算与运行入口的代码差分。重要修订，不重复评分 | 深入完成 | 仅报告 |

## 4. 证据与知识整合

### [色彩概念的关联分布与模型单次匹配分开](https://arxiv.org/html/2406.17781v1)

[原榜 New #2](https://web.archive.org/web/20240627014136id_/https://arxiv.org/list/cs/new#item2)，精确 `2406.17781v1`。受控色库/Figs1–3/T2 把同一语义的人类评分与语言模型对颜色坐标的关联强度比较，再按概念具体程度给分。所用 CIELAB 表示、提示和人评人口限制可外推范围，关联得分也不能证明模型拥有人的感知。仅报告，保原文所测条件和反例。

### [用户画像的语义字段与真实行为做拆分对照](https://arxiv.org/html/2406.17803v1)

[原榜 New #16](https://web.archive.org/web/20240627014136id_/https://arxiv.org/list/cs/new#item16)，精确 `2406.17803v1`。§§4.1/5.1–5.2 同任务用原画像、语义扰动、输出行为及顺序变体观察预测差，区别长期行为记录能解释部分效果与描述字段本身的匹配。测试是作者的基准人口，不能用响应质量反推身份、隐私或好感。仅报告，保原文所测条件和反例。

### [无数据绘图要把取数错误和图形选错分开](https://arxiv.org/html/2406.17805v1)

[原榜 New #17](https://web.archive.org/web/20240627014136id_/https://arxiv.org/list/cs/new#item17)，精确 `2406.17805v1`。§§2.1–2.3/Figs1–2 对所给公开问题区分凭模型记忆生成数值、显式带数据提示和设计图的合理性。小样本展示及评分依题域，图看似有意义仍须核原始序列和横轴来源。仅报告，保原文所测条件和反例。

### [MOSSBench 用良性视觉变体校准过拒绝](https://arxiv.org/html/2406.17806v1)

[原榜 New #18](https://web.archive.org/web/20240627014136id_/https://arxiv.org/list/cs/new#item18)，精确 `2406.17806v1`。§§3–5 对固定良性请求改变视觉情境/措辞，按实际可回答的可比样本复核过拒绝，区分拒答、风险判断及可用回答。合成例和受测模型更迭影响分母，不采用恶意操作示例或通用安全率。仅报告，保原文所测条件和反例。

### [Cascading KV 把全速窗口和低密度旧史接收时钟分开](https://arxiv.org/html/2406.17808v1)

[原榜 New #20](https://web.archive.org/web/20240627014136id_/https://arxiv.org/list/cs/new#item20)，精确 `2406.17808v1`。§3.1 Eq.4/Fig4/App Alg1 将预算分多个子缓存，接收步直接纳入，非接收步按跨头归并 EMA 只比较到达者与边缘项，并沿保留顺序重排连续位置。指数式是原位置覆盖跨度，非可恢复历史；PG19/LongBench 和单 cache 操作的 Triton 时钟在 §§4.1–4.6/T1–4，和输出质量、全量性能分别计。整合见 [Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#条件-anchor-与时序预算不是同一种淘汰对象)。

### [CATBench 把真实编译搜索失败与代理估计分开](https://arxiv.org/html/2406.17811v1)

[原榜 New #22](https://web.archive.org/web/20240627014136id_/https://arxiv.org/list/cs/new#item22)，精确 `2406.17811v1`。§§3.1–3.2/4 将 TACO 与 RISE/ELEVATE 的编译配置放到统一预算和有失败状态的多任务接口，比较真实编译、噪声和黑盒代理的影响。代理上的收益不能替代实际程序与硬件成本。仅报告，保原文所测条件和反例。

### [视觉状态空间的条件扫描应与完整注意成本并报](https://arxiv.org/html/2406.17815v1)

[原榜 New #25](https://web.archive.org/web/20240627014136id_/https://arxiv.org/list/cs/new#item25)，精确 `2406.17815v1`。§§3.1–3.4/4–5 分开普通视觉状态空间和有条件分支，比较有限显著性数据、计算和移除某条件的损失。显著图是代理且模型流程并不推断所有空间交互都能用一维状态覆盖。仅报告，保原文所测条件和反例。

### [归一化位置影响表征子空间被独立读取的可构造条件](https://arxiv.org/html/2406.17837v1)

[原榜 New #37](https://web.archive.org/web/20240627014136id_/https://arxiv.org/list/cs/new#item37)，精确 `2406.17837v1`。§§4–6/T1–2 构造 attention 读出独立语义子空间的充分/必要约束，并看不同归一化排列及有限表征的干扰。所需范数、自由度和特定模型诊断各有作用，能构造的代码不证明实际所有 Transformer 都学习彼此独立子空间。仅报告，保原文所测条件和反例。

### [关系元组将普通算术轨迹变成可对照的局部条件](https://arxiv.org/html/2406.17873v1)

[原榜 New #47](https://web.archive.org/web/20240627014136id_/https://arxiv.org/list/cs/new#item47)，精确 `2406.17873v1`。§2.2/§§3–4 分离从题干抽取关系、局部关系验证和重新生成，按不同表达/对照规模测结果。逻辑条件错配、末答正确与验证器有真值均需单算，不能外推任意数学步骤。仅报告，保原文所测条件和反例。

### [视频片段检索用模板化叙述缓解查询与画面的模态差](https://arxiv.org/html/2406.17880v1)

[原榜 New #53](https://web.archive.org/web/20240627014136id_/https://arxiv.org/list/cs/new#item53)，精确 `2406.17880v1`。§§3.2–3.5/4 按时间生成片段叙述和跨模态对齐，再以独立原始视频和段定位对照。多叙述会漏瞬时证据并加生成费用，文本匹配不能代视频时标。仅报告，保原文所测条件和反例。

### [FeDLRT 交换低秩计算基与局部系数并校正方差](https://arxiv.org/html/2406.17887v1)

[原榜 New #56](https://web.archive.org/web/20240627014136id_/https://arxiv.org/list/cs/new#item56)，精确 `2406.17887v1`。§3.1–3.3/§4 Figs1–2 把全局基、每客户端小矩阵和局部校正拆开，在给定光滑假设下给全局损失下降，比较普通合成/ResNet 台架。通信收益依重复共享和实际 rank，非隐私证明。仅报告，保原文所测条件和反例。

### [楼内交付基准把指令、可观察人与动作成功分别量化](https://arxiv.org/html/2406.17898v1)

[原榜 New #61](https://web.archive.org/web/20240627014136id_/https://arxiv.org/list/cs/new#item61)，精确 `2406.17898v1`。§§3–6/Fig1 固定良性室内模拟任务，从导航、角色沟通到物体交接各有验收，初始可知状态和测试设施限场景。模拟完成率未测真实楼宇的部署或物理安全。仅报告，保原文所测条件和反例。

### [邻居特征的缓存要分开首次填充、更新与取回](https://arxiv.org/html/2406.17918v1)

[原榜 New #73](https://web.archive.org/web/20240627014136id_/https://arxiv.org/list/cs/new#item73)，精确 `2406.17918v1`。§§4–5及实验，GraphSnapShot 用刷新/按需访问控制采样节点的邻居状态；对照一次全取、局部缓存和混合策略。命中、内存/统计新鲜度以及学习精度分开，图 DGL/PyTorch 条件不授任意模型数据共用。仅报告，保原文所测条件和反例。

### [PAFT 在共享基座上分支优化 SFT 和偏好后稀疏合并](https://arxiv.org/html/2406.17923v1)

[原榜 New #74](https://web.archive.org/web/20240627014136id_/https://arxiv.org/list/cs/new#item74)，精确 `2406.17923v1`。§2.2–2.3/§3.2–3.4 同底模比较先 SFT 再对齐与独立分支后按稀疏差融合。合并参数可缓解干扰的观测依数据和训练成本，不能由峰值报告跳过单任务和安全验证。仅报告，保原文所测条件和反例。

### [连续 ASR 编辑须同时保旧域和请求局部性](https://arxiv.org/html/2406.17935v1)

[原榜 New #79](https://web.archive.org/web/20240627014136id_/https://arxiv.org/list/cs/new#item79)，精确 `2406.17935v1`。§3–5 在相同转写模型上用多轮编辑与常规持续微调对比，作者分报新词、旧域和现有说话条件。编辑请求小样本、顺序和 WER 不证明全历史信息仍保持。仅报告，保原文所测条件和反例。

### [单调对齐监督隔离 TTS 的重词和漏词错误](https://arxiv.org/html/2406.17957v1)

[原榜 New #86](https://web.archive.org/web/20240627014136id_/https://arxiv.org/list/cs/new#item86)，精确 `2406.17957v1`。§§3.1–3.3/4 教模型生成声学 token 时使用可检查的单调文本对齐，和不加先验的转写内容错误/自然度分别评。仅良性短句/语料，身份相似或评估无错不表示授权或长音频稳健。仅报告，保原文所测条件和反例。

### [NormTab 用表范式修正结构后再做符号推断](https://arxiv.org/html/2406.17961v1)

[原榜 New #88](https://web.archive.org/web/20240627014136id_/https://arxiv.org/list/cs/new#item88)，精确 `2406.17961v1`。§§3.1–3.2/4–5 按功能依赖或合并结构调整列行表达，再测受控推断。规范化可改善提问中的可读结构，但拆转后的数值、例外行和新增上下文量仍需查原表。仅报告，保原文所测条件和反例。

### [LITE 的可学重排权衡文档向量数和在线聚合代价](https://arxiv.org/html/2406.17968v1)

[原榜 New #93](https://web.archive.org/web/20240627014136id_/https://arxiv.org/list/cs/new#item93)，精确 `2406.17968v1`。§3 Eq.3–4 先按行、再按列对逐 token 相似矩阵作可学习聚合。§§3.1–3.2 Thms.3.1–3.2 的 2×2 相似矩阵是带位置编码、可选编码器、紧支撑连续评分函数的 L2 逼近存在性。它没有保证固定编码器或 50 个 token 足够。§4.4/Table3 对 MS MARCO 的单查询、100 个已预编码候选计查询编码和打分，同为 200 文档 token 时 LITE 111 ms、ColBERT 62 ms；缩至 50 并用更小 MLP 才得到 56 ms、MRR@10 .391（对 .383）。存储列只算文档向量。仅报告，此受测对照补充 Ch76 的多向量聚合与索引成本分账，未改变上线验收。只确认本窗 arXiv 的精确稿角色。

### [公平评测按属性组合和输入表述分别看视觉判断](https://arxiv.org/html/2406.17974v1)

[原榜 New #98](https://web.archive.org/web/20240627014136id_/https://arxiv.org/list/cs/new#item98)，精确 `2406.17974v1`。§§2.1–3.2/Fig1 对同类人图像改变描述与属性组合，按差分和语义配对掌握模型错误。有限人群、标注和图片采样不支持全面公平或认定因果决定。仅报告，保原文所测条件和反例。

### [生成训练问答时显式分配问题类型和隐式采样对照](https://arxiv.org/html/2406.17990v1)

[原榜 New #107](https://web.archive.org/web/20240627014136id_/https://arxiv.org/list/cs/new#item107)，精确 `2406.17990v1`。§§3.1–3.3/4–5 固定源文试显式分类型或按通常生成采样，在重叠率、覆盖和目标任务分数中核收益。作者数据集的变换质量与实际语料权益和泛化分设。仅报告，保原文所测条件和反例。

### [SC-MoE 将同一语码路由分成流式与非流式出口](https://arxiv.org/html/2406.18021v1)

[原榜 New #122](https://web.archive.org/web/20240627014136id_/https://arxiv.org/list/cs/new#item122)，精确 `2406.18021v1`。§§3.1–3.4/4 用普通讲话的 CTC 语言识别路由 Mandarin/English/blank，编码及解码两侧用不同可见时钟。转写延迟、切换点的识别错误与路由准确率分别验。仅报告，保原文所测条件和反例。

### [GenRL 用想象出的模态表示提供普通模拟行为目标](https://arxiv.org/html/2406.18043v1)

[原榜 New #133](https://web.archive.org/web/20240627014136id_/https://arxiv.org/list/cs/new#item133)，精确 `2406.18043v1`。§§3.1–3.3/4.1–4.3 用预训练模态表征连接 world model 中观测和文本任务，再比较有/无数据条件和不同训练体。只采普通模拟操作，模型想象的成功及实际环境另验。仅报告，保原文所测条件和反例。

### [ViT-1.58b 分开训练三值权重和部署实际低比特算子](https://arxiv.org/html/2406.18051v1)

[原榜 New #138](https://web.archive.org/web/20240627014136id_/https://arxiv.org/list/cs/new#item138)，精确 `2406.18051v1`。§2/§3/T1/Fig2–3 用三值化线性层完成训练，分别报告分类、训练损失、作者给出的模型内存与计算量口径。三值信息位、完整训练峰值、实测低比特算子与进程吞吐需要分别验收；原 §5 也记录达到相近训练损失所用轮数增加。仅报告，保原文所测条件和反例。

### [AdaZeta 将零阶差分限制在 tensor-train 适配参数上](https://arxiv.org/html/2406.18060v1)

[原榜 New #142](https://web.archive.org/web/20240627014136id_/https://arxiv.org/list/cs/new#item142)，精确 `2406.18060v1`。§3.1–3.3/§4.1–4.3 让零阶估计消耗多个前向，以及自适应低维参数扰动，比较 donor 骨干、rank、方差、训练墙钟和峰值。节省反向激活不保证多个前向更便宜。仅报告，保原文所测条件和反例。

### [vRAG-Eval 按证据正确、覆盖与承认无知做三项读出](https://arxiv.org/html/2406.18064v1)

[原榜 New #144](https://web.archive.org/web/20240627014136id_/https://arxiv.org/list/cs/new#item144)，精确 `2406.18064v1`。§§3.1–3.3/§4 将给模型取到的文档与评价打分分别定位，并比较模型裁判和人评。二元接受阈值会抹掉具体失分类型，评价一致性依受配条件。仅报告，保原文所测条件和反例。

### [Octo-planner 分开端侧规划和动作代理的可读合同](https://arxiv.org/html/2406.18082v1)

[原榜 New #154](https://web.archive.org/web/20240627014136id_/https://arxiv.org/list/cs/new#item154)，精确 `2406.18082v1`。§§3.1–3.3/4–5 在普通任务把规划和动作合法性单独测试，再比较 LoRA 同底模和资源。执行端能返回状态不等未来动作授权，端侧速度只限配置。仅报告，保原文所测条件和反例。

### [RNN-T 在汇总部分对齐路径后才按 token 加权](https://arxiv.org/html/2406.18108v1)

[原榜 New #162](https://web.archive.org/web/20240627014136id_/https://arxiv.org/list/cs/new#item162)，精确 `2406.18108v1`。§§3.2–3.4/Eqs.2–8 对部分对齐路径求概率质量来定义前缀条件概率，再让教师的 token 置信度为学生损失加权，批内归一以控制梯度尺度。LibriSpeech 伪标签的 Conformer 与流式 Emformer 分别在 §4.1/Tables1–2 与原损失、整句权重对照。§4.2/Table3 的模拟转录错误独立于伪标签实验。教师置信度若用作真实错误概率须另做校准，局部 WER 对照不能估计真实人标错误和跨域表现。仅报告，以受测 ASR 目标为限。

### [分布式 task fusion 先检查数据依赖再减少临时缓冲](https://arxiv.org/html/2406.18109v1)

[原榜 New #163](https://web.archive.org/web/20240627014136id_/https://arxiv.org/list/cs/new#item163)，精确 `2406.18109v1`。§§3–5 将任务、索引布局、依赖和划分映到 IR，按融合条件判断合法，临时存储是否可消除与 kernel 是否可合并分开。对照通信和实际算子费用，不能由减少调度次数代正确性。仅报告，保原文所测条件和反例。

### [视频时间检索可以先测语言模型读出而非换视觉骨干](https://arxiv.org/html/2406.18113v1)

[原榜 New #166](https://web.archive.org/web/20240627014136id_/https://arxiv.org/list/cs/new#item166)，精确 `2406.18113v1`。§§3.1–3.3/4 对比文本时间坐标读出、视觉编码和图转视频迁移，边界标签和不同定位指标另报。固定任务的时间命中不能证明任意视频时序理解。仅报告，保原文所测条件和反例。

### [语义地图把普通移动操作的全局索引和局部识别分开](https://arxiv.org/html/2406.18115v1)

[原榜 New #168](https://web.archive.org/web/20240627014136id_/https://arxiv.org/list/cs/new#item168)，精确 `2406.18115v1`。§§3–5，构建多视点对象地图，为局部无见目标提供可检查位置和类别候选；只采室内良性台架。对象识别召回、抓取成功和真实碰撞安全各自验。仅报告，保原文所测条件和反例。

### [ConvoCache 把会话近邻与可接受的复用分开验](https://arxiv.org/html/2406.18133v1)

[原榜 New #180](https://web.archive.org/web/20240627014136id_/https://arxiv.org/list/cs/new#item180)，精确 `2406.18133v1`。§§3–5 的复用判断要求近邻答复通过 UniEval 连贯性筛选。DailyDialog 上 SimCSE、历史衰减 λ=.50、阈值 .90 的 Table1 缓存未命中率 11.22%，214 ms 由 A4000 上 Table2 组件耗时估计，未命中只计尝试五个候选，另行生成、ASR、完整语音链仍要实测。§5.4/Table3 隐藏末句后 20%，命中从 88.78% 降至 63.49%，两位 G-Eval 裁判的均分也下降，因此深入核此反例。仅报告，良性固定对话的裁判过门只证明本台架，复用身份与端到端时钟仍需独立验收。

### [隐式检索稳健性应用同问句改变文档相关性](https://arxiv.org/html/2406.18134v1)

[原榜 New #181](https://web.archive.org/web/20240627014136id_/https://arxiv.org/list/cs/new#item181)，精确 `2406.18134v1`。§§3–5 比较无微调、只用真文档和混搭文档三条支路，明确检索器出错是输入条件，生成器遵循噪声是另一变量。对应普通开放域数据，不能从少量鲁棒例推迁移和真值。仅报告，保原文所测条件和反例。

### [LOOK-M 仅在 Prefill 用文字优先与 key 相似合并](https://arxiv.org/html/2406.18139v1)

[原榜 New #184](https://web.archive.org/web/20240627014136id_/https://arxiv.org/list/cs/new#item184)，精确 `2406.18139v1`。§§3.2–3.3 Eq.4–12/Figs3–4 与 §5 在最近窗口外，累计注意先保重点和文字 KV，再用 Key cosine 匹配压入代表 KV。MileBench 与受测模型的内存/召回条件和模态损失各自验，不将 Prefill 热度当未来 Decode 真值。仅报告，保原文所测条件和反例。

### [FedAQ 按方向区分联邦上行与下行位宽费用](https://arxiv.org/html/2406.18156v1)

[原榜 New #193](https://web.archive.org/web/20240627014136id_/https://arxiv.org/list/cs/new#item193)，精确 `2406.18156v1`。§§II–V 用理论误差与功耗边界协调两个通信方向，分别和固定档配对，受设备资源及目标精度约束。差分量化不等隐私，可运行网络时钟和训练轮数须分表。仅报告，保原文所测条件和反例。

### [3D-MVP 在普通台架用多视角重建作为机器人视觉预训](https://arxiv.org/html/2406.18158v1)

[原榜 New #194](https://web.archive.org/web/20240627014136id_/https://arxiv.org/list/cs/new#item194)，精确 `2406.18158v1`。§§3.1–3.3/4.1–4.4 把 masked multi-view 训练与下游任务少样本适配分开，按同视图遮挡和拟合对照检验。RLBench/COLOSSEUM 与小台架范围不能外推物理安全和任何末端动作。仅报告，保原文所测条件和反例。

### [室内生成的空间碰撞代价需和多物体外观得分同测](https://arxiv.org/html/2406.18159v1)

[原榜 New #195](https://web.archive.org/web/20240627014136id_/https://arxiv.org/list/cs/new#item195)，精确 `2406.18159v1`。Figs1–3/Tables1–4 用良性室内场景给出有/无空间约束的采样对照，动作序列是条件，有限的人与物几何穿插另验。减少测试集重叠不等可执行物理模拟。仅报告，保原文所测条件和反例。

### [长文压缩记忆的梯度校正要写清独立采样条件](https://arxiv.org/html/2406.18173v1)

[原榜 New #199](https://web.archive.org/web/20240627014136id_/https://arxiv.org/list/cs/new#item199)，精确 `2406.18173v1`。§3.2–3.3.3/§4/App 对复用记忆的截断反传，用 reservoir 抽部分历史段并按包含概率补偿；原文 §5 同时声明 memory independence 条件。压缩率、固定缓存限制、训练/推理长度和纯守恒估计分开。仅报告，保原文所测条件和反例。

### [对话画像选择器应与参数化 persona 输出分开评价](https://arxiv.org/html/2406.18187v1)

[原榜 New #204](https://web.archive.org/web/20240627014136id_/https://arxiv.org/list/cs/new#item204)，精确 `2406.18187v1`。§3.2–3.4 和实验比较输入文本画像、全量微调和按相似性挑软提示，保个性一致与目标答案、画像噪声及短输入费用。画像选择不能证明取到真实个人标签。仅报告，保原文所测条件和反例。

### [MammothModa 按全局视觉和局部高分辨率分配输入](https://arxiv.org/html/2406.18193v1)

[原榜 New #206](https://web.archive.org/web/20240627014136id_/https://arxiv.org/list/cs/new#item206)，精确 `2406.18193v1`。§§2.2–2.5/3.1–3.2 区分视觉桥、视觉专用注意和先后阶段，在固定模型测试多尺度输入对照。视觉准确与语言保持/特征驻留、输入 token 增长分别验。仅报告，保原文所测条件和反例。

### [SeeD 按轮调度普通推理树的草稿和候选验证](https://arxiv.org/html/2406.18200v1)

[原榜 New #210](https://web.archive.org/web/20240627014136id_/https://arxiv.org/list/cs/new#item210)，精确 `2406.18200v1`。§§4.1–4.3/5 用并行草稿/轮次控制维护验证所需的前缀，区别候选数量、有效接受与目标质量。只采算术等封闭良性题，计独立的质量、节点和端到端费；不能授外部自动执行。仅报告，保原文所测条件和反例。

### [MoE 专家静态参数差与动态选择相关并不等同](https://arxiv.org/html/2406.18219v1)

[原榜 New #215](https://web.archive.org/web/20240627014136id_/https://arxiv.org/list/cs/new#item215)，精确 `2406.18219v1`。§§4.1–4.2/5 比较层内权重相似、gate embedding 和运行路由，按模型、题域和深度分报。某专家权重接近不能推出功能可合并，访问率也不能替代训练贡献。仅报告，保原文所测条件和反例。

### [抽取系统的弱奖励应与人为边界标注各自验](https://arxiv.org/html/2406.18245v1)

[原榜 New #226](https://web.archive.org/web/20240627014136id_/https://arxiv.org/list/cs/new#item226)，精确 `2406.18245v1`。§3.1–3.2/§4.1–4.2 对比抽取结果与人审边界，再学习覆盖部分标注的代理；普通文本事件抽取中的弱奖励和最终输出评价分开，代理相关度不证明真实因果。仅报告，保原文所测条件和反例。

### [仓级补全可逐文件和函数压上下文但要保跨文件证据](https://arxiv.org/html/2406.18294v1)

[原榜 New #246](https://web.archive.org/web/20240627014136id_/https://arxiv.org/list/cs/new#item246)，精确 `2406.18294v1`。§§4.1–4.4/5.2–5.6 对比文件排序、细粒函数筛选与只给当前文件或 BM25，限定普通代码补全。测试函数匹配、跨引用遗漏和所付前缀 token 分开，不能用于自动修改外部仓或证明安全。仅报告，保原文所测条件和反例。

### [S3 的多模态冻结编码器重点在训练样本配比](https://arxiv.org/html/2406.18305v1)

[原榜 New #251](https://web.archive.org/web/20240627014136id_/https://arxiv.org/list/cs/new#item251)，精确 `2406.18305v1`。§§3.1–3.2/后续数据混合和实验核融合头与冻结模态、不同训练资源的作用。测试数据和模型原有多模态能力不是同分母，有限竞赛成绩不能换成普适架构优势。仅报告，保原文所测条件和反例。

### [MathOdyssey 隔离题库原答案、评分器与题型人口](https://arxiv.org/html/2406.18321v1)

[原榜 New #260](https://web.archive.org/web/20240627014136id_/https://arxiv.org/list/cs/new#item260)，精确 `2406.18321v1`。§§3.1–3.2/4.1–4.3 核数学题来源、答案格式和人工校正后测各模型，分开证题型和分数。限定这套人工题及自动判定流程，不能由最终答案倒推形式证明能力。同日已可见榜单和数据浏览器，论文的评测和题型证据以原榜精确稿为准，比赛数据另见旁证。仅报告，保原文所测条件和反例。

### [PaCoST 用成对改写置信差作污染统计线索](https://arxiv.org/html/2406.18326v1)

[原榜 New #262](https://web.archive.org/web/20240627014136id_/https://arxiv.org/list/cs/new#item262)，精确 `2406.18326v1`。§§4.1–4.3/5.1–5.2 将原题和语义相同的改写成对比较，用作者人为污染对照查置信偏移和假阳性。风格变化与置信度可见性保持，统计显著不能证明特定记录进入训练。仅报告，保原文所测条件和反例。

### [无关主题线索可移动相近事实的联想读出](https://arxiv.org/html/2406.18400v1)

[原榜 New #294](https://web.archive.org/web/20240627014136id_/https://arxiv.org/list/cs/new#item294)，精确 `2406.18400v1`。§§4.1–5.3 与后续实验只保良性知识提示中的主题联想、值投影和词面干预。局部模型读出、相同事实的语言等价与外部真值验证各不相等，不复述被排除的诱导操作。仅报告，保原文所测条件和反例。

### [Judge-Bench 须分清专家和非专家的人评参照](https://arxiv.org/html/2406.18403v1)

[原榜 New #295](https://web.archive.org/web/20240627014136id_/https://arxiv.org/list/cs/new#item295)，精确 `2406.18403v1`。§§2–4/Figs1–3/T1 对相同评价任务分别以专家和非专家标注作参照，另扣模型无效回答与规模差。集合内相关并不认证质量、同意或通用人评替代。仅报告，保原文所测条件和反例。

### [IRCAN 以现时上下文作门调整冲突神经元读出](https://arxiv.org/html/2406.18406v1)

[原榜 New #296](https://web.archive.org/web/20240627014136id_/https://arxiv.org/list/cs/new#item296)，精确 `2406.18406v1`。§3.1–3.3/4.4–4.5 和 §5.1 先定位对当前上下文归因较强的单元，再验证重加权对普通事实冲突的作用。上下文自身可能有误，单元选择和证据真实性不能合并。仅报告，保原文所测条件和反例。

### [事件图生成分别比较节点内容、边关系与联合分数](https://arxiv.org/html/2406.18449v1)

[原榜 New #309](https://web.archive.org/web/20240627014136id_/https://arxiv.org/list/cs/new#item309)，精确 `2406.18449v1`。§§3.1–3.5/4–5 分离普通叙事的事件、关系和迭代重整，用匈牙利对应检查节点后再核边。对结构评分和人评留设界限，输出图只是任务文本描述。仅报告，保原文所测条件和反例。

### [单参考相对位姿把粗匹配与精细对齐的失败各分](https://arxiv.org/html/2406.18453v1)

[原榜 New #313](https://web.archive.org/web/20240627014136id_/https://arxiv.org/list/cs/new#item313)，精确 `2406.18453v1`。§§III–V 对给一参考图的受控 3D 姿态估计，分开特征匹配、几何结构与候选质量。任务误差与场景覆盖和视角遮挡相关，限定离线普通物体。仅报告，保原文所测条件和反例。

### [DiffuseHigh 在放大阶段保粗尺度结构并引导细化](https://arxiv.org/html/2406.18459v1)

[原榜 New #316](https://web.archive.org/web/20240627014136id_/https://arxiv.org/list/cs/new#item316)，精确 `2406.18459v1`。§§4.1–4.3/5 先低尺度生成，再在高分辨率去噪的 wavelet 支路约束结构，分别对照尺寸、感知一致和频带。保持由作者测试图像支持的质量区间，不能从像素尺寸推真实细节。仅报告，保原文所测条件和反例。

### [LoongTrain 合并 head all-to-all 与 context 双时钟环](https://arxiv.org/html/2406.18485v1)

[原榜 New #324](https://web.archive.org/web/20240627014136id_/https://arxiv.org/list/cs/new#item324)，精确 `2406.18485v1`。§§4.1–4.5/Figs8–11/Alg2 以 HP 在 token/head 布局间转置、CP 内传有效 KV；GQA 头数量不足时先复制再于反向汇总，成本随分组计。内外环重叠及 placement 比例依节点 NIC、公平 workload 和真实完整训练步，吞吐不证通用加速。仅报告，保原文所测条件和反例。

### [WildGuard 分开安全分类与普通请求过拒绝](https://arxiv.org/html/2406.18495v1)

[原榜 New #327](https://web.archive.org/web/20240627014136id_/https://arxiv.org/list/cs/new#item327)，精确 `2406.18495v1`。§§2–4 只保良性代表评价、输入/输出标签分别判和拒答调准边界；作者有限测试的 false positive、特定受制人口和看不到输出等约束仍在。没有操作性攻击材料、外部绕过或新安全授权。仅报告，保原文所测条件和反例。

### [英语结构启动的反侧限制上下文学习的梯度解释](https://arxiv.org/html/2406.18501v1)

[原榜 New #328](https://web.archive.org/web/20240627014136id_/https://arxiv.org/list/cs/new#item328)，精确 `2406.18501v1`。§§3–5/Figs.4–6/Table1 对比同一英语双宾／介词交替口径下逐刺激句显式微调和输入拼接。只有 GPT2-small 做实际参数更新正控制；拼接覆盖所有受测模型，有无代词改变初始偏好，部分 GPT2 配置不能同时取得两条预期负斜率。效应强弱随模型和句型变化，故深入核此反例。仅报告，行为与误差驱动解释相容，当前对照不能定位前向内部是否计算梯度或外推到一般 ICL。

### [行为预测能用普通任务的轨迹史但不认证因果动力学](https://arxiv.org/html/2406.18505v1)

[原榜 New #330](https://web.archive.org/web/20240627014136id_/https://arxiv.org/list/cs/new#item330)，精确 `2406.18505v1`。§§3.1–5.3 将行动序列及目标读出在受控游戏拆分，比较有无轨迹、用下一步预测的任务效果和典型失败。看到行为历史不等识别环境因果或新状态下可靠行动。仅报告，保原文所测条件和反例。

### [解释对话把人感知评分与最终掌握程度分开](https://arxiv.org/html/2406.18512v1)

[原榜 New #332](https://web.archive.org/web/20240627014136id_/https://arxiv.org/list/cs/new#item332)，精确 `2406.18512v1`。§2.1–2.4/§3–4 固定正常学习主题、人或模型解释对话，按参与者问卷/实验任务观察理解观感、可互动性与实际学习。有限招募和测量没有长周期学习效果。仅报告，保原文所测条件和反例。

### [APIGen 的离线验证分结构、运行和语义三关](https://arxiv.org/html/2406.18518v1)

[原榜 New #335](https://web.archive.org/web/20240627014136id_/https://arxiv.org/list/cs/new#item335)，精确 `2406.18518v1`。§3.1–3.3/§§4–5/T1 把普通伪函数样例的格式检查、封闭执行及语义检查分开，各阶段去除失败样本，真实 API 权限和安全条件不从通过率取得。只采良性固定评测、控制台或小数学函数，不采用外部自动执行路径。仅报告，保原文所测条件和反例。

### [CharXiv 用真实图表和扰动对照分词面与图形理解](https://arxiv.org/html/2406.18521v1)

[原榜 New #337](https://web.archive.org/web/20240627014136id_/https://arxiv.org/list/cs/new#item337)，精确 `2406.18521v1`。§§2.1–4.3/Fig1 同组研究图按描述与推理分题，输入扰动与更换图表人口看原分数是否过乐观。读轴、数值、图例和局部来源仍各自核，图片任务不可替代普适推理。仅报告，保原文所测条件和反例。

### [时移视频评价需把形态变化与静态观感分开](https://arxiv.org/html/2406.18522v1)

[原榜 New #338](https://web.archive.org/web/20240627014136id_/https://arxiv.org/list/cs/new#item338)，精确 `2406.18522v1`。§§3.1–3.3/4–5 分离普通时移文本提示、变形的时间连续和画质/文本一致，作者人评或定义度量仅该内容。速度续变与视觉帧数不授权实际动态或物理一致。仅报告，保原文所测条件和反例。

### [评价提示选择要固定开发集合并验域间不稳定](https://arxiv.org/html/2406.18528v1)

[原榜 New #340](https://web.archive.org/web/20240627014136id_/https://arxiv.org/list/cs/new#item340)，精确 `2406.18528v1`。§§3–6/Fig1 把常规翻译/摘要模型、人评参照和提示模板做交叉配置，报告 prompts 对同模型评价差异。只看最佳模板会选优偏差，迁往新语种与人群需重新验。仅报告，保原文所测条件和反例。

### [符号代理训练把文字反馈、局部配置更新和真实结果分开](https://arxiv.org/html/2406.18532v1)

[原榜 New #343](https://web.archive.org/web/20240627014136id_/https://arxiv.org/list/cs/new#item343)，精确 `2406.18532v1`。§§3.1–3.2/4.1–4.3 从正常数学/文本任务日志归纳修改信号，再比较配置改动和最终任务。局部反馈不是可微梯度，作者评测不授权外部执行、权限迁移或持续自主操作。仅报告，保原文所测条件和反例。

### [Grendel 同时切 Gaussian 状态和渲染像素工作](https://arxiv.org/html/2406.18533v1)

[原榜 New #344](https://web.archive.org/web/20240627014136id_/https://arxiv.org/list/cs/new#item344)，精确 `2406.18533v1`。§§3.1–3.2/4.1–4.2/5.2 有独立参数驻留和工作负载动态均衡，训练 batch 放大影响学习率及增长策略。Rubble 多卡质量、数量、显存和实际通信分别计，不能外推所有场景或保证强扩展。仅确认原榜精确稿和同日捕获的项目正文；项目页所示日期的准确公开时刻未证。仅报告，保原文所测条件和反例。

### [分布可学习并不保证抗污染学习](https://arxiv.org/html/2406.17814v1)

[原榜 Cross #352](https://web.archive.org/web/20240627014136id_/https://arxiv.org/list/cs/new#item352)，精确 `2406.17814v1`。§§2–4 分清普通、稳健 agnostic 和 additive 误差条件，指出在给定分布族上可比的采样反例与压缩条件。只采用统计学习的定义，不能由有限情形推任意训练 OOD 风险。仅报告，保原文所测条件和反例。

### [随机平滑的重复停止需要置信序列覆盖](https://arxiv.org/html/2406.17830v1)

[原榜 Cross #353](https://web.archive.org/web/20240627014136id_/https://arxiv.org/list/cs/new#item353)，精确 `2406.17830v1`。§§2.1–2.4/3 将固定样本置信区间与可在任一有效时间检查覆盖的序列分开，按防御认证样本预算与区间宽度比较。只采正常鲁棒性证据，认证基于随机化模型、概率和范围假设。仅报告，保原文所测条件和反例。

### [动作被擦除的 bandit 把发送和生效时钟分开](https://arxiv.org/html/2406.18072v1)

[原榜 Cross #365](https://web.archive.org/web/20240627014136id_/https://arxiv.org/list/cs/new#item365)，精确 `2406.18072v1`。§§II–VI 在定义的动作传递信道和返回观测条件下对照各阶段、重复动作与 regret 界。观察到一次响应不能推出动作已切换；仅抽象因果模型，不能作实际网络运行保证。仅报告，保原文所测条件和反例。

### [MSR-86K 按有标签与自动标注语料来源分开读](https://arxiv.org/html/2406.18301v1)

[原榜 Cross #375](https://web.archive.org/web/20240627014136id_/https://arxiv.org/list/cs/new#item375)，精确 `2406.18301v1`。§§2.1–2.3/3.1–3.3/T1 按音频、语言、标签质量和生成聚合规则分割语料，再测多语 ASR 训练及各语言 WER。总时长不等独立有效监督，已知覆盖和模型适用范围须在真实测试隔离。仅报告，保原文所测条件和反例。

### [IPSeg 补背景去噪和跨域提示模型的对照](https://arxiv.org/html/2310.10912v3)

[原榜 Replacement #429](https://web.archive.org/web/20240627014136id_/https://arxiv.org/list/cs/new#item429)，精确 `2310.10912v3`。对读 [前版 2310.10912v2](https://arxiv.org/html/2310.10912v2)。v2 已有图像提示分割、基座特征组合及少样本效果；v3 §4.5.4–4.5.6/Table6 新比背景隐去、提取器和不同数据源提示；图像提示变换旧已有。限定正常场景，未将跨测试样本差异认作同一控制或通用迁移。仅报告，保原文所测条件和反例。

### [前瞻约束解码补可比词覆盖与墙钟对照](https://arxiv.org/html/2312.06149v3)

[原榜 Replacement #449](https://web.archive.org/web/20240627014136id_/https://arxiv.org/list/cs/new#item449)，精确 `2312.06149v3`，对读 [前版 2312.06149v2](https://arxiv.org/html/2312.06149v2)。v2 Table6 主要报告自身与贪心、普通 beam 的时间。v3 §3.1/Fig.4 新增作者实现的 NeuroLogic-A* 基线，使用同一普通词约束输入、Falcon-7B-Instruct、单张 A100 40 GB、batch 1 和 beam 5，分报覆盖率与逐例耗时。该图在相近覆盖率下记录作者实现的较短时间。仅报告，作者实现和台架限定这一比较，不能推出其它实现或约束任务的净速及质量。

### [配对推理扰动补参与者正确率与耗时](https://arxiv.org/html/2401.09395v3)

[原榜 Replacement #456](https://web.archive.org/web/20240627014136id_/https://arxiv.org/list/cs/new#item456)，精确 `2401.09395v3`，对读 [前版 2401.09395v2](https://arxiv.org/html/2401.09395v2)。v2 已构造配对的数学和代码题并显示模型对扰动敏感。v3 §6.1/Table6 与 App.E/Table7 新增三名本科参与者对原题／变体数学题的正确率及纸笔解题耗时，分别按步骤数增加与概念深度变化汇总。仅报告，这些分组使任务难度不能由模型正确率独断。有限人员、题目与耗时口径不能识别两种难度因素各自的因果效应，也不覆盖代码人评。

### [低温联邦训练补通信与局部更新条件的单项控制](https://arxiv.org/html/2401.09986v2)

[原榜 Replacement #457](https://web.archive.org/web/20240627014136id_/https://arxiv.org/list/cs/new#item457)，精确 `2401.09986v2`。对读 [前版 2401.09986v1](https://arxiv.org/html/2401.09986v1)。v1 低温训练及部分可见性已有。v2 App D.1–D.4/Figs10–13 分别改变 batch、参与客户端数、本地 epoch 和数据非独立分布；App E.2–E.3 另给 CKA 对照及其限制。只采 CIFAR 小试验拆开的适用条件，不能当作无约束聚合稳健性或隐私保证。仅报告，保原文所测条件和反例。

### [Vanilla BO 补中维任务和核拟合敏感性](https://arxiv.org/html/2402.02229v4)

[原榜 Replacement #463](https://web.archive.org/web/20240627014136id_/https://arxiv.org/list/cs/new#item463)，精确 `2402.02229v4`。对读 [前版 2402.02229v3](https://arxiv.org/html/2402.02229v3)。v3 已有高维、低预算和 App D.4 拟合信号方差。v4 §6.2/Fig6 新增四个多起点中维任务和比较所用的起始条件，App F 补控制。现有收益限文内先验、预算和初始样本，不能推广至所有黑盒调参或低维。仅报告，保原文所测条件和反例。

### [成对选子步骤补准确率与输入成本的反侧](https://arxiv.org/html/2402.06918v2)

[原榜 Replacement #473](https://web.archive.org/web/20240627014136id_/https://arxiv.org/list/cs/new#item473)，精确 `2402.06918v2`，对读 [前版 2402.06918v1](https://arxiv.org/html/2402.06918v1)。v1 已有成对比较主法、AQuA/Game24/Sudoku及基本 token 成本。v2 App.C.1–C.3/Tables4–9 新增固定 GoT 排序设置的比较与独立 AQuA 搜索配额控制。Table5 的成对选择在 32/64 元素准确率略升、completion token 略降，但 prompt token 增加。Table9 分开每轮候选生成量与保留数，生成预算给定时保留更多未必换来相应准确率。仅报告，所测任务及解题提示限该工作点，准确率和两类 token 开销不合并成通用净收益。

### [Ouroboros 在真实随机采样设置增加独立对照](https://arxiv.org/html/2402.13720v2)

[原榜 Replacement #480](https://web.archive.org/web/20240627014136id_/https://arxiv.org/list/cs/new#item480)，精确 `2402.13720v2`。对读 [前版 2402.13720v1](https://arxiv.org/html/2402.13720v1)。v1 §§3.3–4 的候选扩展、上下文复用和贪心已有，并将随机采样留未来。v2 §§3.1–3.4/4.2/Table3/App Table8 实测 Llama-2-chat 70B/7B、温度0.5/1.0、top-p0.8，接受提议与实际目标概率分工。报告有限速度/任务误差，不从有限采样实验推出跨核 exact 等价。仅报告，保原文所测条件和反例。

### [九进制留方检验补字符表示与模型条件](https://arxiv.org/html/2402.17709v2)

[原榜 Replacement #482](https://web.archive.org/web/20240627014136id_/https://arxiv.org/list/cs/new#item482)，精确 `2402.17709v2`，对读 [前版 2402.17709v1](https://arxiv.org/html/2402.17709v1)。v1 已有 GPT-2/Llama 的留方检验及另组 GPT-3.5 的直接作答、草稿和显式规则。v2 App.E.2–E.3/Figs.22–23/Table4 新增把九进制数字改为字母后的 Llama 实验，以及 GPT-3.5 Turbo 的九进制留方与随机分布对照。前者的表示替换与分词差异混杂；后者两种切分的训练比例是 81.5% 与 70%，且作者在测试端只抽样。仅报告，局部失败支持训练分布空洞的诊断，不能证实内部使用何种算法。

### [GPICL 的 Maze World 新增多步模型误差对照](https://arxiv.org/html/2405.17234v5)

[原榜 Replacement #531](https://web.archive.org/web/20240627014136id_/https://arxiv.org/list/cs/new#item531)，精确 `2405.17234v5`。对读 [前版 2405.17234v4](https://arxiv.org/html/2405.17234v4)。v4 已有单步世界建模及固定动作的十步定性轨迹。v5 Figure9 按历史长短及部分/完整上下文配置量化九步自回归预测，25×25及更大 maze 超过5步时未超平均猜测。限定良性模拟、历史和预测长度；不能只从即时行为提升推环境模型可靠。仅报告，保原文所测条件和反例。

### [SpeechX 补训练初始化及音素/BPE 的对照](https://arxiv.org/html/2308.06873v2)

[原榜 Replacement #605](https://web.archive.org/web/20240627014136id_/https://arxiv.org/list/cs/new#item605)，精确 `2308.06873v2`。对读 [前版 2308.06873v1](https://arxiv.org/html/2308.06873v1)。v1 已有多任务 codec 建模。v2 Tables IV、VI 新增不同初始化/训练预算、单任务专家与文字单位对照。通过 codec 的 clean/noisy 回归已经见 v1 Table V，需要旧证据处置，不作为当日增量；仅正常语音的可懂度和分层误差。仅报告，保原文所测条件和反例。

### [CritiqueLLM 补跨路径评价数据的校验合同](https://arxiv.org/html/2311.18702v2)

[原榜 Replacement #442](https://web.archive.org/web/20240627014136id_/https://arxiv.org/list/cs/new#item442)，精确 `2311.18702v2`。对读 [前版 2311.18702v1](https://arxiv.org/html/2311.18702v1)。v1 已有带/不带参照的两轮评语和人评。v2 §3.2.1–3.2.3/Fig1 将单答有参照到双答/无参照的转换独立，新增多路径的一致性过滤和数据控制。作者生成批注及交叉门槛非独立真值，仍要保人评样本和额外 GPT-4 标注成本。仅报告，保原文所测条件和反例。

### [Gemma 2 的局部／全局层与 Softcap 构成不同运行路径](https://web.archive.org/web/20240627142100id_/https://storage.googleapis.com/deepmind-media/gemma/gemma-2-report.pdf)

SRC-GOOGLE-AI。06-27T14:21Z 原报告与15:04Z同489,596 B；§§2–5/Tables1、6、7、10。每隔一层取4096局部窗，其他层保8192全局，9B/27B 每 KV 头对应两个 Q heads，attention/输出 logits 的 tanh 上限为50/30。原某些 FlashAttention 运行时不支持同时保持 attention softcap，作者全报告评测仍使用完整 softcap；局部窗口缩小的困惑度检验不等任意质量/吞吐。9B 与未实际发行的 2.6B 在报告中用教师分布，27B 从头训，保存的是词表教师子集。公开 Git PR #66 在02:52Z见静态配置，原公告15:05Z可见9B/27B；两具名 HF 历史401仍隔离，当前晚版 PDF 和后到2B工件不回填。

### [Gemini 1.5 API 的容量开放与客户端工具结果类型](https://web.archive.org/web/20240627135644id_/https://developers.googleblog.com/en/new-features-for-the-gemini-api-and-google-ai-studio/)

SRC-GOOGLE-AI。13:56:44Z 同期原文把 1.5 Pro 2M 从 I/O 候补开放到开发者；并声明 Pro/Flash 同日新 opt-in capability。Python v0.7.1 对照 v0.7.0 及 #396 首公开、合入和 wheel 时钟，新增专门请求字段、返回的结果/运行状态及已发出内容各自类型。只采可见调用和良性封闭评价接口；作者所述隔离以及长文容量不能证明本地执行、权限、2M 一律可靠。Vertex 06-17 的输入上限和本日 context cache 另按对应渠道，不将容量当新模型。

### [OpenAI Python 1.35.5 兼容不同 Python 的迁移 CLI](https://github.com/openai/openai-python/releases/tag/v1.35.5)

SRC-OPENAI。06-26T18:05:01Z 正式 GitHub release，18:05:49.704173Z wheel，均属北京时间 06-27；精确 diff be7a06b 仅在 Python 3.12 及以上显式传入 data filter，较旧 Python 调用该运行时原有默认路径。两个分路的文件处理行为需按实际运行时分别验收。只采静态 CLI 包，未运行迁移或访问外部服务。当天1.35.6的相邻 diff 仅 README 和版本。

### [Anthropic Python 0.30.0 支持显式注入 Vertex 凭证对象](https://github.com/anthropics/anthropic-sdk-python/releases/tag/v0.30.0)

SRC-ANTHROPIC。#542 原 public PR 06-17T20:38:37Z，本日 main 合入 06-26T18:10:04Z、发行18:14:21Z与18:15:02.947151Z首 wheel。对读 sync/async 两条路径，新选项保显式 access token 优先和既有环境凭证回退，credential token 未解析仍失败。只采发布 SDK 的依赖注入、失败和服务所有权，未新证身份或 token 清理安全。

### [Qianfan 模型族和模型版本的请求字段改名](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2024%E5%B9%B46%E6%9C%88)

SRC-BAIDU-ERNIE。中文六月变更表 June27 四个模型服务调用将旧 modelId 的模型族含义转入 modelSetId、旧 modelVersionId 的版本含义转入新 modelId。批量创建新增版本参数并改 endpoint 说明，批量列表和详情新增版本响应。旧名复用且值域改变，需要按确切服务接口验证迁移；当日无 Python 新 wheel，不推断已同时更改所有 SDK 或每个请求都通过。

### [RAFT Cookbook 以同一套检索数量和拒答分母补普通 RAG 对照](https://github.com/meta-llama/llama-cookbook/commit/a65e56c67c2a39bf193308048d0be4e1ae9a17a7)

SRC-META-AI。旧 RAFT 训练机制已在 [原稿](https://arxiv.org/html/2403.10131v1)。本日实际 public Push 39645948882 06-26T17:06:22Z 为官方 raft 分支，不是 main 合入。新增 README、评价数据/脚本及结果：作者上游按 top-k 3/5/7 对照，≤5 未超同模型族70B，top-k 7 才有一个点的 author-judge 对比 76.06 对74.65，且拒答过滤改评分分母。集合含训练 JSON 子集和 FAQ，自家同族裁判，不认独立泛化或自动部署。

### [EAGLE-2 发布带具体草稿预算与运行入口的代码差分](https://github.com/SafeAILab/EAGLE/commit/bfeb532e689a3db4e1a9081c7c83219c9385e84a)

表外 EAGLE。前一报告已收 [2406.16858v1](https://arxiv.org/html/2406.16858v1) 的动态树。公开 Push 39667401490 06-27T09:13:25Z 到主分支，含祖先 bfeb532 15 文件精确差：应用与评测入口显式区分草稿全树 token 预算、深度/候选参数、重用的旧树形状和验证状态。按测试入口、候选提案和目标提交区分，代码并未本地运行。末 SHA filter 仅见公开 id 和对象历史，补丁403隔离。

## 5. 缺口与下一步

以下是**本窗终态保留项**。这些缺口不用于正面证据、Books 或无遗漏断言。取得对应原件、恢复权限或发现可核的新证据后按身份和窗口定点重开。

- OpenAI、Anthropic、Google、Meta、DeepSeek、Moonshot、智谱、百度和 MiniMax 按 §2 所列范围检查；同期完整研究目录有缺口。Seed 实见 type1 47/52、type2 2/31，缺项需要可定位的同期列表和原件。15 个固定 Git 查询均有 HTTP200 响应，其中只有 Meta Cookbook 非空；当时其它分支或归档不可由主线空查询代替。
- 混元整个来源、已经明确停止的同一 Google/OpenReview 入口保持停止。Gemma 9B/27B 两个 HF 仓库历史 401 以端点为范围；当窗结论来自已取得的独立官方报告、公告和公开 Git 证据。恢复权限或提供相应获准的历史记录后才再核未获 HF 材料。
- EAGLE-2 主线公共事件与脚本的 bfeb532 祖先可证，末端 2ec9512 filter 补丁为 403。仅把这个差额留在终态保留项，已核的 15 文件及哪些时间可以算进来见旁证。

窗外交接。OpenAI 1.35.7、Meta #577 公共 PR、GLM-4 OpenVINO 具名提交和 Vertex Gemma2/Hex-LLM 工件均不计本日；实际发布时间和角色按相邻单日复验。

## 6. 复核

复核者：/root/week_acceptance（非本日报作者）
结论：通过

- 独立复算北京时间窗的三个原榜回放、左右对照及 DataCite 注册。Thursday 三栏 345 New、41 Cross、249 Replacement，共 635 个唯一身份；386 个 New/Cross 进入同窗注册结果。逐项核对 §3 与 §4 的 85 对（63 New、4 Cross、11 Replacement、7 机构或工程）、精确版本、证据限定和 Books 决定。复读 11 个入选修订的前后稿，核清 17 个重要修订或后到证据的家族角色及不重复计分。
- 实核 14 个固定来源和 EAGLE 表外单源的入口、返回及停止点。重算 RAFT、Gemma 与 EAGLE 三个公开事件；对读 Gemma 的两份同字节早报告、同期公告、SDK 与千帆接口。当前固定历史目录缺口、Seed 分页不齐、具名鉴权／访问停止及窗外事件沿 §5 隔离。
- 排除复核覆盖旁证所列 23 个具名版本比较，另按主题应用、不可迁移/非新机制与安全停止分层核 18 个身份。代表包括 R590 已有工程实证、R413 的 GAN 条件评估、N7 译题误差的单向选择、N267 函数解释的范围、C381 暂缓领域及 N174／N287／N331／R443／R566 的身份排除。没有无差别重读原榜其余未选件或已经停止的正文。
- 本次复核促成 N93、N162、N180、N328 和 R449、R456、R473、R482 由原作者按原件回补，并实核写回。另以两份同日作者项目回放核 Grendel 和 MathOdyssey 的日期角色，校正 ViT-1.58b 内存口径及 OpenAI CLI 的实际版本分路。机制、单项成本和端到端效果均按各自证据范围判定。
- /root 已核首批准入，并对 Ch45 N20（INFER-KV-CACHE、SF-2024-ARXIV-2406-17808）独立 PRE 与实际 POST。写前 ee1390d049a9 至当次实盘 1b493f7b7e35，索引 bc8b61d6cc2a 保持。复核时确认该段仍在 PackCache 和语音段之间，§3.1/Fig4 所证固定接收、同级边缘 EMA 及顺序重排均在实际正文。1 项整合，84 项仅报告。
- V3、候选与证据逐项配对、Markdown 相对链接和空白检查均通过。本窗的普通项已处理完毕，保留项按 §5 具体证据恢复条件重开。
