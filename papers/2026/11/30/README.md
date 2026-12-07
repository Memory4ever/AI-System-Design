# Daily Research — 2026-11-30

**规范：** V3
**窗口：** 2026-11-29 ～ 2026-11-29
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-30T09:43:34+08:00

## 1. 结论

本窗核验 3 个发布家族：1 个稳定版与 2 个此前已审家族的重要预发行差额。只对改变正确性、状态所有权或可用性合同的部分加深。arXiv 的 12 个目标分类本窗都明确无公告，美东周日批次落在下一个北京时间自然日。

最值得带回书稿的是：**恢复进程全局随机状态，不等于恢复下一次真正抽样的独立生成器**。已补入 Ch35。Qwen 的位置认领需要单独验证写入权，Kimi 的功能档位变化也不等于撤销已经开始的操作；两者的预发行形态只作版本证据。星期一无到期 Weekly。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/index/)首条 11-24→11-20；点查 [API Changelog](https://developers.openai.com/api/docs/changelog)近端日期。 | 已检查 | 未见本窗可核技术事件；暂缓学科不纳入。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)最新日期 11-25 Rust→11-23，至窗口前停止。 | 已检查 | 未见本窗机构研究。 |
| SRC-GOOGLE-AI | [Google Research 11 月目录](https://research.google/blog/2026/11/)上沿 11-25→11-23，[DeepMind News](https://deepmind.google/blog/)公开栏目与 [Pubs](https://research.google/pubs/)年级入口。 | 受阻 | 机构论文无法日级枚举；不访问用户停查的指定材料。 |
| SRC-META-AI | [Meta Research](https://research.meta.ai/)上沿 11-09 Muse Ember→11-06；[旧 FAIR 入口](https://ai.meta.com/research/publications/)确实返回不可用。 | 受阻 | 不以公开新闻切片代正式目录。 |
| SRC-QWEN | [官网公开卡片](https://qwen.ai/home)所见研究 11-16→09-20；[Code releases/Atom](https://github.com/QwenLM/qwen-code/releases.atom)和两个具名正式 tag/精确比较厘清版本。 | 受阻 | 本次双语研究 CMS 下载截断，现存可读片不是完整日级目录；Code 发行原件可用。 |
| SRC-DEEPSEEK | [Research & News](https://deepseek.com/en/news/)公开研究切片上沿 06-24，未见本窗具名事件。 | 已检查 | 不由站点运营状态推模型更新。 |
| SRC-MOONSHOT | [Kimi Research](https://www.kimi.com/en/blog/)研究卡 K3.1 10-24→K3 07-16；[平台博客](https://platform.kimi.com/blog)和 [Kimi Code Atom](https://github.com/MoonshotAI/kimi-code/releases.atom)定点核 a731006、前版和差额。 | 已检查 | Desktop canary 须手动走 CDN，不视为 GA。 |
| SRC-TENCENT-HUNYUAN | 按已有用户停查约束不访问该组或替代路径。 | 受阻 | 不记零命中。 |
| SRC-ZAI | [Research「全部」](https://www.zhipuai.cn/zh/research)上沿 GLM5.4 11-22→08-26；[Release Notes](https://docs.z.ai/release-notes/new-released)仅确认可见近端未见当窗。 | 已检查 | 不从 CMS 编辑日倒推出新模型。 |
| SRC-BYTEDANCE-SEED | [Public Papers](https://seed.bytedance.com/en/public_papers)日期上沿 11-14→11-08，再点查[研究首页](https://seed.bytedance.com/en/research)和 [VeOmni](https://github.com/ByteDance-Seed/VeOmni/releases)上沿 0.1.14（11-26）。 | 已检查 | 旧发布已经处理；不把置顶日期当首公开。 |
| SRC-BAIDU-ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/) 11-11→11-09；[官方 release](https://github.com/PaddlePaddle/ERNIE/releases)可见 4.5 为 2025 年。 | 已检查 | 未见本窗新机制。 |
| SRC-XIAOMI-MIMO | [Paper / Blog](https://mimo.xiaomi.com/)公开卡、[MiMo-Code Atom](https://github.com/XiaomiMiMo/MiMo-Code/releases.atom)到最新稳定 v0.1.18（11-27），历史时间以固定原件为准。 | 已检查 | 无后继发布；研究卡若无日期不作全站断言。 |
| SRC-MINIMAX | [英文博客](https://www.minimax.io/blog)11-26 H3、[中文博客](https://www.minimaxi.com/blog)首 11-28；[Agent Tech Blog](https://code.minimax.io/docs/techblog)上沿 11-17。 | 已检查 | 不重收前日已判的内部评估或重刊。 |
| SRC-ARXIV | [12 个目标日官方页及节日排期](../_sources/daily-20261130/DISCOVERY.md)，均实际返回目标日期与明确零条目，无后页。 | 已检查 | 美东 Nov29 晚已超出本窗；其他独立公布途径不据此计零。 |
| SRC-DEEPSPEED | 由[前日窗外交接](../29/README.md#5-缺口与下一步)触发，仅点查 [v0.20.2](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.20.2)正式发行和必要原始代码。 | 已检查 | 周频目录未重扫；发行与更早 PR 分开。 |
| 补检：[公开查询示例](https://www.google.com/search?q=2026-11-29+LLM+AI+system+research+release) | [两条日期查询与具名官方回查](../_sources/daily-20261130/DISCOVERY.md)，只读首批结果，回到原始材料。 | 已检查 | 不把转载或推荐日期算研究披露，不宣称全网覆盖。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Qwen Code v0.29.0 nightly c66e3b5a](https://github.com/QwenLM/qwen-code/releases/tag/v0.29.0-nightly.20261128.c66e3b5a) | 2026-11-29 | 重要修订：已释放会话的短时认领必须与 writer 授权分开。见[前日同家族](../29/README.md)；不重复评分。 | 深入完成 | 仅报告：新增可选服务端路径，未交付或验证端到端领取；Ch84 权威写入状态分责不变。 |
| [Kimi Code Desktop 1.6.0 canary a731006](https://github.com/MoonshotAI/kimi-code/releases/tag/kimi-code-desktop%401.6.0-canary.20261129032437-a731006) | 2026-11-29 | 重要修订：特性准入按档位、界面和持久 profile 区分，迁移旧偏好不等新装默认。见[前日同家族](../29/README.md)；不重复评分。 | 深入完成 | 仅报告：预发行兼容及具体工具可用性变更，不改写书稿的运行授权边界。 |
| [DeepSpeed v0.20.2](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.20.2) | 2026-11-29 | 训练正确性需核实际抽样流、归约人口与逻辑布局，不以文件可读或张量 shape 代替。2 + 2 + 2 = 6 | 深入完成 | 整合：`TRAIN-CHECKPOINT` [Ch35 RNG State](../../../../books/part-04-training-system/35-checkpoint.md#rng-state-为什么影响可复现性)，只补独立采样 RNG 的持久化与验收。 |

## 4. 证据与知识整合

### [Qwen Code v0.29.0 nightly c66e3b5a](https://github.com/QwenLM/qwen-code/releases/tag/v0.29.0-nightly.20261128.c66e3b5a)

官方精确标签 `2026-11-28T22:46:54Z` 落 11-29 BJT。发布说明从 v0.28.7 起算，不能全当新增；[与前一稳定版的差异](https://github.com/QwenLM/qwen-code/compare/v0.29.0...v0.29.0-nightly.20261128.c66e3b5a)表明 Broker 恢复与 Turn 推送已在稳定版。此次 [#18589](https://github.com/QwenLM/qwen-code/pull/18589)为已释放会话提供限时原子认领；只有当前 placement 成功取得 writer 才清除该认领，预留到期允许跨 owner 重新认领，placement 换代才拒绝持旧资格者。默认关闭的 [#18592](https://github.com/QwenLM/qwen-code/pull/18592)接入服务端，兼容池还必须声明能力；过期后允许再次尝试原推送路径，不是计时器保证完成。固定构建截止 [#18624](https://github.com/QwenLM/qwen-code/pull/18624)的服务端轮询边界，尚无对应 Harness 客户端循环。作者局部回归不能证明端到端调度、完整 CI 或生产结算；Ch84 的 placement 与 writer 分责仍成立。

同发布的 [#17472](https://github.com/QwenLM/qwen-code/pull/17472)另外将外部 worker 的持久绑定放在 Workspace，Session 保存成员关系；普通 Session 结束只解除成员关系，真正回收还须经过单独的终止判断。已有绑定且提供方状态未知时，只在身份和原端点能确认的情况下重新接回，不把未知直接等同于需要再创建。所读为该版本的状态转移，PR 有编译与局部测试记录、非完整宿主验证，不能推出任意 Session 共享、独立动作可并行或完整测试通过；不从下一版本借证据。只报告同一发行下的归属和清理变化，不写成通用部署保证。

### [Kimi Code Desktop 1.6.0 canary a731006](https://github.com/MoonshotAI/kimi-code/releases/tag/kimi-code-desktop%401.6.0-canary.20261129032437-a731006)

发行 `2026-11-29T03:34:03Z`，与前一版比较仅 [a731006](https://github.com/MoonshotAI/kimi-code/commit/a731006e0204ffb2aafd5eb5b4f24996fbaaa3d8) 的 [#5333](https://github.com/MoonshotAI/kimi-code/pull/5333)。Beta 总开关是非破坏性覆盖，Experimental 仍需单项选择；界面支持、即时／新会话／重启的生效时点与 CLI/Desktop 持久 profile 是不同条件，旧配置一次迁移也不等新装默认。[精确标签回归](https://github.com/MoonshotAI/kimi-code/blob/a731006e0204ffb2aafd5eb5b4f24996fbaaa3d8/packages/agent-core-v2/test/agent/toolActivation/toolActivationService.test.ts#L633-L689)以模拟工具说明声明过随 flag 对账的注册项能切换，并不等同于原生 Desktop 端到端验证；可用性变化也不能证明既有动作已被取消或在途效果回滚。服务端元信息不是授权凭证。只审具体配置和工具可用性，不重复昨日的基线回放、不把预发行说成稳定默认或无缝迁移。

### [DeepSpeed v0.20.2](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.20.2)

正式 `published_at=2026-11-28T22:22:02Z`，同一版 [PyPI 源码包](https://pypi.org/pypi/deepspeed/0.20.2/json) 13 秒后上传，都是北京时间 11-29。是稳定版交付，和 [W48](../../weekly/2026-W48/README.md) v0.20.1 的 ReFlow 分责不同，不改变旧 PR 首公开日期。[#8788](https://github.com/deepspeedai/DeepSpeed/pull/8788) 与[精确标签采样器](https://github.com/deepspeedai/DeepSpeed/blob/v0.20.2/deepspeed/runtime/data_pipeline/data_sampling/data_sampler.py#L316-L347)分存进程全局 NumPy RNG 与实际抽样的私有 Generator 状态；旧档无后者仍可加载并告警，但不能断言之后的新抽样和不间断运行一致。作者 M4 单 rank CPU/MPS 的跨 epoch 续跑对照支持这个回归范围，不证明多 rank、异硬件、布局更改或 bitwise 全训练。Ch35 仅整合按实际随机流消费方验收。

同版的[范数归约修正](https://github.com/deepspeedai/DeepSpeed/blob/v0.20.2/deepspeed/runtime/utils.py#L985-L1049)限正数 \(p\) 范数及无穷范数：rank 没有本地参与项时，以设备侧 FP32 零按原组和顺序参加；不推广到任意梯度 collective 或失效 rank。[qgZ](https://github.com/deepspeedai/DeepSpeed/blob/v0.20.2/deepspeed/runtime/comm/coalesced_collectives.py#L31-L77)的两阶段总平均按总 rank 数而不是节点数，作者四 rank Gloo 对照不等真实多节点压测。[#8848](https://github.com/deepspeedai/DeepSpeed/pull/8848)给受限 ZeRO-3 AutoEP/AutoTP 布局分离文件、专家与普通参数身份，不能泛称任意 checkpoint 重分；[路由重放](https://github.com/deepspeedai/DeepSpeed/blob/v0.20.2/deepspeed/moe/ep_router.py#L199-L243)固定已记录的专家 ID，用当前 gate 计算权重，不是冻结 router 梯度或任意重排 token。Ch35 的布局兼容、Ch36 的参与顺序、Ch33 的固定选择／当前评分分责不另写。

[精确低精度训练说明](https://github.com/deepspeedai/DeepSpeed/blob/v0.20.2/docs/_tutorials/subchannel-quantized-training.md)对 forward、输入梯度和权重梯度可分别在 GEMM 执行时选量化；模型与优化器存储精度不因而改变。作者在 H200 的短程训练对照中，宽层和窄/MoE 路径有不同取舍，受测 Qwen2.5 的块缩放缩小 loss 差距却更慢；Ch28 已有算子粒度与整步代价。没有采用上游宣传性能数字，也没运行这些测试，不把一批实现扩大成任意并行/硬件兼容或长期收敛。

## 5. 缺口与下一步

**本窗终态保留项：不用于正面证据、Books、无遗漏断言或性能、安全保证。仅在下列条件满足后定点重开。**

- Google 和 Meta/FAIR 的论文切片：官方博客/新闻仍可用，年级目录或不可用的旧目录不能充当 11-29 的完整日级档案。只在取得当日正式目录、有日期原件时定点补；指定 Google/OpenReview 家族不访问或寻找替代。
- Qwen 中英文研究分组：原站重定向，CMS 读取得到部分内容，备用首页卡片与搜索仅支持已明日期。取得能完整解析的官方双语目录或目标日具名稿时，只重开研究增量；已核 Code 发行保持有效。
- 腾讯混元：只在用户解除停查后重开当日官网「全部」；不访问镜像或其它替代入口。

窗外：Qwen 0.29.1 的独立正式事件及 arXiv 美东周日晚公告归北京时间 11-30 待下一日报按原件核，不前移。

## 6. 复核

复核者：`/root/nov30_audit`

结论：通过

独立复核检查 14 项每日来源及具名 DeepSpeed 交接的覆盖与停止条件，单独重开 12 个精确 arXiv 公告，逐项核 3 个候选的原件、日期、实际差额和 Books 处置。按日期边界、重复与版本差异抽核 Qwen 后继稳定版、Pydantic、openset-llm 及 Kimi 的原日基线，不重扫机构历史目录。按复核收窄 Qwen 的认领到期与 writer 授权、Kimi 的模拟工具回归，以及 DeepSpeed 的范数归约条件；Ch35 实际新增段及两侧通过独立读回，不删原内容。

V3 校验、42 项窗口回归、本地链接与 `git diff --check` 通过；未运行上游实现或基准。定时运行不追加跨模型复核。无到期 Weekly，且 `LEARNING_STATE` 无未暂停的历史 Report 游标。
