# Daily Research — 2023-10-09

**规范：** V3
**窗口：** 2023-10-08 ～ 2023-10-08
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-19T17:50:45+08:00

## 1. 结论

1 个当窗候选家族、1 项标准审阅：ToRA 首次核实的六套权重与两款模型的逐题输出，让外部研究者能固定模型版本并复查原始输出，而不只读论文总分。作者 v2 与发布制品的 34B MATH 分数不同，不能合成一条回执。不是论文首发或新训练方法。Books 判为仅报告，无写入提案。

arXiv 当窗无常规公开公告；官方来源恢复限制、暂停来源和 Symbol-LLM 的未确认日期不作覆盖通过或零命中使用。具名候选、Books 判断与覆盖边界已独立复核。

## 2. 来源覆盖

[查询、停止位置、排除样本及固定版本](../_sources/daily-20231009/DISCOVERY.md)。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [10-10 Research 索引回放](https://web.archive.org/web/20231010091610id_/http://openai.com/research)的首屏 20 条日期从 10-03 到 2022-05-28；核 [10-03 DALL·E 3 system card](https://cdn.openai.com/papers/DALL_E_3_System_Card.pdf) 与 [10-19 产品发布](https://openai.com/index/dall-e-3-is-now-available-in-chatgpt-plus-and-enterprise/) | 已检查 | 索引收录范围有限，不推广到未收录的外部作者渠道 |
| SRC-ANTHROPIC | 10-12 Research 存档回放；当前研究目录与 [10-05 稀疏字典研究](https://www.anthropic.com/research/decomposing-language-models-into-understandable-components)、[10-24 Constitutional AI](https://www.anthropic.com/research/specific-versus-general-principles-for-constitutional-ai) 官方条目定点核对 | 已检查 | 当时目录未提供按日完整导出；只限可读取的研究记录 |
| SRC-GOOGLE-AI | [DeepMind Publications 第 9 页](https://deepmind.google/research/publications/page/9/) 相邻的 10-07 图随机特征和 10-09 Step-Back；Research/Pubs 10-01 存档和目标日官网检索 | 受阻 | Research/Pubs 无覆盖 10-08 的历史可分页目录；两条 DeepMind 边界不是整个 Google Research 的零命中 |
| SRC-META-AI | 10-04 FAIR Research 存档与[公开索引](https://ai.meta.com/global_search/?page=10)，核对 [9-27 长上下文论文](https://ai.meta.com/research/publications/effective-long-context-scaling-of-foundation-models/)和 [Connect 的 Llama 更新](https://ai.meta.com/blog/llama-2-updates-connect-2023) | 受阻 | 前置快照及策展索引不能闭合整窗；无同期 FAIR 主线目录 |
| SRC-QWEN | [Qwen 发布史](https://github.com/QwenLM/Qwen#news)、[Qwen-VL](https://github.com/QwenLM/Qwen-VL) 和两项目窗口内提交首屏读完；定点核脚本、服务示例、文档与父版本对照 | 已检查 | 发现示例默认参数、模型 ID 与文档说明变化；无新增机制或新比较，见附件 |
| SRC-DEEPSEEK | [官方站](https://www.deepseek.com/)最近历史回放是 11-07 DeepSeek Coder；[官方 GitHub 组织](https://api.github.com/orgs/deepseek-ai)10-18 才建立，Coder 窗口内提交为空 | 受阻 | 已排除该 GitHub 入口的当日事件，不能外推站外或迁移前的研究发布 |
| SRC-MOONSHOT | [平台博客](https://platform.kimi.com/blog)、[GitHub](https://github.com/MoonshotAI)及官网仓窗口内提交；后续 Kimi Chat 产品日期只作边界线索 | 受阻 | 未恢复当年平台研究索引；本窗不能用后来的产品回顾替代 |
| SRC-TENCENT-HUNYUAN | 用户暂停，未访问 | 受阻 | 仅用户恢复后重新打开，不作零命中 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)、[发布说明](https://docs.z.ai/release-notes/new-released)及 [ChatGLM2](https://github.com/zai-org/ChatGLM2-6B)/[ChatGLM3](https://github.com/zai-org/ChatGLM3) 窗内提交查询，后两者为空 | 受阻 | 当前 Research/发布说明没有目标日历史页；迁移仓的空结果不约束旧官网 |
| SRC-BYTEDANCE-SEED | [研究论文目录](https://seed.bytedance.com/en/public_papers)与 [GitHub 组织](https://github.com/ByteDance-Seed)，官方说团队成立于 2023，当前组织 2025 年才建立 | 受阻 | 缺同期豆包/Seed 原始研究目录，不能把后建组织等同当时无研究 |
| SRC-BAIDU-ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/)、[PaddlePaddle/ERNIE](https://github.com/PaddlePaddle/ERNIE) 窗内提交查询为空；定点核 [10-17 文心 4.0 官方发布](https://bkso.baidu.com/tashuo/browse/content?id=c879ed0e20ad44147f34090a) | 受阻 | 当前博客和空 Git 结果不闭合 2023 年文心研究目录 |
| SRC-XIAOMI-MIMO | [MiMo](https://mimo.xiaomi.com/)及[小米 2025Q1 披露第 3 页](https://ir.mi.com/static-files/ad8fe815-6b9f-4ee5-bd3c-5a83c1c76f9a#page=3)；首款 MiMo 为 2025 年 4 月 | 不适用 | 仅指注册的 MiMo 项目，不指小米所有历史研究 |
| SRC-MINIMAX | 当前 [研究博客](https://www.minimax.io/blog)、[中文入口](https://www.minimaxi.com/blog)、[GitHub](https://github.com/MiniMax-AI)、[Agent 技术博客](https://agent.minimax.io/docs/techblog)与[公司历史披露](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/1231/2025123100025.pdf)定点比对 | 受阻 | 发行人里程碑非逐日研究目录，未恢复当日技术发布入口 |
| SRC-ARXIV | [同期公布日历](https://github.com/arXiv/arxiv-docs/blob/5f9f48f0258fb8d961674381e3e532062b1c6ea4/source/help/availability.md)、cs.AI/cs.LG/cs.CL 同期列表与 DataCite；最近常规时隙为北京时间 10-06、10-09 各 08:00，12 类同属此公告日程 | 已检查 | 不声称逐类历史快照齐全；DataCite 只补检新 DOI，不证明无替换或异常事件 |
| 表外：[Microsoft ToRA](https://github.com/microsoft/ToRA/blob/77570b20e6e823637d357cab0da0301d76fc85a3/README.md) | 作者公告、六份托管提交树和 release 仓逐题产物，核对既有日报与论文 v2 | 已检查 | 未运行权重；论文与制品分数分开 |
| 表外：[Symbol-LLM](https://github.com/xufangzhi/Symbol-LLM#-news) | README 宣称 10-08，指向数据集；读取 7B/13B Instruct、数据集托管提交与论文记录 | 受阻 | 当前托管记录只能证明 12 月的对象，未找到 10-08 可核权重 |
| 表外：[Llama-Chinese](https://github.com/LlamaChinese/Llama-Chinese) | 单独核 JittorLLMs README 线索、PR 和当日三条提交；不扫描其他项目 | 已检查 | 10-08 更新导航，示例已于 10-07 合并；无当日新执行实现 |
| 表外：[EMNLP 2023 / Lion](https://aclanthology.org/2023.emnlp-main.189/) | 仅核这一家族作者 README、早版 arXiv 与正式发表；不扫会议目录 | 已检查 | 10-08 为录用消息，非新正文、实现或重要修订 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [ToRA 权重与逐题输出发布](https://github.com/microsoft/ToRA/blob/77570b20e6e823637d357cab0da0301d76fc85a3/README.md) | 2023-10-08 | 从只读论文总分变成可固定权重、拿原始输出另行判分；可区分模型、工具执行与 evaluator 的证据边界。对制品事件评分：2 + 2 + 1 = 5 | 标准完成 | 仅报告：可复查性增量绑定这组模型和测试产物，未改变 Books 的版本身份和执行边界 |

## 4. 证据与知识整合

### [ToRA 权重与逐题输出发布](https://github.com/microsoft/ToRA/blob/77570b20e6e823637d357cab0da0301d76fc85a3/README.md)

**本次新增什么。** 既有 [10-03 日报](../03/README.md)已审正文首发（10-02 北京日期）；本次不重入旧论文。10-08 的作者公告、六份 Hugging Face 固定提交及 [作者输出目录](https://github.com/microsoft/ToRA/tree/77570b20e6e823637d357cab0da0301d76fc85a3/src/outputs/llm-agents)彼此对应。逐一核了 2/3/15 个 LLaMA-2 系列权重分片和 2/3/7 个 Code Llama 系列分片，均有非空权重、索引、配置和 tokenizer；不是只发卡片或适配器。作者仓另有 70B 与 Code-34B 在 GSM8K/MATH 的输出和评分记录；六份权重不等于六份逐题产物。

**机制与对照。** [精确 v2](https://arxiv.org/pdf/2309.17452v2) §2.1–2.3 / Algorithm 1 把文本推理和工具执行的 observation 交替送回模型，并用经答案筛选的轨迹训练；该方法不是 10-08 新增。§3.1–3.2 / Table 2 的贪心解码、2048 序列上限、最多 3 次工具执行是作者论文设置；Table 2 的 Code-34B / 70B MATH 答案准确率是 50.8% / 49.7%。10-08 制品的两个 .metrics 各记录 5,000 题，对应 51.0% / 49.7%；GSM8K 各 1,319 题，对应 80.7% / 84.3%。[同版 evaluator](https://github.com/microsoft/ToRA/blob/77570b20e6e823637d357cab0da0301d76fc85a3/src/eval/evaluate.py)对提取后的答案做等价判分，超时按错，不能把正确答案当成中间步骤、工具授权或执行可靠性证据；仓库分数与 v2 的差异没有可确认的归因。同参数规模不等于同基座、同 prompt、同工具或同预算；未下载权重、执行作者代码或复跑模型，不推断新质量收益、硬件容量或推理延迟。

**Books：仅报告。** 实读 [Ch29 的失败轨迹恢复](../../../../books/part-04-training-system/29-sft.md#恢复训练可看见失败历史但不模仿失败动作)、[Ch59 的模型身份](../../../../books/part-06-ai-infrastructure/59-model-registry.md#identity-必须覆盖模型行为)、[Ch78 的工具执行边界](../../../../books/part-07-agent/78-tool-calling.md#从生成文本到环境转移)和 [Ch79 的目标、约束与执行](../../../../books/part-07-agent/79-planning.md#goalconstraint-与-policy)。已有正文分别拥有训练轨迹、权重/配置/评估回执绑定、工具 observation 与执行权限；10-08 具体发行物让这些差别可复查，没有新接口或反例需要改变现有正文。无写前或写后事项，独立复核需检查是否漏判长期增量。

## 5. 缺口与下一步

- **本窗终态保留项：** Symbol-LLM 的 10-08 权重发布须由当日公开的固定权重树（可识别版本和提交）或同期作者公告与相符的制品记录重开；当前 README 链接、后续 12 月上传和后来论文都不能代替。只定点重开本日 Symbol 项；不用于正面证据，不进入 Books，不支持无遗漏断言。
- **本窗终态保留项（覆盖限制）：** OpenAI 与 Anthropic 只查可见目录和带日近邻，不能代历史分页。Google Research/Pubs、FAIR、DeepSeek、Moonshot、Z.ai、Seed、ERNIE、MiniMax 的具体查询与窄恢复条件见[目录缺口](../_sources/daily-20231009/DISCOVERY.md#目录缺口)。不以现代目录、前置快照、GitHub 空页或单个窗外事件填补；仅以同期目录或具名官稿定点重开。arXiv 如出现官方当窗特殊公告或同期列表反证，只重开对应类别。
- **用户暂停：** 腾讯混元只在用户明确恢复后打开；不访问、不作无候选结论。

## 6. 复核

复核者：Codex / root（非本日作者）。

结论：通过

独立复取作者 10-08 固定 README、六个模型各自的固定制品树、两模型四份发布 metrics 和确版 v2 的表 2。各家权重都非空而非模型卡；论文 Code-34B 的 MATH 分数 50.8 与发布汇总 51.0 分属不同证据，70B 为同值，没有配对重评分说明。不运行数据、代码或模型，不借后续制品代旧方法首发；Ch59 的版本绑定及 Ch78 的执行/输出边界仍为独立责任，本案不需要新增章节机制。

按来源与理由抽核五个非候选：Qwen-VL 父版代码已有 embedding/head 分支和显存表，Qwen 只调整微调脚本默认学习率，Llama-Chinese 当日改文档，Lion 当日仅录用状态，Symbol-LLM 作者公告的链接不能绑定同日权重。结合公告时间制度与历史切片，10-08 BJT 夹在两个常规公布窗之间；已读来源详见 §2，缺件按 §5 限定，不声称其他库、完整历史分页或未命中的领域均已审。
