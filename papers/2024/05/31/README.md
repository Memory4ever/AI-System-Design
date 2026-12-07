# Daily Research — 2024-05-31

**规范：** V3
**窗口：** 2024-05-30 ～ 2024-05-30
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T08:14:05+08:00

## 1. 结论

- 逐 token 级联可以由推测执行加速，但必须先定义每个前缀应服从小模型还是大模型。Ch48 已补固定级联分布的接受、残差和后缀回退。CoPE 则让模型用当前 query 对历史内容计数，Ch22 已补位置上界、插值和额外计算，正文同时保留论文公式与附录代码的差异。
- MoNDE 在容量层执行部分冷专家，以激活往返替代专家权重搬运，实验包含真实 GPU profile 和模拟近存设备。Anthropic 正式工具路径的 SDK 工件先于新闻，Qwen 的 GCU 示例也先公开静态补丁，再有上游 PR。托管 SFT 自动拼接只有平台规则披露，训练与硬件结论均限实际证据。
- [当期原榜](https://web.archive.org/web/20240530030014id_/https://arxiv.org/list/cs/new) 450 New／55 Cross／318 Replacement 计 823 个唯一 ID。本窗保留 72 个家族，深入 19、标准 53，其入口为 60 项 New、1 项 Cross、6 项 Replacement 及 5 项工程或机构材料。含 9 项重要修订或后到精确交付，不重评原家族。Books 实际整合 2 项，其余 70 项仅报告。72 项原范围已完成独立验收。OpenAI 发布日期定点修订待独立回读。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/)、[RSS](https://openai.com/news/rss.xml)、[API](https://developers.openai.com/api/docs/changelog)、[Python 1.30.5](https://github.com/openai/openai-python/releases/tag/v1.30.5)及具名调查的[CDX](https://web.archive.org/cdx/search/cdx?url=openai.com%2Findex%2Fdisrupting-deceptive-uses-of-ai-by-covert-influence-operations%2F&from=20240529&to=20240531&output=json&filter=statuscode%3A200)。 | 受阻 | SDK 文件在窗口内，实差分只有等价类型转注和文档。具名调查的 RSS 原登记 05-30 10:00Z 落窗，17:38:17Z 捕获仅为原文可见上界。保留五例观测范围，未发现足以入选的可比较评估或系统差额；同期 Research 日级页仍缺。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)、[API Changelog](https://platform.claude.com/docs/en/release-notes/overview#may-30-2024)、[SDK v0.27.0](https://github.com/anthropics/anthropic-sdk-python/releases/tag/v0.27.0)与[06-01 近邻 News](https://web.archive.org/web/20240601091800id_/https://www.anthropic.com/news)。 | 受阻 | 已审当窗精确 SDK。原 GA 新闻和 0.28.0 是后窗；当日其余研究目录不完整。 |
| SRC-GOOGLE-AI | [Google 05 月技术博客](https://research.google/blog/2024/05/)、[DeepMind papers p4](https://deepmind.google/research/publications/page/4/)、[博客 p9](https://deepmind.google/blog/page/9/)～11、[Gemini API](https://ai.google.dev/gemini-api/docs/changelog)、[Vertex](https://cloud.google.com/vertex-ai/generative-ai/docs/release-notes)。 | 受阻 | CodecLM 的 05-30 博客限定为既有 04 月精确论文释义；无可证独立差额。Google 日级机构研究档缺，已停身份不访问。 |
| SRC-META-AI | [FAIR](https://ai.meta.com/research/)、[五月 Engineering](https://engineering.fb.com/2024/05/)及 [Cookbook](https://github.com/meta-llama/llama-cookbook/commits/main/?since=2024-05-29&until=2024-05-31) 与 Llama3 主线。#547 看开合和 exact patch。 | 受阻 | 可读工程和 PR 证据已核，Llama3 空。FAIR 当日研究原目录缺。 |
| SRC-QWEN | [博客 p7](https://qwenlm.github.io/page/7/)～8 及旧 Qwen、Qwen1.5 的 Git 切片，[#456](https://github.com/QwenLM/Qwen3/pull/456) 和实际小时档。 | 已检查 | 当前仓改名，精确事件保当时 upstream 身份。首次已证静态工件，未验证加速器运行。 |
| SRC-DEEPSEEK | [主页](https://www.deepseek.com/)、[更新](https://api-docs.deepseek.com/updates/)、V2/LLM Git 05-29～31 和 [Base](https://huggingface.co/deepseek-ai/DeepSeek-V2/commits/main)/[Chat](https://huggingface.co/deepseek-ai/DeepSeek-V2-Chat/commits/main) 可见工件史。 | 已检查 | 本日主线无候选，现存目录的 API 日界与仓对象分别采证。 |
| SRC-MOONSHOT | [官方 Changelog](https://platform.kimi.com/blog/posts/changelog) 05-29 Blog 及后邻，配合[官方组织](https://github.com/MoonshotAI)。 | 受阻 | 公布渠道变更只有前邻；旧机构完整 05-30 Research 未恢复。 |
| SRC-TENCENT-HUNYUAN | 用户整源及已识别同身份停止。 | 受阻 | 当日无请求。仅在用户恢复明确范围或提供获准原件后定点重开。 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)、[服务发布日志](https://docs.z.ai/release-notes/new-released)、旧 ChatGLM3、GLM-4、CogVideo 和 CogVLM2 主线 05-29～31。 | 受阻 | 本窗 ChatGLM3 #1245 格式/依赖差分已审；2024-05 机构研究日级原档不足。 |
| SRC-BYTEDANCE-SEED | [技术论文](https://seed.bytedance.com/en/public_papers)、[博客](https://seed.bytedance.com/en/research)配 2024 type 1/2 年度 API 限定分页。 | 受阻 | 实读 47/52 篇与 2/31 条。近邻文档没有目标日条目，需同期遗漏部分。 |
| SRC-BAIDU-ERNIE | [五月发布日志](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2024年5月)、[文心](https://ernie.baidu.com/blog/zh/)、旧工程 Git 以及 Python/JS 分发。 | 受阻 | 托管训练自动拼接只得中文原发布日期和输入量触发声明，细则/历史研究目录尚缺。 |
| SRC-XIAOMI-MIMO | [项目官网](https://mimo.xiaomi.com/)及[首代精确论文](https://arxiv.org/abs/2505.07608v1)。 | 不适用 | MiMo 研究来源于 2025 年才出现。 |
| SRC-MINIMAX | [双语技术博客](https://www.minimax.io/blog)/[中文](https://www.minimaxi.com/blog)、[Agent Tech](https://agent.minimax.io/docs/techblog)、[组织](https://github.com/MiniMax-AI)与双语 News p8～10。 | 受阻 | 技术入口远晚于该期，新闻页为动态站点壳，无可用 05-30 目录。 |
| SRC-OPENREVIEW | New #290 有同题同作者较早 TMLR 线索，定点官方身份页和 PDF。 | 受阻 | 直接 PDF 403、forum 登录挑战后停止；当前 arXiv 可见但无法确认早版与本版实质差额。 |
| SRC-ARXIV | [03:00Z 同期原榜](https://web.archive.org/web/20240530030014id_/https://arxiv.org/list/cs/new)、[15:51Z 复核](https://web.archive.org/web/20240530155136id_/https://arxiv.org/list/cs/new)、三栏位置和精确版本。 | 已检查 | 823 个唯一 ID 内只扫约定主题。早仓和正式论文按角色，不由 DataCite 更新推另批。 |
| 表外：[EasyAnimate](https://github.com/aigc-apps/EasyAnimate/releases/tag/v1) | New #280 定点对照作者 v1 标签和后来的精确论文。 | 受阻 | 新、旧可读技术件已处理；具名 HF 模型历史 401 停止，待适用原件。 |
| 表外：[MAP-Neo](https://huggingface.co/m-a-p) | New #444 比较作者发布账、机构仓和 Matrix 数据历史。 | 受阻 | 可读早工件身份已处理；具名 HF 模型历史 401 停止，待适用原件。 |

[同期原件、原文章节与排除样本](../_sources/daily-20240531/SOURCE_EVIDENCE.md)

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Anthropic Python 0.27.0 的工具流服务正式路径](https://github.com/anthropics/anthropic-sdk-python/releases/tag/v0.27.0) | 2024-05-30 | 已公开工具接口从 beta 到正式 SDK，普通 Messages 和流式客户端发生兼容变化。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [Llama Cookbook #547 改 CUDA 版本的 BF16 检查](https://github.com/meta-llama/llama-cookbook/pull/547) | 2024-05-30 | 移除一个已兼容性变化的导入，但版本解释也随代码从数值元组改为字符串。 2+2+1=5 | 深入完成 | 仅报告 |
| [Qwen1.5 #456 的 GCU 权重转换与调用样例](https://github.com/QwenLM/Qwen3/pull/456) | 2024-05-30 | 厂商 GCU 示例增加权重分片和 Python 至 native 库的静态交接。 2+2+1=5 | 深入完成 | 仅报告 |
| [千帆托管 SFT 的自动拼接入口](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2024年5月) | 2024-05-30 | 托管训练把拼接触发交给平台按规模决定，具体数据语义仍要依实现核。 2+1+1=4 | 标准完成 | 仅报告 |
| [ChatGLM3 #1245 的 Transformers 固定版本](https://github.com/zai-org/ChatGLM3/pull/1245) | 2024-05-30 | 同一静态发布把微调入口依赖版本可选范围锁到原版。 2+2+1=5 | 深入完成 | 仅报告 |
| [二阶矩尺度、裁剪与视觉收敛](https://arxiv.org/html/2405.18498v1) | 2024-05-30 | 二阶矩尺度、裁剪与视觉收敛。 2+2+1=5 | 标准完成 | 仅报告 |
| [图推理所需的 Transformer 尺度](https://arxiv.org/html/2405.18512v1) | 2024-05-30 | 图推理所需的 Transformer 尺度。 2+2+3=7 | 深入完成 | 仅报告 |
| [跨结构蒸馏的低频表示](https://arxiv.org/html/2405.18524v1) | 2024-05-30 | 跨结构蒸馏的低频表示。 2+2+2=6 | 标准完成 | 仅报告 |
| [编码器推理的有界表示](https://arxiv.org/html/2405.18548v1) | 2024-05-30 | 编码器推理的有界表示。 2+2+2=6 | 标准完成 | 仅报告 |
| [Wavelet 频带替换图像切块](https://arxiv.org/html/2405.18616v1) | 2024-05-30 | Wavelet 频带替换图像切块。 2+2+2=6 | 标准完成 | 仅报告 |
| [受限自纠错的上下文数学模型](https://arxiv.org/html/2405.18634v1) | 2024-05-30 | 受限自纠错的上下文数学模型。 2+2+2=6 | 标准完成 | 仅报告 |
| [对象幻觉用对比数据调训](https://arxiv.org/html/2405.18654v1) | 2024-05-30 | 对象幻觉用对比数据调训。 2+2+2=6 | 标准完成 | 仅报告 |
| [双 decoder 的跨模态交接](https://arxiv.org/html/2405.18669v1) | 2024-05-30 | 双 decoder 的跨模态交接。 2+2+2=6 | 标准完成 | 仅报告 |
| [场景条件约束动作生成](https://arxiv.org/html/2405.18700v1) | 2024-05-30 | 场景条件约束动作生成。 2+2+2=6 | 标准完成 | 仅报告 |
| [真实 FP8 与模拟位宽的训练干预](https://arxiv.org/html/2405.18710v1) | 2024-05-30 | 真实 FP8 与模拟位宽的训练干预。 2+2+3=7 | 深入完成 | 仅报告 |
| [内部一致性校准推理输出](https://arxiv.org/html/2405.18711v1) | 2024-05-30 | 内部一致性校准推理输出。 2+2+2=6 | 标准完成 | 仅报告 |
| [CoPE 以查询条件累计位置](https://arxiv.org/html/2405.18719v1) | 2024-05-30 | CoPE 以查询条件累计位置。 3+2+3=8 | 深入完成 | 整合 · MODEL-LONG-CONTEXT · [Ch22 位置有效性](../../../../books/part-02-model/22-long-context.md#共同前提先验证目标距离上的位置有效性) |
| [用解释探针做检索与查询诊断](https://arxiv.org/html/2405.18727v1) | 2024-05-30 | 用解释探针做检索与查询诊断。 2+2+2=6 | 标准完成 | 仅报告 |
| [离线扩散策略分别核保守与提议](https://arxiv.org/html/2405.18729v1) | 2024-05-30 | 离线扩散策略分别核保守与提议。 2+2+2=6 | 标准完成 | 仅报告 |
| [差分隐私微调的噪声作用范围](https://arxiv.org/html/2405.18776v1) | 2024-05-30 | 差分隐私微调的噪声作用范围。 2+2+2=6 | 标准完成 | 仅报告 |
| [偏差认证先给人口和统计条件](https://arxiv.org/html/2405.18780v1) | 2024-05-30 | 偏差认证先给人口和统计条件。 2+2+2=6 | 标准完成 | 仅报告 |
| [掩码和 LayerNorm 改变表示收缩](https://arxiv.org/html/2405.18781v1) | 2024-05-30 | 掩码和 LayerNorm 改变表示收缩。 2+2+2=6 | 标准完成 | 仅报告 |
| [后训练稀疏同时控制掩码和校准](https://arxiv.org/html/2405.18810v1) | 2024-05-30 | 后训练稀疏同时控制掩码和校准。 2+2+2=6 | 标准完成 | 仅报告 |
| [MoNDE 把冷专家执行放在容量层](https://arxiv.org/html/2405.18832v1) | 2024-05-30 | MoNDE 把冷专家执行放在容量层。 3+2+3=8 | 深入完成 | 仅报告 |
| [多模态表示诊断要分拓扑和相似](https://arxiv.org/html/2405.18867v1) | 2024-05-30 | 多模态表示诊断要分拓扑和相似。 2+2+2=6 | 标准完成 | 仅报告 |
| [冻结扩散用输入噪声作优化变量](https://arxiv.org/html/2405.18881v1) | 2024-05-30 | 冻结扩散用输入噪声作优化变量。 2+2+2=6 | 标准完成 | 仅报告 |
| [用低秩低精度表示近似权重矩阵](https://arxiv.org/html/2405.18886v1) | 2024-05-30 | 用低秩低精度表示近似权重矩阵。 2+2+2=6 | 标准完成 | 仅报告 |
| [推理文本归因的条件反证](https://arxiv.org/html/2405.18915v1) | 2024-05-30 | 推理文本归因的条件反证。 2+2+2=6 | 标准完成 | 仅报告 |
| [重复排序影响偏好训练样本](https://arxiv.org/html/2405.18952v1) | 2024-05-30 | 重复排序影响偏好训练样本。 2+2+2=6 | 标准完成 | 仅报告 |
| [EasyAnimate 补切片视频编码与结构说明](https://arxiv.org/html/2405.18991v1) | 2024-05-30 | EasyAnimate 补切片视频编码与结构说明。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [矛盾外部证据与已有知识的评价](https://arxiv.org/html/2405.19010v1) | 2024-05-30 | 矛盾外部证据与已有知识的评价。 2+2+2=6 | 标准完成 | 仅报告 |
| [BLSP-KD 对齐语音条件下的语言输出](https://arxiv.org/html/2405.19041v1) | 2024-05-30 | BLSP-KD 对齐语音条件下的语言输出。 2+2+2=6 | 标准完成 | 仅报告 |
| [三值端侧计算的表示和硬件分开](https://arxiv.org/html/2405.19065v1) | 2024-05-30 | 三值端侧计算的表示和硬件分开。 2+2+2=6 | 标准完成 | 仅报告 |
| [模型编辑用锚点路由分配适配器](https://arxiv.org/html/2405.19086v1) | 2024-05-30 | 模型编辑用锚点路由分配适配器。 2+2+2=6 | 标准完成 | 仅报告 |
| [长图注评价分开覆盖与错误](https://arxiv.org/html/2405.19092v1) | 2024-05-30 | 长图注评价分开覆盖与错误。 2+2+2=6 | 标准完成 | 仅报告 |
| [离线 KL 对齐的单轨迹估计](https://arxiv.org/html/2405.19107v1) | 2024-05-30 | 离线 KL 对齐的单轨迹估计。 2+2+2=6 | 标准完成 | 仅报告 |
| [用图结构诊断计划路径](https://arxiv.org/html/2405.19119v1) | 2024-05-30 | 用图结构诊断计划路径。 2+2+2=6 | 标准完成 | 仅报告 |
| [对图注的 token 置信另做校准](https://arxiv.org/html/2405.19186v1) | 2024-05-30 | 对图注的 token 置信另做校准。 2+2+2=6 | 标准完成 | 仅报告 |
| [扩散用于长轨迹合成及校正](https://arxiv.org/html/2405.19189v1) | 2024-05-30 | 扩散用于长轨迹合成及校正。 2+2+2=6 | 标准完成 | 仅报告 |
| [VideoTree 的按查询选择帧预算](https://arxiv.org/html/2405.19209v1) | 2024-05-30 | VideoTree 的按查询选择帧预算。 2+2+2=6 | 标准完成 | 仅报告 |
| [机器遗忘先选独立重训参照](https://arxiv.org/html/2405.19211v1) | 2024-05-30 | 机器遗忘先选独立重训参照。 2+2+2=6 | 标准完成 | 仅报告 |
| [边缘先按信心决定继续路径](https://arxiv.org/html/2405.19213v1) | 2024-05-30 | 边缘先按信心决定继续路径。 2+2+2=6 | 标准完成 | 仅报告 |
| [冻结扩散用内部坐标做受控编辑](https://arxiv.org/html/2405.19237v1) | 2024-05-30 | 冻结扩散用内部坐标做受控编辑。 2+2+2=6 | 标准完成 | 仅报告 |
| [无线机器人协同推理的切分费用](https://arxiv.org/html/2405.19257v1) | 2024-05-30 | 无线机器人协同推理的切分费用。 2+2+2=6 | 标准完成 | 仅报告 |
| [Speculative Cascades 验证事先定义的逐位置级联](https://arxiv.org/html/2405.19261v1) | 2024-05-30 | Speculative Cascades 验证事先定义的逐位置级联。 3+3+2=8 | 深入完成 | 整合 · INFER-SPECULATIVE-DECODING · [Ch48 接受函数](../../../../books/part-05-inference-system/48-speculative-decoding.md#接受函数粒子与响应级仲裁改变不同的-law) |
| [弱模型搜索与强模型交接](https://arxiv.org/html/2405.19262v1) | 2024-05-30 | 弱模型搜索与强模型交接。 2+2+2=6 | 标准完成 | 仅报告 |
| [多源普通代码数据的后见指令构造](https://arxiv.org/html/2405.19265v1) | 2024-05-30 | 多源普通代码数据的后见指令构造。 2+2+2=6 | 标准完成 | 仅报告 |
| [RISC-V 小核推理的显式内存切块](https://arxiv.org/html/2405.19284v1) | 2024-05-30 | RISC-V 小核推理的显式内存切块。 2+2+2=6 | 标准完成 | 仅报告 |
| [字节翻译的多尺度上下文](https://arxiv.org/html/2405.19290v1) | 2024-05-30 | 字节翻译的多尺度上下文。 2+2+2=6 | 标准完成 | 仅报告 |
| [按前缀截取视觉 Query 的 token 预算](https://arxiv.org/html/2405.19315v1) | 2024-05-30 | 按前缀截取视觉 Query 的 token 预算。 2+2+2=6 | 标准完成 | 仅报告 |
| [偏好优化保留奖励不确定性](https://arxiv.org/html/2405.19316v1) | 2024-05-30 | 偏好优化保留奖励不确定性。 2+2+2=6 | 标准完成 | 仅报告 |
| [偏好目标值的估计供在线或离线用](https://arxiv.org/html/2405.19320v1) | 2024-05-30 | 偏好目标值的估计供在线或离线用。 2+2+2=6 | 标准完成 | 仅报告 |
| [时序高斯蒸馏同时测试语义与位姿](https://arxiv.org/html/2405.19321v1) | 2024-05-30 | 时序高斯蒸馏同时测试语义与位姿。 2+2+2=6 | 标准完成 | 仅报告 |
| [Nest 用检索置信控制草拟 span](https://arxiv.org/html/2405.19325v1) | 2024-05-30 | Nest 用检索置信控制草拟 span。 3+2+2=7 | 深入完成 | 仅报告 |
| [MAP-Neo 补配套训练数据与证据范围](https://arxiv.org/html/2405.19327v1) | 2024-05-30 | MAP-Neo 补配套训练数据与证据范围。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [显式规则查询与一般记忆分开](https://arxiv.org/html/2405.19328v1) | 2024-05-30 | 显式规则查询与一般记忆分开。 2+2+2=6 | 标准完成 | 仅报告 |
| [选择有辨识度的偏好采样](https://arxiv.org/html/2405.19332v1) | 2024-05-30 | 选择有辨识度的偏好采样。 2+2+2=6 | 标准完成 | 仅报告 |
| [生成与向量表示共用语言模型但不同头](https://arxiv.org/html/2405.19333v1) | 2024-05-30 | 生成与向量表示共用语言模型但不同头。 2+2+2=6 | 标准完成 | 仅报告 |
| [X-VILA 的离散语义与视觉直通路径](https://arxiv.org/html/2405.19335v1) | 2024-05-30 | X-VILA 的离散语义与视觉直通路径。 2+2+2=6 | 标准完成 | 仅报告 |
| [动态平滑度主张依状态模型假设](https://arxiv.org/html/2405.19036v1) | 2024-05-30 | 动态平滑度主张依状态模型假设。 2+2+2=6 | 标准完成 | 仅报告 |
| [DiffAug 扩充模型鲁棒对照](https://arxiv.org/html/2306.09192v2) | 2024-05-30 | DiffAug 扩充模型鲁棒对照。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [InstructRetro 新增 MT-Bench 及基线定位](https://arxiv.org/html/2310.07713v3) | 2024-05-30 | InstructRetro 新增 MT-Bench 及基线定位。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [MUDG 新增跨模态索引训练与消融](https://arxiv.org/html/2402.04416v2) | 2024-05-30 | MUDG 新增跨模态索引训练与消融。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [SLEB 把剪整层与 2:4 硬件成效分证](https://arxiv.org/html/2402.09025v2) | 2024-05-30 | SLEB 把剪整层与 2:4 硬件成效分证。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [知识边界评价新增提示语义保真诊断](https://arxiv.org/html/2402.11493v2) | 2024-05-30 | 知识边界评价新增提示语义保真诊断。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [双块长上下文扩展新增长位置压力测试](https://arxiv.org/html/2402.17463v2) | 2024-05-30 | 双块长上下文扩展新增长位置压力测试。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [CLIP-LoRA 的少样本同时对齐视觉与文本分支](https://arxiv.org/html/2405.18541v1) | 2024-05-30 | CLIP-LoRA 的少样本同时对齐视觉与文本分支。 2+2+2=6 | 标准完成 | 仅报告 |
| [同一个模型的提示草稿与硬件树预算](https://arxiv.org/html/2405.18628v1) | 2024-05-30 | 同一个模型的提示草稿与硬件树预算。 3+2+2=7 | 深入完成 | 仅报告 |
| [普通代码自修复分开监督生成和解释](https://arxiv.org/html/2405.18649v1) | 2024-05-30 | 普通代码自修复分开监督生成和解释。 2+2+2=6 | 标准完成 | 仅报告 |
| [反向图像检索区分识别锚点与回答证据](https://arxiv.org/html/2405.18740v1) | 2024-05-30 | 反向图像检索区分识别锚点与回答证据。 2+2+2=6 | 标准完成 | 仅报告 |
| [隐私推理的局部 WAN 运行边界](https://arxiv.org/html/2405.18744v1) | 2024-05-30 | 隐私推理的局部 WAN 运行边界。 2+2+2=6 | 标准完成 | 仅报告 |
| [图文组合检索将图内与候选间上下文分开](https://arxiv.org/html/2405.19226v1) | 2024-05-30 | 图文组合检索将图内与候选间上下文分开。 2+2+2=6 | 标准完成 | 仅报告 |

## 4. 证据与知识整合

### [Anthropic Python 0.27.0 的工具流服务正式路径](https://github.com/anthropics/anthropic-sdk-python/releases/tag/v0.27.0)

精确 0.26.2→0.27.0 #530。原 GitHub 发布 UTC 05-30T15:48:08Z，[PyPI 首工件](https://pypi.org/pypi/anthropic/0.27.0/json)15:48:52.615702Z，BJT 都为 05-30。工具路径移回常规 Messages、类型移出旧 beta 树并去掉固定 beta header；事件迭代器将原始流事件与 JSON 参数累积读出分开。Beta 的工具定义与调用结果分责已存在；只能从源和发布确认客户端接口，不能推出已测试任一第三方服务、工具授权或生产兼容。原新闻 16:30:49.335Z 和同系列 0.28.0 工件均属于后窗。 仅报告。

### [Llama Cookbook #547 改 CUDA 版本的 BF16 检查](https://github.com/meta-llama/llama-cookbook/pull/547)

PR 原页 05-29T21:34:56Z 开、23:31:41Z 合，都为北京时间 05-30，精确 head 7a8c52cb。移除 pkg_resources 包装下的 packaging 导入，CUDA release tuple 改为与字符串 11.0 比较，原 torch BF16 和 NCCL 门保留。比较语义是字典序，例 9.2 的纯字符串排序不能代替数值版本判断；这也不证明旧 CUDA 会通过其余门。证据仅静态改动，无实际 BF16/NCCL launch 或依赖矩阵验证。 仅报告。

### [Qwen1.5 #456 的 GCU 权重转换与调用样例](https://github.com/QwenLM/Qwen3/pull/456)

05-30T08:07:10Z [小时档](https://data.gharchive.org/2024-05-30-8.json.gz) 公共 fork PushEvent 38841290512 指 4d9b35e79，随后 PR 页面 08:16:51Z 创建，上游公开事件 38841617475 在 08:16:53Z；均属北京时间 05-30。五文件 620 行的精确差分提供指定 Qwen1.5‑14B‑Chat 的 TP=2 权重预处理、现有 tokenizer 和 ini 参数、Python 与厂商 native 库的调用样例。第三方库和设备前提须分别满足；同族 06-26 的后续提交与合入不是当日状态，不推新模型、实测性能或已运行。 仅报告。

### [千帆托管 SFT 的自动拼接入口](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2024年5月)

正式 2024 年 5 月更新记录在 05-30 模型训练行声明按数据量自动触发训练样本拼接，SFT/DPO 新增模型入口与 Prompt 工程 V2 的 CRUD 是同页不同能力。原详细 Packing 链接已迁移，未证 threshold、例间隔离 mask、EoS、有效长度、运行或提速。这里只用有限的平台设计披露，不将普通服务公告转成新的训练算法。 仅报告。

### [ChatGLM3 #1245 的 Transformers 固定版本](https://github.com/zai-org/ChatGLM3/pull/1245)

PR 原页 UTC 05-29T16:07:35Z 开、16:08:02Z 合，都是北京时间 05-30 的新日。确切 d13f0ab1 将 Transformers 从 >=4.41.0 改成 ==4.40.0，LangChain 下界从 0.2.0 提至 0.2.1，移除批请求 CLI 未使用的格式化函数。旧 vLLM/Torch 约束保留；只据静态兼容边界，不授能运行、具体回归因果或整个依赖矩阵。 仅报告。

### [二阶矩尺度、裁剪与视觉收敛](https://arxiv.org/html/2405.18498v1)

[原榜 New #14](https://web.archive.org/web/20240530030014id_/https://arxiv.org/list/cs/new#item14)，精确 2405.18498v1。§§3.1–3.2/4。作者在一阶更新里改变梯度二阶矩的指数缩放，再用统一的视觉训练和步长对照区分尺度控制与 clipping。只保有限数据、网络和训练设置的证据，不以统一写法证明所有优化器训练等价。 仅报告。

### [图推理所需的 Transformer 尺度](https://arxiv.org/html/2405.18512v1)

[原榜 New #20](https://web.archive.org/web/20240530030014id_/https://arxiv.org/list/cs/new#item20)，精确 2405.18512v1。§§3–4。按邻接、搜索和三角计数等图任务分开构造或给出资源下界，并比较训练过的 Transformer 与 GNN 在不同图规模/样本量的表现。任务编码、层数及数值模型限制定理适用域；大模型提示实验不是形式保证。 仅报告。

### [跨结构蒸馏的低频表示](https://arxiv.org/html/2405.18524v1)

[原榜 New #25](https://web.archive.org/web/20240530030014id_/https://arxiv.org/list/cs/new#item25)，精确 2405.18524v1。§3.2、§§4.1–4.4。异构教师和学生不用直接逐位置匹配原特征，先取共同低频表示再做对比蒸馏。作者在视觉数据和指定师生配对上换频带与损失，报告容量和精度，不能把收益独归低频或外推异构 LLM。 仅报告。

### [编码器推理的有界表示](https://arxiv.org/html/2405.18548v1)

[原榜 New #38](https://web.archive.org/web/20240530030014id_/https://arxiv.org/list/cs/new#item38)，精确 2405.18548v1。§§2–4 的可满足性与验证构造。问题是给定 encoder 后是否存在令分类性质成立的输入，区分编码器族、输入长度或数值条件下的可判定性和复杂度，不是让编码器答逻辑题的准确率。理论限制不用于实际服务漏洞或模型通用能力。 仅报告。

### [Wavelet 频带替换图像切块](https://arxiv.org/html/2405.18616v1)

[原榜 New #75](https://web.archive.org/web/20240530030014id_/https://arxiv.org/list/cs/new#item75)，精确 2405.18616v1。§§3–5。在像素或上层特征上做子带分解，按所需空间采样规格组合成 token，再对比传统 patch embedding 的图像任务和算量。分辨率/频带布局决定支出，视觉结果不等部署时延或通用感知无损。 仅报告。

### [受限自纠错的上下文数学模型](https://arxiv.org/html/2405.18634v1)

[原榜 New #86](https://web.archive.org/web/20240530030014id_/https://arxiv.org/list/cs/new#item86)，精确 2405.18634v1。§§2.1–4 模型把追加自评文本当作给定分布下的条件更新，证明建立在其观察与采样假设，并用合成数据核对方向。保留可能不改进的条件；不使用与风险规避有关的实验细节，不以理论假设证明生产对话自纠。 仅报告。

### [对象幻觉用对比数据调训](https://arxiv.org/html/2405.18654v1)

[原榜 New #96](https://web.archive.org/web/20240530030014id_/https://arxiv.org/list/cs/new#item96)，精确 2405.18654v1。§§2–4.4。以图片内容为条件构建可见/不可见对象的对照，训练目标和多个幻觉评价分开。对照保留非幻觉任务，收益限视觉数据、匹配采样和现有 judge。不能把低幻觉评分当外部世界核验。 仅报告。

### [双 decoder 的跨模态交接](https://arxiv.org/html/2405.18669v1)

[原榜 New #103](https://web.archive.org/web/20240530030014id_/https://arxiv.org/list/cs/new#item103)，精确 2405.18669v1。§§3–4/Fig1。各模态沿原 decoder 的时间索引自回归，隔层跨注意连接，过投影并由门控制另一流输入，改变与单流合并的交接。ASR 与 TTS 在不同输出方向报率，固定 backbone/编码器和采样方案，不把一套交接当全模态同质量流式。 仅报告。

### [场景条件约束动作生成](https://arxiv.org/html/2405.18700v1)

[原榜 New #122](https://web.archive.org/web/20240530030014id_/https://arxiv.org/list/cs/new#item122)，精确 2405.18700v1。原条件编码、去噪和 ablation。把观察到的人体与场景关系作为分支条件，与更少条件的运动生成比较。只保已测室内动作任务的几何和运动读数，不推真实机器人安全或物理必然性。 仅报告。

### [真实 FP8 与模拟位宽的训练干预](https://arxiv.org/html/2405.18710v1)

[原榜 New #127](https://web.archive.org/web/20240530030014id_/https://arxiv.org/list/cs/new#item127)，精确 2405.18710v1。§§3.1–3.2/4、Fig3–4、Alg1。单列 nanoGPT+MS-AMP 的真实 FP8 训练和选择性模拟截窄矩阵乘法，残差/attention 的较高精度路径另保。指数范围与尾数刻度、训练 loss 与 sharpness 指标分别看。某配置损失抬升或早发不稳定不授所有低精度训练阈值。 仅报告。

### [内部一致性校准推理输出](https://arxiv.org/html/2405.18711v1)

[原榜 New #128](https://web.archive.org/web/20240530030014id_/https://arxiv.org/list/cs/new#item128)，精确 2405.18711v1。§§2.2、3.1–3.2、4。检查不同内部层/候选读出的可观测一致性，单独校准所测推理题的置信信号。读出、分类标签和实际过程分开，内部一致不证明推理真实，采样预算和任务类别可改变收益。 仅报告。

### [CoPE 以查询条件累计位置](https://arxiv.org/html/2405.18719v1)

[原榜 New #133](https://web.archive.org/web/20240530030014id_/https://arxiv.org/list/cs/new#item133)，精确 2405.18719v1。§4/Eqs3–9/Appendix B、§5.1–5.5。每 query 对可见键求软计数，从目标位置向当前查询累计；把上界截断后的非整数距离转换成位置 logit，再加到原内容分数。Eq5/8 的 ceil/floor 系数与 App.B 代码用小数部作 ceil 权重不一致，书稿只采代码界定的插值语义。合成 copy/count、WikiText103 和代码模型分开，未缩小可见键或解除二次交互。 整合 · MODEL-LONG-CONTEXT · [Ch22 位置有效性](../../../../books/part-02-model/22-long-context.md#共同前提先验证目标距离上的位置有效性)。

### [用解释探针做检索与查询诊断](https://arxiv.org/html/2405.18727v1)

[原榜 New #138](https://web.archive.org/web/20240530030014id_/https://arxiv.org/list/cs/new#item138)，精确 2405.18727v1。§§3.1–3.4、5。探针分数用于是否补检索以及何时从回答改写搜索语句，还对控制项做消融。仅采受控问答的检索触发、代价和准确率，探针分数不是事实标签，不把受控模型路径泛化。 仅报告。

### [离线扩散策略分别核保守与提议](https://arxiv.org/html/2405.18729v1)

[原榜 New #139](https://web.archive.org/web/20240530030014id_/https://arxiv.org/list/cs/new#item139)，精确 2405.18729v1。原偏好动作目标、Policy extraction 和有限离线环境对照。训练时增加对高值动作的权重并使用已有容量/分布约束，支持范围小或值估计偏时须回到离线对照。良性基准的累计回报不是在线权限或实景安全。 仅报告。

### [差分隐私微调的噪声作用范围](https://arxiv.org/html/2405.18776v1)

[原榜 New #166](https://web.archive.org/web/20240530030014id_/https://arxiv.org/list/cs/new#item166)，精确 2405.18776v1。§§3.1、4.3、5.1。将拟更新参数/有效子空间与噪声维度分开，比较句子分类同预算的效用、机制假设和梯度裁剪依赖。只采作者记录的防守性聚合指标，不推出任意模型、数据和合成输入的隐私。 仅报告。

### [偏差认证先给人口和统计条件](https://arxiv.org/html/2405.18780v1)

[原榜 New #167](https://web.archive.org/web/20240530030014id_/https://arxiv.org/list/cs/new#item167)，精确 2405.18780v1。原 certification 及人口切片验证。用测定分布和误差约束区分模型平均差异、样本置信和阈值证成。仅在披露的有限群体/采样和置信前提，实践不自动达到公平，不采操弄提示。 仅报告。

### [掩码和 LayerNorm 改变表示收缩](https://arxiv.org/html/2405.18781v1)

[原榜 New #168](https://web.archive.org/web/20240530030014id_/https://arxiv.org/list/cs/new#item168)，精确 2405.18781v1。§§3.2–3.3、4.1–4.4、5。在简化自注意递推中区分可见边对表示混合和逐 token 归一化对方向的作用，再于有限网络数值观察检验。数学前提包括已有结构和读数定义，不推真实长上下文保证。 仅报告。

### [后训练稀疏同时控制掩码和校准](https://arxiv.org/html/2405.18810v1)

[原榜 New #186](https://web.archive.org/web/20240530030014id_/https://arxiv.org/list/cs/new#item186)，精确 2405.18810v1。§§3.1–3.2、4.1–4.3。在校准损失约束下调稀疏元素、结构及有限补偿训练并看消融。视觉数据/架构和硬件稀疏路径是不同条件，压缩率不等 kernel 跳过或端到端吞吐。 仅报告。

### [MoNDE 把冷专家执行放在容量层](https://arxiv.org/html/2405.18832v1)

[原榜 New #196](https://web.archive.org/web/20240530030014id_/https://arxiv.org/list/cs/new#item196)，精确 2405.18832v1。§§3.1–3.4/Fig4/Eqs1–6、§§4.1–4.4/Figs5–8。原模型先选专家，按当前激活负载及设备带宽把高计算量部分搬权重交 GPU，其余只送激活到近存执行，再在 GPU combine。两条路径都计同步和返回，近存效率受专家命中、批次、带宽和复用主导。作者用真实 A100 profile 与近存模型、28nm 综合，证据不是完整现货 CXL 装机。Ch54 已有容量侧执行和不同热分配，留具体对照于报告。 仅报告。

### [多模态表示诊断要分拓扑和相似](https://arxiv.org/html/2405.18867v1)

[原榜 New #216](https://web.archive.org/web/20240530030014id_/https://arxiv.org/list/cs/new#item216)，精确 2405.18867v1。§§III–IV 的 CLIP/CLOOB 比较分开 modality gap、局部与全局有效维度及下游得分；表示靠近时部分下游不相应变好。用所测投影、拓扑统计、固定模型及任务给反例，不支持直接跨模态互换。 仅报告。

### [冻结扩散用输入噪声作优化变量](https://arxiv.org/html/2405.18881v1)

[原榜 New #227](https://web.archive.org/web/20240530030014id_/https://arxiv.org/list/cs/new#item227)，精确 2405.18881v1。§§2–4、附录消融。固定生成器与连续评分，改初始噪声而不更新模型权重，同时对大偏离的噪声约束。仅比较良性图像条件下的评分、样本分布及额外梯度代价，不以 reward 上升认证人效或分布质量。 仅报告。

### [用低秩低精度表示近似权重矩阵](https://arxiv.org/html/2405.18886v1)

[原榜 New #230](https://web.archive.org/web/20240530030014id_/https://arxiv.org/list/cs/new#item230)，精确 2405.18886v1。§§2–5.1。比较低秩和量化同时施加于权重分解的近似误差与所测零样本任务，分别结算因子与残差精度、推理执行接口。压缩误差受矩阵谱和 rank 限制，不等服务 kernel 已实测提速。 仅报告。

### [推理文本归因的条件反证](https://arxiv.org/html/2405.18915v1)

[原榜 New #245](https://web.archive.org/web/20240530030014id_/https://arxiv.org/list/cs/new#item245)，精确 2405.18915v1。§§2.1–2.4、3–4。用任务中可控的信息增删和定位对照，把答案是否借助显式中间文本与文本边是否改变输出区分。限所测任务、归因定义及因果干预强度，不能将自然语言 CoT 当完整计算轨迹。 仅报告。

### [重复排序影响偏好训练样本](https://arxiv.org/html/2405.18952v1)

[原榜 New #260](https://web.archive.org/web/20240530030014id_/https://arxiv.org/list/cs/new#item260)，精确 2405.18952v1。§§3.1–3.3、4/Tables1–2。在同 prompt 的多候选上重复收集排序，再按偏好一致性形成训练子集。ORPO 循环不是额外投票本身的唯一因果，采样分母、语言评价及相同基座各自限制。 仅报告。

### [EasyAnimate 补切片视频编码与结构说明](https://arxiv.org/html/2405.18991v1)

[原榜 New #280](https://web.archive.org/web/20240530030014id_/https://arxiv.org/list/cs/new#item280)，精确 2405.18991v1。§§2.1–2.2/Figs2–3、3–5。视频 VAE 分段消费编码、DiT 管序列时空建模，固定数据清洗/训练和模型来读长视频比较。区分切片峰值、段间时间边界和可生成帧数，不由演示断言任意时长一致。05-29T03:20:33Z 官方 v1 发布说明已有 PixArt motion 模块和时序 attention；本日只认技术原文确认的 Slice VAE 细节与对应对照。不访问返回 401 的模型历史。 仅报告。

### [矛盾外部证据与已有知识的评价](https://arxiv.org/html/2405.19010v1)

[原榜 New #291](https://web.archive.org/web/20240530030014id_/https://arxiv.org/list/cs/new#item291)，精确 2405.19010v1。§§3–6.3。用替换或组合外部事实构造对照，区别资料注入后保持原答、遵从新证据和成功综合。原因也受检索支撑、样本与模型条件影响，不能用排名反推内部知识库或授权。 仅报告。

### [BLSP-KD 对齐语音条件下的语言输出](https://arxiv.org/html/2405.19041v1)

[原榜 New #309](https://web.archive.org/web/20240530030014id_/https://arxiv.org/list/cs/new#item309)，精确 2405.19041v1。§§3.1–3.3/Figs1–3、§4/T1。用文字输入产生教师 next-token 分布，训练语音 adapter 和仅作用语音 token 的 LoRA。CFormer 对齐特征，分别测下游 ASR/语言任务，不用语音保真替代原文字能力。 仅报告。

### [三值端侧计算的表示和硬件分开](https://arxiv.org/html/2405.19065v1)

[原榜 New #321](https://web.archive.org/web/20240530030014id_/https://arxiv.org/list/cs/new#item321)，精确 2405.19065v1。原载体、RISC-V 指令扩展及能耗对照。算子在三值打包表示上执行，软件改写和硬件成本分别测，不以 ternary 位宽的算术容量推量产功耗或任意网络准确率。 仅报告。

### [模型编辑用锚点路由分配适配器](https://arxiv.org/html/2405.19086v1)

[原榜 New #330](https://web.archive.org/web/20240530030014id_/https://arxiv.org/list/cs/new#item330)，精确 2405.19086v1。§§3.1–3.2/Fig2、4.2–4.3/Tables1–2。已请求的编辑分给带知识锚点的稀疏 adapter，比较批内、连续编辑和邻近知识保持，不把正确召回、未改样本和路由均衡合成同一指标。只限所测编辑对象和 checkpoint。 仅报告。

### [长图注评价分开覆盖与错误](https://arxiv.org/html/2405.19092v1)

[原榜 New #332](https://web.archive.org/web/20240530030014id_/https://arxiv.org/list/cs/new#item332)，精确 2405.19092v1。§§3.1–3.2、4.1–4.2、5。将细粒度图注评价对准图像实体、属性与关系，并用另建训练数据核模型变化。匹配和人工对照受任务/检测器/语言限制，不用细节丰富当视觉真实。 仅报告。

### [离线 KL 对齐的单轨迹估计](https://arxiv.org/html/2405.19107v1)

[原榜 New #342](https://web.archive.org/web/20240530030014id_/https://arxiv.org/list/cs/new#item342)，精确 2405.19107v1。§§3.1–3.3、4.1。用固定离线候选的轨迹信息构造 KL 正则策略目标，推导区分估计误差和训练实现，比较有限模型/数据事实性与偏好表现。无在线探索结论，不泛化原样本支持。 仅报告。

### [用图结构诊断计划路径](https://arxiv.org/html/2405.19119v1)

[原榜 New #346](https://web.archive.org/web/20240530030014id_/https://arxiv.org/list/cs/new#item346)，精确 2405.19119v1。§§3.1–3.2、4.1–4.2 与实验。按状态/动作依赖对比语言计划和额外图工具，分别追图已给或提取、路径可行性及任务执行。只采良性任务，与执行许可、自然语言意图完整性分开。 仅报告。

### [对图注的 token 置信另做校准](https://arxiv.org/html/2405.19186v1)

[原榜 New #373](https://web.archive.org/web/20240530030014id_/https://arxiv.org/list/cs/new#item373)，精确 2405.19186v1。§§3.1–3.2 与实验。将原生成读数和外部视觉线索作为元分类器输入，分别检查对象级标签和普通文本变化。原模型置信、标注标准和部署实际检测器不能彼此代签。 仅报告。

### [扩散用于长轨迹合成及校正](https://arxiv.org/html/2405.19189v1)

[原榜 New #376](https://web.archive.org/web/20240530030014id_/https://arxiv.org/list/cs/new#item376)，精确 2405.19189v1。§§4.1–4.3、5.1–5.2。通过扩散产生或校正多步轨迹候选，再在受控离线任务检验连贯与利用。生成的轨迹分布、真实转移动力学和实际执行单独，理论限制依原噪声/可观测条件。 仅报告。

### [VideoTree 的按查询选择帧预算](https://arxiv.org/html/2405.19209v1)

[原榜 New #383](https://web.archive.org/web/20240530030014id_/https://arxiv.org/list/cs/new#item383)，精确 2405.19209v1。§§3.1–3.3/Fig2、§5/Table1。同视频先宽覆盖分簇，再按查询相关性加深少数节点，将分层选帧/送模型和回答评价分开。EgoSchema等只证固定预算与模型组合，忽略片段的覆盖风险和额外 scoring 不消失。 仅报告。

### [机器遗忘先选独立重训参照](https://arxiv.org/html/2405.19211v1)

[原榜 New #385](https://web.archive.org/web/20240530030014id_/https://arxiv.org/list/cs/new#item385)，精确 2405.19211v1。原实验和指标。以留忘、保留和模型对照观测评测结构，避免把单次记忆问答和真实去除当同一资格。只采一般的汇总评估、数据和原模型边界，不含重提取或规避过程。 仅报告。

### [边缘先按信心决定继续路径](https://arxiv.org/html/2405.19213v1)

[原榜 New #387](https://web.archive.org/web/20240530030014id_/https://arxiv.org/list/cs/new#item387)，精确 2405.19213v1。§§3–6/Fig4。轻前端和后端按训练目标共同作用，在边缘可满足阈值时先返回并通知后端，区分网络传输、资源与全量准确率。只保固定视觉任务的正向系统比较，不复述不可靠链路上的安全绕行，也不推生产 SLO。 仅报告。

### [冻结扩散用内部坐标做受控编辑](https://arxiv.org/html/2405.19237v1)

[原榜 New #398](https://web.archive.org/web/20240530030014id_/https://arxiv.org/list/cs/new#item398)，精确 2405.19237v1。只用 §4.3、§5.1/Table1 良性风格场景。用固定概念对照比较定位并移除神经元的输出变化，分别观察目标概念和普通生成的保持。在所测图像条件下不证明唯一表征、版权合格或普适不可恢复。 仅报告。

### [无线机器人协同推理的切分费用](https://arxiv.org/html/2405.19257v1)

[原榜 New #406](https://web.archive.org/web/20240530030014id_/https://arxiv.org/list/cs/new#item406)，精确 2405.19257v1。§§2.1–2.4、3.1 与实验/Tables1–2。把分层流水和各算子内的并行交接同读，实验用指定视觉模型、无线链路和若干设备对比通信、时间和能耗。限正常评估，不移植实景控制或任意环境能力。 仅报告。

### [Speculative Cascades 验证事先定义的逐位置级联](https://arxiv.org/html/2405.19261v1)

[原榜 New #408](https://web.archive.org/web/20240530030014id_/https://arxiv.org/list/cs/new#item408)，精确 2405.19261v1。§§3.1–3.3、4.1–4.2/Eq6/Alg4–5、§6/Fig2/Table2。只保持在相同词表和有效前缀下预先定义的二值 q/p 级联分布；acceptance/residual 用该分布，遇拒弃未支持后续。批量 target 让 Diff 可见两侧概率并承担所有执行成本。原 T5 翻译和摘要只支持有限 quality–latency 权衡。写入 Ch48。 整合 · INFER-SPECULATIVE-DECODING · [Ch48 接受函数](../../../../books/part-05-inference-system/48-speculative-decoding.md#接受函数粒子与响应级仲裁改变不同的-law)。

### [弱模型搜索与强模型交接](https://arxiv.org/html/2405.19262v1)

[原榜 New #409](https://web.archive.org/web/20240530030014id_/https://arxiv.org/list/cs/new#item409)，精确 2405.19262v1。§§3.2、4.1、5.2。用小模型的偏好打分/搜索形成候选，并比较强模型读取和直接生成。只采正常对话任务的目标与预算，分开评分模型、搜索覆盖和独立最终质量，不能以小模型意见充当人类偏好。 仅报告。

### [多源普通代码数据的后见指令构造](https://arxiv.org/html/2405.19265v1)

[原榜 New #410](https://web.archive.org/web/20240530030014id_/https://arxiv.org/list/cs/new#item410)，精确 2405.19265v1。§§2.1–2.5/Figs2–4、3.1。分别记录来源代码、生成指令与普通理解任务，在同家族对照组合及数据清理。已公布样例和 benchmark 松紧不证明无污染或通用代码可靠；只用良性编程/理解集。 仅报告。

### [RISC-V 小核推理的显式内存切块](https://arxiv.org/html/2405.19284v1)

[原榜 New #419](https://web.archive.org/web/20240530030014id_/https://arxiv.org/list/cs/new#item419)，精确 2405.19284v1。原 Snitch 集群、矩阵分块和放置章节与实验。每 cluster 先把块从远端层搬到本地 scratchpad 再做向量/矩阵，区分 ViT 与 GPT 的数据形状、RISC-V 能力与模拟时钟/平台评估。硅上已有组件不表示整组端到端都已实测。 仅报告。

### [字节翻译的多尺度上下文](https://arxiv.org/html/2405.19290v1)

[原榜 New #421](https://web.archive.org/web/20240530030014id_/https://arxiv.org/list/cs/new#item421)，精确 2405.19290v1。§§2–3.2、4.1–4.3。保持字节 token 对生僻序列的输入接口，再以多尺度聚合补充词内与更远上下文，单独查看高低资源翻译、语言方向与序列成本。不能由基准 BLEU 推任意 byte-only 模型质量或时延。 仅报告。

### [按前缀截取视觉 Query 的 token 预算](https://arxiv.org/html/2405.19315v1)

[原榜 New #436](https://web.archive.org/web/20240530030014id_/https://arxiv.org/list/cs/new#item436)，精确 2405.19315v1。§§2–2.1/Fig2、3.1–3.3/Table1、§4.3。训练在同一 query transformer 中随机保留前 m 个输出，运行按预算使用嵌套前缀，固定 LLaVA 基座比较 576→256 等工作点。多任务平均不代表每任务可缩，输出长度也不代表视觉编码全费相同。 仅报告。

### [偏好优化保留奖励不确定性](https://arxiv.org/html/2405.19316v1)

[原榜 New #437](https://web.archive.org/web/20240530030014id_/https://arxiv.org/list/cs/new#item437)，精确 2405.19316v1。§§2.1–2.3、3.1–3.3 与实验。先将偏好对拟合为 reward，再对支持不足的候选加入保守权重，不能从拟合均值直接保证分布外目标。区分原奖励、统计不确定性和人评，限训练任务/模型。 仅报告。

### [偏好目标值的估计供在线或离线用](https://arxiv.org/html/2405.19320v1)

[原榜 New #439](https://web.archive.org/web/20240530030014id_/https://arxiv.org/list/cs/new#item439)，精确 2405.19320v1。§§2–3.1、4/Figs1–2。改变对策略高值或低值的额外激励以控制探索或外推，合成 bandit 验样本条件，LLM 的给定偏好与比较指标另读。离线与在线的收集机会不相等，学习保证只在原假设。 仅报告。

### [时序高斯蒸馏同时测试语义与位姿](https://arxiv.org/html/2405.19321v1)

[原榜 New #440](https://web.archive.org/web/20240530030014id_/https://arxiv.org/list/cs/new#item440)，精确 2405.19321v1。§§3.2–3.4/Fig2、4.1–4.3。高斯表示按时间维持位置并消费二维教师的动态语义表示，分别比较跟踪/编辑和资源开销。只保原合成或受控视频与视角，不能代替真实姿态和绝对语义真值。 仅报告。

### [Nest 用检索置信控制草拟 span](https://arxiv.org/html/2405.19325v1)

[原榜 New #442](https://web.archive.org/web/20240530030014id_/https://arxiv.org/list/cs/new#item442)，精确 2405.19325v1。§§2.2、3.1–3.3/Fig1，§4。分别核近邻分布插值、可采 span 和带宽松参数的混合评分验证，模型隐藏向量参与查找的是检索侧。宽松接受不是严格 target-law；引用具体来源也不保证整段事实可证。只在原数据、检索库及预算中读生成与引文。 仅报告。

### [MAP-Neo 补配套训练数据与证据范围](https://arxiv.org/html/2405.19327v1)

[原榜 New #444](https://web.archive.org/web/20240530030014id_/https://arxiv.org/list/cs/new#item444)，精确 2405.19327v1。§§3–5、benchmark 与数据构成表。该技术报告把 tokenizer、Matrix 数据清理、训练 stages 与权重身份分开，按原表的 base/chat、对照预算和透明度区间解读。作者 HF 组织早期发布账与 Matrix 日期 05-08 定先前工件。本文只给精确的正文定义、各数据阶段以及可读的对照，不把模型或 Matrix 重发为首次工件；早 base 历史 401 处停止。 仅报告。

### [显式规则查询与一般记忆分开](https://arxiv.org/html/2405.19328v1)

[原榜 New #445](https://web.archive.org/web/20240530030014id_/https://arxiv.org/list/cs/new#item445)，精确 2405.19328v1。§§3.1–4/Fig1、5.1–5.3/Figs2–3。普通结构化模拟中规则检索是独立输入，观察正常合作行动、不同规则标注者和人口变化。不会把模拟遵从变成工具执行授权或真实合规评价。 仅报告。

### [选择有辨识度的偏好采样](https://arxiv.org/html/2405.19332v1)

[原榜 New #447](https://web.archive.org/web/20240530030014id_/https://arxiv.org/list/cs/new#item447)，精确 2405.19332v1。§§3.1–3.3、§4/Fig2/Table1。在在线偏好循环显式给当前未知回复采样机会，用长度控制胜率及固定模型比较。探索占用请求预算且受 judge/迭代规则限制，不给任意偏好真实或稳定训练。 仅报告。

### [生成与向量表示共用语言模型但不同头](https://arxiv.org/html/2405.19333v1)

[原榜 New #448](https://web.archive.org/web/20240530030014id_/https://arxiv.org/list/cs/new#item448)，精确 2405.19333v1。§§3.1–3.2/Fig1、4.1–4.3/Tables1–3。模型以聚合视觉及文本 embedding 路径做检索，另以 decoder 做文字生成，多阶段目标和接口各算。检索排名与生成事实性没有相同验收。 仅报告。

### [X-VILA 的离散语义与视觉直通路径](https://arxiv.org/html/2405.19335v1)

[原榜 New #450](https://web.archive.org/web/20240530030014id_/https://arxiv.org/list/cs/new#item450)，精确 2405.19335v1。§§2.1–2.2/Figs2–3、3.1–3.3。多输入接预训 LLM，生成解码同时消费文本空间与视觉 embedding highway，测语义与视觉保持。仅受测模态头和任务，不能把直通当全部时空条件或跨模态互换。 仅报告。

### [动态平滑度主张依状态模型假设](https://arxiv.org/html/2405.19036v1)

[原榜 Cross #490](https://web.archive.org/web/20240530030014id_/https://arxiv.org/list/cs/new#item490)，精确 2405.19036v1。Cross #490 的原理论及数值例。把历史贡献随时间变化的可估计函数与固定表示规模分开，讨论两类模型对受限动态平滑度的误差。有限函数族/数值构造不提供长窗语言模型真实对等或运行成本保证。 仅报告。

### [DiffAug 扩充模型鲁棒对照](https://arxiv.org/html/2306.09192v2)

[原榜 Replacement #544](https://web.archive.org/web/20240530030014id_/https://arxiv.org/list/cs/new#item544)，精确 2306.09192v2；[前版](https://arxiv.org/html/2306.09192v1)。v1 已有去噪辅助分类和 ImageNet/CIFAR 感知含噪数据；v2 §§3–4/Tables1–4/Fig3 正式加入训练时 clean/noisy/单步估计 clean 的配比和近分布 OOD 分类分组。只采良性质量和受控样本，区别额外扩散样本/计算费用与预测校准，不声称原分类器未见数据。 仅报告。

### [InstructRetro 新增 MT-Bench 及基线定位](https://arxiv.org/html/2310.07713v3)

[原榜 Replacement #567](https://web.archive.org/web/20240530030014id_/https://arxiv.org/list/cs/new#item567)，精确 2310.07713v3；[前版](https://arxiv.org/html/2310.07713v2)。v2 已有 retro-fitted encoder/decoder 和训练后关闭检索的对照。v3 §5.5/App.D/T11 新列 MT-Bench 分域汇总，将短问答表和 InstructGPT/NeoX 规模/预算另读。各模型基础训练量、评审与生成条件不同，不给新架构或检索本体因果。 仅报告。

### [MUDG 新增跨模态索引训练与消融](https://arxiv.org/html/2402.04416v2)

[原榜 Replacement #627](https://web.archive.org/web/20240530030014id_/https://arxiv.org/list/cs/new#item627)，精确 2402.04416v2；[前版](https://arxiv.org/html/2402.04416v1)。v1 已有以配对检索缓解 text/image 域差。v2 §3.1/Fig4 引入以文本/图像对训练 paired k-means 比普通 k-means，独立观察 recall、设置 nprobe、延迟与量化程度，§3.2/Appendix 加自适应 text augmentation。不能从查找召回认证下游开放域，11 数据集和几何假设限原方法。 仅报告。

### [SLEB 把剪整层与 2:4 硬件成效分证](https://arxiv.org/html/2402.09025v2)

[原榜 Replacement #638](https://web.archive.org/web/20240530030014id_/https://arxiv.org/list/cs/new#item638)，精确 2402.09025v2；[前版](https://arxiv.org/html/2402.09025v1)。v1 已有按冗余去整层。v2 Figs2–3 和 Tables1–3 添加 2:4/通道删减/整块跳过比较及 70B 双 A100 吞吐和 prefill 时延。矩阵规模上的加速不外推单请求，计 PPL/zero-shot 损失、GPU count 与离线剪枝成本，保小稀疏度工作点条件。 仅报告。

### [知识边界评价新增提示语义保真诊断](https://arxiv.org/html/2402.11493v2)

[原榜 Replacement #645](https://web.archive.org/web/20240530030014id_/https://arxiv.org/list/cs/new#item645)，精确 2402.11493v2；[前版](https://arxiv.org/html/2402.11493v1)。v1 已用对照提示估模型对事实的可观察边界；v2 §§2.1–2.3/Table1 及局限补了弱模型优化后提示有时变义、可观察成功率与知识边界的不同口径。仅采普通事实评测的误差与样本角色，不含找可利用输入的步骤。 仅报告。

### [双块长上下文扩展新增长位置压力测试](https://arxiv.org/html/2402.17463v2)

[原榜 Replacement #654](https://web.archive.org/web/20240530030014id_/https://arxiv.org/list/cs/new#item654)，精确 2402.17463v2；[前版](https://arxiv.org/html/2402.17463v1)。v1 已有不训练的 dual-chunk attention 及先前 chunk 布局。v2 Tables3–4 与 Figs6–8 加入 Mistral 192k needle 压力、Llama2/Together 的 passkey 和位置矩阵示例。压力任务固定对照与长窗应用能力分开，系统内存和完整任务另测。 仅报告。

### [CLIP-LoRA 的少样本同时对齐视觉与文本分支](https://arxiv.org/html/2405.18541v1)

同期 New #34，精确 2405.18541v1。原 v1 §§3–5/Table 1–2 用固定超参数在视觉、文本编码器注意力上做低秩残差，和提示、adapter、线性探测分别比较；ImageNet 16-shot 单 A100 80GB训练时间与11数据集3种子的准确率不是同分母，表内设置不批准所有数据、rank、零样本或部署收益。既有 Ch30 的低秩适配路径不改，保本次多数据集和计时边界。CVPRW 六月为后到正式出版角色。 作者仓最早对象保留 04-14 authored 日期而首次 main 对象的 committer 是 05-30T00:35:21Z，两个时间不直接等于 public event。精确原榜与 DOI 共同支持本窗技术正文，后到月份不反推公开。

### [同一个模型的提示草稿与硬件树预算](https://arxiv.org/html/2405.18628v1)

同期 New #83，精确 2405.18628v1。原 v1 §§3.1–3.3/4.1–4.3/5.1–5.4、Table 1/Figs.6–8。用附加的可训 prompt embeddings 预估不同未来位置，再让已有模型验证候选，按设备模型和条件概率选择稀疏树工作量。A100-40GB/RTX4090、所列 MobileLLaMA/Vicuna 在相应设置的接受长度、时延、训练和内存分别验，极小参数增量不等端到端额外显存同幅下降，不补发布外的效果。Ch48 已承接草稿生成、树预算与核验，报告保单模型结构、原测量及适用条件。 作者维护仓在 05-24 起已有训练材料 Git 对象与演示说明，05-30 的 README 功能是补版面和引用，不据提交时钟推旧对象当时是否可见。此处只以当窗原表支持 hardware budget、接受和场景对照，不主张这一实现全球最早。

### [普通代码自修复分开监督生成和解释](https://arxiv.org/html/2405.18649v1)

同期 New #92，精确 2405.18649v1。原 v1 §§2.1–2.3/3/4.1/4.4、Tables 1–3。在普通编程题固定执行测试下配对错误与修正解，SFT／反馈优化用不同角色；Author oracle 过滤与 Pass@k 及反馈文字解释质量分开。各基准、同模型与调用预算限制，不能由通过现有测试获全语义正确或真实权限。仅报有界良性验证结果。

### [反向图像检索区分识别锚点与回答证据](https://arxiv.org/html/2405.18740v1)

同期 New #145，精确 2405.18740v1。原 v1 §§3.1–3.2/4.1–4.4、Table 1/Figs.4–5 和 App.A.1.3/A.1.5。仅采用 INFOSEEK 普通公开物件与建筑：视觉原题、补反检索结果与文本给出 oracle 实体的对照区分识别入口缺失和给定名称后的问答。人工仅检查样本中的检索文字是否已含答案，搜索频度只是曝光代理，而且不同骨干消费截图能力不同；不赋予闭源参数记忆的直接证明、无污染结论或隐私授权。Ch76 已分取证和消费，保一次观察。

### [隐私推理的局部 WAN 运行边界](https://arxiv.org/html/2405.18744v1)

同期 New #148，精确 2405.18744v1。原 v1 §§4.1–4.4/5/6。在作者限定参与方与威胁假设下，比较公开模型信息、私密输入和模型状态各分支的线性与非线性代价，区分离线预备与在线逐 token、首段与续段和实测网络条件。只保协议责任和作者 aggregate 的运行对照，不转述攻击、重构或可操作安全细节，不将少于三秒当通用端到端、并发 SLA 或独立密码证明。

### [图文组合检索将图内与候选间上下文分开](https://arxiv.org/html/2405.19226v1)

同期 New #393，精确 2405.19226v1。原 v1 §§3.1–3.4/4.1–4.3、Tables 1–3。用轻量多尺度适配、图文协同监督及候选图间 context encoder 分工，所列 IMAGECODE 和 MMVP-VLM 的零样本、微调、同候选分母不混，模型开销和候选规模绑定。留复杂描述组合的局部对照，不主张可替换线上通用视觉检索。

## 5. 缺口与下一步

以下为本窗终态保留项，不用于正面证据、Books 或无遗漏断言。只有对应材料或授权到达后才定点重开。

- OpenAI、Anthropic、Google Research、FAIR、Kimi、Z.ai、百度文心与 MiniMax 的同期完整研究目录仍缺。见 §2 已查的历史页、当前入口和工程切片；补充 05-30 期间的原厂技术页或可绑定版本的官方记录时，仅重开相应来源。OpenAI 具名调查的正式日期已用官方 RSS 补明。若将其另作技术候选，需可核的独立抽样分母或可比较的防守系统评价；当前五例描述保持在来源层。
- Seed 的旧技术目录实际少 5 篇论文和 29 条博客，需要原厂可用目录或具名日事件再检查。EasyAnimate 与 MAP-Neo 的模型 HF 历史有 401，足以定首公开的原厂固定权重历史或作者可用原件出现时，仅重开对应版本角色。已证原榜技术本文的局部结论继续有效。
- 腾讯混元整源与已识别同身份维持用户停止；本日无请求。停止的 Google 论文原件也未访问；须用户明确解除目标范围或提供适用合法原件才定点重开。
- [UTA 精确 2405.19009v1](https://arxiv.org/html/2405.19009v1) 确在 New #290。较早 TMLR 排印线索的同题作者可定位，[OpenReview](https://openreview.net/forum?id=JkFEVbW6wE) 遇 ChallengeRequired 且原 PDF 403 后停止。早期正文和可核公开日期欠缺，无法据 05-30 版确定是首次或新增，不给候选 或 Books；需由用户提供获准的当期可读原件或正式授权后，按原版与此版差额重开本条。

## 6. 复核

复核者：/root（非本日作者）

结论：通过

- /root 完成首批准入校准，独立核了 Ch48 exact-v1 §§4.1–4.2/Eq6/Algs4–5/Remark2、写前及实际盘面写后，只在接受及仲裁节前插入一段和标记 SF-2024-ARXIV-2405-19261。实际 44130804→2265b184，保留原解释路径和 index 95a8d6ab。
- /root 完成 Ch22 CoPE exact-v1 §4/Eqs3–9/Appendix B 与 §5 的写前及写后查验。实际 fce62646→b3da8bd3，单段和标记 SF-2024-ARXIV-2405-18719，与另一处既有 SSM 段并存，index 15e61393 未变。报告保留公式与附录实现疑点，书稿采用机制及边界。
- 独立复算两份同期原榜的 823 个唯一身份、三栏目角色与前一日控制。逐项核 72 个家族的时间、来源身份、证据和 Books 结论，按来源与主题核补重要修订和代表性排除。发现 N34、N83、N92、N145、N148、N393 需补，作者补写后定点回查原件与相关段。N290 的早期技术原件访问未获，保持 §5。CoPE 的当窗 v1 公式疑点保留，本窗不采用后到版。V3、候选表与正文配对、本地链接和两侧空白检查通过。
- 作者定点校正。现存官方 RSS 已经实际复核 05-30 10:00Z 为条目发布时钟，并同当时档 17:38:17Z 核对，不移动原 72 个候选。具名调查只关闭来源日期差，不接入 Books。独立重验官方 RSS 的同标题、link、GUID 和 `Thu, 30 May 2024 10:00:00 GMT`，确认北京时间 05-30 18:00，在本报告窗口。另读 17:38:17Z 的当时原文，确认为后续可见上界。五例及外部分级无监测分母和守方对照，保具名来源记录。定点复核通过。
