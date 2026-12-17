# 2023-12-16 Daily：BJT 12-15 修订榜与具名机构补检

作者过程记录，待独立校准，不代替日报 §4 或 §6。报告窗为北京时间 12-15 整日，即 UTC 12-14 16:00 至 12-15 16:00（右端不含）。六项来自 [Fri, 15 Dec 的当期 Replace 榜](https://web.archive.org/web/20231215060316id_/https://arxiv.org/list/cs/new)，精确 PDF 两版实取并比较。arXiv 历史里的时间是版本提交时钟；R667/R693/R701 即使提交早于本窗也不能据此否认其本窗挂牌。未用本体 DOI 初始登记替修订挂牌，不把本次挂牌推成原机制首发。

## 待独立校准的差额

| 挂牌与精确版本 | 仅拟采用的修订差额 | 初判 |
| --- | --- | --- |
| R514 Data Portraits [v1](https://arxiv.org/pdf/2303.03919v1) → [v2](https://arxiv.org/pdf/2303.03919v2)（v2 提交 12-14 16:55:42Z） | v1 已有 Bloom filter、striding、空间与 Pile/Stack 查询；v2 §5 / Table 4 新增受控文档分类，比较 sketch 与全文检索，检索深度改变成本和召回。只审代理的选择、检索预算与可比性，不能从一个数据集外推训练数据无泄漏；NeurIPS 收录本 [正式 PDF](https://proceedings.neurips.cc/paper_files/paper/2023/file/3112ee706d21d734c15532c1239773e1-Paper-Datasets_and_Benchmarks.pdf)可能同含新结果，未核其更早公开时钟，所以仅认当窗 arXiv 修订，不称首次公开。 | 拟审查对照增量，标准；原机制不重计。 |
| R600 InternLM-XComposer [v4](https://arxiv.org/pdf/2309.15112v4) → [v5](https://arxiv.org/pdf/2309.15112v5)（v5 提交 12-14 17:21:39Z） | v4 §4.3 主要为定性结果；v5 §4.3 加同批交错成文人评与 GPT-4V 多维度量表。架构与旧发布不重计；先核评审分歧、题集、对照进入方式和是否共同支撑同一结论。 | 拟审评测可识别性增量，标准；不当成 v2.0 模型。 |
| R680 Functional GD [v1](https://arxiv.org/pdf/2312.06528v1) → [v2](https://arxiv.org/pdf/2312.06528v2)（v2 提交 12-14 17:19:55Z） | 命题与实验口径有实质澄清：ReLU/softmax 注意力相似度并非命题所需的 kernel，留在实验比较；v2 把真实 PSD kernel 与实验中的非 PSD 矩阵延拓分开。原本功能梯度下降解释不重计；如果采用，需把作者实验证据与命题覆盖范围写开。 | 拟作严格受限的修订处置；不写成对通用 LLM 的机制定理。 |
| Qwen-VL-Plus [英语](https://github.com/QwenLM/Qwen-VL/commit/6fc17b8827.patch) / [中文](https://github.com/QwenLM/Qwen-VL/commit/f81c390f54.patch)同一发布材料 | 官方主支切片可见 04:33:26Z / 04:36:43Z；两种语言 patch 均 HTTP 200、同表七列；父版已有升级、Web/API 与能力说明，历史记录另列 11-28 DocVQA。拟仅作当日重新披露的基准表范围判断，不给新模型、新服务首发或解码机制。 | 拟低分仅作报告或代表排除；按是否有独立项目命题校准。 |

## 代表排除

- R667 Concordia [v1](https://arxiv.org/pdf/2312.03664v1) / [v2](https://arxiv.org/pdf/2312.03664v2)（v2 提交 12-13 20:13:25Z）：新增主要是相关工作、LLM 模拟背景与展望的表述。作者原来的 game master、动作落地、记忆组件已在 v1；本次文本差分未定位新的实现或受控对照。若图表或同日正式代码变更证明有新的可验证机制，按该增量重开。
- R693 VILA [v1](https://arxiv.org/pdf/2312.07533v1) / [v2](https://arxiv.org/pdf/2312.07533v2)（v2 提交 12-14 03:47:52Z）：正文大块仅参考文献重号（新增 Aiello 等）；冻结 LLM、交错预训、回混文本指令和原图表的结论已在 v1。未用最新 v4 倒填历史。
- R701 SwitchHead [v1](https://arxiv.org/pdf/2312.07987v1) / [v2](https://arxiv.org/pdf/2312.07987v2)（v2 提交 12-14 06:35:33Z）：两版均 18 页，抽取后两处差异只在 arXiv 页眉版本和日号。未见当窗新路由或实验；若能用原件指出纯视觉图表的实际增量，再复开。

## 机构补检与 OpenAI 后到准入

- [OpenAI 12-14 21:26:25Z](https://web.archive.org/web/20231214212625id_/https://openai.com/research) 与[右界 12-15 15:54:27Z](https://web.archive.org/web/20231215155427id_/https://openai.com/research) 两份都是 HTTP 200、333,976 字符、标题 Research index，抽取研究目的链接一致；按已知论文核早侧。正式 [Weak-to-strong 原发布页](https://web.archive.org/web/20231214180754id_/https://openai.com/research/weak-to-strong-generalization) HTTP 200、99,385 bytes，实际标题对应并带论文链接；[19:12:22Z 原 PDF 捕获](https://web.archive.org/web/20231214191222id_/https://cdn.openai.com/papers/weak-to-strong-generalization.pdf) HTTP 200、`%PDF-1.5`、2,024,332 bytes，SHA-256 `b24b8ccb4d650a6676976f94fc9c4a103468c1980e7ec8b3ddc3a666fffdaba9`。页面与正文分别证明最迟 BJT 12-15 02:07:54 / 03:12:22 可见，不冒充发布秒数；[厂商现行迁移页](https://openai.com/index/weak-to-strong-generalization/)显示当地 12-14。[同窗 grants 原页](https://web.archive.org/web/20231214185251id_/https://openai.com/blog/superalignment-fast-grants) HTTP 200，为资助公告，不能独立加计一个技术机制。
- **新增拟准入：OpenAI Weak-to-Strong Generalization。** 只以研究页与同期 PDF 为当窗事件；[arXiv v1](https://arxiv.org/abs/2312.09390v1)显示 12-14 23:07:33Z 提交，时间已晚于 PDF 捕获，不拿它代替更早发布。拟落点 Ch31 监督质量与奖励、Ch66 的评价边界，候选中心是从低能力模型生成的任务监督训练较强学生，分别对照弱监督器和用真标注训练的强模型上界，且 NLP／棋题／内部 reward modeling 不能混作同信号的一条结论。等独立校准再读受影响端点、失配及现有 Books；不从代理上升到前沿模型安全保证。现未做 Books 判断。
- 12-14～12-16 UTC exact CDX 对 OpenAI News、Anthropic Research / News、Meta Blog、Kimi Blog、MiniMax 双语 Blog、智谱 Research、DeepSeek 官网均 HTTP 200 空列表；只能报告没有这些 URL 的 200 captures。[Meta Research 唯一命中](https://web.archive.org/web/20231215203707id_/https://ai.meta.com/research/) 实得 200 标题 Research - AI at Meta，但 20:37:07Z 在右界后，只见入口而非可枚举的当窗论文集。其余旧目录的可定日内容仍需精确恢复。
- Github 官方 commits API 以 `since=2023-12-14T16:00:00Z`、`until=2023-12-15T15:59:59Z`，八仓均 HTTP 200，均无下一页。[Qwen](https://github.com/QwenLM/Qwen)、[Qwen-Audio](https://github.com/QwenLM/Qwen-Audio)、[DeepSeek-LLM](https://github.com/deepseek-ai/DeepSeek-LLM)、[DeepSeek-Coder](https://github.com/deepseek-ai/DeepSeek-Coder)、[Paddle ERNIE](https://github.com/PaddlePaddle/ERNIE)、[ChatGLM3](https://github.com/zai-org/ChatGLM3) 的各自主支返回零；[Qwen-VL](https://github.com/QwenLM/Qwen-VL) 返回四条（两图、两语言 README 为一个表更新）；[CogVLM](https://github.com/zai-org/CogVLM) 返回 21 条。CogVLM [#192](https://github.com/zai-org/CogVLM/pull/192.diff) 原补丁 HTTP 200 包含同家族模型、训练和 demo 路径，是 CogAgent 公开工件而非第三个独立架构，其他可疑局部差异继续定点判。零只限这六个主支查询，不涵盖机构网站、删仓或未挂牌研究。
- [百度官方 2023 年 12 月千帆更新日志](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2023%E5%B9%B412%E6%9C%88)实读 12-15 仅平台介绍及场景视频条目，夹在 12-13 API 与 12-20 计费/调优 API 之间。不把产品介绍视作技术更新，不用千帆 changelog 替 ERNIE Research。
