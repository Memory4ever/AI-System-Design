# 2023-12-27 Daily：发现与首批准入

窗口：2023-12-26 BJT，即 UTC `[2023-12-25 16:00, 2023-12-26 16:00)`。检查时间：2026-12-09T22:25:58+08:00。

## arXiv

- [2023-12-19 同期规则](https://raw.githubusercontent.com/arXiv/arxiv-docs/f5ae15ba6afd7151d45e950355595a2fc0875458/source/help/availability.md)规定周一名义公告为 ET 20:00；ET 12-25 是该快照列出假日，换算后对应本窗 BJT 12-26 09:00 名义槽。这里只外推公告排程，不从假日推导没有任何事件。
- [当日 CDX](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&matchType=exact&from=20231226&to=20231226&output=json&filter=statuscode:200) 实得 HTTP 200。[05:19:11Z](https://web.archive.org/web/20231226051911id_/https://arxiv.org/list/cs/new)、[05:32:07Z](https://web.archive.org/web/20231226053207id_/https://arxiv.org/list/cs/new)、[15:48:39Z](https://web.archive.org/web/20231226154839id_/https://arxiv.org/list/cs/new) 三个重放均 200；正文三段均为 Mon, 25 Dec 23，05:19 与 15:48 的 510 个条目 ID/序号逐项相同。这不是 26 日公告。只记录已核的正常 CS 榜边界，不再筛旧榜。
- [同窗 DataCite 查询](https://api.datacite.org/dois?query=doi%3A10.48550%2Farxiv.2312.%2A%20AND%20registered%3A%5B2023-12-25T16%3A00%3A00Z%20TO%202023-12-26T16%3A00%3A00Z%7D&page%5Bsize%5D=1000) HTTP 200，`meta.total=0`、目录无下页。该字段只查询同命名空间 DOI 登记事件，不能代实榜、覆盖无 DOI/延迟登记，或判断修订及站外首发。以“无常规新榜信号”描述 arXiv，不写全部来源零命中。

## 首批实例

| 材料原件 | 时间口径与首筛 |
| --- | --- |
| [Qwen #606：API Auth](https://github.com/QwenLM/Qwen/pull/606/files) · [merge](https://github.com/QwenLM/Qwen/commit/54bca4fcd6c6ae00fd7fe03fc4d33a147087afe4) | GitHub 主支合并记录 `2023-12-26T07:25:44Z`、PR 页合并事件 `07:25:45Z`，均同窗。**拟入选**。它是参考 OpenAI API demo 的已合并可选认证门，不是全生态新认证层。原 demo 的请求处理与访问门原先不绑定，该 PR 将可选鉴权放到 HTTP middleware；需要分开判断 demo 配置、启用后的行为及生产授权的未覆盖部分（Ch62/Ch72，须定唯一 owner）。仅比较防御权限边界，不做攻击复现或提出规避方案。 |
| [Qwen-VL 21abff81](https://github.com/QwenLM/Qwen-VL/commit/21abff81b2d2ecd893795ac8c49fb72b3e6ce5f3) / [5ffae05a](https://github.com/QwenLM/Qwen-VL/commit/5ffae05ab30fa45f6b9c09541feadc4821e8e6ba) | 提交字段 09:24:34Z / 13:33:17Z，原补丁 200。代表排除：Web demo 从现有 `chat` 读取整段改为调用既有 `chat_stream` 逐段显示，另有 demo 依赖改动；不是新 engine 调度、KV 或模型生成机制。这一排除不依赖把提交时间认作单独发行。 |
| [ChatGLM3 TensorRT-LLM 部署指南](https://github.com/zai-org/ChatGLM3/commit/2ed3a442faf2063ffbd577f47f2909f110254186) / [0.7.0 版本固定](https://github.com/zai-org/ChatGLM3/commit/875fac3eca4919804b9c5a915bb1610a7dc63a2d) | GitHub 原补丁 200，记录 09:22:39Z / 08:58:27Z。代表排除：文档移到 demo 目录、引入已有上游示例与 PIN、说明本地 CLI；不是推出新的执行计划或声称部署性能。触发 [TensorRT-LLM 0.7.0 upstream](https://raw.githubusercontent.com/NVIDIA/TensorRT-LLM/v0.7.0/examples/chatglm/README.md) 定点检查：该基线确实已有 ChatGLM3、Base、32k 和单/多 GPU 的配套说明，不把部署指南当上游首发。 |
| [OpenAI Preparedness Framework Beta](https://cdn.openai.com/openai-preparedness-framework-beta.pdf#page=1) | 封面 12-18，机制相关但窗外；[Weak-to-strong](https://openai.com/index/weak-to-strong-generalization/) 官方 12-14 也是窗外，不把搜索索引日期当发布。 |

## 机构入口与恢复边界

- 以 `12-24 < 日期 < 12-28` 定向院系官方域与 `AI model research / language vision model / 大模型 发布 论文` 检索；搜索结果的异年事件、新闻转载和弱无结果不作证据。
- [DeepMind 官方历史目录](https://deepmind.google/blog/page/10/) 实际跨 2023-11 至 2024-01；2023-12 分组包含年度总结、FunSearch、NeurIPS 与 Gemini，仅为 DeepMind 博客层切片，不能替代 Google Research 全部相关论文。Anthropic 当前 [研究入口](https://www.anthropic.com/research)可由[同期原文](https://www.anthropic.com/news/evaluating-and-mitigating-discrimination-in-language-model-decisions)检得 12-07 早稿，仍缺 26 日有界历史目录。
- [Meta 官方分页](https://ai.meta.com/global_search/?page=10)实际跨 2023-11 至 12 月初；[Audiobox](https://ai.meta.com/blog/audiobox-generating-audio-voice-natural-language-prompts/)原公告 11-30，论文/演示更新 12-11，不重列当前窗。需再查后继页/当月后半。
- GitHub main commit 切片查询为 `since=2023-12-25T16:00:00Z&until=2023-12-26T15:59:59Z&per_page=100`：Qwen 1 条、Qwen-VL 2 条、Qwen-Audio 0 条、DeepSeek-LLM/Coder 各 0、ChatGLM3 4 条、PaddlePaddle/ERNIE 0 条，均单页（各不超过 4）。这不涵盖模型 registry、历史公告或 release。CogVLM API 403，当前项目主页不代历史查询。
- Kimi 官方 [平台 Blog](https://platform.kimi.com/blog)当前分页日期晚于本窗；Seed [论文目录](https://seed.bytedance.com/en/public_papers)与 Z.ai [研究页](https://www.zhipuai.cn/zh/research)实际 HTTP 200，但页面文本不能定位当前日历史记录。百度[技术入口](https://ernie.baidu.com/blog/zh/)模板主要是 2026；[MiniMax 现站](https://www.minimax.io/blog)及[官方发布档](https://ir.minimax.io/news-events/new-releases)没有可用的 2023-12-26 分页边界。MiMo [官方 README](https://github.com/XiaomiMiMo/MiMo)所见是 2025 系列，须补正式首批公告才把本窗明确判为不适用，而非“小米没有相关研究”。混元继续暂停，未查。

## 校准后续与第二批候审

- [首批准入](CALIBRATION.md)与[#606 独立证据](EVIDENCE_REVIEW.md)已落。只处理 11-09 公开 PR 在 12-26 合入主支的局部可选共享凭据门，不列首发、生产授权或部署保证；Ch62 有现成设计判断，不写书。[千帆本窗原日志](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2023%E5%B9%B412%E6%9C%88)确有 ERNIE 3.5 和 Bot-8K 的 function 正反例文档更新，未发现当日接口语义或执行正确性的改动；只作代表排除。
- [Qwen-VL-Chat 作者分发履历](https://huggingface.co/api/models/Qwen/Qwen-VL-Chat/commits/main)50 条内有本窗 3 个流式相关提交。实取 [12-05 父版](https://huggingface.co/Qwen/Qwen-VL-Chat/resolve/37124e214e313d50125bad97b23270b64acb012c/modeling_qwen.py)与[本窗末版](https://huggingface.co/Qwen/Qwen-VL-Chat/resolve/6665c780ade5ff3f08853b4262dcb9c8f9598d42/modeling_qwen.py)：流式生成器在父版已有，净差分仅流式解码保留图像特殊标记，生成工具文件字节相同。候审的是串流输出序列化的局部兼容约束，不是新增流式引擎；仓库 Web demo 排除照旧。没有运行或测吞吐。
- CogVLM 的 GitHub HTML 分支回退成功，7 条窗内记录归并为两个相关 PR。首个[合入差分](https://github.com/zai-org/CogVLM/commit/2018319696bd944b424eedb6bcdc13a5d0d635a3.patch)附带双语视觉 SFT 的 [确版数据说明](https://raw.githubusercontent.com/zai-org/CogVLM/54f28da181fa99cbe25180d16a595f0490a0f964/dataset.md)，[作者分发履历](https://huggingface.co/api/datasets/zai-org/CogVLM-SFT-311K/commits/main)显示 12-08 只有初始化、12-26T10:03:17Z 才上传数据。拟审公开可复现切片、翻译／回译和授权边界；三类计数 22,464／56,673／76,634，不能凭名称写成 311,000 实际公开图像，更不把这批数据当作商业双语 checkpoint 的训练原料。稍后 PR 文案归为同一事件。两项待独立校准后再决定日报处置，不改日期。

补检原始范围：OpenAI 官方 RSS 1,450 条按 BJT 过滤 12-26 无条、12-27 Research 快照为窗外实档，12-24～26 exact CDX 空。Anthropic Research、Meta Blog 与 Moonshot 官网 12-25～26 exact CDX 均实返 200 空；分别补现行 Research、Meta 9/10 页与同期 Audiobox、Kimi 2024-01-31 平台回顾。Google 12 月 Blog 12 项，DeepMind 第 7 页出版索引夹窗 12-25／01-04，Google Publications 当日 exact CDX 实返空。Qwen 72B/72B-Chat/Audio-Chat 作者履历 15/12/7 条日切无项，VL 见上；DeepSeek 67B-Chat/Coder 33B Instruct 7/27 项无本窗制品。Seed 年切片 US 11/12、最新 12-12，CN 无条，差额与博客留缺。MiMo 官方项目 2025-04 首发，不适用；当前智谱、文心与 MiniMax 目录不提供 2023 逐日记录。以上仅实际入口边界，不填机构零命中。

## 第二批准入后精确证据

[第二批独立准入](CALIBRATION_SECOND.md)已完成，以下是作者读取变更：

- 流式条件：精确 [父 tokenizer](https://huggingface.co/Qwen/Qwen-VL-Chat/resolve/37124e214e313d50125bad97b23270b64acb012c/tokenization_qwen.py)对比[末版 tokenizer](https://huggingface.co/Qwen/Qwen-VL-Chat/resolve/6665c780ade5ff3f08853b4262dcb9c8f9598d42/tokenization_qwen.py)，末版才增加 `keep_image_special` 的实际消费：当 `skip_special_tokens` 为真且启用该参数时，保留 ref/box/quad 三对边界 ID，不等于全部图像标签或协议控制 token。原有 image 标签成对的预处理与生成工具未变。12-26 的 [Web demo](https://github.com/QwenLM/Qwen-VL/commit/21abff81b2d2ecd893795ac8c49fb72b3e6ce5f3)在临时文本展示去掉 ref/box，另保留最终累计文本用于框选绘制；证明消费者可分别处理渲染和展示，不证明任意 tokenizer、后端、分片有效或实际端到端运行。
- CogVLM 原分发前后 [12-08 树](https://huggingface.co/api/datasets/zai-org/CogVLM-SFT-311K/tree/80189dab0437ab57e7e99768cbfef4999990eb7d?recursive=false&expand=true)及 [12-26 树](https://huggingface.co/api/datasets/zai-org/CogVLM-SFT-311K/tree/c32a09b2135248c82adb5adb5345e5550b2d6594?recursive=false&expand=true)均 200。前者只有 `.gitattributes` 与短 README；后者列同名 LFS ZIP 8,219,020,365 bytes、双语 README。[确版分发卡](https://huggingface.co/datasets/zai-org/CogVLM-SFT-311K/raw/c32a09b2135248c82adb5adb5345e5550b2d6594/README.md)的署名、上游、处理方式、三类计数和 CC BY-NC 4.0 声明，与当日 GitHub 说明相合。文件树核验不展开或下载 ZIP，不证明样本去重率、回译效果、第三方权利或完整训练重放。
