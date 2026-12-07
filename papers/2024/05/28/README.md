# Daily Research — 2024-05-28

**规范：** V3
**窗口：** 2024-05-27 ～ 2024-05-27
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T08:04:16+08:00

## 1. 结论

- 在固定激活大小和重复间隔下，单个流水线 stage 的前向到最后消费的时间给出在途份数上界。缩短这段驻留可省峰值，V-Min 在部分时长配置下会让空档每周期重复。Ch38 已补单模型一段，保留虚拟 stage、真实通信缓冲与版本约束。
- 稀疏训练、层量化和扩散采样的比较分别把 GPU 时间、误差代理与缓存驻留纳入验收。固定理论 FLOPs、平均位宽或采样步数只能限定一个轴，还须按实际任务比较质量和账单。DeepSeek-V2 和 CogVLM2 对应当日公开的局部兼容修订。
- 同期原榜 844 个唯一身份。共保留 78 个家族，46 项深入、32 项标准，17 项重要修订按实际差额审阅，其中 2 项是工程版本。1 项整合 Books，77 项仅报告。整日待非作者独立复核。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/)、[官方 RSS](https://openai.com/news/rss.xml)、[API 历史](https://developers.openai.com/api/docs/changelog)、[SDK 工件](https://pypi.org/pypi/openai/json)及 [Research 回放](https://web.archive.org/web/20240527194322id_/https://openai.com/research/)。 | 受阻 | 近邻回放已跨窗；官方 SDK 此窗无首制品。05-28T03:00Z 的安全委员会为后窗制度文。没有本日完整历史技术目录。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)、[News](https://www.anthropic.com/news)、[平台历史](https://platform.claude.com/docs/en/release-notes/overview)、[SDK](https://pypi.org/pypi/anthropic/json)、[最近 News 原件](https://web.archive.org/web/20240527170036id_/https://www.anthropic.com/news)。 | 受阻 | 对读 05-21 稀疏字典及 05-23 近邻目录，窗内没有同期 Research 正文目录，News 回放 17:00Z 属下一窗。 |
| SRC-GOOGLE-AI | [DeepMind Publications p4](https://deepmind.google/research/publications/page/4/)／[p5](https://deepmind.google/research/publications/page/5/)、[Blog p9](https://deepmind.google/blog/page/9/)、[Research 2024](https://research.google/pubs/?category=2024)、[五月博客](https://research.google/blog/2024/05/)、[Gemini 日志](https://ai.google.dev/gemini-api/docs/changelog)和 [Vertex 日志](https://cloud.google.com/vertex-ai/generative-ai/docs/release-notes)。 | 受阻 | 已核可见历史日志和日期近邻；原 publications 域 CDX 05-26–28 未回同期目录。具体停止的论文入口未访问。 |
| SRC-META-AI | [FAIR](https://ai.meta.com/research/)、[同期博客 05-27T15:03:26Z](https://web.archive.org/web/20240527150326id_/https://ai.meta.com/blog/)、[工程月档](https://engineering.fb.com/2024/05/)及 Llama3／Cookbook 默认仓日期切片。 | 受阻 | 原博客的可见卡片没有目标日技术稿；两个主仓 UTC 截窗为空。FAIR 同日目录缺失，工程日 URL 返回 404，仅不作排除全站依据。 |
| SRC-QWEN | [历史博客 p7](https://qwenlm.github.io/page/7/)（相邻 05-11 及 06-06/07）和 [Qwen #1265](https://github.com/QwenLM/Qwen/pull/1265)。 | 已检查 | #1265 在 05:32:00Z 公开、05:42:12Z 合并，仅更换 CLI 清历史完整拼法，简写与实际清理路径原有。Qwen1.5 截窗无条目；不以此覆盖所有旧支。 |
| SRC-DEEPSEEK | [API 更新](https://api-docs.deepseek.com/updates/)、[V2 HF #6](https://huggingface.co/deepseek-ai/DeepSeek-V2/discussions/6)、[HF 历史](https://huggingface.co/deepseek-ai/DeepSeek-V2/commits/main)和 [V2 GitHub 主线](https://github.com/deepseek-ai/DeepSeek-V2/commits/main/)。 | 已检查 | HF 本窗训练 dtype 纠错入选；GitHub be220c20 仅文档空行。arXiv 的 Lite 修订等于已早发布的 PDF 差额，不再列。 |
| SRC-MOONSHOT | [Kimi 历史日志](https://platform.kimi.com/blog/posts/changelog)、[官方组织](https://github.com/MoonshotAI)、Cookbook 05-26–28 日期切片；[旧官网最近回放](https://web.archive.org/web/20240528194451id_/https://www.moonshot.cn/)。 | 受阻 | Cookbook 无当窗提交，旧官网只回后窗入口壳，不能承载目标日技术目录。 |
| SRC-TENCENT-HUNYUAN | 按用户要求保持整源及已识别同身份停止。 | 受阻 | 用户恢复相应范围或提供允许处理的确切原件后定点重开。 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)、[News p4](https://www.zhipuai.cn/zh/news?page=4)、[当前历史日志](https://docs.z.ai/release-notes/new-released)、GLM/Cog 三仓时界及 [CogVLM2 #49](https://github.com/zai-org/CogVLM2/pull/49)。 | 受阻 | 主支公开事件确认微调评估、推理量化两工件。已证父对象在主线，但较早首次公推仍未定时；机构 Research 同日全目录缺失。 |
| SRC-BYTEDANCE-SEED | [Research](https://seed.bytedance.com/en/research)、[Papers](https://seed.bytedance.com/en/public_papers)、2024 年 API type 1/2 的 token 0/20/40 及 [火山 2024 发行](https://docs.volcengine.com/docs/ark/model-release-announcement-2024?lang=zh)。 | 受阻 | 论文末页实际 47/52、博客 2/31；返回后续 token 已见无续。仅限实际切片。 |
| SRC-BAIDU-ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/)、[千帆五月历史](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2024年5月)、[ERNIE 仓](https://github.com/PaddlePaddle/ERNIE/releases)与 [SDK](https://pypi.org/pypi/erniebot/json)。 | 受阻 | 同日 SDK 首工件及主线切片无命中；窗前 API 产品变更按其日期。技术博客无本日完整原始入口。 |
| SRC-XIAOMI-MIMO | [项目官网](https://mimo.xiaomi.com/)和[首篇稿](https://arxiv.org/abs/2505.07608v1)。 | 不适用 | 该项目于 2025 年公开。 |
| SRC-MINIMAX | [英文 Blog](https://www.minimax.io/blog)、[中文 Blog](https://www.minimaxi.com/blog)、[Agent 技术页](https://agent.minimax.io/docs/techblog)、[官方组织](https://github.com/MiniMax-AI)与双语 News API p8–10。 | 受阻 | 各页 6/5/0，p9 无余页。英／中可见边界最早 2025-02-10／2024-10-23，旧域同期 CDX 无其中日记录。 |
| SRC-ARXIV | [Monday 首可读原榜](https://web.archive.org/web/20240527014740id_/https://arxiv.org/list/cs/new)、[15:01Z 原榜](https://web.archive.org/web/20240527150142id_/https://arxiv.org/list/cs/new)及同期前、后控。 | 已检查 | 原榜 New 448、Cross 77、Replacement 319，共 844 唯一身份，DataCite 897/OAI 407 另记；题摘筛后的精确版本处置见附录。 |
| 表外：[GHArchive](https://www.gharchive.org/) | 05-27 UTC 06–08Z 实读，限核 CogVLM2 精确公共事件。 | 已检查 | 公开主线先到 3279fdb… 后到 2d1c05f…，其中 #49 PR 和多个中间工件同日分开。 |

[实际来源及工件回执](../_sources/daily-20240528/SOURCE_EVIDENCE.md) · [版本、原榜和抽检记录](../_sources/daily-20240528/PAPER_NOTES.md)

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [DeepSeek-V2 修正训练专家汇总 dtype](https://huggingface.co/deepseek-ai/DeepSeek-V2/discussions/6) | 2024-05-27 | 训练分支在专家加权和之后恢复预期输入 dtype，保推断分支独立。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [CogVLM2 的微调评估与量化入口修订](https://github.com/zai-org/CogVLM2/pull/49#event-12942200029) | 2024-05-27 | 同模型分开训练评估 loss／generate 和部署入口的位宽选择，记录每条路径新合同。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [ViT 区分分组与上下文化的匹配模态](https://arxiv.org/html/2405.14880v1) | 2024-05-27 | 用 Q/K 内积矩阵的奇异分解检查同向语义分组和异质上下文读取。 2+2+2=6 | 深入完成 | 仅报告 |
| [BiMix 将数据混合比例与训练量联合拟合](https://arxiv.org/html/2405.14908v1) | 2024-05-27 | 区分数据比例和训练量，对低成本拟合转移到较大模型的条件做实测。 2+2+2=6 | 标准完成 | 仅报告 |
| [SliM-LLM 将分组精度和组内校准分开](https://arxiv.org/html/2405.14917v1) | 2024-05-27 | 按 salience 分配组位宽，再用不同组内误差权重校准。 2+2+2=6 | 标准完成 | 仅报告 |
| [Mallows-DPO 分别处理偏好方向和离散度](https://arxiv.org/html/2405.14953v1) | 2024-05-27 | 在 DPO 中显式建模偏好集中程度，区分已知偏好和从代理估计。 2+2+2=6 | 标准完成 | 仅报告 |
| [在线 VLM 适配需强基线和分布切片](https://arxiv.org/html/2405.14977v1) | 2024-05-27 | 比较 prompt、视觉／文本集成和更新模型参数的真实增量。 2+2+2=6 | 深入完成 | 仅报告 |
| [Butterfly 稀疏乘法按内存流量验 kernel](https://arxiv.org/html/2405.15013v1) | 2024-05-27 | 定位蝶形稀疏单因子乘法的重排／访存，并分别看完整模型验证。 2+2+2=6 | 深入完成 | 仅报告 |
| [AdjointDEIS 将扩散采样梯度改成反向求解](https://arxiv.org/html/2405.15020v1) | 2024-05-27 | 分别推导反向 ODE／SDE 与数值离散，算清储存路径和重构误差。 2+2+2=6 | 深入完成 | 仅报告 |
| [OAC 用输出敏感性校准层权重误差](https://arxiv.org/html/2405.15025v1) | 2024-05-27 | 以近似输出 Hessian 修正层内量化的校准目标。 2+2+2=6 | 标准完成 | 仅报告 |
| [CEEBERT 跨域出口的奖励是代理](https://arxiv.org/html/2405.15039v1) | 2024-05-27 | 在无目标标签推断时按候选出口在线平衡深度开销和输出代理。 2+2+2=6 | 标准完成 | 仅报告 |
| [同激活计算的稀疏模型需要另计墙钟](https://arxiv.org/html/2405.15052v1) | 2024-05-27 | 在相近实际训练时间对照 Dense/MoE，保通信和分片成本。 3+2+2=7 | 深入完成 | 仅报告 |
| [MuDreamer 让任务潜状态绕过像素重建](https://arxiv.org/html/2405.15083v1) | 2024-05-27 | 使用控制相关辅助监督与 latent world model，分开任务效果及视觉重构目标。 2+2+2=6 | 标准完成 | 仅报告 |
| [推理最终改对与中间步骤忠实可分离](https://arxiv.org/html/2405.15092v1) | 2024-05-27 | 受控改动中间解释后，比真实纠正和忽略解释的输出。 2+2+2=6 | 深入完成 | 仅报告 |
| [RAEE 用邻例索引选择早退深度](https://arxiv.org/html/2405.15198v1) | 2024-05-27 | 将历史参考的出口条件转成检索信号，明确查询开销和预测后果。 2+2+2=6 | 深入完成 | 仅报告 |
| [LUD 的词汇跨度接收依赖词组预测](https://arxiv.org/html/2405.15208v1) | 2024-05-27 | 将词组内的多个位置并行预测与自适应接收、重复处理分开。 2+2+2=6 | 标准完成 | 仅报告 |
| [iVideoGPT 压缩后续观察并保动作接口](https://arxiv.org/html/2405.15223v1) | 2024-05-27 | 按上下文压缩观察，动作和奖励保独立条件及读出。 2+2+2=6 | 深入完成 | 仅报告 |
| [DEEM 分开扩散特征的视觉读出与生成](https://arxiv.org/html/2405.15232v1) | 2024-05-27 | 用扩散视觉特征与对齐路径评估感知，而不从生成质量推识别。 2+2+2=6 | 标准完成 | 仅报告 |
| [扩深预训练需计入生长前后完整计算](https://arxiv.org/html/2405.15319v1) | 2024-05-27 | 同模型族比较生长算子和固定训练，保生长时点和训练预算。 3+2+2=7 | 深入完成 | 仅报告 |
| [流水线重复周期给出激活驻留上界](https://arxiv.org/html/2405.15362v1) | 2024-05-27 | 从单微批 F/B/W 的阶段寿命推设备峰值上界，单独核周期重复气泡。 3+3+2=8 | 深入完成 | 整合 · `TRAIN-PIPELINE-PARALLEL` · [Ch38 交错流水线](../../../../books/part-04-training-system/38-pipeline-parallel.md#interleaving-为什么引入-virtual-stages) |
| [AutoCoder 分开训练样本的测试反馈与外部能力](https://arxiv.org/html/2405.14906v1) | 2024-05-27 | 普通代码生成的数据筛入使用执行检查，区分该检查和未见任务的结果。 2+2+2=6 | 标准完成 | 仅报告 |
| [扩散蒸馏区分同一轨迹子序列与多次重训](https://arxiv.org/html/2405.14961v1) | 2024-05-27 | 在一次蒸馏内学习选定采样路径，保子序列与速度质量的约束。 2+2+2=6 | 标准完成 | 仅报告 |
| [RE-Adapt 将领域适配和指令能力回接分开](https://arxiv.org/html/2405.15007v1) | 2024-05-27 | 从同源 base/instruct 构造偏移，再比较领域微调后回接效果。 2+2+2=6 | 标准完成 | 仅报告 |
| [空间推理将可接受答案集合和解题难度分开](https://arxiv.org/html/2405.15064v1) | 2024-05-27 | 用同源场景定义多种合理的空间描述，避免以单标签评绝对正确。 2+2+2=6 | 标准完成 | 仅报告 |
| [合成组合和比较任务的泛化阶段不同](https://arxiv.org/html/2405.15071v1) | 2024-05-27 | 对照内部参数表征与检索型外显记忆，分开分布内跃迁和系统泛化。 3+2+2=7 | 深入完成 | 仅报告 |
| [查询路由保成本边界与预测误差](https://arxiv.org/html/2405.15130v1) | 2024-05-27 | 对每请求的估计成功率和价格联合求前沿，并检查错误预测如何转移。 2+2+2=6 | 标准完成 | 仅报告 |
| [iREPO 区分选择标签与隐式成对报酬](https://arxiv.org/html/2405.15230v1) | 2024-05-27 | 拟合经验偏好差和软标签，将标注噪声与下游评测独立报告。 2+2+2=6 | 标准完成 | 仅报告 |
| [多步推理的匹配路径须逐任务验证](https://arxiv.org/html/2405.15302v1) | 2024-05-27 | 在受控合成关系中区分注意力匹配是否带来多步答案与猜测上界。 2+2+2=6 | 标准完成 | 仅报告 |
| [Spectraformer 独立选择随机特征的矩阵和映射](https://arxiv.org/html/2405.15310v1) | 2024-05-27 | 在核近似中拆可替换的权重结构与特征分量，联合比较时间和误差。 2+2+2=6 | 标准完成 | 仅报告 |
| [LC-Boost 需检查证据跨度后选择短上下文](https://arxiv.org/html/2405.15318v1) | 2024-05-27 | 用任务依赖的上下文摄取对照固定长或短输入，保漏证据情况。 2+2+2=6 | 深入完成 | 仅报告 |
| [文本条件可在扩散不同阶段贡献不等](https://arxiv.org/html/2405.15330v1) | 2024-05-27 | 分开早期构形和晚期细节条件，检查固定 prompt 控制。 2+2+2=6 | 深入完成 | 仅报告 |
| [BiSup 把局部裁剪与传播误差的补偿分开](https://arxiv.org/html/2405.15346v1) | 2024-05-27 | 按联合校准控制量化误差，拆权重激活裁剪、低秩残差与 prompt 精度。 2+2+2=6 | 标准完成 | 仅报告 |
| [编译可执行与 RISC-V 模拟计时分层](https://arxiv.org/html/2405.15380v1) | 2024-05-27 | 沿 MLIR 工件和 gem5 目标区分测量阶段和未覆盖硬件。 2+2+2=6 | 标准完成 | 仅报告 |
| [程序化世界模型分离生成、状态验证与计划](https://arxiv.org/html/2405.15383v1) | 2024-05-27 | 在良性合成环境对候选程序的轨迹一致性和规划收益分别比较。 2+2+2=6 | 标准完成 | 仅报告 |
| [平滑在线分类的可学性可弱于批学习](https://arxiv.org/html/2405.15424v1) | 2024-05-27 | 构造无界标签反例，并给另一组充分条件限定推广。 2+2+2=6 | 深入完成 | 仅报告 |
| [高维表示的阶段峰值不等于机制定位](https://arxiv.org/html/2405.15471v1) | 2024-05-27 | 并列内在维度、探针与下游转移证据，检查实测层作用。 2+2+2=6 | 深入完成 | 仅报告 |
| [NTKEval 分出同类数学题收益与技能迁移](https://arxiv.org/html/2405.15485v1) | 2024-05-27 | 用更新前的核代理对照改表面或深层结构时的解题反应。 2+2+2=6 | 标准完成 | 仅报告 |
| [LD3 优化少步轨迹的离散点](https://arxiv.org/html/2405.15506v1) | 2024-05-27 | 固定扩散 ODE 与求解器，从教师路径学习时间网格，计离线成本。 2+2+2=6 | 深入完成 | 仅报告 |
| [稀疏子矩阵微调有不同的参数与内存账](https://arxiv.org/html/2405.15525v1) | 2024-05-27 | 稀疏更新索引选择与 dense base 前向、优化器状态分开比较。 2+2+2=6 | 标准完成 | 仅报告 |
| [Spry 把前向估计的方差与端侧峰值一起评](https://arxiv.org/html/2405.15551v1) | 2024-05-27 | 按客户端分配可训练层后估计梯度，不能把跳过反传的内存获益当收敛保证。 3+2+2=7 | 深入完成 | 仅报告 |
| [Meteor 的推理文本分支与图文骨干独立评估](https://arxiv.org/html/2405.15574v1) | 2024-05-27 | 辅助 Mamba 压入较长 rationale 的表示，区分生成和理由作用。 2+2+2=6 | 标准完成 | 仅报告 |
| [DuetFaaS 通过配对减小发布基准环境噪声](https://arxiv.org/html/2405.15610v1) | 2024-05-27 | 独立并行地运行前后版本，按配对观测和部署环境评价回归。 2+2+2=6 | 标准完成 | 仅报告 |
| [提示适配器按文本条件分配视觉读出](https://arxiv.org/html/2405.15684v1) | 2024-05-27 | 在通用视觉 token 前后加入语义感知读出，按问题类型检查。 2+2+2=6 | 标准完成 | 仅报告 |
| [近存计算按数据流使用率比较模拟和数字](https://arxiv.org/html/2405.14978v1) | 2024-05-27 | 统一分解 SRAM 宏、ADC 周期和映射用量，在实际架构选择前保仿真约束。 2+2+2=6 | 深入完成 | 仅报告 |
| [计算最优缩放随误差主导项切换](https://arxiv.org/html/2405.15074v1) | 2024-05-27 | 在幂律随机特征和 SGD 条件下，分开表示、容量与优化噪声的缩放相区。 2+2+2=6 | 深入完成 | 仅报告 |
| [共形分类将动态群组选择和校准分责](https://arxiv.org/html/2405.15106v1) | 2024-05-27 | 在先选属性群后估集合覆盖，分开群组覆盖和平均集合大小。 2+2+2=6 | 标准完成 | 仅报告 |
| [黑盒稳定性验证受数据与查询预算限制](https://arxiv.org/html/2405.15107v1) | 2024-05-27 | 区分待证的训练样本扰动稳定性和可用查询规模，并说明证伪范围。 2+2+2=6 | 深入完成 | 仅报告 |
| [分辨合成与真实数据不能跨域直接比较](https://arxiv.org/html/2405.15337v1) | 2024-05-27 | 从判别误差估 TV 距离界，保分类器和分布条件。 2+2+2=6 | 标准完成 | 仅报告 |
| [重新划验证拆分改变 HPO 优化噪声](https://arxiv.org/html/2405.15393v1) | 2024-05-27 | 区分每轮重采样和固定 holdout/CV 的预算及最终测试。 2+2+2=6 | 标准完成 | 仅报告 |
| [MambaVC 比较状态扫描的压缩质量与成本](https://arxiv.org/html/2405.15413v1) | 2024-05-27 | 将视觉选择性扫描用于编码／解码，区分码率、失真与结构开销。 2+2+2=6 | 标准完成 | 仅报告 |
| [重复样本改变 SGD 发现多索引方向的条件](https://arxiv.org/html/2405.15459v1) | 2024-05-27 | 分开统计信息指数和重复样本后的训练动态，保硬反例。 2+2+2=6 | 深入完成 | 仅报告 |
| [Freya PAGE 按异步 worker 时间核优化复杂度](https://arxiv.org/html/2405.15545v1) | 2024-05-27 | 区分梯度 oracle 次数与异构计算时间，保适用规模条件。 2+2+2=6 | 深入完成 | 仅报告 |
| [非线性加噪保留分布结构时更改 score 监督](https://arxiv.org/html/2405.15625v1) | 2024-05-27 | 区分混合前向过程及准确估计 score 所需的额外方差控制。 2+2+2=6 | 标准完成 | 仅报告 |
| [线性逆问题可把观测依赖移出 score 训练](https://arxiv.org/html/2405.15643v1) | 2024-05-27 | 在固定观测算子及噪声下从任务相关 score 变换得到条件 score。 2+2+2=6 | 标准完成 | 仅报告 |
| [多头 Transformer 的不同趋于无穷有不同动力学](https://arxiv.org/html/2405.15712v1) | 2024-05-27 | 分开每头维度、头数和深度的极限以及实际有限网络。 2+2+2=6 | 深入完成 | 仅报告 |
| [Score 模型把逼近误差和经验误差分开传播](https://arxiv.org/html/2405.15754v1) | 2024-05-27 | 限定 Wasserstein/IPM 保证所用的正则与测试族，区别 ESM 和 DSM。 2+2+2=6 | 深入完成 | 仅报告 |
| [ASVD 新增长上下文低秩缓存切片](https://arxiv.org/html/2312.05821v2) | 2024-05-27 | 新增权重投影中间表示的 KV 存储及压缩率对比，保早期权重量化处理。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [注意力重用补跨模型同类时延对照](https://arxiv.org/html/2401.01008v2) | 2024-05-27 | 保旧 PHAST 策略；新增 SDXL/PartiPrompts 对比及按不同参考信号拆读。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [Transformer 表达机制补实验验证](https://arxiv.org/html/2402.00522v4) | 2024-05-27 | 保持原任务形式理论，增加层、头、FFN 和位置机制的有限工作点。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [InternLM-Math 给 Plus 后续模型补数学任务对照](https://arxiv.org/html/2402.06332v2) | 2024-05-27 | 仅记新版附录新增的正式证明、非形式解题和模型谱系差额。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [VerMCTS 增固定生成 token 的程序验证切片](https://arxiv.org/html/2402.08147v2) | 2024-05-27 | 保旧局部程序 verifier 和树搜索，补按采样 token 预算比较得到正确程序。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [无提示 CoT 补候选排序和难度反例](https://arxiv.org/pdf/2402.10200v2) | 2024-05-27 | 保旧 top-k 探索与置信排序，只记同候选数的替代排序、无提示采样及难度切片。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [多目标奖励条件补已有算法的独立基线](https://arxiv.org/html/2402.10207v4) | 2024-05-27 | 保持原奖励条件化与两阶段训练，仅加 MODPO 同目标指标的对照。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [DS-Agent 区分开发轨迹和冻结部署的失败来源](https://arxiv.org/html/2402.17453v4) | 2024-05-27 | 保旧 case-based 方式，记录两种阶段的真实失败分层。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [SparseLLM 补非线性门控与另一模型族](https://arxiv.org/html/2402.17946v3) | 2024-05-27 | 保旧全局剪枝，增加 Llama-2 门控路径的优化及独立压力测量。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [InfoRE 补抽取与裁剪分职责的消融](https://arxiv.org/html/2404.13985v2) | 2024-05-27 | 维持旧的关系重组架构，新加入去除抽取／裁剪与简单相似裁剪对比。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [Phi-3 补早已发布视觉型号的训练和报告对照](https://arxiv.org/html/2404.14219v3) | 2024-05-27 | 只吸收评测协议、视觉状态与已知薄弱项，不重记 Build 发布。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [Soft Preference Optimization 补过训反例与基线](https://arxiv.org/html/2405.00747v2) | 2024-05-27 | 补同任务固定评审下不同目标的峰后行为和损失对照。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [MeteoRA 补多 LoRA 前向实现的真实取舍](https://arxiv.org/html/2405.13053v2) | 2024-05-27 | 保原 token 路由，新增逐适配器循环与批矩阵前向的运行时间及驻留。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [LAA-Net 补深伪检测分布的防护测量](https://arxiv.org/html/2401.13856v2) | 2024-05-27 | 分开域内和跨数据的误报／漏报指标，增加公开基准的变化维度。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [VoT 补较小模型和不适合空间显化的反例](https://arxiv.org/html/2404.03622v2) | 2024-05-27 | 保原状态轨迹表示，新列更小模型与不同任务的正负迁移。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [DETAIL: Task DEmonsTration Attribution for Interpretable In-context Learning](https://arxiv.org/html/2405.14899v1) | 2024-05-27 | 对示例内部核回归的影响估计和实际删例干预分别验。2+2+2=6 | 标准完成 | 仅报告 |
| [Direct Preference Optimization With Unobserved Preference Heterogeneity](https://arxiv.org/html/2405.15065v1) | 2024-05-27 | EM 估计潜在人群的偏好策略，集成另优化最坏群体后悔。3+2+2=7 | 深入完成 | 仅报告 |
| [VB-LoRA: Extreme Parameter Efficient Fine-Tuning with Vector Banks](https://arxiv.org/html/2405.15179v1) | 2024-05-27 | 向量库复用子向量，跨层混合和合并后执行分账。3+2+2=7 | 深入完成 | 仅报告 |
| [MicroAdam: Accurate Adaptive Optimization with Low Space Overhead and Provable Convergence](https://arxiv.org/html/2405.15593v1) | 2024-05-27 | 压缩短梯度历史重建 Adam 型矩，并通过量化残差反馈补偿。3+2+2=7 | 深入完成 | 仅报告 |
| [MLPs Learn In-Context](https://arxiv.org/html/2405.15618v1) | 2024-05-27 | 同分布训练的无注意力 MLP 在玩具输入可获得 in-context 表现。3+2+2=7 | 深入完成 | 仅报告 |
| [Understanding the differences in Foundation Models: Attention, State Space Models, and Recurrent Neural Networks](https://arxiv.org/html/2405.15731v1) | 2024-05-27 | 用动态系统框架区分注意力的精确状态与有限近似。2+2+2=6 | 深入完成 | 仅报告 |
| [Filtered Corpus Training (FiCT) Shows that Language Models can Generalize from Indirect Evidence](https://arxiv.org/html/2405.15750v1) | 2024-05-27 | 过滤直接构式后检验剩余语料的间接泛化证据。2+2+2=6 | 标准完成 | 仅报告 |

## 4. 证据与知识整合

### [DeepSeek-V2 修正训练专家汇总 dtype](https://huggingface.co/deepseek-ai/DeepSeek-V2/discussions/6)

[官方讨论和 PR](https://huggingface.co/deepseek-ai/DeepSeek-V2/discussions/6)于 05-27T03:43:03Z 有初始讨论，03:58:54Z 转公开 open，主线 10:43:28Z 有 [94cf30… 补丁](https://huggingface.co/deepseek-ai/DeepSeek-V2/commit/94cf30b275b8d3211807dcbf549a1a6cc1acd0f6.diff)，翌秒标 merge。原作者报告 Float/Half 不一致；在 `DeepseekV2MoE.forward` 的 training 分支计算路由专家加权和后，把 `y` 转回 `hidden_states.dtype`，再 reshape 和接辅助 loss，推理路径不变。原仓主支同日 README 空行和已公开 V2 发版不是这一行为的证据；只按精确差分收兼容性纠错，无全步梯度、混合精度数值与性能验收。 仅报告。

### [CogVLM2 的微调评估与量化入口修订](https://github.com/zai-org/CogVLM2/pull/49#event-12942200029)

当时 THUDM 主仓 [06Z 公推](https://data.gharchive.org/2024-05-27-6.json.gz) 38729455873 06:04:09Z 为 [3279 补丁](https://github.com/zai-org/CogVLM2/commit/3279fdb7656ebfd3bea2e12112f374ac197b1779.patch)。微调示例将带 labels 的 forward loss 与不带 labels 的 generate 拆开，padding/gather 后解码，不能把剩余生成切片、有效 token 分母或实验准确率视为已纠正。保存 checkpoint 移入外层训练循环，旧末尾等候与 writer.close 从所示差分移除；实际多进程保存一致性未核。后到 [#49 精确 patch](https://github.com/zai-org/CogVLM2/pull/49.patch) 07:18:48Z 初开、08:06:31Z merge，同日主线最终 2d1c05…。CLI 和 OpenAI 格式示例新增 4/8 bit 参数，Web 示例读取 QUANT。路径名含 int4 是启发式并覆盖请求位宽，未按 checkpoint metadata 消重。CLI 单卡 48GiB 条件是静态拦截；目标设备与量化内核没有在此复跑，16 GB 不当容量保证，降低依赖下界不等运行兼容。与 BJT 05-24 早权重、05-25 夜训练配置为同族，不重复计模型。 仅报告。

### [ViT 区分分组与上下文化的匹配模态](https://arxiv.org/html/2405.14880v1)

[原榜 New #5](https://web.archive.org/web/20240527014740id_/https://arxiv.org/list/cs/new#item5)，精确 `2405.14880v1`。§§3–5 及 §4.2 将左右奇异方向的相近、异质与跨图响应分开，看注意力中的组内聚合和背景条件。跨 token 的语义例依赖受测 ViT、所取层／头及数据；能用模态拆分说明相关结构，不能据此给所有头标因果职能。 仅报告。

### [BiMix 将数据混合比例与训练量联合拟合](https://arxiv.org/html/2405.14908v1)

[原榜 New #15](https://web.archive.org/web/20240527014740id_/https://arxiv.org/list/cs/new#item15)，精确 `2405.14908v1`。§§3.1–3.4、5.1–5.3 同时拟合每个数据域的混合比例和 token 数，再比较不同混合的实际训练结果；低规模 proxy 的排序、最终 loss 和任务分数有各自条件。混合改变有效数据多样性，规模、域、权重或预算变化后须重测残差，不以原曲线选任意语料。 仅报告。

### [SliM-LLM 将分组精度和组内校准分开](https://arxiv.org/html/2405.14917v1)

[原榜 New #17](https://web.archive.org/web/20240527014740id_/https://arxiv.org/list/cs/new#item17)，精确 `2405.14917v1`。§§3.2–3.4、4 按权重 salience 的空间聚集给结构化组分平均位宽，另把局部 salience 用于校准。对照需固定平均位宽、校准数据和模型；权重存储、反量化、位宽混跑、请求吞吐有不同开销，不能从困惑度或量化形状直接推生产提速。 仅报告。

### [Mallows-DPO 分别处理偏好方向和离散度](https://arxiv.org/html/2405.14953v1)

[原榜 New #22](https://web.archive.org/web/20240527014740id_/https://arxiv.org/list/cs/new#item22)，精确 `2405.14953v1`。§§3.1–3.4、4 分开 Mallows 排序模型的扩散参数和二元选中／落选反馈，并讨论离散度估计与损失加权。给定近似分布与其拟合质量是前提，权重和训练目标不直接验证人群多样性；换标注来源或偏好群体需重校。 仅报告。

### [在线 VLM 适配需强基线和分布切片](https://arxiv.org/html/2405.14977v1)

[原榜 New #35](https://web.archive.org/web/20240527014740id_/https://arxiv.org/list/cs/new#item35)，精确 `2405.14977v1`。§§3.4、4 按数据集和 CLIP 变体比较 zero-shot、学习 prompt、图文集成与在线更新。在强未更新基线上部分适配路径没有稳定收益；源模型、分布切片和是否利用测试批影响结论，测到一个域的精度不能证明持续部署无回归。 仅报告。

### [Butterfly 稀疏乘法按内存流量验 kernel](https://arxiv.org/html/2405.15013v1)

[原榜 New #52](https://web.archive.org/web/20240527014740id_/https://arxiv.org/list/cs/new#item52)，精确 `2405.15013v1`。§§2.2、3–6 区分已测形状的数据重写时间与重新组织后的 CUDA kernel。乘单个蝶形因子、完整层调用和模型推理各有工作集和调度费用，不能把针对规则稀疏的工作点推到任意矩阵或端到端服务。 仅报告。

### [AdjointDEIS 将扩散采样梯度改成反向求解](https://arxiv.org/html/2405.15020v1)

[原榜 New #56](https://web.archive.org/web/20240527014740id_/https://arxiv.org/list/cs/new#item56)，精确 `2405.15020v1`。§§3.1–3.3、4.1–4.2、5 根据采样器的经验概率流或扩散 SDE 求伴随梯度，不保存朴素全路径全部中间量。伴随求解、噪声耦合、轨迹近似与具体效用各自需要对照；只有可微输出目标，不能把积分器开销结论迁移到任意训练或编辑。 仅报告。

### [OAC 用输出敏感性校准层权重误差](https://arxiv.org/html/2405.15025v1)

[原榜 New #58](https://web.archive.org/web/20240527014740id_/https://arxiv.org/list/cs/new#item58)，精确 `2405.15025v1`。§§4.1–4.4、5–6 在跨层、跨行独立近似下聚合输出相关 Hessian，再沿量化流程比较下游性能。层误差、全模型输出和实际低位内核分开，代理与校准样本依语言模型／任务变化；不据局部验证给运行时吞吐承诺。 仅报告。

### [CEEBERT 跨域出口的奖励是代理](https://arxiv.org/html/2405.15039v1)

[原榜 New #66](https://web.archive.org/web/20240527014740id_/https://arxiv.org/list/cs/new#item66)，精确 `2405.15039v1`。§§3.1–3.3、4、5.2–5.4 保留在源任务训练的中间分类器，用目标分布上的出口预测构造 bandit 反馈。置信相关信号不能当真正在线标签，阈值、域变化速度、判断额外开销与固定深模型分别检验。 仅报告。

### [同激活计算的稀疏模型需要另计墙钟](https://arxiv.org/html/2405.15052v1)

[原榜 New #69](https://web.archive.org/web/20240527014740id_/https://arxiv.org/list/cs/new#item69)，精确 `2405.15052v1`。§§2.2–2.3、3.1–3.4 按作者的 3D 分片和硬件区分理论 FLOPs、token 人口、GPU 小时及实际速度，比较达到相近时间预算时可选的模型大小与专家布局。固定稀疏 baseline 的结果不能推出所有 MoE 不省，也不能把某种分片优势当相同模型质量。要按专家流量、互联、batch 和完整训练预算重做比较。 仅报告。

### [MuDreamer 让任务潜状态绕过像素重建](https://arxiv.org/html/2405.15083v1)

[原榜 New #87](https://web.archive.org/web/20240527014740id_/https://arxiv.org/list/cs/new#item87)，精确 `2405.15083v1`。§§4.1–4.2、5 在 Dreamer 路线以不重建像素的辅助学习保任务相关预测，良性仿真任务和视觉分心切片评价不同设计。真实环境行为受数据和动作约束，不能以受控样本回报签发迁移、操作或安全。 仅报告。

### [推理最终改对与中间步骤忠实可分离](https://arxiv.org/html/2405.15092v1)

[原榜 New #92](https://web.archive.org/web/20240527014740id_/https://arxiv.org/list/cs/new#item92)，精确 `2405.15092v1`。§§3.3–3.5、4–5 固定模型和题型对受调中间串做人工判别，将最终答对、可见更正和绕过错误的输出分组；注入位置、统计人口及标注规则影响观察。它提供过程代理的反例，不把文字忠实性定为模型的隐状态完整因果解释。 仅报告。

### [RAEE 用邻例索引选择早退深度](https://arxiv.org/html/2405.15198v1)

[原榜 New #150](https://web.archive.org/web/20240527014740id_/https://arxiv.org/list/cs/new#item150)，精确 `2405.15198v1`。§§3.1–3.2、4.2–4.6 固定或控制检索库大小、邻例数、模型及任务，分开构库、检索耗时、出口发展和生成质量。历史例覆盖不足会错误停早，允许在满足质量前提时比延迟，不能视跳层推断与原深度模型等价。 仅报告。

### [LUD 的词汇跨度接收依赖词组预测](https://arxiv.org/html/2405.15208v1)

[原榜 New #156](https://web.archive.org/web/20240527014740id_/https://arxiv.org/list/cs/new#item156)，精确 `2405.15208v1`。§§3.1–3.3、4 在额外训练后预测词汇单元未来 token，按接受条件控制实际提交长度并处理重复。训练产生的标签和当前模型的分布一起决定效果；质量对照不是对任意输入的精确采样证明，不能复用完整目标验证的正确性。 仅报告。

### [iVideoGPT 压缩后续观察并保动作接口](https://arxiv.org/html/2405.15223v1)

[原榜 New #163](https://web.archive.org/web/20240527014740id_/https://arxiv.org/list/cs/new#item163)，精确 `2405.15223v1`。§§3.1–3.3、4 把上下文和后续观测用不同码率表示，再在良性任务里接动作条件和 reward 预测，比较视频预测与交互表现。压缩节省 token，仍要统计重建和 rollout 误差、训练数据和行动边界；模拟轨迹质量不能作为真实控制许可。 仅报告。

### [DEEM 分开扩散特征的视觉读出与生成](https://arxiv.org/html/2405.15232v1)

[原榜 New #169](https://web.archive.org/web/20240527014740id_/https://arxiv.org/list/cs/new#item169)，精确 `2405.15232v1`。§§3.1–3.3、4.2–4.3 比较扩散特征提取、对齐与自回归语言条件。使用的模型、多模态数据、骨干训练和表征读出均影响理解测试；联合生成输出、单个视觉指标与广泛感知能力不能互证。 仅报告。

### [扩深预训练需计入生长前后完整计算](https://arxiv.org/html/2405.15319v1)

[原榜 New #223](https://web.archive.org/web/20240527014740id_/https://arxiv.org/list/cs/new#item223)，精确 `2405.15319v1`。§§3.1–3.2、4.1–4.2 用增长算子把较小模型的层复制到更深模型，比较何时增长及增长倍率，报告全程训练量与 loss。预测的计算缩放和相应工作点实测需要分开，给定数据／结构内最省的时点不能直接迁到另一分布或优化器。 仅报告。

### [流水线重复周期给出激活驻留上界](https://arxiv.org/html/2405.15362v1)

[原榜 New #244](https://web.archive.org/web/20240527014740id_/https://arxiv.org/list/cs/new#item244)，精确 `2405.15362v1`。§§2.1–2.3/Eq.1、3.1–3.2/Fig.5、4.2/Fig.7 与 App.E 将 F 开始到 B/W 最后消费的寿命和重复间隔单列。V 形在同设备配较长和较短寿命的 stage，V-Min 更早释放但在所列时长下会出现每周期泡，V-Half/V-ZB 是不同工作点。上界只针对固定激活尺寸，P2P、算子 workspace、真实异质时延及梯度流水必须另验。 整合 · `TRAIN-PIPELINE-PARALLEL` · [Ch38 交错流水线](../../../../books/part-04-training-system/38-pipeline-parallel.md#interleaving-为什么引入-virtual-stages)。

### [AutoCoder 分开训练样本的测试反馈与外部能力](https://arxiv.org/html/2405.14906v1)

[原榜 New #14](https://web.archive.org/web/20240527014740id_/https://arxiv.org/list/cs/new#item14)，精确 `2405.14906v1`。§§3.1–3.2、4、5.1–5.4 可核正常程序的执行反馈用于筛生成数据，再比较不同模型在普通代码题和数据分析题的结果。用例不足时错误程序仍可能通过，代码生成质量取决于题目与测试覆盖；不采用潜在安全缺陷复现或生成的执行流程。 仅报告。

### [扩散蒸馏区分同一轨迹子序列与多次重训](https://arxiv.org/html/2405.14961v1)

[原榜 New #26](https://web.archive.org/web/20240527014740id_/https://arxiv.org/list/cs/new#item26)，精确 `2405.14961v1`。§§3.2–3.6、4.1–4.4 把既有教师轨迹的子序列纳入学生正向与反向定义，比较不同子序列、质量与插值。所给步数是受测操作点，不能与另一模型的每步计算／蒸馏成本混作一个倍率，也不能推出任意短步都与教师等价。 仅报告。

### [RE-Adapt 将领域适配和指令能力回接分开](https://arxiv.org/html/2405.15007v1)

[原榜 New #48](https://web.archive.org/web/20240527014740id_/https://arxiv.org/list/cs/new#item48)，精确 `2405.15007v1`。§§3、4.1–4.2、5.1–5.5 将逆推的指令适配器与领域微调分离，测试低秩近似和闭卷／带检索条件。必须保持模型祖先、参数接口和两类评价；能重新影响指令表现不等同于参数或安全行为可任意移植。 仅报告。

### [空间推理将可接受答案集合和解题难度分开](https://arxiv.org/html/2405.15064v1)

[原榜 New #76](https://web.archive.org/web/20240527014740id_/https://arxiv.org/list/cs/new#item76)，精确 `2405.15064v1`。§§3.1–3.5、4.1–4.2 按方向、拓扑和观察角构造限定的居家物体关系，再按多跳关系评价。生成场景与可接受标签集合限定结论，文本分数不能证明实际感知或场景操作能力。 仅报告。

### [合成组合和比较任务的泛化阶段不同](https://arxiv.org/html/2405.15071v1)

[原榜 New #81](https://web.archive.org/web/20240527014740id_/https://arxiv.org/list/cs/new#item81)，精确 `2405.15071v1`。§§3.1–3.3、4–5 用合成知识关系比较组合法和比较法；部分组合任务晚期改善但分布外系统性仍有限，比较任务的并行读出在另设条件成立。能力差与训练图、预置事实和检索配置有关，不能推广为参数记忆总优或模型已经发现真实世界推理程序。 仅报告。

### [查询路由保成本边界与预测误差](https://arxiv.org/html/2405.15130v1)

[原榜 New #113](https://web.archive.org/web/20240527014740id_/https://arxiv.org/list/cs/new#item113)，精确 `2405.15130v1`。§§III–V 区分已观测成本、bootstrap/稳健响应质量预测及实际分配；算总预算时还要扣评估、重复候选、输入长度与路由器开销。受测模型、任务和价格固定；旧离线质量不是实时承诺。 仅报告。

### [iREPO 区分选择标签与隐式成对报酬](https://arxiv.org/html/2405.15230v1)

[原榜 New #167](https://web.archive.org/web/20240527014740id_/https://arxiv.org/list/cs/new#item167)，精确 `2405.15230v1`。§§4.1–4.3、5.1–5.2 用离线或模型生成候选的概率反馈定义经验双样本目标；理论差额从指定的经验分布及 loss 前提推出。作者 Phi-2/Mistral-7B 的模型评测不估计跨标注群体偏好真值，软标签没有替代对照费用。 仅报告。

### [多步推理的匹配路径须逐任务验证](https://arxiv.org/html/2405.15302v1)

[原榜 New #208](https://web.archive.org/web/20240527014740id_/https://arxiv.org/list/cs/new#item208)，精确 `2405.15302v1`。§§2–5、App E 按数据关系、注意力读出及噪声对照检验匹配路径；§5 给并行推理的假设和上界猜测。受测训练分布和残差读取证据不同于在任意输入间复现内部算法。 仅报告。

### [Spectraformer 独立选择随机特征的矩阵和映射](https://arxiv.org/html/2405.15310v1)

[原榜 New #215](https://web.archive.org/web/20240527014740id_/https://arxiv.org/list/cs/new#item215)，精确 `2405.15310v1`。§§2.1–2.4、3.1–3.3、4.1–4.3 用统一接口对照多种特征函数和矩阵采样，保训练吞吐、显存和质量三项。随机特征数与误差从给定序列、基准、backbone 变化；单个配置的硬件训练结果不授在线长上下文。 仅报告。

### [LC-Boost 需检查证据跨度后选择短上下文](https://arxiv.org/html/2405.15318v1)

[原榜 New #222](https://web.archive.org/web/20240527014740id_/https://arxiv.org/list/cs/new#item222)，精确 `2405.15318v1`。§§2.2–2.3、3.2–3.5 按任务动态访问候选文档片段，再报告分组性能及资源。能以较短窗口解决许多题不证明跨段组合、时间顺序和目录召回无损；候选生成、二次请求和最坏证据跨度都需计入。 仅报告。

### [文本条件可在扩散不同阶段贡献不等](https://arxiv.org/html/2405.15330v1)

[原榜 New #231](https://web.archive.org/web/20240527014740id_/https://arxiv.org/list/cs/new#item231)，精确 `2405.15330v1`。§§4.1–4.2、5.1–5.2、6 在受测生成器中按频率和条件 token 的可替换时段对读，报告部分采样时段省文本 guidance 的结果。视觉印象、词语对应关系和运行速度各有证据；不得当全扩散模型公用截止步或长提示不变。 仅报告。

### [BiSup 把局部裁剪与传播误差的补偿分开](https://arxiv.org/html/2405.15346v1)

[原榜 New #241](https://web.archive.org/web/20240527014740id_/https://arxiv.org/list/cs/new#item241)，精确 `2405.15346v1`。§§4.1–4.5、5 用校准和短训练控制层间／token 误差；激活、常驻低秩因子与提示阶段较高精度不属于相同费用账。只在作者的 Llama/Qwen 位宽、组大小与校准集比较困惑度等，须核相应内核和服务流量。 仅报告。

### [编译可执行与 RISC-V 模拟计时分层](https://arxiv.org/html/2405.15380v1)

[原榜 New #257](https://web.archive.org/web/20240527014740id_/https://arxiv.org/list/cs/new#item257)，精确 `2405.15380v1`。§II–III 在具体推断工作负载跟踪编译、运行和模拟架构，定位受模拟器实现限制的阶段。模拟配置不是实际芯片吞吐，编译通过也不支持任意算子、模型或量化路径的实现。 仅报告。

### [程序化世界模型分离生成、状态验证与计划](https://arxiv.org/html/2405.15383v1)

[原榜 New #259](https://web.archive.org/web/20240527014740id_/https://arxiv.org/list/cs/new#item259)，精确 `2405.15383v1`。§§3–5.3、6.1 将可运行模型代码的候选分数和作者收集的状态轨迹对照，再在同类普通模拟环境纵向评价计划。静态可执行、吻合采样轨迹与真实接口一致有不同失效模式；仅使用安全测试台架的结果，不释放外部执行权限。 仅报告。

### [平滑在线分类的可学性可弱于批学习](https://arxiv.org/html/2405.15424v1)

[原榜 New #278](https://web.archive.org/web/20240527014740id_/https://arxiv.org/list/cs/new#item278)，精确 `2405.15424v1`。§§2.1–2.3、3–4 分开 i.i.d. PAC、平滑对手和无界标签空间，并用复杂度条件区分充分保证。有限标签或已固定分布情况不能由此倒推；结果是给定模型下统计界限，不等于稀缺流量上的训练性能。 仅报告。

### [高维表示的阶段峰值不等于机制定位](https://arxiv.org/html/2405.15471v1)

[原榜 New #304](https://web.archive.org/web/20240527014740id_/https://arxiv.org/list/cs/new#item304)，精确 `2405.15471v1`。§§3.1–3.5、4.1–4.2 比较多个语言模型的层表示，内在维度峰值、跨模型相对信息内容与可迁移读出受样本和估计器影响。统计关系支持有限几何诊断，不能据此给定模型层签发语义因果责任。 仅报告。

### [NTKEval 分出同类数学题收益与技能迁移](https://arxiv.org/html/2405.15485v1)

[原榜 New #312](https://web.archive.org/web/20240527014740id_/https://arxiv.org/list/cs/new#item312)，精确 `2405.15485v1`。§§3.2、4–6.3 比较同技能及交叉技能条件，核代理反应和实际训练后的正确率分别测。模型、问题改写和小范围线性化误差都限制；不能把一种训练格式的迁移结果当作数学理解判定。 仅报告。

### [LD3 优化少步轨迹的离散点](https://arxiv.org/html/2405.15506v1)

[原榜 New #320](https://web.archive.org/web/20240527014740id_/https://arxiv.org/list/cs/new#item320)，精确 `2405.15506v1`。§§3.1–3.3、5.2–5.4 把学生实际接收的噪声状态与教师路径目标组合校准离散点，再按 NFE、步时、FID 分账。所测预训练模型、CFG 及分辨率固定；原网格与模型共同验收，不能在未知求解器直接移植。 仅报告。

### [稀疏子矩阵微调有不同的参数与内存账](https://arxiv.org/html/2405.15525v1)

[原榜 New #329](https://web.archive.org/web/20240527014740id_/https://arxiv.org/list/cs/new#item329)，精确 `2405.15525v1`。§§3.1–3.3、4.1–4.4 选择若干权重子矩阵作为显式更新空间，并对照低秩适配和整模微调。选址、索引展开、训练 kernel 和重载是否合并各需核，不能用低可训练参数在另一实现推吞吐或绝对显存。 仅报告。

### [Spry 把前向估计的方差与端侧峰值一起评](https://arxiv.org/html/2405.15551v1)

[原榜 New #338](https://web.archive.org/web/20240527014740id_/https://arxiv.org/list/cs/new#item338)，精确 `2405.15551v1`。§§2、3.1–3.2、4、5.1–5.4 将服务端层分配、前向估计及联邦聚合分责，独立度量准确率、峰值显存和到收敛时长。梯度噪声、参与客户端及模型层组合会变化；只保同模型下的对照，未验证所有设备、掉线或隐私。 仅报告。

### [Meteor 的推理文本分支与图文骨干独立评估](https://arxiv.org/html/2405.15574v1)

[原榜 New #352](https://web.archive.org/web/20240527014740id_/https://arxiv.org/list/cs/new#item352)，精确 `2405.15574v1`。§§3–4 比较理由构造、遍历与给答案的多模态骨干，在作者数据和评估套件分别核语言输出与视觉问答。辅助模型、rationale 成本、监督数据和最终模型有不同预算；理由不是模型真实因果路径证书。 仅报告。

### [DuetFaaS 通过配对减小发布基准环境噪声](https://arxiv.org/html/2405.15610v1)

[原榜 New #369](https://web.archive.org/web/20240527014740id_/https://arxiv.org/list/cs/new#item369)，精确 `2405.15610v1`。§§3.1–3.3、4.1–4.3 看 AWS Lambda 的成对测量、样本数与置信区间，再按受测 workload 检测回归。共享背景噪声和“并行且隔离”假设变化时需重新估偏；统计有把握不等于完整生产负载或所有冷启动都回归。 仅报告。

### [提示适配器按文本条件分配视觉读出](https://arxiv.org/html/2405.15684v1)

[原榜 New #407](https://web.archive.org/web/20240527014740id_/https://arxiv.org/list/cs/new#item407)，精确 `2405.15684v1`。§§3.1–3.2、4.1–4.3 与 App B.1 比较 global/local 文本、位置读取和骨干不变的对照。提示更相关不等于全图视觉信息无损，受词汇覆盖、视觉网格、token 预算和追加训练限制。 仅报告。

### [近存计算按数据流使用率比较模拟和数字](https://arxiv.org/html/2405.14978v1)

[原榜 Cross #461](https://web.archive.org/web/20240527014740id_/https://arxiv.org/list/cs/new#item461)，精确 `2405.14978v1`。§§II-A–II-D、III–V 将 AIMC/DIMC 的宏实现、ADC/DAC 和数据流映射放到同一成本模型；卷积和 depthwise 的可展开量不同，能效／面积交点会动。物理约束模型及仿真不是芯片或真实模型吞吐。 仅报告。

### [计算最优缩放随误差主导项切换](https://arxiv.org/html/2405.15074v1)

[原榜 Cross #467](https://web.archive.org/web/20240527014740id_/https://arxiv.org/list/cs/new#item467)，精确 `2405.15074v1`。§§1.1、2–3 在给定幂指数、宽度与时间预算比较有效误差曲线；相边界、指数及有限数值校验只属这类随机特征，不能外推所有 LLM 的最优训练量。 仅报告。

### [共形分类将动态群组选择和校准分责](https://arxiv.org/html/2405.15106v1)

[原榜 Cross #471](https://web.archive.org/web/20240527014740id_/https://arxiv.org/list/cs/new#item471)，精确 `2405.15106v1`。§§1.2–1.3、2.1–2.2、3 区分自适应属性选择的数据、许可群的校准和有限群体样本；边际／有条件保证与实验覆盖的对象从属于假设。不能自动验证未观测交群或数据漂移条件。 仅报告。

### [黑盒稳定性验证受数据与查询预算限制](https://arxiv.org/html/2405.15107v1)

[原榜 Cross #472](https://web.archive.org/web/20240527014740id_/https://arxiv.org/list/cs/new#item472)，精确 `2405.15107v1`。§§2.1–2.2、3–4 固定黑盒访问、样本和计算预算，刻画对一般学习器的稳定性测试限制。理论量的定义不承担某个生产模型失稳，也不否定可见结构、公布随机性或专门假设下的测试。 仅报告。

### [分辨合成与真实数据不能跨域直接比较](https://arxiv.org/html/2405.15337v1)

[原榜 Cross #487](https://web.archive.org/web/20240527014740id_/https://arxiv.org/list/cs/new#item487)，精确 `2405.15337v1`。§§2.1–2.2、3.1–3.2、4–5 区分最佳分类器的界与有限训练分类器估计，对高斯／指数族和 MNIST 合成样本分别检查。判别器误差、样本比例和任务选择影响误差，不能以一组近邻排序签发真实性或隐私。 仅报告。

### [重新划验证拆分改变 HPO 优化噪声](https://arxiv.org/html/2405.15393v1)

[原榜 Cross #491](https://web.archive.org/web/20240527014740id_/https://arxiv.org/list/cs/new#item491)，精确 `2405.15393v1`。§§2.1–2.3、3、4.1–4.2 比较固定拆分与重划的泛化、成本和数值变化；内层验证分布变化影响超参搜索噪声。独立测试和重复样本必须保留，不能把验证集换法当同预算总是更优。 仅报告。

### [MambaVC 比较状态扫描的压缩质量与成本](https://arxiv.org/html/2405.15413v1)

[原榜 Cross #494](https://web.archive.org/web/20240527014740id_/https://arxiv.org/list/cs/new#item494)，精确 `2405.15413v1`。§§3.2.1–3.2.4、4.1–4.3 将图像和视频扩展分开，比较状态块与 Transformer 单元在指定数据、分辨率与码率下的结果。减少模型运算不是实际编解码墙钟或清晰度的无条件保证。 仅报告。

### [重复样本改变 SGD 发现多索引方向的条件](https://arxiv.org/html/2405.15459v1)

[原榜 Cross #501](https://web.archive.org/web/20240527014740id_/https://arxiv.org/list/cs/new#item501)，精确 `2405.15459v1`。§2、3.1–3.2 与后部 multi-index 分析，以高维目标和 Gaussian 设定研究少次重复带来的参数更新。稀疏奇偶与方向耦合的条件不同，不能用重复样本数外推自然语言泛化或记忆。 仅报告。

### [Freya PAGE 按异步 worker 时间核优化复杂度](https://arxiv.org/html/2405.15545v1)

[原榜 Cross #512](https://web.archive.org/web/20240527014740id_/https://arxiv.org/list/cs/new#item512)，精确 `2405.15545v1`。§§1.1–1.3、3、4.1–4.3 按随机刷新、异步梯度和已知光滑有限和设临界步预算。作者的时间最优界依样本数、worker 数和计算时模型，不代表 Adam、网络流量或实际长尾训练容忍得到验证。 仅报告。

### [非线性加噪保留分布结构时更改 score 监督](https://arxiv.org/html/2405.15625v1)

[原榜 Cross #515](https://web.archive.org/web/20240527014740id_/https://arxiv.org/list/cs/new#item515)，精确 `2405.15625v1`。§§2.1、3–3.1、4–5 在高斯混合和图像数据比较前向动态，再用方差减小项做得分匹配。以合成模式和图像结果分别计，没有普遍的对称性保真或 mode collapse 解决保证。 仅报告。

### [线性逆问题可把观测依赖移出 score 训练](https://arxiv.org/html/2405.15643v1)

[原榜 Cross #517](https://web.archive.org/web/20240527014740id_/https://arxiv.org/list/cs/new#item517)，精确 `2405.15643v1`。§§2.1–2.2、3 与数值比较把线性观测条件下的辅助学习和每个观测的采样拆开。要求所给噪声／先验及近似成立，线性算子变化、分辨率或域外先验需重验，不推到任意非线性图像恢复。 仅报告。

### [多头 Transformer 的不同趋于无穷有不同动力学](https://arxiv.org/html/2405.15712v1)

[原榜 Cross #520](https://web.archive.org/web/20240527014740id_/https://arxiv.org/list/cs/new#item520)，精确 `2405.15712v1`。§§2.1–2.2、3.1–3.3、4 对照特征学习参数化与不同极限的相关结构。DMFT 与有限网络预报需要对应缩放和训练设置，头部的极限退化不能直接诊断任意当前模型或决定部署配置。 仅报告。

### [Score 模型把逼近误差和经验误差分开传播](https://arxiv.org/html/2405.15754v1)

[原榜 Cross #523](https://web.archive.org/web/20240527014740id_/https://arxiv.org/list/cs/new#item523)，精确 `2405.15754v1`。§§3.1–3.5、4.1–4.2 用源分布、终时函数类别和 score 估计的正则控制误差传播；把各种训练损失和有限样本误差分开。理论稳健不代表对抗安全、任意分布采样或图像测量保证。 仅报告。

### [ASVD 新增长上下文低秩缓存切片](https://arxiv.org/html/2312.05821v2)

[原榜 Replacement #609](https://web.archive.org/web/20240527014740id_/https://arxiv.org/list/cs/new#item609)，精确 `2312.05821v2`。前版已有权重低秩分解、通道尺度及 rank 搜索。v2 §§3.4、4.3/Fig.3、Table 2 为同族增加 K/V 中间投影驻留及容量－困惑度对照。作者仓已有 05-23「kv cache compress」对象，本日只采正式方法和表，公开部署角色不由提交时钟判。低秩表示到实际 Attention 消费仍有重建、RoPE 和内核限制，Ch45 已有 producer 与重建的职责。 [同族前版](https://arxiv.org/html/2312.05821v1)。 仅报告。

### [注意力重用补跨模型同类时延对照](https://arxiv.org/html/2401.01008v2)

[原榜 Replacement #616](https://web.archive.org/web/20240527014740id_/https://arxiv.org/list/cs/new#item616)，精确 `2401.01008v2`。v1 已有策略搜索与 SD v1.5、COCO/不同求解器及存储精度工作点。v2 Fig.1、Fig.6 同节/Tables 1–2 将原 ImageNet 条件选的策略移到 SDXL/PartiPrompts，另看与未近似基线的 PSNR 和生成总体 FID。两种指标排序可分离，逐图与总体指标不混。固定比较不推出所有 prompt 或缓存免费。 [同族前版](https://arxiv.org/html/2401.01008v1)。 仅报告。

### [Transformer 表达机制补实验验证](https://arxiv.org/html/2402.00522v4)

[原榜 Replacement #633](https://web.archive.org/web/20240527014740id_/https://arxiv.org/list/cs/new#item633)，精确 `2402.00522v4`。v3 已有按记忆交互结构的理论划分，v4 §7、App G.1–G.2/Tables 2–4 将理论洞见分别用 Boolean、合成记忆和单 A100 的 26–32M 级 OpenWebText 对照。规模、参数配平和训练量共同决定观察，表中头数有重复标示，不作精确超参发行；不能从实验验证所有架构定律。 [同族前版](https://arxiv.org/html/2402.00522v3)。 仅报告。

### [InternLM-Math 给 Plus 后续模型补数学任务对照](https://arxiv.org/html/2402.06332v2)

[原榜 Replacement #649](https://web.archive.org/web/20240527014740id_/https://arxiv.org/list/cs/new#item649)，精确 `2402.06332v2`。v1 已有数学预训练/工具助理与正式证明。v2 Appendix E/Tables 20–22 另记 Plus 四个规模，明确正式 Lean 4 与 MATH/GSM8K 等非形式题是不同验收。较小模型初始化自 InternLM2，MoE 起点不同，数据调整亦影响；作者工件已有日期更早的同族公告，故不称本日模型首发、也不独归一个训练方法。 [同族前版](https://arxiv.org/html/2402.06332v1)。 仅报告。

### [VerMCTS 增固定生成 token 的程序验证切片](https://arxiv.org/html/2402.08147v2)

[原榜 Replacement #652](https://web.archive.org/web/20240527014740id_/https://arxiv.org/list/cs/new#item652)，精确 `2402.08147v2`。v1 §§3–5 已有部分程序验证、树搜索、回溯及整程序采样相比。v2 §4.1/§4.2、Fig.7 等按 Pass@T 控制从模型采样 token 数，并补普通 Dafny/Lean 等题与超参反应；形式验证成本、库／题目限制及运行时授权独立。只用良性沙盒的程序规范指标。 [同族前版](https://arxiv.org/html/2402.08147v1)。 仅报告。

### [无提示 CoT 补候选排序和难度反例](https://arxiv.org/pdf/2402.10200v2)

[原榜 Replacement #658](https://web.archive.org/web/20240527014740id_/https://arxiv.org/list/cs/new#item658)，精确 `2402.10200v2`。两版精确 PDF 各 23 页。v1 已有相同探索、margin 和任务分组。v2 §2.2/Tables 2–3 对比十条候选下全序列 log-prob 排序、长度归一和答案置信，并在固定题用常规采样复查；§3.2/Table 6/Fig.5 记录随难度的限制。抽取答案跨度、人选任务和预算是前提，搜索到显式步骤不证明其是模型的内部因果程序。 [同族前版](https://arxiv.org/pdf/2402.10200v1)。 仅报告。

### [多目标奖励条件补已有算法的独立基线](https://arxiv.org/html/2402.10207v4)

[原榜 Replacement #659](https://web.archive.org/web/20240527014740id_/https://arxiv.org/list/cs/new#item659)，精确 `2402.10207v4`。v3 已有正相关奖励试验、MORS 消融及旧数据混合对照。本窗 v4 App.C.3/Fig.11 单独增加 MODPO，比较归一后的两个目标工作点而非综合值。原训练奖励模型、方向、指标范围和有限数据固定，不归纳对人类偏好、任意安全或所有前沿的保证。 [同族前版](https://arxiv.org/html/2402.10207v3)。 仅报告。

### [DS-Agent 区分开发轨迹和冻结部署的失败来源](https://arxiv.org/html/2402.17453v4)

[原榜 Replacement #673](https://web.archive.org/web/20240527014740id_/https://arxiv.org/list/cs/new#item673)，精确 `2402.17453v4`。v3 已有 case bank、结构化数据分析与基线。v4 新 App C/Tables 7–8 按开发和特定部署实验中抽到的失败分类型，评估错误、普通执行错误和模型执行能力分开。任务台架、案例来源及重试预算限制解释；不采外部执行或攻防应用。 [同族前版](https://arxiv.org/html/2402.17453v3)。 仅报告。

### [SparseLLM 补非线性门控与另一模型族](https://arxiv.org/html/2402.17946v3)

[原榜 Replacement #674](https://web.archive.org/web/20240527014740id_/https://arxiv.org/list/cs/new#item674)，精确 `2402.17946v3`。v2 已有 OPT/AdaGP 及高稀疏度比较。v3 §§4.2–4.3.2、5/Tables 1–2 与 App.A.4–A.5/Tables 3–6 新增门控投影的非二次子问题、Llama-2 受测配置、校准与耗时。每层掩码、质量指标和剪枝时间分别，理论非结构稀疏不等内核具备提速。 [同族前版](https://arxiv.org/html/2402.17946v2)。 仅报告。

### [InfoRE 补抽取与裁剪分职责的消融](https://arxiv.org/html/2404.13985v2)

[原榜 Replacement #724](https://web.archive.org/web/20240527014740id_/https://arxiv.org/list/cs/new#item724)，精确 `2404.13985v2`。v1 已有 InfoRE、问题分组和整体 QA/读解。v2 §5.2 Table 3 单任务 2WikiMultiHopQA 比较抽取、裁剪和相似性路线，Tables 4–5 另列结构质量与跨生成器。声称局部控制收益，不能由一个数据集换阈值或替代实际检索召回。 [同族前版](https://arxiv.org/html/2404.13985v1)。 仅报告。

### [Phi-3 补早已发布视觉型号的训练和报告对照](https://arxiv.org/html/2404.14219v3)

[原榜 Replacement #726](https://web.archive.org/web/20240527014740id_/https://arxiv.org/list/cs/new#item726)，精确 `2404.14219v3`。v2 已有小／中纯文本模型的结构与 8K、4-bit 等设置；[Microsoft Build](https://azure.microsoft.com/en-us/blog/new-models-added-to-the-phi-3-family-available-on-microsoft-azure/)及[原模型卡](https://huggingface.co/microsoft/Phi-3-vision-128k-instruct/blob/ed2772fabe9dc9acd0caad54b62761d92520cc44/README.md)早有型号和图文链条。v3 §6.1–6.4/Tables 2–3/Fig.7 加入具名训练阶段、九组公开指标及聚合防御对照。标明 MM1 两例非同 pipeline，复杂推理和未落地证据仍限制；只读评测方法及防护统计，不展开敏感示例。 [同族前版](https://arxiv.org/html/2404.14219v2)。 仅报告。

### [Soft Preference Optimization 补过训反例与基线](https://arxiv.org/html/2405.00747v2)

[原榜 Replacement #735](https://web.archive.org/web/20240527014740id_/https://arxiv.org/list/cs/new#item735)，精确 `2405.00747v2`。v1 已有 SPO 分布目标与对 DPO 的故事比较，v2 §7/Fig.1/Table 1、App E.3/Fig.2 新列更多基线和过训区间，在作者 GPT-3.5 评审及特定 SFT 基准下不同方法的峰值不等耐过训。分布偏差、生成计费和人工外部评审仍需独立验证。 [同族前版](https://arxiv.org/html/2405.00747v1)。 仅报告。

### [MeteoRA 补多 LoRA 前向实现的真实取舍](https://arxiv.org/html/2405.13053v2)

[原榜 Replacement #776](https://web.archive.org/web/20240527014740id_/https://arxiv.org/list/cs/new#item776)，精确 `2405.13053v2`。[05-25 日报](../25/README.md)已审 v1 路由。本版 §4.4/Fig.5、App.A.7/Figs.6–8 对比 loop、单 LoRA 上界与两种批矩阵路径；图5受测任务，图6–8随机合成配置，时间／token、驻留与乘积是三种口径。Torch BMM 延长序列会多占内存，Triton 路径也不是普适 SLO，保基础模型/适配器精度和真实流量。 [同族前版](https://arxiv.org/html/2405.13053v1)。 仅报告。

### [LAA-Net 补深伪检测分布的防护测量](https://arxiv.org/html/2401.13856v2)

[原榜 Replacement #627](https://web.archive.org/web/20240527014740id_/https://arxiv.org/list/cs/new#item627)，精确 `2401.13856v2`。v1 已有图像局部伪影定位、AUC 与扰动比较。v2 §8/Tables 6–7 系列分开 AP、AR、accuracy 与 mF1，§§8.2–8.3 仅核防御检测在特定公开数据质量下仍可能波动。Table 7 的预训练来源、数据域改变和指定模型共同影响结果，不能从成绩认可生成、识别某个身份或实际跨平台可靠性。 [同族前版](https://arxiv.org/html/2401.13856v1)。 仅报告。

### [VoT 补较小模型和不适合空间显化的反例](https://arxiv.org/html/2404.03622v2)

[原榜 Replacement #708](https://web.archive.org/web/20240527014740id_/https://arxiv.org/list/cs/new#item708)，精确 `2404.03622v2`。v1 主要 GPT-4/4V。v2 §5.3/Table 3 加 GPT-3.5、Llama3-8B/70B 并按任务与 CoT 比较，70B 也有 visual tiling 例外。文本格子是生成中间态、非视觉传感；输出和实际坐标可单验，推理时开销与样本受控，无跨任务通用承诺。 [同族前版](https://arxiv.org/html/2404.03622v1)。 仅报告。

### [DETAIL: Task DEmonsTration Attribution for Interpretable In-context Learning](https://arxiv.org/html/2405.14899v1)

[原榜 New #13](https://web.archive.org/web/20240527014740id_/https://arxiv.org/list/cs/new#item13)，精确 `2405.14899v1`。§4 和 §5.1–5.5/Figs.2–6/Tables 2–4 用内部表示的核近似归因，单列删例或改标签后的真实输出与运行时间。解释依赖所选层、prompt 人口、投影和近似，归因排序及某一设置的准确率不构成通用因果分解。黑箱迁移是把近似分数拿去控制外部模型的选例顺序，不能解释其内部。 仅报告。

### [Direct Preference Optimization With Unobserved Preference Heterogeneity](https://arxiv.org/html/2405.15065v1)

[原榜 New #77](https://web.archive.org/web/20240527014740id_/https://arxiv.org/list/cs/new#item77)，精确 `2405.15065v1`。§4、§5.1–5.2、§6/Fig.2/Appendix Table 1 分开 latent mixture 的 soft 分配及组各自 DPO 和最小最大后悔。最差后悔参照各组最优策略，和最大化最低奖励不同。受测的是合成 contextual bandit 和已设分群，估计的可识别性、偏好人口与各组对照不能由平均奖励替代。 仅报告。

### [VB-LoRA: Extreme Parameter Efficient Fine-Tuning with Vector Banks](https://arxiv.org/html/2405.15179v1)

[原榜 New #138](https://web.archive.org/web/20240527014740id_/https://arxiv.org/list/cs/new#item138)，精确 `2405.15179v1`。§§3.2–3.4、4.1–4.4/Tables 4–5 先拆 LoRA 矩阵子向量，利用共用库供不同位置选择且加权 top-k，静态结果可合并。参数和检查点编码、训练共享依赖与 rank 各是账，推理收益需验具体合并/执行路径。受测 NLU/NLG／指令任务与固定库配置不足以推所有底座或认适配器等价。 仅报告。

### [MicroAdam: Accurate Adaptive Optimization with Low Space Overhead and Provable Convergence](https://arxiv.org/html/2405.15593v1)

[原榜 New #361](https://web.archive.org/web/20240527014740id_/https://arxiv.org/list/cs/new#item361)，精确 `2405.15593v1`。§§3.1–3.2/4.1–4.3、§5/Tables 1–3 把稀疏缓存、滑动历史重建一／二阶矩和量化误差反馈分开。理论采用受约束梯度、两压缩器及对应 AMSGrad 型分析。真实 BERT/Llama-2 的峰值同时含激活和梯度，历史长度、解码与重建成本分别验证，不能从部分测试把更新或收敛等同 AdamW。 仅报告。

### [MLPs Learn In-Context](https://arxiv.org/html/2405.15618v1)

[原榜 New #373](https://web.archive.org/web/20240527014740id_/https://arxiv.org/list/cs/new#item373)，精确 `2405.15618v1`。§§2.1–2.2、3.1–3.3、4 用任务族抽样训练，再在合成回归/分类和配对／离群任务的测量中比较 MLP、Mixer 与 Transformer。观察可反证将所有 in-context 能力归为注意力，训练分布、输入长度、位置与组合难度都固定。不能由玩具输入推广自然语言、未见任务或任意模型等效。 仅报告。

### [Understanding the differences in Foundation Models: Attention, State Space Models, and Recurrent Neural Networks](https://arxiv.org/html/2405.15731v1)

[原榜 New #425](https://web.archive.org/web/20240527014740id_/https://arxiv.org/list/cs/new#item425)，精确 `2405.15731v1`。§§3.1–3.2.3、4.1及配套实验把软最大注意的无限维精确表示、有限特征近似和指定离散 SSM/RNN 写在同框架内。特征分解与状态维数决定误差和成本，理论可写成同一递推与针对一个任务训练质量相同是两种主张。 仅报告。

### [Filtered Corpus Training (FiCT) Shows that Language Models can Generalize from Indirect Evidence](https://arxiv.org/html/2405.15750v1)

[原榜 New #436](https://web.archive.org/web/20240527014740id_/https://arxiv.org/list/cs/new#item436)，精确 `2405.15750v1`。§§3.1–3.2.2、4–5.4/Figs.3–6 分开结构与词汇过滤，比较同训练模型在 BLiMP、切片损失、正确率变化及词概率变化。语料过滤无法排除所有隐性线索、实验 parser 误差或换域，观察不证明唯一句法机制或所有直接例全消失。 仅报告。

## 5. 缺口与下一步

以下为本窗外部终态保留项，不用于正面证据、Books 或无遗漏断言。对应原件到达后只重开受影响项。

- Google Research、OpenAI、Anthropic、Meta FAIR、Moonshot、智谱、百度文心和 MiniMax，现有可读目录及近邻未覆盖所有目标日研究条目。缺同期官方正文或可绑定到历史技术正文与日期的官方索引，取得后只补实体；Seed 还缺带日期的 5 篇论文／29 条博客目录差额。
- 腾讯混元整源及已识别同身份继续按授权停止。用户恢复对应范围或提供可处理的精确原件后再开。相关已知需要挑战验证的身份不经旁路。
- [71bd 对象](https://github.com/zai-org/CogVLM2/commit/71bdbe5c39d38beb0151cb106b3966a2a8e012f6)仅以当前公推的父身份支持本窗主线上界。若得到 05-25 BJT 公开事件绑定同 SHA，才定点重开 05-26 日报的角色。PRTS 较早仓对象只证仓史；若恢复可定时的同期正文并包含 N223 同一比较，再检验论文当前角色。
- 窗外交接：05-28 北京时间的 DataCite 新集合 1661 和原窗口早回仍 Monday 的边界，CogVLM2 后到 CLI 补丁、iVideoGPT 后到代码及 Seed 两条日期目录线索交下一日起按实际角色核。它们不进入本窗。

## 6. 复核

复核者：/root（非本日作者）

结论：通过

- 实际核对 78 个家族的原件、日期、准入、表文配对和 Books 处置。复算原榜 448／77／319、三个当窗 Monday 回放的 844 个唯一身份、周末旧榜与 DataCite 897 条。重查已识别的重点修订、纠错和排除，以主题和理由抽核早稿、保留范围、窄场景及通用综述，不将宽榜作全文队列。独审发现 N13、N77、N138、N361、N373、N425、N436 需补，作者实写后逐项回读。补查 PRTS 和 CogVLM2 71bd 的公开关联，两接口 HTTP 200 后只有仓创建时间及空关联 PR，仍不能给更早技术首公开。受影响的工程角色和历史原件缺口留在 §5。
- Ch38 `TRAIN-PIPELINE-PARALLEL` 的 N244 写前和实际写后已分别由 `/root` 独立核过。只增加 `SF-2024-ARXIV-2405-15362` 一段，位于虚拟 stage 与 BitPipe 之间。实际写前 SHA-256 `3d2367af55f4eb70989fc9d079cbb356c24c297c43678fd2c565c1f42261c3c7`，写后 `be07a611efa5678e60a3ebc35e8286b58ad1da392a5296e20cd729fa5af1ba98`。两侧段及索引 `a39a9070bad9b5ee5644a70f60faf33e868d3f6b` 已查。按设备相加的限制、V-Min 重复泡及与实际显存的区别均已复核。
- V3、实际 Markdown、内部引用和两侧 Git 空白检查通过。未对受限稿件作覆盖或执行保证。
