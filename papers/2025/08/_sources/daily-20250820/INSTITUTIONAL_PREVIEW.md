# 08-20 Daily · 具名机构事件可审正文

仅 2025-08-19 BJT。以下为可移入日报的逐段作者拟文，不是独立准入，不改变当前 12 项候选或日期。归属低于完整性能/机制证据；新材料不占共享 Books。

续点：[实际独立回执](INDEPENDENT_EVIDENCE_PRE_20261123.md)及[正式日报](../../20/README.md)已将 DeepSeek 保作资产可见性事实、Qwen 官博仅同核心补证，两次代码合入归一重要工程修订。以下保留原提请复核措辞，不是当前候选数。

## DeepSeek · 制品事件

**复核点：** [外部账号原始事件](https://huggingface.co/api/models/deepseek-ai/DeepSeek-V3.1-Base/discussions/1)的 `repo`、`isPullRequest`、首问与首个不同账户回复的 `events[].createdAt`、`author.type`、`isOwner`、`isOrgMember`；[作者提交序列](https://huggingface.co/api/models/deepseek-ai/DeepSeek-V3.1-Base/commits/main)中 42 与 163 两棵树及索引文件名集合；[完整技术记录](DEEPSEEK_V31_BASE.md)中的 config/08-21 API 反侧。身份只据 HF 公开的 owner/org member 标志，不推账户线下雇佣或匿名作者关系；问题和社区推测不作规格来源。

> **DeepSeek-V3.1-Base 的当日可见资产，非 API 首发。** [公开讨论 #1](https://huggingface.co/deepseek-ai/DeepSeek-V3.1-Base/discussions/1)在 08-19 22:49:48 BJT 有非仓主、非组织成员的用户提问，22:51:16 有另一外部账号回复；身份和时间来自 [HF 原始事件](https://huggingface.co/api/models/deepseek-ai/DeepSeek-V3.1-Base/discussions/1)，不是拿建仓时间推可见性。讨论前最近的作者固定树仅有 42 个分片记录，索引已列 163 个；22:53:25 BJT 的后续 [固定树](https://huggingface.co/deepseek-ai/DeepSeek-V3.1-Base/tree/f1d03437cff904dee72b4fb9888ca13ea731a375)才与[索引](https://huggingface.co/deepseek-ai/DeepSeek-V3.1-Base/resolve/f1d03437cff904dee72b4fb9888ca13ea731a375/model.safetensors.index.json)的 163 个不同文件名完全对上。该快照未有模型卡，固定 config 只确认可见制品标识；不证明于首帖时全分片可下载、何刻首次公开、运行可用或有新架构。[08-21 正式 API 发布](https://api-docs.deepseek.com/news/news250821/)另计。

**建议处置：** 若独立接纳，按当窗 Base 制品公开可见与分批成形的发行事实仅报告；不给未认证的首次发布时间、训练增量或 Books 段。

## Qwen · 发布、技术解释和修正分账

**复核点：** [英文官博](https://qwenlm.github.io/blog/qwen-image-edit/)源码 `datePublished=2025-08-19T01:30:00+08:00` 与可见标题日期；窗前 [固定卡 `5fad88a`](https://huggingface.co/Qwen/Qwen-Image-Edit/blob/5fad88a7025ae90aade787a85d58ae5163de7c82/README.md)的介绍与 Gallery。固定卡已经写入 Qwen2.5-VL 语义路、VAE 外观路、局部/语义编辑、中英保样式改字及串联纠错示例；官博同样解释这些取舍，未见需要分为新技术事件的对照差额。窗前 [PR #1](https://huggingface.co/api/models/Qwen/Qwen-Image-Edit/discussions/1)和 [PR #3](https://huggingface.co/api/models/Qwen/Qwen-Image-Edit/discussions/3)的首事件 `isOrgMember=true`，是作者侧工件工作，不当外部访问正控；作者 [News](https://github.com/QwenLM/Qwen-Image#news)的 08-18 release 标签、固定卡提交和博客实际 BJT 日期均保留，不以其中任何一项自动定全权重首次公开。

> **Qwen-Image-Edit 官博是当日技术解释。** 08-19 01:30 BJT 的[官博](https://qwenlm.github.io/blog/qwen-image-edit/)把同一源图的视觉语义条件（Qwen2.5-VL）和外观条件（VAE）分开：局部外观编辑希望保留未编辑区域，语义编辑可改像素而保持身份或语义。跨中英文改字和串联修字是说明例，不是像素逐点不变的保证或双路受控消融。早先的[固定模型卡](https://huggingface.co/Qwen/Qwen-Image-Edit/blob/5fad88a7025ae90aade787a85d58ae5163de7c82/README.md)已有这些路径和例子，官博不另加模型家族、架构首发或新性能结论，不凭博客日期给制品重定日。

> **同族当日代码修正另审。** Diffusers [#12188 / `dba4e00`](https://github.com/huggingface/diffusers/commit/dba4e007fed65d0cdfa35a431e02f4be7b90753d)改为用源图的 `image_size` 直接求默认尺寸，不再先用源宽高覆盖请求的输出宽高；[#12190 / `cc48b93`](https://github.com/huggingface/diffusers/commit/cc48b9368fc026fa1fd36d38bb3801bcb3be764d)移除按预设宽高档另选的分支，使源图 resize、preprocess 和图像条件 shape 使用同一 calculated 尺寸，输出 latent 尺寸单列。两次是 08-19 BJT 合入的实现变更，不是新权重、双语编辑的新能力或官博示例本身。作者提到图像对齐，但无同权重、同输出请求、同输入/种子的配平质量实测，不量化画质或性能收益。

**建议处置：** 官博并入来源与同家族公开说明，不另计候选；两次代码修正成一个同族更正事件，等独立准入再决定是否进 §3/4。更正需复核两次各修什么，避免把后一个源图条件调整改写成前一个请求尺寸修复。仅本稿预审，不锁 Ch42 或其它章节。
