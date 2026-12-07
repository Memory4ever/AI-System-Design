# Daily Research — 2024-06-06

**规范：** V3
**窗口：** 2024-06-05 ～ 2024-06-05
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T10:08:00+08:00

## 1. 结论

- SpecExec 由草稿选预计算位置，再沿真实前缀使用目标自身的分布。单请求权重卸载的候选预算及回退已整合到 Ch48。DuQuant 在 Ch49 增加原块旋转、重排与再旋转的执行次序。Loki 的低维候选与全维子集计算由 Ch45 既有论证覆盖。
- 当时 GLM-4 作者工件和千帆系统记忆的可证角色均来自本窗原件。仓库对象时钟、实际主线兼容差额和包分发分别核。
- 三个书稿增量分别处理异步反解的权重语义（Ch38）、低秩加稀疏参数化的持久与临时张量预算（Ch28），以及用独立弱模型替代同权重受损分支的一种引导条件（Ch24）。
- 当窗原榜 442 New、76 Cross、398 Replacement 共 916 个唯一身份。按主题入选 88 家族，66 New、10 Cross、9 Replacement 和 3 工程或机构；39 深入、49 标准。5 项写入 Books，另有 2 项已有覆盖；终态保留与独立终审见 §5–6。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/)、[原 RSS](https://openai.com/news/rss.xml)、[API 更新](https://developers.openai.com/api/docs/changelog)、[Python分发](https://pypi.org/pypi/openai/json) | 受阻 | 当前可见目录与包首交付已核，缺可停止的同期研究日档。1.31.1 以 UTC 06-05 16:14 后的 wheel 边界另日处置。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)、[API发布日志](https://platform.claude.com/docs/en/release-notes/overview)、[Python](https://pypi.org/pypi/anthropic/json) | 受阻 | 指定发行包当窗无新首文件，同期研究日线不全。 |
| SRC-GOOGLE-AI | [Research 2024 六月](https://research.google/blog/2024/06/)、[出版索引](https://research.google/pubs/?category=2024)、[DeepMind](https://deepmind.google/blog/page/9/)、[Gemini](https://ai.google.dev/gemini-api/docs/changelog)、[Vertex](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/release-notes) | 受阻 | 实查本月章目。06-05 具名医学影像域应用不纳。完整当日研究日档待同期原件；已停具名 OpenReview 保持停止。 |
| SRC-META-AI | [Research](https://ai.meta.com/research/)、[工程六月](https://engineering.fb.com/2024/06/)、Llama3/Cookbook 的 10 条仓库回补中本组两分支 | 受阻 | Llama3 窗内空，Cookbook 5 个历史对象。RAFT 精确 SHA 与实际公网事件同窗，#549 原 PR 早已公开，余是文档链接、样例或路径，不重收。同期 FAIR/Research 日档不全。 |
| SRC-QWEN | [Blog p7](https://qwenlm.github.io/page/7/) 与 p6、Qwen 历史主线及 Qwen-VL master | 已检查 | 同期博客的近旁日期在本窗外，两个明确分支 REST 窗内空。 |
| SRC-DEEPSEEK | [主页](https://www.deepseek.com/)、[API 更新](https://api-docs.deepseek.com/updates/)、V2 main | 已检查 | API 服务近界已读，V2 窗内固定分支空，不拿静态公开首页覆盖其它栏目。 |
| SRC-MOONSHOT | [博客](https://platform.kimi.com/blog)、[更新日志](https://platform.kimi.com/blog/posts/changelog)及 Cookbook master | 受阻 | 可见日志和分支已查，目标日完整研究目录未恢复。 |
| SRC-TENCENT-HUNYUAN | 依用户停止全源与可识别同身份 | 受阻 | 无请求，仅在用户恢复范围后重开。 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)、[发布说明](https://docs.z.ai/release-notes/new-released)、[同期GLM-4](https://web.archive.org/web/20240605054625id_/https://github.com/THUDM/GLM-4)及 GLM-4/CogVideo/CogVLM2 三 main | 受阻 | 已确认同期 GLM-4 可见角色、25 个主线对象和 #28 兼容修正。CogVideo 空、CogVLM2 的一个 README 更新不采新机制。历史机构目录不全。 |
| SRC-BYTEDANCE-SEED | [论文目录](https://seed.bytedance.com/en/public_papers)、[主页](https://seed.bytedance.com/en/research)、2024 年列表的四个 offset | 受阻 | 论文实见 47/52，博客实见 2/31；另核 Seed-TTS 真正正文恰属 Cross。未见部分没有零命中结论。 |
| SRC-BAIDU-ERNIE | [正式2024日志](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2024年6月)、[文心旧博客](https://ernie.baidu.com/blog/zh/)与 ERNIE release/v1.5 | 受阻 | 系统记忆的实际公开文档已得到。当前迁移后的旧 API 页空，旧博客史缺日切片，仓指定分支空。 |
| SRC-XIAOMI-MIMO | [官方项目](https://mimo.xiaomi.com/)和[初代技术报告](https://arxiv.org/abs/2505.07608v1) | 不适用 | 当期早于项目公开。 |
| SRC-MINIMAX | [中文](https://www.minimaxi.com/blog)与[英文](https://www.minimax.io/blog)的第8–10页、[Agent Tech Blog](https://agent.minimax.io/docs/techblog) | 受阻 | p10 无早到当期的研究项目。需目标日带完整日期的原件。 |
| SRC-ARXIV | [02:18:50Z 原榜](https://web.archive.org/web/20240605021850id_/https://arxiv.org/list/cs/new)、[10:01Z 后档](https://web.archive.org/web/20240605100100id_/https://arxiv.org/list/cs/new)，前页和后一北京日捕获作为控制 | 已检查 | 实盘目标两档同字节。题摘、精确正文、版次和代表关闭均已核；合表只覆盖 CS 原榜范围。[辅助记录](../_sources/daily-20240606/SOURCE_EVIDENCE.md)列出公告和数据源边界。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [云端给可部署的个体适配状态，端侧执行前向](https://arxiv.org/html/2406.01601v1) | 2024-06-05 | 云端给可部署的个体适配状态，端侧执行前向。2+2+2=6 | 标准完成 | 仅报告 |
| [浏览器评测用任务检查点定位断点](https://arxiv.org/html/2406.01623v1) | 2024-06-05 | 浏览器评测用任务检查点定位断点。2+2+2=6 | 标准完成 | 仅报告 |
| [不完整问法先分澄清与直接回答的触发条件](https://arxiv.org/html/2406.01633v1) | 2024-06-05 | 不完整问法先分澄清与直接回答的触发条件。2+2+2=6 | 标准完成 | 仅报告 |
| [输出约束分损失形状、反例选择与主任务整合](https://arxiv.org/html/2406.01647v1) | 2024-06-05 | 输出约束分损失形状、反例选择与主任务整合。2+2+2=6 | 标准完成 | 仅报告 |
| [推理平台分别估算显存、带宽和互联预算](https://arxiv.org/html/2406.01698v1) | 2024-06-05 | 推理平台分别估算显存、带宽和互联预算。2+3+2=7 | 深入完成 | 仅报告 |
| [通道旋转和跨块排列分别消解局部尖峰](https://arxiv.org/html/2406.01721v1) | 2024-06-05 | 通道旋转和跨块排列分别消解局部尖峰。3+3+2=8 | 深入完成 | 整合 `INFER-TENSORRT-LLM` [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md#量化前先诊断分布保持代数等价不等于保持量化结果) |
| [扩散层可按步选择重算或复用激活](https://arxiv.org/html/2406.01733v1) | 2024-06-05 | 扩散层可按步选择重算或复用激活。3+3+2=8 | 深入完成 | 仅报告 |
| [先构造满足稀疏结构的正交初始化](https://arxiv.org/html/2406.01755v1) | 2024-06-05 | 先构造满足稀疏结构的正交初始化。2+3+2=7 | 深入完成 | 仅报告 |
| [权重衰减改变可分析的局部特征学习阶段](https://arxiv.org/html/2406.01766v1) | 2024-06-05 | 权重衰减改变可分析的局部特征学习阶段。2+2+3=7 | 深入完成 | 仅报告 |
| [多语指令和回答质量的跨语言反馈协议分开](https://arxiv.org/html/2406.01771v1) | 2024-06-05 | 多语指令和回答质量的跨语言反馈协议分开。2+2+2=6 | 标准完成 | 仅报告 |
| [QR 低秩初始化须配合残余基座](https://arxiv.org/html/2406.01775v1) | 2024-06-05 | QR 低秩初始化须配合残余基座。2+3+2=7 | 深入完成 | 已有覆盖 `TRAIN-LORA` [Ch30](../../../../books/part-04-training-system/30-lora.md) |
| [逆强化学习的奖励可转移性由原动力学可识别性限制](https://arxiv.org/html/2406.01793v1) | 2024-06-05 | 逆强化学习的奖励可转移性由原动力学可识别性限制。2+2+2=6 | 标准完成 | 仅报告 |
| [生成置信度按回答中与条件关联的 token 重加权](https://arxiv.org/html/2406.01806v1) | 2024-06-05 | 生成置信度按回答中与条件关联的 token 重加权。2+2+2=6 | 标准完成 | 仅报告 |
| [外推伪标签的可靠性和拒答阈值分开校准](https://arxiv.org/html/2406.01825v1) | 2024-06-05 | 外推伪标签的可靠性和拒答阈值分开校准。2+2+2=6 | 标准完成 | 仅报告 |
| [价值目标可在函数空间追踪而不逐参数锁步](https://arxiv.org/html/2406.01838v1) | 2024-06-05 | 价值目标可在函数空间追踪而不逐参数锁步。2+2+2=6 | 标准完成 | 仅报告 |
| [迭代上下文测出的是提示协议下的隐式先验](https://arxiv.org/html/2406.01860v1) | 2024-06-05 | 迭代上下文测出的是提示协议下的隐式先验。2+2+2=6 | 标准完成 | 仅报告 |
| [图位置编码的贡献依结构信号和训练假设](https://arxiv.org/html/2406.01977v1) | 2024-06-05 | 图位置编码的贡献依结构信号和训练假设。2+2+2=6 | 标准完成 | 仅报告 |
| [离线决策序列分段缩短步内与跨步状态距离](https://arxiv.org/html/2406.02013v1) | 2024-06-05 | 离线决策序列分段缩短步内与跨步状态距离。2+2+2=6 | 标准完成 | 仅报告 |
| [音频自监督对照区分状态空间骨干与训练目标](https://arxiv.org/html/2406.02178v1) | 2024-06-05 | 音频自监督对照区分状态空间骨干与训练目标。2+2+2=6 | 标准完成 | 仅报告 |
| [高压缩率下按真实问题选择上下文信息](https://arxiv.org/html/2406.02376v1) | 2024-06-05 | 高压缩率下按真实问题选择上下文信息。2+2+2=6 | 标准完成 | 仅报告 |
| [自纠触发的置信变化与潜在概念代理各自验](https://arxiv.org/html/2406.02378v1) | 2024-06-05 | 自纠触发的置信变化与潜在概念代理各自验。2+3+2=7 | 深入完成 | 仅报告 |
| [开放答案的语义相似和局部证据校验分开计](https://arxiv.org/html/2406.02524v1) | 2024-06-05 | 开放答案的语义相似和局部证据校验分开计。2+2+2=6 | 标准完成 | 仅报告 |
| [用 target 前缀分布缓存消除卸载路径的部分串行前向](https://arxiv.org/html/2406.02532v1) | 2024-06-05 | 用 target 前缀分布缓存消除卸载路径的部分串行前向。3+3+2=8 | 深入完成 | 整合 `INFER-SPECULATIVE-DECODING` [Ch48](../../../../books/part-05-inference-system/48-speculative-decoding.md#从-accepted-progress-到真实成本) |
| [DiT 量化必须区分 CFG 两支、扩散步和通道](https://arxiv.org/html/2406.02540v1) | 2024-06-05 | DiT 量化必须区分 CFG 两支、扩散步和通道。2+3+2=7 | 深入完成 | 仅报告 |
| [低维近筛决定候选，完整维度计算子集权重](https://arxiv.org/html/2406.02542v1) | 2024-06-05 | 低维近筛决定候选，完整维度计算子集权重。3+3+2=8 | 深入完成 | 已有覆盖 `INFER-KV-CACHE` [Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#structured-knowledge-只有进入-physical-access-plan-才改变-kv-成本) |
| [输出方差须与对错误选项的认知不确定性分开评估](https://arxiv.org/html/2406.02543v1) | 2024-06-05 | 输出方差须与对错误选项的认知不确定性分开评估。2+3+2=7 | 深入完成 | 仅报告 |
| [GLM-4 将文本、长上下文与视觉工件分别发布](https://web.archive.org/web/20240605054625id_/https://github.com/THUDM/GLM-4) | 2024-06-05 | GLM-4 将文本、长上下文与视觉工件分别发布。2+3+2=7 | 深入完成 | 仅报告 |
| [千帆将系统记忆的管理与请求绑定拆开](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2024年6月) | 2024-06-05 | 千帆将系统记忆的管理与请求绑定拆开。2+2+2=6 | 深入完成 | 仅报告 |
| [Seed-TTS 技术稿补足语音质量指标的适用边界](https://arxiv.org/html/2406.02430v1) | 2024-06-05 | Seed-TTS 技术稿补足语音质量指标的适用边界。重要修订，不重复评分 | 深入完成 | 仅报告 |
| [视频检索分开帧级激励和远近帧聚合](https://arxiv.org/html/2406.01604v1) | 2024-06-05 | 视频检索分开帧级激励和远近帧聚合。2+2+2=6 | 标准完成 | 仅报告 |
| [冻结语言分支预计算固定历史的最后一位表示](https://arxiv.org/html/2406.01638v1) | 2024-06-05 | 冻结语言分支预计算固定历史的最后一位表示。2+2+2=6 | 标准完成 | 仅报告 |
| [先找可作为对照的自改进策略，再训练偏好鲁棒层](https://arxiv.org/html/2406.01660v1) | 2024-06-05 | 先找可作为对照的自改进策略，再训练偏好鲁棒层。2+3+2=7 | 深入完成 | 仅报告 |
| [按局部支持稀疏性处理分布式权重平均](https://arxiv.org/html/2406.01753v1) | 2024-06-05 | 按局部支持稀疏性处理分布式权重平均。2+2+2=6 | 标准完成 | 仅报告 |
| [形式合成把文法、语义关系与求解器分开](https://arxiv.org/html/2406.01792v1) | 2024-06-05 | 形式合成把文法、语义关系与求解器分开。2+2+2=6 | 标准完成 | 仅报告 |
| [连续视觉估计分测前向迁移和旧场景遗忘](https://arxiv.org/html/2406.01797v1) | 2024-06-05 | 连续视觉估计分测前向迁移和旧场景遗忘。2+2+2=6 | 标准完成 | 仅报告 |
| [视觉剪枝的谱代理和真实执行代价分别计](https://arxiv.org/html/2406.01820v1) | 2024-06-05 | 视觉剪枝的谱代理和真实执行代价分别计。2+2+2=6 | 标准完成 | 仅报告 |
| [跨样本无标注相似关系辅助已冻结视觉分类](https://arxiv.org/html/2406.01837v1) | 2024-06-05 | 跨样本无标注相似关系辅助已冻结视觉分类。2+2+2=6 | 标准完成 | 仅报告 |
| [动作连续潜变量的重建与编辑任务需分别验](https://arxiv.org/html/2406.01867v1) | 2024-06-05 | 动作连续潜变量的重建与编辑任务需分别验。2+2+2=6 | 标准完成 | 仅报告 |
| [编码率归约对目标景观的解释受正则化和秩限制](https://arxiv.org/html/2406.01909v1) | 2024-06-05 | 编码率归约对目标景观的解释受正则化和秩限制。2+2+3=7 | 深入完成 | 仅报告 |
| [Langevin 有限步靠近模态与混合是不同要求](https://arxiv.org/html/2406.02017v1) | 2024-06-05 | Langevin 有限步靠近模态与混合是不同要求。2+2+2=6 | 标准完成 | 仅报告 |
| [架构性能预测借相邻子图关系估计未跑候选](https://arxiv.org/html/2406.02056v1) | 2024-06-05 | 架构性能预测借相邻子图关系估计未跑候选。2+2+2=6 | 标准完成 | 仅报告 |
| [FPGA Strassen 需要比较节省乘加与增加搬运](https://arxiv.org/html/2406.02088v1) | 2024-06-05 | FPGA Strassen 需要比较节省乘加与增加搬运。2+2+2=6 | 标准完成 | 仅报告 |
| [带人工标注的翻译纠错要计定位质量](https://arxiv.org/html/2406.02267v1) | 2024-06-05 | 带人工标注的翻译纠错要计定位质量。2+2+2=6 | 标准完成 | 仅报告 |
| [损失聚合的在线权重由各专家所见损失与超参数限定](https://arxiv.org/html/2406.02292v1) | 2024-06-05 | 损失聚合的在线权重由各专家所见损失与超参数限定。2+2+2=6 | 标准完成 | 仅报告 |
| [检索图扩散须保互近邻边和簇内关系的差额](https://arxiv.org/html/2406.02343v1) | 2024-06-05 | 检索图扩散须保互近邻边和簇内关系的差额。2+2+2=6 | 标准完成 | 仅报告 |
| [加权低秩求解看代价权重是否可分解](https://arxiv.org/html/2406.02431v1) | 2024-06-05 | 加权低秩求解看代价权重是否可分解。2+2+2=6 | 标准完成 | 仅报告 |
| [预训练扩容不由初始化当步损失单独选择](https://arxiv.org/html/2406.02469v1) | 2024-06-05 | 预训练扩容不由初始化当步损失单独选择。2+3+2=7 | 深入完成 | 仅报告 |
| [MoE 压缩分专家内稀疏与专家数量变化](https://arxiv.org/html/2406.02500v1) | 2024-06-05 | MoE 压缩分专家内稀疏与专家数量变化。2+3+2=7 | 深入完成 | 仅报告 |
| [可控相机轨迹需另测生成的一致性](https://arxiv.org/html/2406.02509v1) | 2024-06-05 | 可控相机轨迹需另测生成的一致性。2+2+2=6 | 标准完成 | 仅报告 |
| [机器人仿真任务覆盖与复现实物控制需分别收据](https://arxiv.org/html/2406.02523v1) | 2024-06-05 | 机器人仿真任务覆盖与复现实物控制需分别收据。2+3+2=7 | 深入完成 | 仅报告 |
| [多语图文调优要同时看设问语言和评阅偏差](https://arxiv.org/html/2406.02539v1) | 2024-06-05 | 多语图文调优要同时看设问语言和评阅偏差。2+2+2=6 | 标准完成 | 仅报告 |
| [扩散引导改噪声步时需重新估代价和失真](https://arxiv.org/html/2406.02549v1) | 2024-06-05 | 扩散引导改噪声步时需重新估代价和失真。2+2+2=6 | 标准完成 | 仅报告 |
| [模运算的技能泛化区分多任务学习与组成迁移](https://arxiv.org/html/2406.02550v1) | 2024-06-05 | 模运算的技能泛化区分多任务学习与组成迁移。2+2+2=6 | 标准完成 | 仅报告 |
| [示范分类的收益须和额外 test-time token 一起比较](https://arxiv.org/html/2310.00901v3) | 2024-06-05 | 示范分类的收益须和额外 test-time token 一起比较。重要修订，不重复评分 | 深入完成 | 仅报告 |
| [自适应剪枝的峰值和达标时间须记录绝对量](https://arxiv.org/html/2401.12200v2) | 2024-06-05 | 自适应剪枝的峰值和达标时间须记录绝对量。重要修订，不重复评分 | 深入完成 | 仅报告 |
| [RAG 风险校准增不同生成底座与证据数的同协议比较](https://arxiv.org/html/2402.03181v4) | 2024-06-05 | RAG 风险校准增不同生成底座与证据数的同协议比较。重要修订，不重复评分 | 深入完成 | 仅报告 |
| [长回复筛选增加专用提示匹配长度的受控对照](https://arxiv.org/html/2402.04833v2) | 2024-06-05 | 长回复筛选增加专用提示匹配长度的受控对照。重要修订，不重复评分 | 深入完成 | 仅报告 |
| [回答自评补不同底座与多任务的转移边界](https://arxiv.org/html/2403.09972v2) | 2024-06-05 | 回答自评补不同底座与多任务的转移边界。重要修订，不重复评分 | 深入完成 | 仅报告 |
| [逐层压缩 KV 的新对照补模型大小和绝对延迟](https://arxiv.org/html/2405.10637v2) | 2024-06-05 | 逐层压缩 KV 的新对照补模型大小和绝对延迟。重要修订，不重复评分 | 深入完成 | 仅报告 |
| [音频适配器补 slot 分配与类别路由反例](https://arxiv.org/html/2402.00828v2) | 2024-06-05 | 音频适配器补 slot 分配与类别路由反例。重要修订，不重复评分 | 深入完成 | 仅报告 |
| [树上的分支耦合改变 HMM 消息传递的接口](https://arxiv.org/html/2406.01663v1) | 2024-06-05 | 树上的分支耦合改变 HMM 消息传递的接口。2+2+2=6 | 标准完成 | 仅报告 |
| [EP 的随机矩估计与确定性固定点应分辨](https://arxiv.org/html/2406.01801v1) | 2024-06-05 | EP 的随机矩估计与确定性固定点应分辨。2+2+2=6 | 标准完成 | 仅报告 |
| [扩散 boosting 多次建模残差信息](https://arxiv.org/html/2406.01813v1) | 2024-06-05 | 扩散 boosting 多次建模残差信息。2+2+2=6 | 标准完成 | 仅报告 |
| [自适应方差缩减的理论依赖平滑与随机估计条件](https://arxiv.org/html/2406.01959v1) | 2024-06-05 | 自适应方差缩减的理论依赖平滑与随机估计条件。2+2+2=6 | 标准完成 | 仅报告 |
| [连续 ODE 指导出来的优化器须重验离散步](https://arxiv.org/html/2406.02006v1) | 2024-06-05 | 连续 ODE 指导出来的优化器须重验离散步。2+2+2=6 | 标准完成 | 仅报告 |
| [同时语音翻译需要将接收与播报同步验收](https://arxiv.org/html/2406.02133v1) | 2024-06-05 | 同时语音翻译需要将接收与播报同步验收。2+3+2=7 | 深入完成 | 仅报告 |
| [mini-batch 先改变迭代时间与样本复杂度的相对权衡](https://arxiv.org/html/2406.02157v1) | 2024-06-05 | mini-batch 先改变迭代时间与样本复杂度的相对权衡。2+2+3=7 | 深入完成 | 仅报告 |
| [图神经网络的深度退化依传播与参数状态](https://arxiv.org/html/2406.02269v1) | 2024-06-05 | 图神经网络的深度退化依传播与参数状态。2+2+2=6 | 标准完成 | 仅报告 |
| [隐式信号表示降低 ReLU 低频偏置要看输入映射](https://arxiv.org/html/2406.02529v1) | 2024-06-05 | 隐式信号表示降低 ReLU 低频偏置要看输入映射。2+2+2=6 | 标准完成 | 仅报告 |
| [Llama Cookbook RAFT 补 Llama 3 对话训练样本与评估路径](https://github.com/meta-llama/llama-cookbook/commit/f44281aaff6579f29d975d23f98ab3fa1a5566fd.patch) | 2024-06-05 | 同族样本改用原模型对话模板并重设逐轮监督和具体评价任务。重要修订，不重复评分 | 深入完成 | 仅报告 |
| [DEFT 用独立小网络保留预训练扩散器的观测条件](https://arxiv.org/html/2406.01781v1) | 2024-06-05 | 条件修正的训练能复用现有无条件先验。3+2+2=7 | 深入完成 | 仅报告 |
| [Plug-and-Play Guidance 把双分支知识蒸馏到侧路](https://arxiv.org/html/2406.01954v1) | 2024-06-05 | 冻结原去噪器时，引导功能可通过侧路进入，另验主干与侧路成本。2+2+2=6 | 标准完成 | 仅报告 |
| [Zyda 将跨来源去重强度纳入数据配方](https://arxiv.org/html/2406.01981v1) | 2024-06-05 | 去重比例可能改变模型感知的数据人口，应同预算重训检查。2+2+2=6 | 标准完成 | 仅报告 |
| [序列推荐的 AE 与 AR 比较依训练和评价协议](https://arxiv.org/html/2406.02048v1) | 2024-06-05 | 先控数据、损失和评测，再用模块替换定位 AE 与 AR 的量差。2+2+2=6 | 标准完成 | 仅报告 |
| [PETRA 把可逆反解与异步权重版本同时纳入流水线](https://arxiv.org/html/2406.02052v1) | 2024-06-05 | 少持有历史状态的代价是更新后反解的近似和额外激活通信。3+3+2=8 | 深入完成 | 整合 `TRAIN-PIPELINE-PARALLEL` [Ch38 异步 Pipeline](../../../../books/part-04-training-system/38-pipeline-parallel.md#异步-pipeline去掉-bubble-会把成本移到参数版本) |
| [同一短推理任务对表达和验证方式敏感](https://arxiv.org/html/2406.02061v1) | 2024-06-05 | 控制关系不变时，答案正确、输出格式和模型自评需要分测。2+2+2=6 | 标准完成 | 仅报告 |
| [让下一训练段接收前一连续段的状态](https://arxiv.org/html/2406.02080v1) | 2024-06-05 | 跨段 carry 和可回传的梯度跨度可分别决定，训练与线上初态的差异须测。2+3+2=7 | 深入完成 | 仅报告 |
| [用候选片段后的可辨识信息校正局部解码](https://arxiv.org/html/2406.02120v1) | 2024-06-05 | 当前最可能 token 接近时，动态片段级评价改变解码选择。2+2+2=6 | 标准完成 | 仅报告 |
| [SLTrain 只优化低秩因子与固定稀疏坐标的值](https://arxiv.org/html/2406.02214v1) | 2024-06-05 | 训练持久状态可压缩，临时稠密张量仍由算子 shape 决定。3+3+2=8 | 深入完成 | 整合 `TRAIN-PRETRAINING` [Ch28 低秩与结构化训练](../../../../books/part-04-training-system/28-pretraining.md) |
| [多语指令调优应分别评价答对与答得一致](https://arxiv.org/html/2406.02301v1) | 2024-06-05 | 同题跨语一致与绝对准确可以背离，英语中间解与译入筛选需独立核。2+2+2=6 | 标准完成 | 仅报告 |
| [外置 KV 连入注意力需定义位置与兼容身份](https://arxiv.org/html/2406.02332v1) | 2024-06-05 | 冻结模型时可以用 decoder query 取模型所生外部 KV，另验位置、近邻和层次。2+3+2=7 | 深入完成 | 仅报告 |
| [Flash Diffusion 将短轨迹蒸馏与时步人口一起选择](https://arxiv.org/html/2406.02347v1) | 2024-06-05 | 训练所见时间步与压缩后实际调用步共同影响短步质量。2+3+2=7 | 深入完成 | 仅报告 |
| [算术逐位错误应区分条件预测与前缀传播](https://arxiv.org/html/2406.02356v1) | 2024-06-05 | 先锁正确前缀再测尾位，才能区分局部能力和上游错误累积。2+2+2=6 | 标准完成 | 仅报告 |
| [Autoguidance 使用同条件但较弱的独立模型作参照](https://arxiv.org/html/2406.02507v1) | 2024-06-05 | 同一条件下可沿主模型和弱参照之差引导，需另找强度与成本区间。2+3+2=7 | 深入完成 | 整合 `MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24 生成引导的弱参照](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md) |
| [MatMul-free LM 分别验证三值线性层与递推 token mixer](https://arxiv.org/html/2406.02528v1) | 2024-06-05 | 能少乘法的架构应分别算算子、单 block 和端到端。3+3+2=8 | 深入完成 | 仅报告 |
| [诊断位置读口应同时控制因果 mask](https://arxiv.org/html/2406.02536v1) | 2024-06-05 | 位置敏感性可由合法可见性与显式位置输入共同产生。2+2+2=6 | 标准完成 | 仅报告 |
| [推理误差诊断 v3：增同源与异源模型控制](https://arxiv.org/html/2311.08516v3) | 2024-06-05 | 新增 Gemini Pro、PaLM2 Unicorn 的固定任务比较。重要修订，不重复评分 | 深入完成 | 仅报告 |
| [自适应稀疏 v3：补 Triton 实际子集读取](https://arxiv.org/html/2402.06126v3) | 2024-06-05 | 新增中间门控筛选到内核访存及在线测时的同链对照。重要修订，不重复评分 | 深入完成 | 仅报告 |

## 4. 证据与知识整合

### [云端给可部署的个体适配状态，端侧执行前向](https://arxiv.org/html/2406.01601v1)

[原榜 New #3](https://web.archive.org/web/20240605021850id_/https://arxiv.org/list/cs/new#item3)。精确 `2406.01601v1`。§3/Figs.2–4、§4/Tables 1–3、6。用冻结视频和语言模块构造端侧低开销适配路径，个体样本和适配权重的角色分开。作者在选定视频问答和文字检索比较精度，Table 6 按四个给定网络速率分列上传、下载数据量及时间。本对照不支持生产网络时延、隐私保证或其他模型的兼容结论。仅报告。

### [浏览器评测用任务检查点定位断点](https://arxiv.org/html/2406.01623v1)

[原榜 New #12](https://web.archive.org/web/20240605021850id_/https://arxiv.org/list/cs/new#item12)。精确 `2406.01623v1`。§§3.1–4.2、5.2/Tables 2–4。将良性页面动作及跨状态任务按实际进度打点，分别读单动作、检查点和终点。任务后段的样本只有已到达的 trial，不能以条件成功率推总体故障概率；本报告仅保受控评估，未采用攻防操作。仅报告。

### [不完整问法先分澄清与直接回答的触发条件](https://arxiv.org/html/2406.01633v1)

[原榜 New #15](https://web.archive.org/web/20240605021850id_/https://arxiv.org/list/cs/new#item15)。精确 `2406.01633v1`。§§2.2–2.4/3/4、Tables 2–3。作者抽样检查信息缺省，并比较直接答、询问和按需切换策略；对一致受限的推荐对话观察用户接续。带模拟或人工挑选限制，不能用更爱询问证明完成目标或任意对话代理更可靠。仅报告。

### [输出约束分损失形状、反例选择与主任务整合](https://arxiv.org/html/2406.01647v1)

[原榜 New #22](https://web.archive.org/web/20240605021850id_/https://arxiv.org/list/cs/new#item22)。精确 `2406.01647v1`。§§2.1–2.3/3–5。把连续约束代理、违例样本和主损失梯度的使用方式拆开再比较。固定 NLI 等数据和原逻辑规则只诊断一组可行权衡，训练期惩罚不保证推理期硬约束。仅报告。

### [推理平台分别估算显存、带宽和互联预算](https://arxiv.org/html/2406.01698v1)

[原榜 New #30](https://web.archive.org/web/20240605021850id_/https://arxiv.org/list/cs/new#item30)。精确 `2406.01698v1`。§§III–V 与 Fig.1。GenZ 用逐算子 roofline 和显式通信校准估算设备，用有限 vLLM/H100 与 2/4/8 卡通信测量校准效率。默认未采充分通信重叠，模拟端到端与随 workload 切换的瓶颈依假设，不把外推当实测平台能力。仅报告，保原作者校准范围。

### [通道旋转和跨块排列分别消解局部尖峰](https://arxiv.org/html/2406.01721v1)

[原榜 New #34](https://web.archive.org/web/20240605021850id_/https://arxiv.org/list/cs/new#item34)。精确 `2406.01721v1`。§3.2/Fig.2/Eq.5、§4.2/Table 5。缩放后先各块旋转，再跨块 zigzag 重排，最后在新块旋转，逆变换折入权重以保未量化矩阵乘语义。W4A4/W4A8 消融分别验，校准人口、激活舍入、坐标布局和 kernel 成本仍要绑定；低位数值不因代数等价而相等。注重本次独立组内和组间控制。

### [扩散层可按步选择重算或复用激活](https://arxiv.org/html/2406.01733v1)

[原榜 New #40](https://web.archive.org/web/20240605021850id_/https://arxiv.org/list/cs/new#item40)。精确 `2406.01733v1`。§§3.2–3.4/4、Figs.1–3。保持原 DiT 权重，以当前层与更早去噪步的残差更新作受限替代，按步/块学习连续近似开关并在执行时定阈值。起点、步序和阈值决定 stale 误差与真实算力，所测特定模型和采样器不证明可任意换步或缓存正确。仅报告，Ch24 的旧中间状态和实际新去噪读数需分别验证。

### [先构造满足稀疏结构的正交初始化](https://arxiv.org/html/2406.01755v1)

[原榜 New #47](https://web.archive.org/web/20240605021850id_/https://arxiv.org/list/cs/new#item47)。精确 `2406.01755v1`。§§3.1/3.4/4–5。用保持正交的 Givens 过程产生掩码与实值权重，让稀疏模式和奇异值起点配合，比较固定稀疏网络的深层训练。初始化时等距性依层和算子形式，限制稀疏度与训练结果，未由初始性质证所有后续 Jacobian 或 GPU 利用率。仅报告。

### [权重衰减改变可分析的局部特征学习阶段](https://arxiv.org/html/2406.01766v1)

[原榜 New #54](https://web.archive.org/web/20240605021850id_/https://arxiv.org/list/cs/new#item54)。精确 `2406.01766v1`。§§3–5。沿受限两层网络训练阶段分析权重如何形成与固定的特征方向，局部阶段需要网络、数据和正则化条件，再查有效下降方向。证明不推出任意宽/深网络、优化器或数据的训练终点。仅报告，保理论边界。

### [多语指令和回答质量的跨语言反馈协议分开](https://arxiv.org/html/2406.01771v1)

[原榜 New #57](https://web.archive.org/web/20240605021850id_/https://arxiv.org/list/cs/new#item57)。精确 `2406.01771v1`。§§3.1–3.3/4、Tables 1–2。针对低资源语系构造指令/回答及通过共享语言或反馈判分的不同数据环节，用原模型和选定多语目标评价。语言识别、原始翻译、外部判分和任务保持不能互代；预算和所用语言之外需复验。仅报告。

### [QR 低秩初始化须配合残余基座](https://arxiv.org/html/2406.01775v1)

[原榜 New #59](https://web.archive.org/web/20240605021850id_/https://arxiv.org/list/cs/new#item59)。精确 `2406.01775v1`。§2/Fig.1、Figs.2–4。以权重 QR 的部分分量初始化低秩适配器，Eq.4 从冻结基座减去带缩放的对应初始化项，而 Eq.5 印出的基座符号和缩放不完全一致。仅按匹配的基座与缩放能保代数起点解释，不声称原印刷式两者自动吻合。作者有限骨干、秩和优化设置给收敛对照，不由正交初始化推普遍更快。Ch30 已有残余基座与初始化成本；此处保具体 QR 和公式边界。

### [逆强化学习的奖励可转移性由原动力学可识别性限制](https://arxiv.org/html/2406.01793v1)

[原榜 New #68](https://web.archive.org/web/20240605021850id_/https://arxiv.org/list/cs/new#item68)。精确 `2406.01793v1`。§§3.1–3.4/4–5。候选奖励在源环境生成相同专家策略，移到改变的动力学后不一定需求相同。用可行性/正则化条件和受限例子验迁移，对真实行为、奖励语义及开放任务不外推。仅报告。

### [生成置信度按回答中与条件关联的 token 重加权](https://arxiv.org/html/2406.01806v1)

[原榜 New #75](https://web.archive.org/web/20240605021850id_/https://arxiv.org/list/cs/new#item75)。精确 `2406.01806v1`。§§3.1–3.3/4、Fig.2。用选择后的注意力头给 token 对条件的重要度，以有上下文似然另看序列风险。头选择、提示与任务可能改变排序，分长短及所测问答参照；不能仅据注意力代理给真实性保证。仅报告。

### [外推伪标签的可靠性和拒答阈值分开校准](https://arxiv.org/html/2406.01825v1)

[原榜 New #84](https://web.archive.org/web/20240605021850id_/https://arxiv.org/list/cs/new#item84)。精确 `2406.01825v1`。§§3.1–3.3/4.1。对训练支持外的样本，用方向性伪标签和专家匹配再测 OOD 准确率与不确定拒答。标签线索和外推幅度不匹配时仍可能产生高置信错判；有限表格以及选定人口不授通用置信率。仅报告。

### [价值目标可在函数空间追踪而不逐参数锁步](https://arxiv.org/html/2406.01838v1)

[原榜 New #90](https://web.archive.org/web/20240605021850id_/https://arxiv.org/list/cs/new#item90)。精确 `2406.01838v1`。§§3–5。用预测目标的局部前瞻与快速复制隔开目标值和参数身份，给出有限情况和作者样例。TD 目标跟踪与目标网络结构相同不是同一约束，收敛依任务和函数近似。仅报告。

### [迭代上下文测出的是提示协议下的隐式先验](https://arxiv.org/html/2406.01860v1)

[原榜 New #100](https://web.archive.org/web/20240605021850id_/https://arxiv.org/list/cs/new#item100)。精确 `2406.01860v1`。§3、Tables 1–2。把前一轮输出及证据输入下一轮，在有限可枚举任务检查生成链可否达到稳定分布，再以人类先验和直接预测比较。模板、上下文和有限混合速度影响估计，不能把链得到的量当模型内部唯一先验。仅报告。

### [图位置编码的贡献依结构信号和训练假设](https://arxiv.org/html/2406.01977v1)

[原榜 New #169](https://web.archive.org/web/20240605021850id_/https://arxiv.org/list/cs/new#item169)。精确 `2406.01977v1`。§§3/4.2–4.3。将图注意、位置信号与标签生成模型明确分开，给受限定理与合成对照，保图结构和样本复杂度前提。该结果不能把同类位置编码的网络影响带到任意基础模型。仅报告。

### [离线决策序列分段缩短步内与跨步状态距离](https://arxiv.org/html/2406.02013v1)

[原榜 New #183](https://web.archive.org/web/20240605021850id_/https://arxiv.org/list/cs/new#item183)。精确 `2406.02013v1`。§§3.1–3.3/4/5。Mamba 决策序列将回报、状态和动作的交互以及跨时间递推分别安排，比较受控离线轨迹。收益受任务长度、历史覆盖和目标回报条件影响，不能据离线 benchmark 推真实闭环安全。仅报告。

### [音频自监督对照区分状态空间骨干与训练目标](https://arxiv.org/html/2406.02178v1)

[原榜 New #272](https://web.archive.org/web/20240605021850id_/https://arxiv.org/list/cs/new#item272)。精确 `2406.02178v1`。§§2.1–2.2/3、Table 1。SSAM 以有限音频序列和辅助预测口径训练，分别读不同音频数据集的冻结表示结果。参数、标注任务和预训练数据均影响差额；不由序列复杂度直接推端侧实时加速或全部类声音识别能力。仅报告。

### [高压缩率下按真实问题选择上下文信息](https://arxiv.org/html/2406.02376v1)

[原榜 New #368](https://web.archive.org/web/20240605021850id_/https://arxiv.org/list/cs/new#item368)。精确 `2406.02376v1`。§§2.2/3.1–3.3/4、Table 1。以查询引导选择/压缩并联合动态压缩率，在相同表内检验 key 信息丢失和闭卷对照。全问题事先可见是实际约束，未来问题不能复用同一压缩上下文保证覆盖；另计压缩与读入开销。仅报告。

### [自纠触发的置信变化与潜在概念代理各自验](https://arxiv.org/html/2406.02378v1)

[原榜 New #370](https://web.archive.org/web/20240605021850id_/https://arxiv.org/list/cs/new#item370)。精确 `2406.02378v1`。§§2.1–2.4/3。分开不确定性下降和激活中可读概念的经验关联，在限定生成设置看迭代自改何时退步或停止；理论分析有自身假设。主结果不能将相关解释凌驾于外部真值或证明多步 agent 自纠。仅报告。

### [开放答案的语义相似和局部证据校验分开计](https://arxiv.org/html/2406.02524v1)

[原榜 New #425](https://web.archive.org/web/20240605021850id_/https://arxiv.org/list/cs/new#item425)。精确 `2406.02524v1`。§§2–3/4.1–4.4。用可比较向量和少量任务提示分开答复整体匹配、无支持片段检出与运行成本。受测文本和参考答复的完备度限制相似度证据，低成本不替事实核验。仅报告。

### [用 target 前缀分布缓存消除卸载路径的部分串行前向](https://arxiv.org/html/2406.02532v1)

[原榜 New #427](https://web.archive.org/web/20240605021850id_/https://arxiv.org/list/cs/new#item427)。精确 `2406.02532v1`。§§4.1–4.3/5.2–5.3、Algs.1–2。草稿依累积条件概率选常见前缀，目标一轮按合法祖先掩码算已提议前缀的真正目标分布，实际交付仍对目标自己的当前条件分布顺序采样。未命中重新调用相同目标，拟合草稿选择和采样分布各自承担不同职责。Llama2 等 7B/70B 对照限单请求、显式 CPU 权重卸载、16bit 或 GPTQ4bit，控制温度、top-p、上下文及 32+ 输出 token；额外目标 tree forward、暂存、传输和短任务开销纳入。不能从目标算子局部或平均 tokens/round 推常驻并发 SLO。

### [DiT 量化必须区分 CFG 两支、扩散步和通道](https://arxiv.org/html/2406.02540v1)

[原榜 New #433](https://web.archive.org/web/20240605021850id_/https://arxiv.org/list/cs/new#item433)。精确 `2406.02540v1`。§§3.1–3.3/4.3、Figs.4–6。对条件/无条件及时间步的激活动态按 token 取 minmax，分段校准通道平衡，按层和时间敏感度选择混合精度。低位质量和性能证据分别核，欠缺可直接执行的混精和动态 kernel 时延用 INT8 局部代测，不能当 W4A8/W6A6 实际端到端。仅报告，保用量化校准与真实执行两套证据。

### [低维近筛决定候选，完整维度计算子集权重](https://arxiv.org/html/2406.02542v1)

[原榜 New #435](https://web.archive.org/web/20240605021850id_/https://arxiv.org/list/cs/new#item435)。精确 `2406.02542v1`。§§4.1–4.3/5、Alg.1、Figs.3/6。同一完整正交 Q/K 变换在固定坐标中保持点积，截成 d 维做全历史候选选择，再对子集完整 K/V 算缩放 softmax。PCA 离线，完整 KV 容量仍在；pre/post-RoPE 在 Llama3 等模型差异不能合并，Fig.6 排除 KV append，局部核图不能代端到端。当前缓存章已有选前缀后再全维计算和保存完整基态这两个独立边界。

### [输出方差须与对错误选项的认知不确定性分开评估](https://arxiv.org/html/2406.02543v1)

[原榜 New #436](https://web.archive.org/web/20240605021850id_/https://arxiv.org/list/cs/new#item436)。精确 `2406.02543v1`。§§3.1/4.1/5–6。用多次上下文生成估计条件分布的变化，再以分数测试观察误报漏报。估计受原模型、prompt bootstrap、辅助问题和选择阈值制约；采样间差异或多数一致均不能认证知识真值。仅报告，保统计与系统的不同开销。

### [GLM-4 将文本、长上下文与视觉工件分别发布](https://web.archive.org/web/20240605054625id_/https://github.com/THUDM/GLM-4)

当期作者仓 05:46:25Z 已公开 README，并明确列 Chat、Chat-1M 与 Vision 三工件和各自适用输入。文本和视觉的官方模型页分别有本窗 02:50:56Z、02:41:31Z 的公网讨论事件。README 将 1M 上下文描述绑定特定 Chat 版；HF 当前可回溯早一日的固定文件与 LFS 映射，但 commit 表内时间不核作早一日可公开下载或 1M 已运行。本窗采用当时作者列出的接口与发布分层。随后[公开 #28](https://github.com/zai-org/GLM-4/pull/28)于 10:07:08Z 合入，其已读接口差分把普通角色的回复边界、空元数据路径及 demo 最大长度配置分开；这是原厂示例的兼容修正，不等同厂商客户端完整协议、模型上下文或运行证明。对该 demo 只取良性角色/参数校验问题，工具执行逻辑未经独立安全验证。

### [千帆将系统记忆的管理与请求绑定拆开](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2024年6月)

官方 2024 年 06-05 日条将创建、列举、删除、查询内容及更新系统记忆写作产品 API，另在具体 ERNIE 3.5/4.0 模型文档中列 `enable_system_memory` 和 `system_memory_id`。应用可把存量对象的生命周期与单个请求的选择分开，作为接口变更审阅。老文档 URL 的当前回放无法给历史请求 schema、保留默认值、删除传播或一致性，不根据名称判断访问控制或内部向量读写。按日志能证的兼容范围止，仅报告。

### [Seed-TTS 技术稿补足语音质量指标的适用边界](https://arxiv.org/html/2406.02430v1)

[原榜 Cross #507](https://web.archive.org/web/20240605021850id_/https://arxiv.org/list/cs/new#item507)。精确 `2406.02430v1`。同期榜 Cross #507 与 v1 身份可核。此前项目站已公开同族样本与作者说明。只读 §3.1/Tables 1、3 及 Fig.2 的受控文本一致性测量及主观质量对照，分语言、发音或错误统计和人工偏好。不同作者的筛样、语言和人口不宜合并；不采用操作性仿声过程，也不将作者样本当身份、版权或全场景可识别能力证据。

### [视频检索分开帧级激励和远近帧聚合](https://arxiv.org/html/2406.01604v1)

[原榜 New #5](https://web.archive.org/web/20240605021850id_/https://arxiv.org/list/cs/new#item5)。精确 `2406.01604v1`。§§3.1–3.3/4、Tables 1–2。保持 CLIP4Clip 主体，逐个控制帧间局部激励、全局聚合与选取帧数，再比多种 excitation 模块。固定 MSR-VTT 等语料效果会受片段抽样和时间窗影响；不证明通用视频表示变好。仅报告。

### [冻结语言分支预计算固定历史的最后一位表示](https://arxiv.org/html/2406.01638v1)

[原榜 New #17](https://web.archive.org/web/20240605021850id_/https://arxiv.org/list/cs/new#item17)。精确 `2406.01638v1`。§§4.2–4.3/5.2–5.3、Fig.2/Tables 2–3。TimeCMA 从同一有界时间序列生成固定文本表达，冻结 GPT-2，离线缓存最后 token 的各变量表示，再与时序分支做 learned 对齐。作者 B1 和固定入窗/预测长度的质量及成本不可推滚动输入无效检查或前缀可全局复用。只取重复训练计算的取舍。仅报告。

### [先找可作为对照的自改进策略，再训练偏好鲁棒层](https://arxiv.org/html/2406.01660v1)

[原榜 New #27](https://web.archive.org/web/20240605021850id_/https://arxiv.org/list/cs/new#item27)。精确 `2406.01660v1`。§§4.1–4.2/5，分自改进候选和鲁棒目标的离线近似，考察参照分布、任务法域与反例并不是同一数据。仅作者固定偏好代理与语言生成基座，理论目标和实际样本质量分开，不用 OOD 均值授权任意偏好一致。仅报告。

### [按局部支持稀疏性处理分布式权重平均](https://arxiv.org/html/2406.01753v1)

[原榜 New #46](https://web.archive.org/web/20240605021850id_/https://arxiv.org/list/cs/new#item46)。精确 `2406.01753v1`。§§2–7、Tables 1–2 与 Alg.1。面对稀疏高维分类器的权重平均，先由局部解选有效分量，再以集中或稀疏修正规避大量无效统计。同一训练集的通信、协调与节点时间分别观察，边缘目标与数据支持不能推广到 dense 全模型训练。仅报告。

### [形式合成把文法、语义关系与求解器分开](https://arxiv.org/html/2406.01792v1)

[原榜 New #67](https://web.archive.org/web/20240605021850id_/https://arxiv.org/list/cs/new#item67)。精确 `2406.01792v1`。§§2/3.1–3.3/4、Table 1。SemGuS 将候选产生、关系语义和求解策略分给接口，并用 baseline 枚举/解析器实证具体作用。良性代码与表达式任务的已解题数不证明任意语义完备或跨预算优越。仅报告。

### [连续视觉估计分测前向迁移和旧场景遗忘](https://arxiv.org/html/2406.01797v1)

[原榜 New #70](https://web.archive.org/web/20240605021850id_/https://arxiv.org/list/cs/new#item70)。精确 `2406.01797v1`。§§4–5/Tables 1–2。固定数据序列和骨干，对正则与样本重放分别看中间、最终时刻的性能，换更大骨干还需重验结论。视觉里程计的距离代理、保留空间和顺序决定代价，不能推任意连续微调。仅报告。

### [视觉剪枝的谱代理和真实执行代价分别计](https://arxiv.org/html/2406.01820v1)

[原榜 New #81](https://web.archive.org/web/20240605021850id_/https://arxiv.org/list/cs/new#item81)。精确 `2406.01820v1`。§§3.1–3.3/4.1–4.5。用小批数据的谱先验挑受控子网络，比较票据初始化、学习与实际构造成本。维度和特征都影响代理，有疏权重不证明硬件能加速或恢复同精度。仅报告。

### [跨样本无标注相似关系辅助已冻结视觉分类](https://arxiv.org/html/2406.01837v1)

[原榜 New #89](https://web.archive.org/web/20240605021850id_/https://arxiv.org/list/cs/new#item89)。精确 `2406.01837v1`。§§3.1–3.3/4。TransCLIP 用文本类别分数作初判，再以同批无标图像相似关系和熵项约束，单看 zero-/few-shot 对照。合法测试样本可同时取得是前提，test cohort 改变会影响结果，不能套入逐请求隔离。仅报告。

### [动作连续潜变量的重建与编辑任务需分别验](https://arxiv.org/html/2406.01867v1)

[原榜 New #104](https://web.archive.org/web/20240605021850id_/https://arxiv.org/list/cs/new#item104)。精确 `2406.01867v1`。§§3–4、Tables 1–3。以短动作 VAE 和潜空间扩散组合表示，以作者编辑、运动重建和离散 VQ 对照区分指导与表征影响。离线姿态统计不等实机控制或动态安全，mask 和任务范围须保留。仅报告。

### [编码率归约对目标景观的解释受正则化和秩限制](https://arxiv.org/html/2406.01909v1)

[原榜 New #124](https://web.archive.org/web/20240605021850id_/https://arxiv.org/list/cs/new#item124)。精确 `2406.01909v1`。§§2.2–4、数值 §5。分析正规化 MCR² 的稳定点和不同子空间间的几何，将可分性与编码率目标在特定假设下关联。所证全局属性依矩阵维度、目标和参数范围，不能由玩具数据推一般表示训练。仅报告。

### [Langevin 有限步靠近模态与混合是不同要求](https://arxiv.org/html/2406.02017v1)

[原榜 New #185](https://web.archive.org/web/20240605021850id_/https://arxiv.org/list/cs/new#item185)。精确 `2406.02017v1`。§§3.2/4–5。对指定多峰密度与步长，考察何时落入高概率局部及有限时间内混合不足。并非任何维度、未校准 score 都能由观测局部成功推出完整分布，先验、噪声尺度与有限时间均须保留。仅报告。

### [架构性能预测借相邻子图关系估计未跑候选](https://arxiv.org/html/2406.02056v1)

[原榜 New #207](https://web.archive.org/web/20240605021850id_/https://arxiv.org/list/cs/new#item207)。精确 `2406.02056v1`。§§3.1–3.3/4.1–4.3。让架构选择器共同编码拓扑和组件上下文，再分别比较半监督预测与预算下真正取得的模型。结论依作者 NAS 搜索空间和已标性能，不用代理替实际训练成本或目标硬件测试。仅报告。

### [FPGA Strassen 需要比较节省乘加与增加搬运](https://arxiv.org/html/2406.02088v1)

[原榜 New #228](https://web.archive.org/web/20240605021850id_/https://arxiv.org/list/cs/new#item228)。精确 `2406.02088v1`。Figs.1–4、§§III–IV。把递归分块和临时加法/数据流塞进已有 Vitis BLAS 两种接口，按尺寸、频率与缓冲需求实测。小矩阵及代价不均时额外混合和存储可能抵消乘数节省，不推 GPU 或端到端大模型收益。仅报告。

### [带人工标注的翻译纠错要计定位质量](https://arxiv.org/html/2406.02267v1)

[原榜 New #314](https://web.archive.org/web/20240605021850id_/https://arxiv.org/list/cs/new#item314)。精确 `2406.02267v1`。§§3–6、Tables 1–3。用对已生成译文的人工错误位置作局部条件，对比不给位置与给不同种类提示后的改写，以及标注一致性。位置事实由人提供，不能从修复好推出模型也能自行发现错误。仅报告。

### [损失聚合的在线权重由各专家所见损失与超参数限定](https://arxiv.org/html/2406.02292v1)

[原榜 New #323](https://web.archive.org/web/20240605021850id_/https://arxiv.org/list/cs/new#item323)。精确 `2406.02292v1`。§§3–5、7/Table 1。正规条件下将权重向量更新与组合损失映射联系，以多种聚合函数和学习率观察对各预测者的选择。论文的天气任务只作有限例，辅助目标性质与深网批优化不等同。仅报告。

### [检索图扩散须保互近邻边和簇内关系的差额](https://arxiv.org/html/2406.02343v1)

[原榜 New #350](https://web.archive.org/web/20240605021850id_/https://arxiv.org/list/cs/new#item350)。精确 `2406.02343v1`。§§4.1–4.3/5.1–5.3、Tables 1–2。先用双向相似往返检查起始图边，再在簇结构内传播，与按单向邻居重排分开。作者图像检索工作点受初始召回、向量空间和图构造成本制约。仅报告。

### [加权低秩求解看代价权重是否可分解](https://arxiv.org/html/2406.02431v1)

[原榜 New #387](https://web.archive.org/web/20240605021850id_/https://arxiv.org/list/cs/new#item387)。精确 `2406.02431v1`。§§3–5、Tables 1–2。对若干结构化逐元素权重的逆给可解近似路径，再用所测 Fisher 权重的低秩占比和重建误差对照。结构假设和局部误差不直接推出低比特任务质量或任意权重的全局解。仅报告。

### [预训练扩容不由初始化当步损失单独选择](https://arxiv.org/html/2406.02469v1)

[原榜 New #402](https://web.archive.org/web/20240605021850id_/https://arxiv.org/list/cs/new#item402)。精确 `2406.02469v1`。§§2–3.3、实证与局部预测反例。堆叠/增长可以保持某些前向量，却要继续计短暂恢复和优化轨迹。比较用扩容后几百步损失预测较长期趋势，保作者模型/样本和额外训练步数，不能从零步或短窗推所有规模最优。仅报告。

### [MoE 压缩分专家内稀疏与专家数量变化](https://arxiv.org/html/2406.02500v1)

[原榜 New #413](https://web.archive.org/web/20240605021850id_/https://arxiv.org/list/cs/new#item413)。精确 `2406.02500v1`。§§4.1–4.3/5.1–5.2、Tables 2–3。把专家里的剪枝/量化与裁剪专家数两类决策按同任务和预算比较，激活专家改变时还影响路由覆盖。所测层配置、量化器、驻留字节及真实服务时间独立，不将算术/容量变化当可直接加和。仅报告。

### [可控相机轨迹需另测生成的一致性](https://arxiv.org/html/2406.02509v1)

[原榜 New #417](https://web.archive.org/web/20240605021850id_/https://arxiv.org/list/cs/new#item417)。精确 `2406.02509v1`。§§3.1–3.3/4.1–4.3。将给定路径的几何控制作为条件，并沿场景一致性和跨帧视角指标分别评测。相机输入、遮挡场景和作者预处理依赖，不以运动听令指标认证真实三维几何。仅报告。

### [机器人仿真任务覆盖与复现实物控制需分别收据](https://arxiv.org/html/2406.02523v1)

[原榜 New #424](https://web.archive.org/web/20240605021850id_/https://arxiv.org/list/cs/new#item424)。精确 `2406.02523v1`。§§3–5、Figs.1/10–11。RoboCasa 分场景、物体、基础和组合任务，真实和合成轨迹用训练规模与泛化对照。仿真多样性不能代真实硬件接触、长任务可靠性或物理安全，开放资产也不证明任意学习配方。仅报告。

### [多语图文调优要同时看设问语言和评阅偏差](https://arxiv.org/html/2406.02539v1)

[原榜 New #432](https://web.archive.org/web/20240605021850id_/https://arxiv.org/list/cs/new#item432)。精确 `2406.02539v1`。§§3.1–3.3/4–5。MMMB 评估在翻译与原图图文对上比较不同语言，训练中提示与视觉输入的语言分布独立。固定模型评分、标题渗漏和翻译噪声限制归因；英语改善不推广到各语系。仅报告。

### [扩散引导改噪声步时需重新估代价和失真](https://arxiv.org/html/2406.02549v1)

[原榜 New #440](https://web.archive.org/web/20240605021850id_/https://arxiv.org/list/cs/new#item440)。精确 `2406.02549v1`。§§2.1–2.2/3.1–3.3/4。允许引导强度随去噪区间变化，并比较梯度取样与原稳定 path 的局部效果。收益绑定冻结模型、目标函数和采样步数，不能把更贴代理当统计真值或即时 GPU 收益。仅报告。

### [模运算的技能泛化区分多任务学习与组成迁移](https://arxiv.org/html/2406.02550v1)

[原榜 New #441](https://web.archive.org/web/20240605021850id_/https://arxiv.org/list/cs/new#item441)。精确 `2406.02550v1`。§§3/4.1–4.3。改变训练任务数、难度和模型宽度，分别读任务内拟合、上下文识别及未见组合。受控代数和单一序列模型不能认证开放上下文学习、任意组合的一致性或规模阈值。仅报告。

### [示范分类的收益须和额外 test-time token 一起比较](https://arxiv.org/html/2310.00901v3)

[原榜 Replacement #590](https://web.archive.org/web/20240605021850id_/https://arxiv.org/list/cs/new#item590)。对读[前版 2310.00901v2](https://arxiv.org/html/2310.00901v2)。v2 已有先判断示范质量再做任务的两阶段方法，Table 3 和 Fig. 3 已对照训练与推理的分类标签并观察判断准确率与 ROUGE-L 的相关性。v3 §4.3 Table 5 增加同一 LLaMA-2 设置下五次 Self-Consistency 采样对照，分列 SuperNI 与 MMLU 的任务指标和实际输入/输出 token 记账，实耗并未等同。改进只能用于所测任务与推理协议，不能以分类准确率替代难例的主任务评估或把差额全归于分类步骤。

### [自适应剪枝的峰值和达标时间须记录绝对量](https://arxiv.org/html/2401.12200v2)

[原榜 Replacement #661](https://web.archive.org/web/20240605021850id_/https://arxiv.org/list/cs/new#item661)。对读[前版 2401.12200v1](https://arxiv.org/html/2401.12200v1)。v1 已有 prune/tune 预算、初始稀疏率和蒸馏。v2 App. F 的 Fig. 5 组织了初始稀疏率和初始 rank 对照，相关主要对照原 v1 Figs. 3–4 已有。v2 Tables 11–12 新列达到目标精度的时间、实际训练峰值显存和推理耗时，强调总任务而非平均稀疏率。对照受具体模型、训练停点与硬件条件制约。

### [RAG 风险校准增不同生成底座与证据数的同协议比较](https://arxiv.org/html/2402.03181v4)

[原榜 Replacement #679](https://web.archive.org/web/20240605021850id_/https://arxiv.org/list/cs/new#item679)。对读[前版 2402.03181v3](https://arxiv.org/html/2402.03181v3)。v3 已有 BM25/稠密检索、有限验证集的风险校准和分布移位条件。v4 §J.6/Table 1 新比较 Llama2-7B、Mistral-7B-Instruct-v0.2、Llama2-13B 在 AESLC 下随证据条数的风险界。样本、损失和模型范围冻结，风险界不替接口可用、全域泛化或逐请求事实证明。

### [长回复筛选增加专用提示匹配长度的受控对照](https://arxiv.org/html/2402.04833v2)

[原榜 Replacement #683](https://web.archive.org/web/20240605021850id_/https://arxiv.org/list/cs/new#item683)。对读[前版 2402.04833v1](https://arxiv.org/html/2402.04833v1)。v1 §5 Fig. 6 已有 Llama-2-7B 推迟 EOS 的长度匹配对照，Fig. 7 的微调轮次曲线也已存在。v2 §5 Fig. 6(b) 增 Mistral-7B-v0.1 经专用提示配长的反侧验证，Table 2 增多个基座的 MT-Bench 单评。输出长度、配长手段与评判器分别记录，已测条件下的偏好差不能外推任意长示范都有益。

### [回答自评补不同底座与多任务的转移边界](https://arxiv.org/html/2403.09972v2)

[原榜 Replacement #745](https://web.archive.org/web/20240605021850id_/https://arxiv.org/list/cs/new#item745)。对读[前版 2403.09972v1](https://arxiv.org/html/2403.09972v1)。v1 Table 5 已在 Flipkart 单任务比较多个 LLM。v2 Table 5 扩 GLM-4 三种良性任务，App.Table 9 增 Gemini 人口的不同任务评估。回答真实性、诱导出的解释和判分要区分；不同模型和协议差异不能由 AUROC 外推真实拒答阈值或攻击拦截。仅报告守方可读的评价。

### [逐层压缩 KV 的新对照补模型大小和绝对延迟](https://arxiv.org/html/2405.10637v2)

[原榜 Replacement #792](https://web.archive.org/web/20240605021850id_/https://arxiv.org/list/cs/new#item792)。对读[前版 2405.10637v1](https://arxiv.org/html/2405.10637v1)。v1 已有少数共享 KV 层、暖身层、迭代 prefill，以及一组吞吐。v2 App.Table 10 给不同模型尺寸在单 A100-80GB、固定 prompt 2048 等设定的推理延迟和吞吐，保不同层压缩配置和 prefill 训练额外成本。不能用固定上下文和 batch 推任意服务的质量与 tail。

### [音频适配器补 slot 分配与类别路由反例](https://arxiv.org/html/2402.00828v2)

[原榜 Replacement #895](https://web.archive.org/web/20240605021850id_/https://arxiv.org/list/cs/new#item895)。对读[前版 2402.00828v1](https://arxiv.org/html/2402.00828v1)。v1 Tables 1–2 已有 soft 和 dense MoA，以及 AST 中 Pfeiffer／Houlsby 两种放置点。v2 §3.3、Table 3/Fig.3 新增适配器数与 slot 数配比、按类别显示实际专家激活频率，作为原任务准确率和固定参数预算之外的有限诊断。频率依人口和配方，不能当固有专家语义或所有任务上的最优分摊。仅报告。

### [树上的分支耦合改变 HMM 消息传递的接口](https://arxiv.org/html/2406.01663v1)

[原榜 Cross #460](https://web.archive.org/web/20240605021850id_/https://arxiv.org/list/cs/new#item460)。精确 `2406.01663v1`。问题定义、递推及数值例将传统子枝条件独立改成需共享公共边界状态，避免把同名树 HMM 当作直接兼容。支付组合状态转移和可识别性代价，固定实验模型不推任意图或神经路由。仅报告。

### [EP 的随机矩估计与确定性固定点应分辨](https://arxiv.org/html/2406.01801v1)

[原榜 Cross #463](https://web.archive.org/web/20240605021850id_/https://arxiv.org/list/cs/new#item463)。精确 `2406.01801v1`。§§2.1–3、受限比较中，将采样时噪声引起的参数更新与预设矩匹配目标分开；结合适当更新坐标/步长以控制不稳定。效果限所测后验族，近似不证实际真值或任意噪声弱收敛。仅报告。

### [扩散 boosting 多次建模残差信息](https://arxiv.org/html/2406.01813v1)

[原榜 Cross #464](https://web.archive.org/web/20240605021850id_/https://arxiv.org/list/cs/new#item464)。精确 `2406.01813v1`。§§2–3、有限监督学习对照。分扩散生成的条件输出与 boosting 拆分的残差/组合阶段，保单阶段与组合成本。表格数据和指定损失的拟合不认证基础生成的整体提升或通用校准。仅报告。

### [自适应方差缩减的理论依赖平滑与随机估计条件](https://arxiv.org/html/2406.01959v1)

[原榜 Cross #470](https://web.archive.org/web/20240605021850id_/https://arxiv.org/list/cs/new#item470)。精确 `2406.01959v1`。§§2–4、Table 1，核 STORM 类不同方差及平滑假设、梯度估计和收敛次数，不把约束放宽解释成任意重尾梯度或更少真实训练时间。仅报告。

### [连续 ODE 指导出来的优化器须重验离散步](https://arxiv.org/html/2406.02006v1)

[原榜 Cross #473](https://web.archive.org/web/20240605021850id_/https://arxiv.org/list/cs/new#item473)。精确 `2406.02006v1`。§§3.1–3.3/4。分开连续系统的加速机制、学习优化器离散化以及测试集之外泛化，验离散稳定范围。所测有限问题与步长不证明大模型运行预算。仅报告。

### [同时语音翻译需要将接收与播报同步验收](https://arxiv.org/html/2406.02133v1)

[原榜 Cross #482](https://web.archive.org/web/20240605021850id_/https://arxiv.org/list/cs/new#item482)。精确 `2406.02133v1`。§§2–4，面向端侧的同时语音翻译要分开增量输入、估计何时发音及下游生成；质量比较须与音频 chunk、延迟定义和作者模型人口绑定。局部延迟与受测平台不承诺新语系、线上功耗或完整并发。仅报告。

### [mini-batch 先改变迭代时间与样本复杂度的相对权衡](https://arxiv.org/html/2406.02157v1)

[原榜 Cross #485](https://web.archive.org/web/20240605021850id_/https://arxiv.org/list/cs/new#item485)。精确 `2406.02157v1`。§§2–3、Table 1。one-pass SGD 的两层模型中，以目标函数信息阶与协变量条件分别给计算迭代与新样本预算区间；增加 batch 可减少迭代而样本效率并不等比例。理论到大模型需要不同数据、硬件、优化器验证。仅报告。

### [图神经网络的深度退化依传播与参数状态](https://arxiv.org/html/2406.02269v1)

[原榜 Cross #494](https://web.archive.org/web/20240605021850id_/https://arxiv.org/list/cs/new#item494)。精确 `2406.02269v1`。§§3–5。将深层图传播的受限光谱/信息收敛行为同真实训练表现分离，用反例检查邻域同质化不能脱离权重及非线性条件判定。不同图结构与稳定性不受一张性能表覆盖。仅报告。

### [隐式信号表示降低 ReLU 低频偏置要看输入映射](https://arxiv.org/html/2406.02529v1)

[原榜 Cross #517](https://web.archive.org/web/20240605021850id_/https://arxiv.org/list/cs/new#item517)。精确 `2406.02529v1`。§§3–4，明确坐标特征与频谱受到哪些输入变换影响，在受控隐式表示任务比较重建。架构、像素与采样条件不同，不能据此给所有重建任务全局近似保证。仅报告。

### [Llama Cookbook RAFT 补 Llama 3 对话训练样本与评估路径](https://github.com/meta-llama/llama-cookbook/commit/f44281aaff6579f29d975d23f98ab3fa1a5566fd.patch)

[公开 PushEvent](https://data.gharchive.org/2024-06-04-23.json.gz) `39002033566` 于 06-04T23:23:52Z 在官方旧仓 ID 667297720 的 `refs/heads/raft`，`7367f7e…→f44281a…`。精确 patch 中 `raft_dataset.py` 对新版 tokenizer 先按 chat template 组成 system/user/assistant，再按实际轮结束 token 给训练标签设 span；原 Llama 2 字符模板保独立路径。新增评估配置、问答样本与调用组织，按训练监督有效位置、样本进入不同侧和运行指标分别验。题答样本不是独立效果，在特定 template/结束 token 的分割也不自动兼容任何 tokenizer。原 RAFT 方法与后续主线 PR 不是本次的新训练方案。仅报告。

### [DEFT 用独立小网络保留预训练扩散器的观测条件](https://arxiv.org/html/2406.01781v1)

[原榜 New #61](https://web.archive.org/web/20240605021850id_/https://arxiv.org/list/cs/new#item61)，精确 `2406.01781v1`。§§2–3.3、§4.1 Tables 1–2。冻结无条件图像生成器，让小网络学习观测相关的路径修正。给定作者假设下的条件解释与小网络拟合误差分别验。普通图像补全、超分与非线性观测图像复原的对照区分包含拟合的总时间、单图采样时间和质量，不能把结果迁到其他测量模型。仅取普通自然图像实证。

### [Plug-and-Play Guidance 把双分支知识蒸馏到侧路](https://arxiv.org/html/2406.01954v1)

[原榜 New #156](https://web.archive.org/web/20240605021850id_/https://arxiv.org/list/cs/new#item156)，精确 `2406.01954v1`。§§4.2–4.4、Eq. 4、Figs. 3–5、§5.2–5.3 Tables 1–3。把双支 teacher 差额传给小 feature 注入网络，冻住主去噪器。full/tiny 指导模块，与采样步蒸馏是两个控制变量。原 SD 系 U-Net 和经 DreamBooth 微调的小样例保引导范围；低 guidance 有 FID 退步，删除一次主干求值还需扣除侧路和训练开销。

### [Zyda 将跨来源去重强度纳入数据配方](https://arxiv.org/html/2406.01981v1)

[原榜 New #170](https://web.archive.org/web/20240605021850id_/https://arxiv.org/list/cs/new#item170)，精确 `2406.01981v1`。§2.3、§3 Table 2 与 Figs. 3–5 比较采样后跨来源 MinHash 去重阈值 40/80%，保 1.4B Pythia、50B token 及数据配比；部分指标反向，对 RefinedWeb 也不占全优。混合来源变化与重复控制的单效应需另验。作者 [Zyda 06-07 公告](https://www.zyphra.com/our-work/zyda)另属分发角色，论文不证当前窗可下载。

### [序列推荐的 AE 与 AR 比较依训练和评价协议](https://arxiv.org/html/2406.02048v1)

[原榜 New #203](https://web.archive.org/web/20240605021850id_/https://arxiv.org/list/cs/new#item203)，精确 `2406.02048v1`。§§3.1–4.2 Tables 3–4 和 §6 Figs. 4–5。调整 SASRec/BERT4Rec 的评价和训练因素再对比训练方式。窗口、谱差和模块搜索分别比较；命题只及四组序列推荐数据和披露目标。结果不能单独建立语言生成中 AE/AR 的因果优越性。

### [PETRA 把可逆反解与异步权重版本同时纳入流水线](https://arxiv.org/html/2406.02052v1)

[原榜 New #205](https://web.archive.org/web/20240605021850id_/https://arxiv.org/list/cs/new#item205)，精确 `2406.02052v1`。§3.3 Alg. 1、Eq. 5、Fig. 3 与 §4 Tables 2–3、Fig. 4。以当前权重和后继 stage 反向传来的输出估计反解前向输入，并以它反传。前向和反向快照不一致会带来重建与梯度误差；不可逆 stage 仍需缓冲或重算，逆向还要传激活。RevNet/CIFAR/ImageNet 的有限质量与存储对照和 Table 3 状态估算不能作为真实训练时间证据。Ch38 已按版本语义展开，不对其他骨干签相同轨迹。

### [同一短推理任务对表达和验证方式敏感](https://arxiv.org/html/2406.02061v1)

[原榜 New #212](https://web.archive.org/web/20240605021850id_/https://arxiv.org/list/cs/new#item212)，精确 `2406.02061v1`。§§2.1–2.3、3.1–3.2 Figs. 2–3 和附录 Tables 1–5。改变同一关系任务的数字、句式、输出长度及是否要求思考，保可核答案、重复取样及原调用模型标签。错题后验解释不能单独定位内部因果，所选变体也不自动代表所有任务。

### [让下一训练段接收前一连续段的状态](https://arxiv.org/html/2406.02080v1)

[原榜 New #224](https://web.archive.org/web/20240605021850id_/https://arxiv.org/list/cs/new#item224)，精确 `2406.02080v1`。§§3.1–3.2、4.1–4.3 Figs. 4–7。沿同一连续语料把前段最终状态给下一段，边界截断梯度；不打乱连续段的对照、不同 SSM/线性骨干和段长、较高步长下的训练不稳定各自限定可用范围。代表性困惑度与短期回传不能担保任意长记忆；本实验协议保在日报。

### [用候选片段后的可辨识信息校正局部解码](https://arxiv.org/html/2406.02120v1)

[原榜 New #240](https://web.archive.org/web/20240605021850id_/https://arxiv.org/list/cs/new#item240)，精确 `2406.02120v1`。§§3.1–3.2、4–5、Figs. 2–3 与 Tables 2–4。扩展候选至动态 span，用近似输入条件的反向得分比较可辨识性。普通摘要、翻译设置中的阈值、候选数和附加前向开销一起计；与保留目标的精确分布、事实校验和全前缀搜索分别验。

### [SLTrain 只优化低秩因子与固定稀疏坐标的值](https://arxiv.org/html/2406.02214v1)

[原榜 New #293](https://web.archive.org/web/20240605021850id_/https://arxiv.org/list/cs/new#item293)，精确 `2406.02214v1`。§§3.1–3.3 Eq. 2/Alg. 1，§5.1 Tables 1–3。直接从零优化 `BA+S`，固定随机稀疏索引，前向 scatter-add 生成稠密权重，反向从保存因子/坐标和值重构并回聚参数梯度。不同规模 LLaMA 与 60M 的稀疏对照限各自预算，临时层张量和重构次数单列。Ch28 已将这种参数化与训练主体本身持久 dense 的路径衔接。

### [多语指令调优应分别评价答对与答得一致](https://arxiv.org/html/2406.02301v1)

[原榜 New #327](https://web.archive.org/web/20240605021850id_/https://arxiv.org/list/cs/new#item327)，精确 `2406.02301v1`。§§3–5 Figs. 2–5、Tables 1–2。用英语计算与翻译获多语题解，再过滤译入后仍匹配原答案的样本。MGSM/MSVAMP 的人口、训练底座与人工检查覆盖各有限；跨语同答不能证明正确或模型使用相同中间过程。

### [外置 KV 连入注意力需定义位置与兼容身份](https://arxiv.org/html/2406.02332v1)

[原榜 New #344](https://web.archive.org/web/20240605021850id_/https://arxiv.org/list/cs/new#item344)，精确 `2406.02332v1`。§§2.1–2.5、3.1–3.3 Tables 1–2 及 Figs. 2、6。按 decoder query 近邻取同模型预计算 KV，与本地上下文共同执行注意力，另调参与层。ALiBi 以邻接相对位置处理所取记忆，RoPE 外部缓存留在未旋转形式用于另定位。近邻索引开销、阈值、测试人口及模型版本限定；反事实查找与困惑度只支持原工作点。保作该无再训练路径的实证。

### [Flash Diffusion 将短轨迹蒸馏与时步人口一起选择](https://arxiv.org/html/2406.02347v1)

[原榜 New #353](https://web.archive.org/web/20240605021850id_/https://arxiv.org/list/cs/new#item353)，精确 `2406.02347v1`。§§4.1–4.5 Figs. 2–3、§5.1–5.2 Tables 1–2 与 Fig. 5。学生短轨迹以 teacher 条件为参考，时间步采样分配随训练推进改变，同时结合同分布和对抗正则。只取普通图像生成，作者两个 COCO split 的 FID/低 NFE 不是同一对照；蒸馏预算与端侧墙钟分开，不从短轨迹授任意 prompt 的真实提速。

### [算术逐位错误应区分条件预测与前缀传播](https://arxiv.org/html/2406.02356v1)

[原榜 New #360](https://web.archive.org/web/20240605021850id_/https://arxiv.org/list/cs/new#item360)，精确 `2406.02356v1`。§§2.1–2.3、3 Figs. 1–3、Tables 1–2。分别读出给正确前缀的尾位概率与自由生成的尾位；固定分词、整数格式和小规模算术。局部读出有能力不意味着模型执行列式算法或稳定解决其他组合结构。

### [Autoguidance 使用同条件但较弱的独立模型作参照](https://arxiv.org/html/2406.02507v1)

[原榜 New #416](https://web.archive.org/web/20240605021850id_/https://arxiv.org/list/cs/new#item416)，精确 `2406.02507v1`。§4 Eq. 3、§5.1 Table 1、App. A。弱参照以相同噪声、时间和条件，但用较小或较少训练的独立 checkpoint。两套 EMA 与 model capacity、选取引导强度共同限制 EDM2/ImageNet 的 FID 和分布对照；组合 CFG 后另验导向与多样性。Ch24 已补这条独立参照支路。

### [MatMul-free LM 分别验证三值线性层与递推 token mixer](https://arxiv.org/html/2406.02528v1)

[原榜 New #426](https://web.archive.org/web/20240605021850id_/https://arxiv.org/list/cs/new#item426)，精确 `2406.02528v1`。§§3.1–3.3、4.2–4.5、5.2 Figs. 2、4 及 Tables 1–3。输入相关门控递推替代 QK/PV，三值线性层执行条件加减。GPU fused 与 reference、D5005 d=512 单 block 和 370M/1.3B 完整 token 外推各自分开；Table 2 与段落的局部时间表述不同。2.7B 的 49.9 对 50.7 是该任务集均值。证据不支持完整模型在 FPGA 上以 13W 实测，故保作者实验边界，仅报告。

### [诊断位置读口应同时控制因果 mask](https://arxiv.org/html/2406.02536v1)

[原榜 New #430](https://web.archive.org/web/20240605021850id_/https://arxiv.org/list/cs/new#item430)，精确 `2406.02536v1`。§§2.1–2.3、3.2–3.3、4.2–4.3 Tables 1–3 与 Fig. 5。对照因果 mask 和显式位置表示，用选定 hidden channel 或注意位置项做受控干预。局部工作点支持相关性与有限可控性，不授单一维度的位置语义、自然长尾或跨长度可用性。

### [推理误差诊断 v3：增同源与异源模型控制](https://arxiv.org/html/2311.08516v3)

[原榜 Replacement #612](https://web.archive.org/web/20240605021850id_/https://arxiv.org/list/cs/new#item612)，精确 `2311.08516v3`。§§3–4 Tables 4、5 与[原 v2](https://arxiv.org/html/2311.08516v2)对读。已发布版的出错位置及反思方法不重评；v3 在同五类受控题中新增 Gemini Pro 与 PaLM2 Unicorn 的对照。PaLM2 Unicorn 也是生成原轨迹的模型，可能使同源诊断对照有利。Gemini 缺部分提示路线，判错位置和判最终答案正确分别计。评价同类轨迹的出错诊断，不能外推任意语言模型或内部因果。

### [自适应稀疏 v3：补 Triton 实际子集读取](https://arxiv.org/html/2402.06126v3)

[原榜 Replacement #685](https://web.archive.org/web/20240605021850id_/https://arxiv.org/list/cs/new#item685)，精确 `2402.06126v3`。§§4.3、5.3 Fig. 8 与[原 v2](https://arxiv.org/html/2402.06126v2)对读。旧版已有主要门控与 FLOPs；v3 增 Triton 2.3.0 实现与单 RTX 3090 Ti、Llama2-7B 的报告工作点，按中间单元索引读 Up 和 Down 子集并将路由开销计入。约 50% 稀疏设定下的实际延迟只作原模型、形状、内核和路由边界，未运行本地硬件。

## 5. 缺口与下一步

- 本窗终态保留项。OpenAI、Anthropic、Google Research、FAIR、Kimi、智谱、文心及 MiniMax 的同期研究日切片未全部取得。Seed 的可见目录差 5 篇论文／29 个博客条目；千帆的 2024-06-05 原日志可读，但五个系统记忆操作的旧请求响应原页未恢复。以上不用于正面证据、Books 或无遗漏断言。获相应目标日官方存档、可核公开日的具名原件、历史协议版或作者工件后只重开对应条。
- 已停腾讯混元全源和可识别同身份、已停 Google OpenReview 同身份按原设置，无访问。需要明确恢复许可或获准原件才能定点重开。
- 边界交接。历史官方 GLM-4 文本、长上下文与视觉公开仅按实得当日原件，早一日 HF 提交不代表当时可下载。OpenAI SDK 1.31.1 的首次分发在 06-05T16:14Z 后，属于下日；Meta Cookbook 的分支工件与后续主线合入分别确认。Seed-TTS 本日只采技术稿量化评测内容，早期项目样例与弃用技术角色保留在对应历史窗。

- 窗外线索。原榜 Cross #443 的 [`2406.00503v1` 精确 arXiv 注册](https://api.datacite.org/dois/10.48550/arxiv.2406.00503)为 `arxiv.content`／`findable`／`registered=2024-06-04T03:18:34Z`，确认早于本窗；目标日跨列未增技术事件。精确主榜上榜日须有同期 math.OC 原公告，未移动现有报告的候选归属。身份与原读法保于[原始记录](../_sources/daily-20240606/SOURCE_EVIDENCE.md)。本窗可执行工作已处理，以上材料缺口仅按对应条件重开。

## 6. 复核

复核者：`/root/weekly_projects`

结论：通过

- 独立核对三份目标原榜正文哈希、前一公告对照、442/76/398 分栏及 DataCite／OAI 边界。逐条复算 88 对候选与证据，66 New、10 Cross、9 Replacement、3 工程或机构，39 项深入与 49 项标准。复核了 85 个论文位置和精确身份、附带三处机构或工程差分及其时间。对照 9 项修订的前后版本，并核本文各候选方法、主要对照、成本和适用边界。原榜宽名单及未恢复机构日档未全量深审。
- 分层复核明确排除样本，包括 N7 综述、N16 安全范围排除、N105 单领域应用、N162 已存在的作者正文，以及 19 个已读的具名版本差额。由版本差额查得 R612 的新增模型与 R685 的实际执行证据，原作者增补后回读。Cross #443 的注册早于本窗，移出候选。新核 16 项由原作者根据当期正件撰写，复核了新增行和证据。R590、R683、R661 的已有与新增实验已分清。
- 独立写前、写后核对实际 Books。Ch48 `7feedacd…`、Ch49 `c252e4ac…`、Ch38 `31dd9a00…`、Ch28 `e4194543…`、Ch24 `d1569cb5…` 每处仅增本项论证，邻接和 Git index `95a8d6ab…`、`5310537d…`、`a39a9070…`、`14e46c37…`、`25363222…` 核同。Ch45 已有近筛后全维子集计算与缓存身份边界，Ch30 已有非零低秩因子要扣除同缩放残余基座的起点，均不需改书。
- V3 格式与一致性、§3/4 配对、报告及旁证本地链接与锚点、工作树及暂存差异空白检查通过。外部保留按 §5 隔离。
