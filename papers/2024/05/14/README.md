# Daily Research — 2024-05-14

**规范：** V3
**窗口：** 2024-05-13 ～ 2024-05-13
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T05:49:41+08:00

## 1. 结论

- 有理传递函数让已知序列的 SSM 并行分支先得到有限冲激响应，再以带 padding 的卷积产生输出。运行时还需区分全序列 FFT 与递推状态。HMT 用分段查询回读旧压缩槽，SKVQ 则保留原位置信息并改变部分历史精度。它们在不同层面节约预算，不能由名义状态大小推同一服务曲线。
- OpenAI 两项 SDK 纠错的公开 PR 落在本日，合入成品和 GPT-4o 原新闻落在次日。工程兼容、产品开关和厂家模型证据在相应日期按实物记。
- Monday 原榜 471 个唯一 ID，主题筛选及固定／触发来源合计留下 40 个家族，7 项深入、32 项标准、1 项局部关闭。4 项重要修订均已审阅、不重复评分。Ch22 已整合一处有限 SSM 的频域推理断面，其余 39 项仅报告。全稿独立终验通过。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/)、[RSS](https://openai.com/news/rss.xml)、API 历史和 PyPI 日期窗；[#1413](https://github.com/openai/openai-python/pull/1413) 和 [#1415](https://github.com/openai/openai-python/pull/1415) 本日公开，GPT-4o 查原直播及首回放。 | 已检查 | 原 RSS GMT 和实际公开钟不是同一来源口径；已以原镜头和确日期的公开材料隔离至相邻日。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)、[05-13 新闻归档](https://web.archive.org/web/20240513032545id_/https://www.anthropic.com/news)、[API](https://platform.claude.com/docs/en/release-notes/overview)、[PyPI](https://pypi.org/pypi/anthropic/json) 0.25.8→0.25.9。 | 已检查 | 研究目录不能补列未公开内容；05-14 UTC 夜间的 SDK 是后续北京时间 05-15。 |
| SRC-GOOGLE-AI | [论文 4–5 页](https://deepmind.google/research/publications/page/4/)、[博客 9–11](https://deepmind.google/blog/page/10/)、[Google Research 2024](https://research.google/pubs/?category=2024)、[Gemini](https://ai.google.dev/gemini-api/docs/changelog) 和 [Vertex](https://cloud.google.com/vertex-ai/generative-ai/docs/release-notes) 条目及 SDK 邻版。 | 已检查 | 05-13T20:59:47Z wheel 及 05-14 当地 I/O 窗外，未用于这一日。 |
| SRC-META-AI | [Research](https://ai.meta.com/research/)、[博客 13–14 页](https://ai.meta.com/blog/?page=13)、[Engineering 五月](https://engineering.fb.com/2024/05/)、Llama3/Cookbook 05-12～14 日期切；N175 FAIR 原榜论文，Cookbook #499/#496 具名角色和 [#506](https://github.com/meta-llama/llama-cookbook/pull/506) 当日公开开头。 | 已检查 | 当前博客历史索引有限；工程日期不能同时证明所有分支公开。 |
| SRC-QWEN | [官方博客第 7–8 页](https://qwenlm.github.io/page/7/) 和 [Qwen1.5 主线](https://github.com/QwenLM/Qwen1.5/commits/main/?since=2024-05-12&until=2024-05-14)，主线与本窗最近提交分别核。 | 已检查 | 05-11 18:10+08 条在前；05-14 的训练文档随后，不重复 #394。 |
| SRC-DEEPSEEK | [站点](https://www.deepseek.com/)、[API 更新](https://api-docs.deepseek.com/updates/)、[V2 主线](https://github.com/deepseek-ai/DeepSeek-V2/commits/main/?since=2024-05-12&until=2024-05-14) 与 Base/Chat 工件边界。 | 已检查 | API 历史页起始 05-17，现条目与 Git 日期过滤不授当期完整覆盖。 |
| SRC-MOONSHOT | [平台日志](https://platform.kimi.com/blog/posts/changelog)、[GitHub](https://github.com/MoonshotAI)，04-30 Tool Calling 与 05-29 Blog 间回读。 | 已检查 | 只覆盖实际可读公告和组织条目。 |
| SRC-TENCENT-HUNYUAN | 用户暂停所有混元源及已识别同一身份，保持停止。 | 受阻 | 待明确复开授权或获授权精确原件后定点重开。 |
| SRC-ZAI | [正式 Research](https://www.zhipuai.cn/zh/research)、[新闻第 4 页](https://www.zhipuai.cn/zh/news?page=4)、[新版变更条](https://docs.z.ai/release-notes/new-released) 及 GLM-4/CogVideo/CogVLM 固定有界主线。 | 已检查 | 仅支持实际日过滤和历史目录覆盖。 |
| SRC-BYTEDANCE-SEED | [网本论文与博客](https://seed.bytedance.com/en/public_papers) 从官方 API 2024 游标 0/20/40 取得论文 19/18/10，博客 0/20 为 2/0。 | 受阻 | 公开响应 47/2 少于 total 52/31，不能按未返回条目报零。 |
| SRC-BAIDU-ERNIE | [ERNIE 技术博客](https://ernie.baidu.com/blog/zh/)、[文心 05 月 API 记录](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj)、发布与 develop 日切；05-13 Python SDK 增既有模型入口。 | 已检查 | 精确条目只证可调用名字，05-14 另记不同的接口参数。 |
| SRC-XIAOMI-MIMO | [官方入口](https://mimo.xiaomi.com/) 及 [可验早期 v1](https://arxiv.org/abs/2505.07608v1) 均为 2025 项目世代。 | 不适用 | MiMo 当时尚未存在。 |
| SRC-MINIMAX | 官方中英文技术博客、Agent Tech、[官方组织](https://github.com/MiniMax-AI) 以及中英文新闻第 9 页。 | 受阻 | 返回网页壳，对应历史技术声明、正文和日期未能界定。 |
| SRC-ARXIV | [Monday 13 May 原榜](https://web.archive.org/web/20240513041133id_/https://arxiv.org/list/cs/new)、同日捕获与 DOI/cs/stat 辅核；265 New、33 Cross、173 Replacement，唯一 ID 471。 | 已检查 | 原榜计数与实际主题筛选分开；附必要原件与版本对照。 |
| SRC-MLSYS | 由当年正式会同日触发，查 [官方日程](https://mlsys.org/virtual/2024/schedule) 本窗分钟和相关定点。 | 已检查 | 会址时区本日截止前只是签到、早餐；技术演说自北京时间次日开始，已在早期公开的论文不复计。 |

[实际来源与停点](../_sources/daily-20240514/SOURCE_EVIDENCE.md) · [精确版本与筛选](../_sources/daily-20240514/PAPER_NOTES.md)

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [OpenAI Python 1.28.2 的两项公开兼容修正](https://github.com/openai/openai-python/compare/v1.28.1...v1.28.2.patch) | 2024-05-13 | 新增序列化选项的版本门限定旧环境，轮询等待改用同步／异步各自的 sleep。 2+2+2=6 | 深入完成 | 仅报告 |
| [Llama 3 端侧部署样例钉住配置](https://github.com/meta-llama/llama-cookbook/pull/506) | 2024-05-13 | 在单个可核 Android 示例固定量化工件、上下文与 prefill 分块，配置估算与系统指标分开。 1+2+1=4 | 已关闭 | 仅报告 |
| [LLM-QBench](https://arxiv.org/html/2405.06001v1) | 2024-05-13 | 拆开等价变换、剪裁、重建及校准数据，固定量化条件逐项测。 2+2+2=6 | 标准完成 | 仅报告 |
| [人设问卷的被评估效应](https://arxiv.org/html/2405.06058v1) | 2024-05-13 | 同模型在可见题数和题组变化下会改变报告的社会可取性。 2+2+2=6 | 标准完成 | 仅报告 |
| [文本世界中按目标重组已有策略](https://arxiv.org/html/2405.06059v1) | 2024-05-13 | 将少样本目标下各预学策略的动作倾向合并，单独适应新目标。 2+2+2=6 | 标准完成 | 仅报告 |
| [极简任务提示的策略迁移](https://arxiv.org/html/2405.06063v1) | 2024-05-13 | 用单步／低信息任务提示诊断全轨迹示范保留的必要信号。 2+2+2=6 | 标准完成 | 仅报告 |
| [Hierarchical Memory Transformer](https://arxiv.org/html/2405.06067v1) | 2024-05-13 | 把当前片摘要用于回读已存分段记忆，保留相邻局部输入。 2+2+2=6 | 深入完成 | 仅报告 |
| [人和 AI 协作比较需要三条基线](https://arxiv.org/html/2405.06087v1) | 2024-05-13 | 同时量人单独、AI 单独和人机协作，基线改写会改变协作收益正负。 2+2+2=6 | 标准完成 | 仅报告 |
| [长文本 PPL 的局部性反例](https://arxiv.org/html/2405.06105v1) | 2024-05-13 | 长文本整段语言困惑度与长距离上下文问答不是同一性能指标。 2+2+2=6 | 标准完成 | 仅报告 |
| [指令选择按成本枚举合法重写](https://arxiv.org/html/2405.06127v1) | 2024-05-13 | 为固定 IR/ISA 语义先找可证等价，再在匹配规则中筛成本最低。 2+2+2=6 | 标准完成 | 仅报告 |
| [有理传递函数的整段 SSM 路径](https://arxiv.org/html/2405.06147v1) | 2024-05-13 | 直接得到有限长卷积核频谱，避免并行遍历时物化逐时刻状态。 3+2+2=7 | 深入完成 | 整合 `MODEL-LONG-CONTEXT` · [Ch22](../../../../books/part-02-model/22-long-context.md#ssm把累加器推广为有动态的状态) |
| [语音识别的真实与合成不流利组](https://arxiv.org/html/2405.06150v1) | 2024-05-13 | 按错误类型与流利性拆 ASR 整体词错率，测已知替代条件的偏差。 2+2+2=6 | 标准完成 | 仅报告 |
| [跨域离线策略先判断转移差异](https://arxiv.org/html/2405.06192v1) | 2024-05-13 | 用对比式表示筛源经验，使经验共享按动态差异选择。 2+2+2=6 | 标准完成 | 仅报告 |
| [DARA 在冻结骨干间共享适配投影](https://arxiv.org/html/2405.06217v1) | 2024-05-13 | 分别验证模态内适配与两骨干间的共享升维，定位测试只覆盖原模型与三组数据。 2+2+2=6 | 标准完成 | 仅报告 |
| [SKVQ](https://arxiv.org/html/2405.06219v1) | 2024-05-13 | 重排统计相近的通道并裁剪量程，近期和 sink 保高精度以减少长历史误差。 2+2+2=6 | 标准完成 | 仅报告 |
| [TODO 模式的复现与普通修正](https://arxiv.org/html/2405.06225v1) | 2024-05-13 | 由同次普通功能改动中的成对遗漏定位，分开位置检测和补齐质量。 2+2+2=6 | 标准完成 | 仅报告 |
| [自动模型卡的证据回指](https://arxiv.org/html/2405.06258v1) | 2024-05-13 | 把模型／数据文档拆字段生成并评估证据缺失，避免完备表面等于可追溯。 2+2+2=6 | 标准完成 | 仅报告 |
| [动态潜在表示面对无关像素](https://arxiv.org/html/2405.06263v1) | 2024-05-13 | 为世界模型分开承载与行动相关的历史和外部干扰因素。 2+2+2=6 | 标准完成 | 仅报告 |
| [从通用语言模型剪出领域模型](https://arxiv.org/html/2405.06275v1) | 2024-05-13 | 校准阶段按领域任务布置权重保留，单域多任务与单任务剪枝区分。 2+2+2=6 | 标准完成 | 仅报告 |
| [LMD3](https://arxiv.org/html/2405.06331v1) | 2024-05-13 | 用原训练分布密度与改写干预共同测试单样本的可学性。 2+2+2=6 | 标准完成 | 仅报告 |
| [DP-DyLoRA](https://arxiv.org/html/2405.06368v1) | 2024-05-13 | 联邦低秩适配在给定隐私预算内改变有效 rank，再核端侧内存。 2+2+2=6 | 标准完成 | 仅报告 |
| [开发助理的安全检查在交付前发生](https://arxiv.org/html/2405.06371v1) | 2024-05-13 | 区分开发者接受建议的位置、可做的审查与团队的交付保证。 2+2+2=6 | 标准完成 | 仅报告 |
| [Memory Mosaics](https://arxiv.org/html/2405.06394v1) | 2024-05-13 | 将多个学习到的关联记忆分工，用读写条件区分可恢复组合。 2+2+2=6 | 标准完成 | 仅报告 |
| [ARC 的声明式程序合成与表示选择](https://arxiv.org/html/2405.06399v1) | 2024-05-13 | 先从网格抽 objects 和 relations，再对多种对象描述分解搜索空间。 2+2+2=6 | 标准完成 | 仅报告 |
| [用奖励估计的不确定度选择监督](https://arxiv.org/html/2405.06424v1) | 2024-05-13 | 把多模型/贝叶斯代理给出的响应偏好置信度用于训练控制。 2+2+2=6 | 标准完成 | 仅报告 |
| [ProCIS 同时衡量何时介入与找对什么](https://arxiv.org/html/2405.06460v1) | 2024-05-13 | 检索命中按应介入的话轮和文档相关性共同记账。 2+2+2=6 | 标准完成 | 仅报告 |
| [SketchDream](https://arxiv.org/html/2405.06461v1) | 2024-05-13 | 以草图推深度并只扭曲到最近视角，让多视图控制分支把条件传播至其余视图；局部编辑细化 3D 掩码。 2+2+2=6 | 标准完成 | 仅报告 |
| [UniDM 对照表格补值的检索选择](https://arxiv.org/html/2405.06510v1) | 2024-05-13 | 等数量对照表格属性与行选择，将无检索的数据转换和 token 成本单列。 2+2+1=5 | 标准完成 | 仅报告 |
| [长尾问答的结构三元组与篇章](https://arxiv.org/html/2405.06524v1) | 2024-05-13 | 把可检索的长尾节点、证据格式与答案依赖分开验证。 2+2+2=6 | 标准完成 | 仅报告 |
| [并行离散图像预测的条件组合](https://arxiv.org/html/2405.06535v1) | 2024-05-13 | 在共享 masked token 预测中按条件重新组合 logits，让局部概念并入同一生成回合。 2+2+2=6 | 标准完成 | 仅报告 |
| [SEMamba 语音增强的因果与离线路径](https://arxiv.org/html/2405.06573v1) | 2024-05-13 | 把时／频建模、双向上下文、约束损失和推理处理开关分开。 2+2+2=6 | 标准完成 | 仅报告 |
| [低秩分解的准确与执行联合比较](https://arxiv.org/html/2405.06626v1) | 2024-05-13 | 在候选 rank、权重位置和层选择间建立精度／效率分界。 2+2+2=6 | 标准完成 | 仅报告 |
| [非交换数据的条件 conformal 可计算性](https://arxiv.org/html/2405.06627v1) | 2024-05-13 | 区别理论任意联合分布的有效性和特定反馈采样有可算 reweight。 2+2+2=6 | 标准完成 | 仅报告 |
| [视觉网络分析的图编码反例](https://arxiv.org/html/2405.06634v1) | 2024-05-13 | 在已知小图上对照静态图像输入与可检验节点关系。 2+2+2=6 | 标准完成 | 仅报告 |
| [Value Augmented Sampling](https://arxiv.org/html/2405.06639v1) | 2024-05-13 | 基座不再训，每步用训练出的价值估计对少量候选 token 重新加权。 2+2+2=6 | 标准完成 | 仅报告 |
| [SUPRA 将软最大值注意力适配为递归注意力](https://arxiv.org/html/2405.06640v1) | 2024-05-13 | 用可学 Q/K 特征、头衰减与输出 GroupNorm 继续训练已有模型。 2+2+2=6 | 标准完成 | 仅报告 |
| [可测忠实性模型补明评价约束](https://arxiv.org/html/2310.07819v2) | 2024-05-13 | 重要修订把普通微调无忠实性消融与 mask 分布检验的限制公开。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [JEI-DNN 增加早退门的目标形状和独立骨干对照](https://arxiv.org/html/2310.09163v2) | 2024-05-13 | 修订验证最优退点之后标签是否全为正，并比较专门／通用骨干。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [RNN/Transformer 检索边界的定理与实验收窄](https://arxiv.org/html/2402.18510v3) | 2024-05-13 | 修订删掉特殊 IsTree 的额外保证，并把混合架构结论收窄到可比。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [QServe 量化公式勘误](https://arxiv.org/html/2405.04532v2) | 2024-05-13 | 修订统一物理量与整数 zero-point 的位置，避免读者从错式落实现。 重要修订，不重复评分 | 深入完成 | 仅报告 |

## 4. 证据与知识整合

### [OpenAI Python 1.28.2 的两项公开兼容修正](https://github.com/openai/openai-python/compare/v1.28.1...v1.28.2.patch)

同一版本家族先公开 [#1413](https://github.com/openai/openai-python/pull/1413)（05-13T12:07:13Z）与 [#1415](https://github.com/openai/openai-python/pull/1415)（13:46:53Z）。#1413 更新 Pydantic2 锁定版本及字面类型识别，v1 包装器对 context、serialize_as_any 和非默认 warnings 明确拒绝。#1415 的固定头 570d28f 把 Runs.poll 的 time.sleep 换成同步 self._sleep 与异步 await self._sleep，已有轮询间隔／终态管理不因等待接口改动而消失。精确代码和测试只支持差分语义，未证吞吐、服务端状态或所有第三方依赖。GitHub tag 16:46:04Z，PyPI 首 wheel 16:46:50.204958Z，均北京时间次日，分开记。仅报告本 SDK 接口。

### [Llama 3 端侧部署样例钉住配置](https://github.com/meta-llama/llama-cookbook/pull/506)

[公开 PR #506](https://github.com/meta-llama/llama-cookbook/pull/506) 于 05-12T17:18:52Z 打开，北京时间 05-13 01:18:52。只采用打开前已存在且随 PR 公布的[首补丁 4612e092](https://github.com/meta-llama/llama-cookbook/commit/4612e0927ed3ba1ec90d2df6db2d1dc8e76ba958.patch)。该样例把 Llama 3 8B Instruct 的 q4f16_1、上下文 768、prefill 分块 256 以及 Android 手机的模型库和运行时分别列出。OnePlus 12（Snapdragon 8 Gen 3、12 GB）是作者报告的单机配置，JSON 内的 estimated_vram_bytes 是构建配置估计。没有可比的时延、能耗或复现数据，后续重写及 05-16T18:24:58Z 合并（北京时间 05-17）不回填。仅报告。

### [LLM-QBench](https://arxiv.org/html/2405.06001v1)

[原榜 New #11](https://web.archive.org/web/20240513041133id_/https://arxiv.org/list/cs/new#item11)，精确 `2405.06001v1`。§§3.1–3.3 与 Tables 1–4 对照校准数据、Llama-2-70B w2a16g64 的策略、制备时间。Table 5 的 KV 质量和 Fig.2 的 A100 速度另列，32K 入/512 出与指定模型/内核下的吞吐不能外推为任何 benchmark 或部署默认。只采控制位宽和校准试验的可比边界，留报告。

### [人设问卷的被评估效应](https://arxiv.org/html/2405.06058v1)

[原榜 New #25](https://web.archive.org/web/20240513041133id_/https://arxiv.org/list/cs/new#item25)，精确 `2405.06058v1`。正文按 Big Five 题项、可见题数与相同输出评分比较多个模型。对调反向表述及上下文长度使社会常模倾向可作外部诊断，不能从评分断言内部自我意识，亦不能把被试人格量表标准搬成模型通用行为。仅报告评价设计。

### [文本世界中按目标重组已有策略](https://arxiv.org/html/2405.06059v1)

[原榜 New #26](https://web.archive.org/web/20240513041133id_/https://arxiv.org/list/cs/new#item26)，精确 `2405.06059v1`。§§4–6/Figs.1–3 在良性 LIGHT 任务融合以前目标的动作 logits，对照从头 KG-A2C、冻结或解冻专家、加入随机专家。可训练的混合判别不自动取得新工具或执行权限。新任务环境、预训练策略可用性和样本数限制迁移；仅报告。

### [极简任务提示的策略迁移](https://arxiv.org/html/2405.06063v1)

[原榜 New #28](https://web.archive.org/web/20240513041133id_/https://arxiv.org/list/cs/new#item28)，精确 `2405.06063v1`。§4.2/Fig.1 同时采用固定任务说明及一个短 learned prompt，持续消费最近 K 步历史。§5.3 Figs.2／Tables 1–3 对照全轨迹和纯 learned prompt、提示长度，保良性仿真域；组合能力依训练任务族和目标空间，短提示质量不证其他长时策略可丢全部历史。仅报告。

### [Hierarchical Memory Transformer](https://arxiv.org/html/2405.06067v1)

[原榜 New #31](https://web.archive.org/web/20240513041133id_/https://arxiv.org/list/cs/new#item31)，精确 `2405.06067v1`。§§3.1–3.3/Fig.1：独立提取当前段检索 query、从已完成段 bank 做 recall，旧片尾部作短期感知接口；再编码当前片并追加压缩槽。§4/Fig.3 的训练预热与加 recall 后的 BPTT，§5 同基座 RMT／HMT 有条件区分。原记忆、recall 计算及跨段训练均计费。同期 [#5](https://github.com/OswaldHe/HMT-pytorch/pull/5) 01:00:08Z 公开，01:00:14Z 合并；精确头 `5316623…` 将 OPT 的输入嵌入宽度用于 memory map，另有加载远端数据代码的信任变化。只作静态接口记录，未运行任何外部代码，不为隔离或适配作保证。同一家族深入处理版本与训练机制，因此留报告。

### [人和 AI 协作比较需要三条基线](https://arxiv.org/html/2405.06087v1)

[原榜 New #41](https://web.archive.org/web/20240513041133id_/https://arxiv.org/list/cs/new#item41)，精确 `2405.06087v1`。原 v1 的汇总区分 augmentation 相对 human-only 与 synergy 相对 max(human, AI)，并按决策和内容生成任务分层。数百效应值来自多类模型和试验，人与模型强弱可能同时影响角色分配，不能把调节量当人机流程因果。后到 10 月正式版不替代本日。仅报告三方对照设计。

### [长文本 PPL 的局部性反例](https://arxiv.org/html/2405.06105v1)

[原榜 New #48](https://web.archive.org/web/20240513041133id_/https://arxiv.org/list/cs/new#item48)，精确 `2405.06105v1`。正文 Table 1 的同模型长度/任务分组、上下文位置分析表明 PPL 尤受局部普通 token 影响，不能替代稀疏证据定位及推理。保留目标长度、训练 context 上限、题集切片和准确分母；作者的弱相关无权证明 PPL 在所有语料中完全无价值。仅报告。

### [指令选择按成本枚举合法重写](https://arxiv.org/html/2405.06127v1)

[原榜 New #57](https://web.archive.org/web/20240513041133id_/https://arxiv.org/list/cs/new#item57)，精确 `2405.06127v1`。正文 CEGISAll、Figs.1–3 用 counterexample 验候选等价并在固定宽度/指令集合去重，Fig.4 分量展示不同剪枝与运行时间。支持的候选语义、成本度量及搜索完备范围必须一起限定，局部最短规则不保证 GPU 全图最优或实际 latency。仅报告编译合成接口。

### [有理传递函数的整段 SSM 路径](https://arxiv.org/html/2405.06147v1)

[原榜 New #68](https://web.archive.org/web/20240513041133id_/https://arxiv.org/list/cs/new#item68)，精确 `2405.06147v1`。§3.1–3.3、Fig.2/Alg.1 对已知长度以有理分式参数学习有限截断核，按根点评估 FFT 系数后逐点比值，recover 有限冲激响应，再用带 padding 的线性卷积。切回流式需把截断分子恢复成伴随实现读出，近极点数值必须验；v1 Eq.16 末行印刷错已在窗外 v2 两处改正，报告不采用错置矩阵。§4.1／App. Tables 6–7 使用单层与指定长度/维度。同期 [固定代码](https://raw.githubusercontent.com/ruke1ire/RTF/03bcc88d6883eb7bb568b2388c7f8fa38054a9ff/rtf.py) 的 get_k 接受不超过配置截长的输入，forward 与 step 各走不同通路；静态看到 get_C 的左侧线性求解，不把它当作 Eq.13 行向量形式的逐位验证。Ch22 把这道转换检查并入状态和扫描段。

### [语音识别的真实与合成不流利组](https://arxiv.org/html/2405.06150v1)

[原榜 New #70](https://web.archive.org/web/20240513041133id_/https://arxiv.org/list/cs/new#item70)，精确 `2405.06150v1`。§3.1–3.3/§4.1–4.2 将真实 FluencyBank 子集与插入重复等合成反差分开，测六个具体 ASR 下错误分布。人群抽样、录音差异与语言不能由合成反事实控制，不用于医疗诊断或全部用户公平保证。仅报告。

### [跨域离线策略先判断转移差异](https://arxiv.org/html/2405.06192v1)

[原榜 New #80](https://web.archive.org/web/20240513041133id_/https://arxiv.org/list/cs/new#item80)，精确 `2405.06192v1`。§§3.1–3.4/Figs.2–3 训练对比表示估计源目标的 transition 信息差，§5 Tables 1–2 在固定 MuJoCo/多种动态偏移对比全集混合与既有过滤；离线标注选择与策略价值各自可复查。只选良性模拟指标。目标动态样本和可对齐假设限制较强时保目标单训，留报告。

### [DARA 在冻结骨干间共享适配投影](https://arxiv.org/html/2405.06217v1)

[原榜 New #94](https://web.archive.org/web/20240513041133id_/https://arxiv.org/list/cs/new#item94)，精确 `2405.06217v1`；[同期作者仓](https://web.archive.org/web/20240513051044id_/https://github.com/liuting20/DARA) 05-13T05:10:44Z 可见。§§3.1–3.2/Fig.2/Eqs.1–5 分别冻结视觉与语言骨干，DA 先做各自模态适配，RA 构建各自的降维表示，把各自专用与参数共享的升维输出拼接。Tables 1–4 对 RefCOCO、RefCOCO+、RefCOCOg 的视觉定位与原组内消融，更新比例的分母只用两个骨干的参数。有限配置未验证实时运行或跨域使用，后到 IEEE 日期不能提前。仅报告。

### [SKVQ](https://arxiv.org/html/2405.06219v1)

[原榜 New #96](https://web.archive.org/web/20240513041133id_/https://arxiv.org/list/cs/new#item96)，精确 `2405.06219v1`。§3.1/Fig.2/Eqs.1–3 的重排由 Q/K 同置换与 V/输出对应关系抵消，支持量化前等价而非量化后等价；离线选组和裁剪，动态估计当前 scale/zero。§3.2/Fig.3 过窗才量化，固定 sink，高精及 metadata 均计；§4.3 Tables 2–4 区分组、窗口与方法，本机数字和 App. Table 5 roofline 估算分开。整体已见 Ch45 的分组和保真 frontier，留特定校准及实验条件于报告。

### [TODO 模式的复现与普通修正](https://arxiv.org/html/2405.06225v1)

[原榜 New #98](https://web.archive.org/web/20240513041133id_/https://arxiv.org/list/cs/new#item98)，精确 `2405.06225v1`。§§3.2–3.3/Table 1 用历史提交和人工验证定义漏标位置，Table 2 分开评价建议的普通维护补齐；保留是否存在其它同型位置的混淆。只用于普通维护，不提供故障武器化、利用、跨仓攻击或无人合并。原有仓库结构、语言及手工判断限制迁移，留报告。

### [自动模型卡的证据回指](https://arxiv.org/html/2405.06258v1)

[原榜 New #114](https://web.archive.org/web/20240513041133id_/https://arxiv.org/list/cs/new#item114)，精确 `2405.06258v1`。§§3–5/Tables 1–2/Fig.2 将 CardBench 的模型、数据角色和字段拆开，再用原论文／README 检索来支持结构化生成和评价；被披露信息和原件里完全不存在的信息不同。需保生成证据可回指人工，不能把生成风险字段当外部审计、申请许可或事实真值。仅报告。

### [动态潜在表示面对无关像素](https://arxiv.org/html/2405.06263v1)

[原榜 New #117](https://web.archive.org/web/20240513041133id_/https://arxiv.org/list/cs/new#item117)，精确 `2405.06263v1`。方法与附录将被遮挡输入的在线 RSSM 和原输入的 EMA 分支对齐，以与动作有关的动态/回报构成约束。§4–6 在有限良性仿真比较 Dreamer、分支消融和不同背景干扰。只能在实测良性台架支持对干扰更稳，不授真实物理环境一律可靠。仅报告。

### [从通用语言模型剪出领域模型](https://arxiv.org/html/2405.06275v1)

[原榜 New #123](https://web.archive.org/web/20240513041133id_/https://arxiv.org/list/cs/new#item123)，精确 `2405.06275v1`。§§3.1–3.3 的双重要度与 §§4–5 Tables 2–3 分开一般权重与领域权重，比较同稀疏率和后续 LoRA；表面稀疏若未落硬件不提供延迟保证；后训练回退、跨域准确与实际部署速度需另测。仅报告。

### [LMD3](https://arxiv.org/html/2405.06331v1)

[原榜 New #151](https://web.archive.org/web/20240513041133id_/https://arxiv.org/list/cs/new#item151)，精确 `2405.06331v1`。§4/Fig.1 用 embedding KDE，§§5.3–5.4/Figs.2–3 对具体测试题增释义作控制干预，另外用预训练语料密度做相关分析。用意是检验估计量，不提供混入公开测评的方案。重复、语义近邻、训练规模与模型族影响关系，不能用估计值直接代表知识或通用数据归因。仅报告。

### [DP-DyLoRA](https://arxiv.org/html/2405.06368v1)

[原榜 New #165](https://web.archive.org/web/20240513041133id_/https://arxiv.org/list/cs/new#item165)，精确 `2405.06368v1`。只采防护与训练部分。正文的方法在不同 clients／非 IID 条件保原隐私会计，rank 随训练选择而非给每客户任意信任。Figs.2–6 多域任务、隐私预算、设备分割和模型内存为对照；不能让 rank 本身担保差分隐私或推演攻击。仅报告。

### [开发助理的安全检查在交付前发生](https://arxiv.org/html/2405.06371v1)

[原榜 New #166](https://web.archive.org/web/20240513041133id_/https://arxiv.org/list/cs/new#item166)，精确 `2405.06371v1`。§§3.3–3.7/Table 1 和 Fig.2 据 27 个访谈和辅以论坛读数，保开发者如何在阅读、测试、交付阶段进行普通审阅的防护性归纳。样本自报不能推出真实缺陷率或某 SDK 的安全等级。仅报告。

### [Memory Mosaics](https://arxiv.org/html/2405.06394v1)

[原榜 New #175](https://web.archive.org/web/20240513041133id_/https://arxiv.org/list/cs/new#item175)，精确 `2405.06394v1`。§§2–4/Figs.1–5 将固定训练的特征取法与推理时增长的关联对分开；值包含下一观察，读时只访问已经提交的历史对，读写留出目标时钟，三月球任务中多头学习周期关系。§5/Figs.10–13 的合成及有限文本评估只证该网络、样本和条件，不能由透明合成任务推出真实语言内部解耦或固定状态。仅报告。

### [ARC 的声明式程序合成与表示选择](https://arxiv.org/html/2405.06399v1)

[原榜 New #176](https://web.archive.org/web/20240513041133id_/https://arxiv.org/list/cs/new#item176)，精确 `2405.06399v1`。§§2.1–3.1、Fig.2 把对象表征与规律描述分开，正文 ARC 测试固定谓词库和预算中比较多表征与单一编码。经验受人写的原语与分解影响，不把求得少量 grid 程序视为通用推理或在其它域自动搜索。仅报告。

### [用奖励估计的不确定度选择监督](https://arxiv.org/html/2405.06424v1)

[原榜 New #186](https://web.archive.org/web/20240513041133id_/https://arxiv.org/list/cs/new#item186)，精确 `2405.06424v1`。§3.3/Fig.3 的 URM 通过 MC dropout 将成对 reward gap 的概率差拆不同不确定度。§4.2/Table 2 固定 DPO 数据考察随机顺序与基于 proxy 的课程，§5 Tables 3–5 再比较 loss 权重与单应答代理。无学习率衰减的课程和加权目标分开，置信代理及 GPT 裁判不能认证一般对齐或安全。仅报告。

### [ProCIS 同时衡量何时介入与找对什么](https://arxiv.org/html/2405.06460v1)

[原榜 New #199](https://web.archive.org/web/20240513041133id_/https://arxiv.org/list/cs/new#item199)，精确 `2405.06460v1`。§§3–6，Fig.6 的 npDCG 区分早／晚插入和文档相关，Fig.7 的检索与主动分类分开，Tables 3–4 以固标注对照。主动出现频率和早触发代价依话题、标注规则和真实用户需求，未赋发送或调用权限。仅报告。

### [SketchDream](https://arxiv.org/html/2405.06461v1)

[原榜 New #200](https://web.archive.org/web/20240513041133id_/https://arxiv.org/list/cs/new#item200)，精确 `2405.06461v1`。§4.1/Eq.2 在 MVDream 的 ControlNet 分支只显式给原草图和最近的深度 warp，远视角是空输入，由跨视图 Attention 共享；§4.3.2 以精化的 3D 标签投影保护未编辑区，并交替优化整物体及局部。§5.2 Tables 1–2 分别在自选 20/15 例比较文本对齐，Fig.10/12 为定性机制消融，CLIP 分数不能证几何精度或任意草图泛化；作者例示复杂几何、局部细节与逐样本优化成本。仅报告。

### [UniDM 对照表格补值的检索选择](https://arxiv.org/html/2405.06510v1)

[原榜 New #221](https://web.archive.org/web/20240513041133id_/https://arxiv.org/list/cs/new#item221)，精确 `2405.06510v1`。§§4.2–4.4/5.3 与 Tables 8–9 分别将选出的属性、记录换成等数量随机表项，测对补值的影响。Table 10 在明确不使用检索的转换分支比较解析与平铺序列化，并对照简单和构造的目标提示。Table 7 单列相对 FM 的额外 token。原表集、模型和人工参照固定，不能由此确认生产数据质量或通用检索效果。[MLSys 正式稿](https://proceedings.mlsys.org/paper_files/paper/2024/hash/dcb38c6ad7911842ab31081be9540b89-Abstract-Conference.html) 记 05-29，不用来前移日期。仅报告。

### [长尾问答的结构三元组与篇章](https://arxiv.org/html/2405.06524v1)

[原榜 New #224](https://web.archive.org/web/20240513041133id_/https://arxiv.org/list/cs/new#item224)，精确 `2405.06524v1`。§§3–4/Table 1 比较精确长尾测试构造和注入 passages／知识三元组。用 gold 或选中检索原件时权限/噪声不同，AMR 排序可改善有限系统，不能从检到 triple 推下游事实正确或同样访问成本。仅报告。

### [并行离散图像预测的条件组合](https://arxiv.org/html/2405.06535v1)

[原榜 New #228](https://web.archive.org/web/20240513041133id_/https://arxiv.org/list/cs/new#item228)，精确 `2405.06535v1`。§§2.1–2.4/Fig.1 组合无条件／单条件离散分布并对未填 token 并行预测，§3.3–3.5/Fig.2 把多概念满足率、FID 和采样用时分别比较。只在实测提示和图像质量/文本匹配指标，后验组合一般不等真实联合分布，不能照搬扩散结果。仅报告。

### [SEMamba 语音增强的因果与离线路径](https://arxiv.org/html/2405.06573v1)

[原榜 New #241](https://web.archive.org/web/20240513041133id_/https://arxiv.org/list/cs/new#item241)，精确 `2405.06573v1`。§§3.1–3.3、§4 的 speech enhancement 对照按具体语料和损失组合，增强频谱与延迟质量需同模型部署条件验证。双向机制得读取完整观测段，不能从离线分数推单帧因果、实时或通用理解。仅报告。

### [低秩分解的准确与执行联合比较](https://arxiv.org/html/2405.06626v1)

[原榜 New #259](https://web.archive.org/web/20240513041133id_/https://arxiv.org/list/cs/new#item259)，精确 `2405.06626v1`。§§3.1–3.4、§4 将 rank、被分解 tensor 与 layer 当独立旋钮，并用真实测试基准或模型吞吐验证组合；先对比原 dense 与物理执行，再看尺寸压缩，不能把低秩乘法数量直接折作 GPU 延迟。保持任务、稀疏恢复训练和设备形状条件。仅报告。

### [非交换数据的条件 conformal 可计算性](https://arxiv.org/html/2405.06627v1)

[原榜 New #260](https://web.archive.org/web/20240513041133id_/https://arxiv.org/list/cs/new#item260)，精确 `2405.06627v1`。§4.2 Theorem 4.1 通过联合密度诱导一般置换权重，§5 Eq.8 在 Y|X 保持不变的反馈移位中因式分解，截断估计进一步换计算和精度。黑盒优化／主动学习仅为该假设下对照。必须知道所需联合概率或协议可重算相关权重，完整极一般形式开销不可用；仅合成实验与有限样本覆盖，不能泛化成分布无假设的生产风险保证。仅报告。

### [视觉网络分析的图编码反例](https://arxiv.org/html/2405.06634v1)

[原榜 New #261](https://web.archive.org/web/20240513041133id_/https://arxiv.org/list/cs/new#item261)，精确 `2405.06634v1`。§§3–5 固定 maximum degree、balanced triad 和 component 三类任务，控制具体样本与模型的显示格式。渲染辨认、语言解析与组合推断混杂，指标不证明任何 VLM 无法学习图算法或已得到真实网络识别。仅报告。

### [Value Augmented Sampling](https://arxiv.org/html/2405.06639v1)

[原榜 New #263](https://web.archive.org/web/20240513041133id_/https://arxiv.org/list/cs/new#item263)，精确 `2405.06639v1`。§3.3/Fig.1 以 TD 拟合前缀值，对基座 top 候选进行受限值修正。§4.1–4.3/Figs.2–5 逐分对比质量、偏好和 KL，§4.7/Table 3 消融价值估计。剪掉未进候选的词、额外逐步前向和奖励偏差不会消失；只用摘要／风格等良性任务，不把启发式当全局或安全最优。仅报告。

### [SUPRA 将软最大值注意力适配为递归注意力](https://arxiv.org/html/2405.06640v1)

[原榜 New #264](https://web.archive.org/web/20240513041133id_/https://arxiv.org/list/cs/new#item264)，精确 `2405.06640v1`。§2.3 Eqs.9–10/Fig.2 正文定义新核，输出 GroupNorm 替换分数分母，对照训练并行和推理递归属于新算子等价，不继承旧 softmax 数值。§3 Tables 1–3 分开短 NLU、长 Qasper/NarrativeQA 与上训练稳定性；基座既有训练预算和长程落差需保留，不能从小追加训练宣称完全继承。仅报告变体与反例。

### [可测忠实性模型补明评价约束](https://arxiv.org/html/2310.07819v2)

[原榜 Replacement #337](https://web.archive.org/web/20240513041133id_/https://arxiv.org/list/cs/new#item337)，精确 `2310.07819v2`。对读 [前版 2310.07819v1](https://arxiv.org/html/2310.07819v1)。v1 已有 mask-aware 微调、删除评价和 MaSF 分布统计。v2 §6/Appendix B 的新增限制是普通微调的忠实性消融不能直接比较，分布内只作统计检验，仍需固定模型、多次运行及验证人口。非医疗切片取 Fig.4，配置差异不是对其它模型后处理的证明。仅报告评价适用边界。

### [JEI-DNN 增加早退门的目标形状和独立骨干对照](https://arxiv.org/html/2310.09163v2)

[原榜 Replacement #339](https://web.archive.org/web/20240513041133id_/https://arxiv.org/list/cs/new#item339)，精确 `2310.09163v2`。对读 [前版 2310.09163v1](https://arxiv.org/html/2310.09163v1)。v1 已有冻结 backbone 联合训练 gates 与 intermediate classifiers。v2 §§9.12/9.14–9.16、Figs.15/17–21 在 ImageNet T2T-ViT-14 与 Dynamic Perceiver 的不同骨干上量早退，并在 SVHN 的 Fig.19 对比 ExitIfMin/ExitSubsequent、Fig.20 单列条件准确率。标签后继条件改变会影响整条退出曲线。Mul-Add／准确率和平台真实耗时不同，结果不等 LLM token 早退保证。仅报告。

### [RNN/Transformer 检索边界的定理与实验收窄](https://arxiv.org/html/2402.18510v3)

[原榜 Replacement #380](https://web.archive.org/web/20240513041133id_/https://arxiv.org/list/cs/new#item380)，精确 `2402.18510v3`。对读 [前版 2402.18510v2](https://arxiv.org/html/2402.18510v2)。v2 已有外部上下文读取、单 attention 混合、IsTree 测试及复杂度前提。v3 §§5–6/Theorem 5.7/App.B.12 保留一般任务的有限位宽与 CoT 长度条件，删 v2 的二元无 CoT 特例论证，普通 IsTree 对照保留。同 Fig.5 的作者总结从最优缩成与 Transformer 可比。固定 model dim 的存储和允许从外部重读的预算分开，不能把旧宣传句作为通用检索能力。仅报告。

### [QServe 量化公式勘误](https://arxiv.org/html/2405.04532v2)

[原榜 Replacement #427](https://web.archive.org/web/20240513041133id_/https://arxiv.org/list/cs/new#item427)，精确 `2405.04532v2`。对读 [前版 2405.04532v1](https://arxiv.org/html/2405.04532v1)。v1 已有 W4A8KV4 的内核和部署对照。v2 §3.1 Eq.1 将表达由 (X+z)/s 改成 X/s+z，符合原式 z 的整数标度，使整数零点和原反量化在同一单位。其余吞吐图、条件和测试基本沿用，4-bit 论文性能不再重计，代码路径另有版本边界。仅报告本日勘误。

## 5. 缺口与下一步

本窗终态保留项如下。它们不用于正面证据、Books 或无遗漏断言。获得各项指定原件或授权后，只定点重开受影响事项。

- 腾讯混元整源、已识别同身份及已明确停止的会议材料维持停点。仅获授权精确原件或明确恢复对应授权时重开，停点不授候选、书稿和覆盖证明。
- [MiniMax](https://www.minimax.io/blog) 缺当期可读的技术正文与绑定日期；[Seed](https://seed.bytedance.com/en/public_papers) 官方分页少于标称条数。可接受能在同期官方目录证日、一手技术原文或可绑定版本，送达后只重开受影响来源。
- GPT-4o 的同期直播、正式正文与 SDK 先后已交下一报告窗口，详见[来源对读](../_sources/daily-20240514/SOURCE_EVIDENCE.md)。若出现当前 RSS 绝对时钟下的完整同期原件，应仅重核文章归属，不预先覆盖已能确认的工件发布事件。

## 6. 复核

复核者：`/root/weekly_org`（独立非作者）

结论：通过

- 逐项核对 15 条登记来源及触发来源的实际窗口、历史原件、查询停止范围与可采用角色。复算两份 Monday 原榜均为 1,387,283 字节、SHA256 `2a14dc5087710e18cfdafda2cec92ebab8064eb67d1a6ef5f82cf502ccd967fc`。全榜 265 New、33 Cross、173 Replacement 共 471 个唯一 ID。逐项对回正文与候选 40 个家族的日期、证据范围及 Books 决定，包括 34 项 New、4 项 Replacement 及两项工程角色。未把 DOI 登记、OAI 记录或整页标题当候选清单。
- 回读七项深入材料，核对 HMT 的 recall / local context，RTF 的有限冲激响应及实现转置风险，四个前后精确版本与 OpenAI SDK 两个本日公开修正。对标准项对回各自原件关键机制与对照，包括 DARA 的两个冻结 backbone 和 UniDM 的等数量随机及无检索转换。复查 #506 首补丁限定 q4f16_1、768／256 和作者单设备样例。按 4 分做局部关闭，保留接口说明和可复查原件。
- 定点复核 R337/R339/R380/R427 的真实版本差额，修正图号、旧版已有统计与一般 IsTree 边界。另按用途和证据差分抽检 N37/N81/N180/N203/N232、C272/C293、R314/R319/R420/R428/R468。明确停点的材料只核身份。未遍历其余排除材料全文，未运行模型或重做性能实验。混元、Seed 分页缺口、MiniMax 和 GPT-4o 日期角色按 §5 隔离。

- Ch22 的 RTF 整合经 `/root` 使用精确 `2405.06147v1` §§3.1–3.3 / Algorithm 1 与现有 affine-scan 段，同项独立写前、实际写后复核均通过。当前 [Ch22](../../../../books/part-02-model/22-long-context.md) 只增标记 `SF-2024-ARXIV-2405-06147` 的段落和空行，原邻段保全。暂存对象 `15e61393dc98196100c5dfc07550db8afa29e8c8` 未改变。
- V3、9 处本地文件与锚点、目标工作树与暂存区空白检查通过。作者此前记录 254 + 42 项测试通过。
