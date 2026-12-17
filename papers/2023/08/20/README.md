# Daily Research — 2023-08-20

**规范：** V3
**窗口：** 2023-08-19 ～ 2023-08-19
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-16T10:25:09+08:00

## 1. 结论

北京时间周六无 arXiv 常规公告。已恢复范围内保留 0 项候选：DeepMind/Meta 的具名出版条目有更早正文，llama.cpp 的当窗主线变化仅涉及 demo 文本、构建或文档，vLLM 用户故障报告没有确版修复证据。0 候选只对已整理的来源范围负责；外部失档明确隔离，不进入 Books。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [RSS](https://openai.com/news/rss.xml) 1,470 个 pubDate 转北京；当窗无条目，最近邻为 08-16 收购公告与 08-22 GPT-3.5 Turbo 微调 | 已检查 | 限带日期的 RSS |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)、[News](https://www.anthropic.com/news?subjects=alignment)、[08-15 SKT](https://www.anthropic.com/news/skt-partnership-announcement)及官网日期/模型/对齐/推理补查；未出现本窗具名原件 | 已检查 | 限可恢复栏目，空 CDX 不代替同期全站档案 |
| SRC-GOOGLE-AI | [Google 8 月博客](https://research.google/blog/2023/08/)两页从 08-21 跳至 08-18；[DeepMind 出版第 9 页](https://deepmind.google/research/publications/page/9/)的 [Levin Tree Search](https://deepmind.google/research/publications/21589/)已有较早正文；DeepMind 博客和官网主题补检未恢复当日新增 | 受阻 | 已检查博客和 DeepMind 目录，缺 Google Research 论文目录的同期原档 |
| SRC-META-AI | [出版目录第 25 页](https://ai.meta.com/results/?content_types%5B0%5D=publication&page=25)；08-19 出版目录见 [EXPRESSO](https://arxiv.org/abs/2308.05725)及 [MuAViC](https://ai.meta.com/blog/muavic-audio-visual-speech-translation-benchmark/)；分别有本窗前 arXiv 和 03-08 作者公告，不重计 | 已检查 | 限实际返回的日期切片；再版若出现实质变化须定点重开 |
| SRC-QWEN | [作者发布史](https://github.com/QwenLM/Qwen#news-and-updates)无同日记录，[主线日切片](https://github.com/QwenLM/Qwen/commits/main/?since=2023-08-18T16%3A00%3A00Z&until=2023-08-19T16%3A00%3A00Z)实际空、无续页 | 已检查 | 限公开发布史和主分支 |
| SRC-DEEPSEEK | 组织 REST 403；[官网](https://www.deepseek.com/)和[公开仓页](https://github.com/deepseek-ai?tab=repositories)可读，日期主题补检未见具名同期原件；同期官网 CDX 空 | 受阻 | 现行组织和仓库不能证明早期无事件 |
| SRC-MOONSHOT | [早期网站仓 master](https://github.com/MoonshotAI/moonshotai.github.io/commits/master/?since=2023-08-18T16%3A00%3A00Z&until=2023-08-19T16%3A00%3A00Z)有效、无提交且无续页；[平台博客](https://platform.kimi.com/blog)未恢复同期条目，早期站点 CDX 空 | 受阻 | 分支切片不代替当期部署和发布档 |
| SRC-TENCENT-HUNYUAN | 按用户要求暂停 | 受阻 | 不访问，不计零命中 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)同期 CDX 空；[ChatGLM2 发布史](https://github.com/zai-org/ChatGLM2-6B#更新信息)无具名同窗发布，[主线](https://github.com/zai-org/ChatGLM2-6B/commits/main/?since=2023-08-18T16%3A00%3A00Z&until=2023-08-19T16%3A00%3A00Z)真实空、无续页 | 受阻 | 需同窗机构研究目录，不能以单仓替代 |
| SRC-BYTEDANCE-SEED | [2023 论文目录](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&count=20&page_token=0&order_desc=true)实取 11/11、无续页，窗跨 06-13 PolyVoice 与 08-28 MagicEdit 之间 | 受阻 | 同期技术博客未恢复；不能从目前论文档推断无发布 |
| SRC-BAIDU-ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/)与[千帆 2023 年 8 月变更档](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2023年8月)；变更档相邻 08-16（插件流式）与 08-22（模型训练/评价/服务），无 08-19 行；[默认分支](https://github.com/PaddlePaddle/ERNIE/commits/release/v1.5/?since=2023-08-18T16%3A00%3A00Z&until=2023-08-19T16%3A00%3A00Z)有效且空、无续页，博客 CDX 空 | 受阻 | 未取同期研究档，不以平台变更或现有分支替代 |
| SRC-XIAOMI-MIMO | [系列仓库](https://github.com/XiaomiMiMo/MiMo)首代发布史在 2025 | 不适用 | 不外推小米其他团队 |
| SRC-MINIMAX | [英文入口](https://www.minimax.io/blog)和[中文入口](https://www.minimaxi.com/blog)核 08-19 及模型、训练、推理主题；英文博客 CDX 空 | 受阻 | 缺同期技术发布档，当前入口不能证明 2023-08 无事件 |
| SRC-ARXIV | 同期日程无美东周五 20:00 常规公告。12 类精确路径的 CDX 查询及 DataCite 同窗登记补检均空；上一日快照仍显示 08-17 邻批 | 已检查 | 无窗内原榜实拍，不以空索引证明无异常公告；有官方例外或具名反证再打开对应类别 |
| SRC-LLAMA-CPP | [主线日切片](https://github.com/ggml-org/llama.cpp/commits/master/?since=2023-08-18T16%3A00%3A00Z&until=2023-08-19T16%3A00%3A00Z)无续页，显示 7 项，按北京实际落窗 3 个；排除 demo 缺省提示、xxd 构建兼容、README 绑定链接 | 已检查 | GGUF 预告窗外，不能视作新格式已生效 |
| 表外：[vLLM #798](https://github.com/vllm-project/vllm/issues/798) | 只核当日具名分布式初始化故障，当前窗内未见确版修复 | 已检查 | 无受控归因或新机制，不扩扫固定周源 |

[发现和本日恢复记录](../_sources/daily-20230820/DISCOVERY.md)

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |

无。已恢复范围内没有达到准入标准的当窗贡献。

## 4. 证据与知识整合

无候选进入证据审阅或 Books。三篇目录材料的早稿、三项 llama.cpp 排除与一条 vLLM 故障报告的原始依据见 [DISCOVERY](../_sources/daily-20230820/DISCOVERY.md)。

## 5. 缺口与下一步

- **本窗终态保留项：** Google Research 缺完整论文日档；DeepSeek、Moonshot、智谱、ERNIE、MiniMax 缺同期研究发布史，Seed 缺同期技术博客。不用于正面证据、Books 或无遗漏断言。取得北京 08-19 官方快照、具名作者原件或可核日期的制品后，只重开相应源。arXiv 缺窗内快照，遇具名官方异常公告/邮件才定点重开。混元仅可在授权解除后重开。

## 6. 复核

复核者：主线程（非作者，2026-12-16 北京时间）。

复核了北京自然日边界、同期周末日程与 08-17 延期公告，重查 CS / cs.AI / cs.RO 原榜档案和 DataCite 登记，确认这些结果不覆盖异常公告。核到 OpenAI RSS 邻点、Qwen 有效空分支、Seed 11 项无续页，复算 Google、Moonshot、MiniMax 的原入口档案抽样；空索引不视为机构全覆盖。逐一对照 LTS、EXPRESSO、MuAViC 的窗前原件、llama.cpp 三处排除及 vLLM #798 的日志，均不支持本窗新增机制或修复。未发现需写 Books 的候选；§5 保留各外部限制和定点重开条件，不作无遗漏承诺。

结论：通过
