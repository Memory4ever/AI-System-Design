# 2023-12-25 Daily：周日窗口与首批

来源窗：2023-12-24 BJT，UTC [12-23 16:00, 12-24 16:00)。检查开始：2026-12-09T22:37:07+08:00。

## 公告证据

- [同期官方日程](raw/arxiv-schedule-20231219.md)无周六 EST 公告；周日 EST 20:00 已是下一个 BJT 日，且本窗与 ET 12-25 假日不是同一个日历边界。[当日 CDX](raw/arxiv-cs-cdx.json) 有 117 个 UTC 捕获；[04:50Z](raw/arxiv-cs-20231224045051.html)、[05:02Z](raw/arxiv-cs-20231224050223.html)、[15:47Z](raw/arxiv-cs-20231224154727.html) 重放 200。三份正文均标 Fri, 22 Dec 23，逐项核对 554 个序号/ID 分段与顺序相同；两份早间字节相同，近右界原件字节有变化但三段与 ID 未变。只支持可复见常规 CS 仍是旧榜，不把周五旧稿重新筛成本窗候选。
- [DataCite 原件](raw/datacite-window-p1.json) 用 `client-id=arxiv.content`、2312 DOI 和来源窗全范围作登记补检，HTTP 200，total 0，无下一页。只支持登记谓词，不与公告数、其他机构或异步事件共用。

## 日级机构切片

