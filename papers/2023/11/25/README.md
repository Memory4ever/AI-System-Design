# Daily Research — 2023-11-25

**规范：** V3
**窗口：** 2023-11-24 ～ 2023-11-24
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-11T11:24:48+08:00

## 1. 结论

北京时间 11-24 对应美东感恩节公告延期窗口。arXiv 可读原榜仍是旧批次，不把旧榜的 567 项算入本窗。唯一入选家族为阿里 PAI 的 DeepSeek/CodeLlama 训练移植：精确合并版未通过语法解析，脚本声明的 RoPE 缩放也没有传到构造点。已完成这项正确性审阅，未写 Books。百度当天确有评估 API 上线，但不能由此推出新评价机制；假日公告延期也不能推广为机构来源零发布。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/)、模型/系统和日期限定的官方检索及 [发布说明](https://help.openai.com/en/articles/6825453-chatgpt-release-notes) | 受阻 | 当窗线索未找到官方技术正文。旧 Research 路径当窗 CDX 请求 TLS 失败；不能用社区帖或 11-21 语音说明代替。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research) 和模型、长上下文、工具使用检索；[Claude 2.1](https://www.anthropic.com/news/claude-2-1) 11-21 | 受阻 | 当窗目录 CDX 请求未成功，已知产品页不覆盖时段。 |
| SRC-GOOGLE-AI | [Research 月博客](https://research.google/blog/2023/11/) 无 24 日条目；[论文年度索引](https://web.archive.org/web/20231128054533id_/https://research.google/static/data/publications-7bc6baf2a08de25e4dfecca1a8af3ac918c8225faec85810cb9c7375959c8e1d.json) 中 522 个 2023 行；[DeepMind Debate](https://deepmind.google/research/publications/34920/) 和 [Vertex ComputeToken](https://docs.cloud.google.com/vertex-ai/docs/core-release-notes#November_24_2023) 定点核窗 | 受阻 | 年度索引只标年份；Debate 提交不等于当窗公告。Vertex 是读取现有 tokenizer 输出的预览接口，未披露新算法。 |
| SRC-META-AI | [Meta Research](https://ai.meta.com/research/) 的语言模型、生成和推理官方域名定点；11-24 的推理系统结果实为 [2018 年原文](https://ai.meta.com/research/publications/deep-learning-inference-in-facebook-data-centers-characterization-performance-optimizations-and-hardware-implications/) | 受阻 | 保留年份排除，未取同期 Research 索引。 |
| SRC-QWEN | [Qwen](https://github.com/QwenLM/Qwen#readme) 和 [Qwen-Audio](https://github.com/QwenLM/Qwen-Audio#news-and-updates) 官方发布历史；Qwen-72B 权重 11-30，音频报告 11-15、权重 11-30 | 已检查 | PAI 的 Qwen 训练接口与 Qwen 官方权重是不同事件。 |
| SRC-DEEPSEEK | [Coder 项目页](https://deepseekcoder.github.io/) 及 [当窗默认分支提交](https://api.github.com/repos/deepseek-ai/DeepSeek-Coder/commits?since=2023-11-23T16:00:00Z&until=2023-11-24T15:59:59Z)，并回查 [DeepSeek-LLM 官方仓](https://github.com/deepseek-ai/DeepSeek-LLM) | 受阻 | Coder 提交为空，非公告目录；独立 PAI 训练集成不算 DeepSeek 底座发布。 |
| SRC-MOONSHOT | [Kimi 平台更新记录](https://platform.kimi.com/blog/posts/changelog) 和 [MoonshotAI 组织](https://github.com/MoonshotAI)，按长上下文、模型与 Agent 查本期 | 受阻 | 现代更新记录覆盖晚期，历史主页索引请求 TLS 失败。 |
| SRC-TENCENT-HUNYUAN | 用户要求继续暂停 | 受阻 | 不是零结果，不恢复。 |
| SRC-ZAI | [当前研究](https://www.zhipuai.cn/zh/research)、[ChatGLM3 当窗提交](https://api.github.com/repos/zai-org/ChatGLM3/commits?since=2023-11-23T16:00:00Z&until=2023-11-24T15:59:59Z)；精查四个合并，见发现记录 | 受阻 | 已处理官方仓库切片，较广的历史机构研究列表仍不可确认；不把示例/配置 PR 当新模型。 |
| SRC-BYTEDANCE-SEED | [Seed 2023 论文 API](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&count=20&page_token=0&order_desc=true)，`x-tt-locale: US` 返回 11 条，换算均无 BJT 11-24 目录日期；[Research](https://seed.bytedance.com/en/research) 补查公开技术说明 | 受阻 | `total=12` 的差额 1 无身份/日期，不能作为无遗漏证据。 |
| SRC-BAIDU-ERNIE | [千帆 11 月官方记录](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj) 原表：11-24 新增 XuanYuan 对接，为千帆中文版 Llama-2、SQLCoder、CodeLlama 增预置服务，并新增评估任务创建/详情/报告/停止 API；另有 SDK 文档更新 | 已检查 | 证实的是 API 上线与既有能力暴露。11-08 已公告 SDK 可接入评估；四项 Resources 封装为 12-07。历史接口正文标 2024-03-20，首版字段和任务语义不从新版倒推，不入选。 |
| SRC-XIAOMI-MIMO | [小米官方发布历程](https://www.mi.com/global/about/) 与 [MiMo 项目](https://github.com/XiaomiMiMo/MiMo) | 不适用 | 指定 MiMo 研究线首发在 2025，不否认早年其它小米模型。 |
| SRC-MINIMAX | [英文](https://www.minimax.io/blog)、[中文技术博客](https://www.minimaxi.com/blog)、[模型仓](https://github.com/MiniMax-AI) 和官方 [speech-01 回顾](https://www.minimaxi.com/news/%E6%9C%8D%E5%8A%A1%E8%B6%85%E8%BF%87-2000-%E5%AE%B6%E4%BC%81%E4%B8%9A%E7%94%A8%E6%88%B7) | 受阻 | 旧 index 请求 TLS 失败；speech-01 回顾日期只到月份。 |
| SRC-ARXIV | [同年官方感恩节规则](https://github.com/arXiv/arxiv-docs/blob/5f9f48f0258fb8d961674381e3e532062b1c6ea4/source/help/availability.md#L17-L40) 和 [本窗末端完整原榜](https://web.archive.org/web/20231124154902id_/https://arxiv.org/list/cs/new)；时间与部分回放的范围见[发现记录](../_sources/daily-20231125/DISCOVERY.md) | 已检查 | 常规公告，非全部作者/机构公开。部分 CDX 摘要仅有索引，不当作已读全榜。 |
| 表外：[阿里云 PAI](https://github.com/alibaba/Pai-Megatron-Patch) | 日期限定检索命中 [PR #78](https://github.com/alibaba/Pai-Megatron-Patch/pull/78)，精确父子快照复算 | 已检查 | 表外具名的当窗适配，不扩扫 Weekly 的 Megatron-LM。 |
| 表外：[01.AI Yi](https://huggingface.co/01-ai/Yi-34B) | 核本窗误报为本日底座首发及 [PR #178](https://github.com/01-ai/Yi/pull/178) 的范围 | 已检查 | 只查具名原设置及后续 README 清理，不宣称 01.AI 全覆盖。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [PAI Megatron Patch：DeepSeek/CodeLlama RoPE 与训练适配（PR #78）](https://github.com/alibaba/Pai-Megatron-Patch/pull/78) | 2023-11-24 | 复用 Megatron 模型前须保持模型专属位置参数一路一致；该补丁尝试接入基数和缩放，但精确发布快照存在静态正确性反证。2 + 2 + 1 = 5 | 深入完成 | 仅报告：这是单个合并快照的移植正确性反证，未新增位置机制或普遍运行边界。 |

## 4. 证据与知识整合

### [PAI Megatron Patch：DeepSeek/CodeLlama RoPE 与训练适配（PR #78）](https://github.com/alibaba/Pai-Megatron-Patch/pull/78)

PR 在 11-24 03:49:27Z 公开创建、09:22:40Z 合并，均在北京时间当窗。以精确父版本 `0dc91d4` 与合并版本 `cc076a0` 的同路径为对照，父版能解析，[合并版](https://github.com/alibaba/Pai-Megatron-Patch/blob/cc076a0d8ec414a36c70939bbf3a61e3a573570f/megatron_patch/model/llama2/rotary_pos_embedding.py#L22-L63) 第 26 行形参缺逗号，静态解析失败，且该模块由 Transformer 导入。领域问题不是换一个默认数字：RoPE 频率基数和位置坐标缩放共同决定相位，训练脚本、模型权重的配方与实际执行必须一致。

[DeepSeek 预训练脚本](https://github.com/alibaba/Pai-Megatron-Patch/blob/cc076a0d8ec414a36c70939bbf3a61e3a573570f/examples/deepseek/run_pretrain_megatron_deepseek.sh) 声明基数 100000、位置缩放 4，但 [Transformer 构造点](https://github.com/alibaba/Pai-Megatron-Patch/blob/cc076a0d8ec414a36c70939bbf3a61e3a573570f/megatron_patch/model/llama2/transformer.py#L628-L633) 只传基数。即使只讨论语法问题以外的代码意图，初始 sin/cos 表构造除以 scale，超初始长度重建分支没有同一处理。CodeLlama 微调脚本也有专属基数，不能用 DeepSeek 的缩放参数替换。只核静态证据；没有 GPU 训练、转换、质量、吞吐或有效长窗实验，不批准运行或兼容性保证。

按正确性反证深入核、仅报告。[Ch13 的位置编码](../../../../books/part-02-model/13-position-encoding.md#rope把位置变成旋转)（`MODEL-POSITION-ENCODING`）已有相位/频率公式、旋转维数与训练配方绑定的约束。当前快照没有新增设计机制，也不证明调整任何单个缩放值即可迁移既有 checkpoint；不写共享 Books。

## 5. 缺口与下一步

- **本窗终态保留项。** [来源恢复条件](../_sources/daily-20231125/DISCOVERY.md#当窗来源恢复条件) 按机构列出同期目录、时间或同稿正文的具体缺口；百度只在能确认是 11-24 首版且含任务语义的官方正文或同期实现出现时重开。新原件仅定点重开对应项。均不用于正面证据、Books 或无遗漏断言；混元只待用户授权。

## 6. 复核

复核者：主会话（非本报告作者）

结论：通过

独立核 PR #78 页面原时钟和目标分支、父子确版及 `ast.parse` 正反对照，复查构造点没有 scale 及初始/扩长分支不一致；不宣称运行了训练或权重转换。Ch13 已绑定相位与配置，采作快照反证仅报告。逐个对读智谱 #432/#437/#438/#441 及 Yi #178 精确差分，分开日志、示例、脚本整理和参数化；定点核百度 API 公告、后续 SDK 发版、Vertex 预览与 DeepMind 日期组合，未把入口上线当成新模型机制。arXiv 旧榜尾项与节日时钟按实际捕获核，种子明细差额及其他缺档不计零；未全量重审旧榜或所有机构年份。无 Books 写入。
