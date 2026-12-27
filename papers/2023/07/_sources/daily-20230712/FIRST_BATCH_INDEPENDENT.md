# 2023-07-12 Daily：独立首批准入

复核者：主协调，非日报作者。以北京时间 07-11 自然日为窗，实读 [当期官方 New](https://web.archive.org/web/20230711010237id_/https://arxiv.org/list/cs/new) 的 New #45/#253/#332/#406 及 Anthropic 官方 07-11 页面；本回执不签日报、书稿或其余题摘。

- [When Do Transformers Shine in RL? v1](https://arxiv.org/html/2307.03864v1)：**通过。** §§2/3 以观察历史足不足、当前动作多久之后有回报差两个轴设计任务，§5.1–5.3 显示 Transformer 优势更可靠地见于远程记忆，增加层/头没有一致改善长程信用，PyBullet 1.5M 步多数短记忆任务 LSTM 样本效率更高。可改「长上下文解决长程 RL」的解释，不凭有限任务断言任何架构不能做信用分配。
- [Miriam v1](https://arxiv.org/html/2307.04339v1)：**通过。** §§6/7 的 block 与 grid 粒度让调度器可限制单个 kernel 的并行占用，非提高 stream 优先级即能抢占任意正在跑的 kernel。§8.2/Fig.8 受测 MDTB A 相对 Sequential 端侧吞吐增加，但紧急任务的延迟在两台设备上仍多 21%/28%；总体与紧急请求延迟不是同一个利用率指标。
- [Read, Look or Listen? v1](https://arxiv.org/html/2307.04532v1)：**通过。** §§2–4 把人标「某种输入足够回答」扩大到全 TVQA 的分类标签，再在模型端遮蔽模态做另一件事。99% 属扩展标签及该题组，不是逐题人工实测或普遍模态比例；图像能力、听觉与字幕捷径要分验，不把单次屏蔽解释为唯一因果路径。
- [AnimateDiff v1](https://arxiv.org/html/2307.04725v1)：**通过。** §§3–4 的时间模块在同一个 SD v1 基座训练，再插入同系模型；免特定模型重训不等免第一次视频训练。评估和局部退步由作者继续读回，不能宣布任意 adapter、基座、视频长度或物理稳定性兼容。
- [Claude 2](https://www.anthropic.com/news/claude-2)与[模型卡](https://assets.claude.com/bd2a28d2535bfb0494cc8e2a3bf135d2e7523226.pdf)：**通过合理的测量反侧，不采未披露机制。** 作者原发与同日可见报道界定日期，100k 输入接口、训练曲线随上下文长度和有限基准均是不同测试；相对 Claude 1.3 的部分改进不能外推所有能力，主要价值是当期同卡测量口径可分解。

代表排除： [行人轨迹 v1](https://arxiv.org/abs/2307.03786v1)题摘中的驾驶特定轨迹误差和预测速度不支撑本项目主通用路径；[ChatGPT 调查 v1](https://arxiv.org/abs/2307.04251v1)主题相关但无新对照；[Google ArchGym](https://research.google/blog/an-open-source-gymnasium-for-machine-learning-assisted-computer-architecture-design/)与[六月 v1](https://arxiv.org/html/2306.08888v1)是已见的统一环境、预算和搜索方法，不因官方 Blog 回顾首发。保持发现记录的后批和来源缺项，不用此签署代替证据或 Books 判断。
