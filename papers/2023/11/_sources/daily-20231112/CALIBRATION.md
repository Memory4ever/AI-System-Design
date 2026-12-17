# 2023-11-12｜独立首批准入校准

复核者：11-17～11-21 的日报作者，非 11-12 作者。2026-12-11 10:41 +08:00。参考 [当日 discovery](DISCOVERY.md)；本次只校准 1 项拟准入、2 项代表排除及 arXiv 窗口结论，不是日报 §6 终审。

## 准入：ChatGLM3 PR #239，保留纠错事件

- [官方 PR API](https://api.github.com/repos/zai-org/ChatGLM3/pulls/239) 的 `created_at=2023-11-09T08:17:07Z` 在窗外；`merged_at=2023-11-11T07:11:51Z` 即北京时间 11-11 15:11:51，在窗内。[官方合并对象](https://api.github.com/repos/zai-org/ChatGLM3/commits/a3d15f9cca3bf0e0d0919c82d265e98c309360e3) 含两个父对象、committer 07:11:50Z、只修改 `finetune_demo/preprocess_utils.py`。归属理由是合入权威默认分支的修订事件，而不是补丁首次可见、模型权重发布或该问题首次被发现。
- [PR 文件原差分](https://api.github.com/repos/zai-org/ChatGLM3/pulls/239/files) 只在训练 demo 的工具定义 JSON 增加 `indent=4`，未改变 `ensure_ascii=False`、对象内容、拼接前缀、loss mask 或推理路径。独立读取 [精确 tokenizer 对象](https://huggingface.co/zai-org/chatglm3-6b/raw/e46a14881eae613281abbd266ee918e93a56018f/tokenization_chatglm.py)：`build_chat_input` 仅在有 `tools` 的 system 历史项按四空格将其拼入正文，再调用 `build_single_message` 编码。用含中文的良性工具描述在标准库复算：两种 JSON 文本不等、反序列化对象相等。未运行模型/下载代码；没有得到完整训练与推理输入同 token 或工具调用质量的结论。
- 同意狭义准入，建议 `2 + 2 + 1 = 5`，并按纠错规则深入受影响接口：结构等价并不保证渲染输入等价；该补丁修的是两阶段的一个边界参数，非通用 JSON schema 或推理输出解析修复。长期规则与现有 `TRAIN-SFT` 模板/监督边界对读，判定是否已有实质覆盖；在 Books 判定前不能把这个版本事实当成测得的 input drift、准确率或安全收益。

## 代表排除与窗口

- [OpenAI DevDay 原发布](https://openai.com/index/new-models-and-developer-products-announced-at-devday/) 明载 11-06；确认现页的更正实际描述取消原定 12-11 的型号别名自动迁移，不是把计划迁移日当更正日。现页提示未标更正时刻；仅在有两端可比快照或具名官方更新令其落窗时重开更正，不重跑首发。
- [Anthropic Claude 2.1](https://www.anthropic.com/news/claude-2-1) 明载 11-21，核心公告与身份相符，首发排除；非当窗技术报告。
- 窗口北京时间 11-11（UTC `[2023-11-10T16:00Z,2023-11-11T16:00Z)`）；[同期官方公告/假日表](https://raw.githubusercontent.com/arXiv/arxiv-docs/f5ae15ba6afd7151d45e950355595a2fc0875458/source/help/availability.md) 给出周五、周六无通常公告，11 月节日列 11-23。独立调用 Availability 后 [HTTP 200 回放](https://web.archive.org/web/20231111115955id_/https://arxiv.org/list/cs/new)，1,003,959 字节、完整 HTML、末页 512，三个栏目标题均 Fri, 10 Nov 23，SHA-256 `4b72a3ca799c7cf8f2a2569e6e008ecf2b41cb64ea0b71692e4a998e7e14d701` 与作者一致。支持本窗无新**常规**批次；未把旧榜作为逐篇入口，不从快照或旧 CDX 失败断言任意非例行公告均不存在。

未独立评完整机构目录、未验收 Books 判断或写入。待作者交付正文后按同一复核关系继续终核。