| 入口 | 查询达到的位置、限制 |
| --- | --- |
| [OpenAI RSS](https://openai.com/news/rss.xml) | 本次 HTTP 200，1,450 条日期均成功解析到末，BJT 12-24 无条；[临窗 Research CDX](raw/openai-research-cdx.json) 无可用历史条目。单独查限定 OpenAI 官方域的当日研究公开；无可核新增技术，RSS 不代表全站。 |
| [Anthropic Research](https://www.anthropic.com/research) | 200 仅现行首页，[Research](raw/anthropic-research-cdx.json) 和 [News](raw/anthropic-news-cdx.json) 12-23～26 exact 无捕获；域内限定到当日技术成果未恢复。带来源日期的历史索引或文章是恢复条件。 |
| [Google Research 月博客](https://research.google/blog/2023/12/) / [DeepMind 第 8 页](https://deepmind.google/research/publications/page/8/) | 两个 200，前者 12-22 汇编为月档最近项，另做 12-24 域内模型/系统查询；后者未形成可复核全日期切片，保留 DeepMind/Google 论文历史覆盖边界。 |
| [Meta Research](https://ai.meta.com/research/) | 200 当前目录，[CDX](raw/meta-research-cdx.json) 两个同期捕获；[12-24 05:26 BJT 重放](raw/meta-research-20231223212646.capture) 200 且有 Research 页标题，但未取回可核日期的项目列表；不是研究目录零命中。 |
| Qwen | [原系列 News](https://raw.githubusercontent.com/QwenLM/Qwen/main/README.md) 2023-11-30 为本切片末次重大模型发布；[主支 12-23～25 日期切片](https://github.com/QwenLM/Qwen/commits/main/?since=2023-12-23&until=2023-12-25) 200，从条目 `committedDate` 取 12-24，无本窗项；日期为 25 日的 Docker/GPTQ 不挪入。 |
| DeepSeek | [DeepSeek-LLM](https://github.com/deepseek-ai/DeepSeek-LLM/commits/main/?since=2023-12-23&until=2023-12-25) 与 [Coder](https://github.com/deepseek-ai/DeepSeek-Coder/commits/main/?since=2023-12-23&until=2023-12-25) 主支切片皆 200、No commits history；LLM 原 README 链 2401.02954，不当成本窗论文。这是项目主支及技术报告入口，不代表所有仓和发布渠道。 |
| Moonshot | [项目博客](https://platform.kimi.com/blog) 200 当代目录，[历史 CDX](raw/kimi-blog-cdx.json) 无返回、当日限定检索未识别可恢复原件。取得同期目录或具名正文时重开。 |
| 混元 | 继续暂停，不查。 |
| Z.ai | [Research](https://www.zhipuai.cn/zh/research) 200 当前页；[ChatGLM3 主支](https://github.com/zai-org/ChatGLM3/commits/main?since=2023-12-23&until=2023-12-25) 200，窗内两个 TensorRT-LLM demo 提交；直接复查 diff 见下。 |
| Seed | 官方论文和博客 [US 论文](raw/seed-2023-type-1-US.json)、[CN 论文](raw/seed-2023-type-1-CN.json)、[US 博客](raw/seed-2023-type-2-US.json)、[CN 博客](raw/seed-2023-type-2-CN.json)。页 0 / count 20 / publish_year 2023；US 论文 total 12，实际 11，has_more false，标题与原日期看完，最新 12-12 BJT Vista-LLaMA；另一条及 CN/博客历史不可用。待真实缺失条目或同期具名原文才重开，不填零。 |
| 百度 | [技术博客](https://ernie.baidu.com/blog/zh/) 200 现行，[CDX](raw/baidu-blog-cdx.json) 无 capture；[ERNIE 主支 12-23～25](https://github.com/PaddlePaddle/ERNIE/commits/main/?since=2023-12-23&until=2023-12-25) 200 无条，release API 403。[千帆 2023-12 完整月段](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2023%E5%B9%B412%E6%9C%88) 从 12-21 到 12-26 没有 12-24 行，不能替文心研究日期。 |
| MiMo | [小米官方报告](https://ir.mi.com/static-files/ad8fe815-6b9f-4ee5-bd3c-5a83c1c76f9a#page=3) 写明 2025 年 4 月首次推出 MiMo；对该项目本窗不适用。 |
| MiniMax | [官方技术博客](https://www.minimax.io/blog) 200 当代，12-23～26 [CDX](raw/minimax-blog-cdx.json) 无 capture，官方域限定日期未定位同期内容。保留需要当期正式发布记录或作者原件的缺口。 |

## 首批准入与代表排除

- **拟入选，局部部署接口。** [ChatGLM3 55b3a89](https://github.com/zai-org/ChatGLM3/commit/55b3a89f2c1a5bbdf3132b50bc134c249ca49431) 为 12-24 22:54:22 BJT 在主支增加 TensorRT-LLM 交互 CLI，[503111f](https://github.com/zai-org/ChatGLM3/commit/503111f6ac70425c216eebdb5cf4a02b0add769e) 22:57 调整目录。其 `tensorrt_llm_cli_demo.py` 消费既有 engine artifact，按 config 传递 tokenizer/plugin/quantization 和并行参数。代码校验总 world size 等于 TP×PP，但构造运行映射时传的是 `tp_size=world_size`，不是已证明任意 PP/多机配置均可消费。把约束限定为示例的 artifact/配置接口，非新的引擎、性能结果或生产部署；拟 owner `INFER-TENSORRT-LLM`。
- **实际按需触发**：[TensorRT-LLM v0.7.0](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v0.7.0) 12-20 已发布；[上游固定版本 ChatGLM README](https://raw.githubusercontent.com/NVIDIA/TensorRT-LLM/v0.7.0/examples/chatglm/README.md) 在下游 CLI 之前已有 ChatGLM3/Base/32k、上游运行示例和 support matrix。排除“本窗首次支持 ChatGLM3”“通用多倍加速”两条主张。目录改名及注释里工具示例路径改动也不另计机制。
- **代表排除，演示而非新机制。** [PowerInfer 原项目 Changelog](https://github.com/seanslab-org/PowerInfer/blob/main/README.md) 标 12-24 的 Falcon(ReLU)-40B-FP16 在线 Gradio 演示，未交付可与 12-19 正文比较的新调度或运行证据，不重复收其稀疏机制。无公开端在线验收或硬件复现实验。

[非作者校准](CALIBRATION.md) 后继续按最终路径核对：两次主支提交页面的 `authoredDate`、`committedDate` 分别为 BJT 22:54:22 和 22:57:22，并由日期切片确认在主支。503111f 只有路径及 README 链接修改，脚本保持不变；工具示例注释的路径更新不变更执行功能，分类 notebook 的本地路径/命令与输出记录变化不是新的微调机制或可复现实验。详细处置见[日报 §4](../../25/README.md#4-证据与知识整合)，不与后到文档重复计数。
