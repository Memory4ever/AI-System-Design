# Daily Research — 2024-06-02

**规范：** V3
**窗口：** 2024-06-01 ～ 2024-06-01
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T08:40:29+08:00

## 1. 结论

- CogVLM2 的 LoRA 示例在每轮评估中删掉了一项传入模型的 ZeRO 布尔参数。官方固定模型的 `forward` 签名不接收它。DeepSpeed stage 仍由原配置和插件处理，受影响的是训练流程中的验证损失计算和对应模型签名。按同家族重要修订深入核实。另有两次公开 PushEvent 可证 Position Coupling 的代码工件在本日已经包含按数位重配位置 ID 的实现，论文正文与受控结果由后窗核。2 项仅报告。
- arXiv 本窗没有新的 CS 公告轮次。窗口内页沿用 Friday 05-31 的 808 个身份，只有一个 ID 从同一 Friday 榜 New 改列 Cross。登记量为 0，OAI 单条是旧论文维护记录。机构来源按实际覆盖和缺口分别记录。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [News RSS](https://openai.com/news/rss.xml)、[Research](https://openai.com/research/)、[API 日志](https://developers.openai.com/api/docs/changelog)、[Python 分发](https://pypi.org/pypi/openai/json)和前后回放 | 受阻 | 可见 05-30 具名条与后继技术文不落本窗，SDK 当窗 0。缺 06-01 本日 Research 完整原档。 |
| SRC-ANTHROPIC | [06-01T09:18Z News 原榜](https://web.archive.org/web/20240601091800id_/https://www.anthropic.com/news)、[Research](https://www.anthropic.com/research)、[版本说明](https://platform.claude.com/docs/en/release-notes/overview)、[Python 分发](https://pypi.org/pypi/anthropic/json) | 已检查 | News 原榜头条仍为已公开的 05-30 Tools GA，SDK 分发 0。Research 历史完整分类页缺失，只采可见具名条。 |
| SRC-GOOGLE-AI | [DeepMind Publications p4](https://deepmind.google/research/publications/page/4/)、[DeepMind Blog p9](https://deepmind.google/blog/page/9/)、[Google Research 六月](https://research.google/blog/2024/06/)、[Gemini](https://ai.google.dev/gemini-api/docs/changelog)、[Vertex](https://cloud.google.com/vertex-ai/generative-ai/docs/release-notes) | 已检查 | 06-04／05 相邻具名研究正文和此后 API 角色无本窗增量。可读历史目录囊括所列月份。 |
| SRC-META-AI | [06-01T00:43Z 原研究页](https://web.archive.org/web/20240601004355id_/https://ai.meta.com/research/)、[06:53Z 第二回放](https://web.archive.org/web/20240601065324id_/https://ai.meta.com/research/)、[六月工程](https://engineering.fb.com/2024/06/)、Llama 3／Cookbook 当窗主线 | 已检查 | 研究页为精选；Cookbook 两个 Git 对象只涉及样例替换和文档，未证正向机制。 |
| SRC-QWEN | [第 7 页](https://qwenlm.github.io/page/7/)和当窗 Qwen1.5 历史对象 | 已检查 | GitHub 重定向至 Qwen3，日窗过滤 0；06-06 Qwen2 正式博客在后窗。 |
| SRC-DEEPSEEK | [V2 仓](https://github.com/deepseek-ai/DeepSeek-V2)、[官方服务更新](https://api-docs.deepseek.com/updates/)及 V2/Coder 主线 | 已检查 | 当窗两仓 0／0，无本日服务版本记录，早 Lite 与 API 不重复。 |
| SRC-MOONSHOT | [官方日志](https://platform.kimi.com/blog/posts/changelog)、[历史官网回放](https://web.archive.org/web/20240530182005id_/https://www.moonshot.cn/)与 Cookbook 当窗历史 0 | 受阻 | 日志最近为 05-29，窗外近邻官网原回只返回应用壳，缺 06-01 可读技术原目录。 |
| SRC-TENCENT-HUNYUAN | 用户要求整源停止，本轮未访问 | 受阻 | 只在用户意图恢复或提供有权处理原件时定点复开。 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)、[官方发布说明](https://docs.z.ai/release-notes/new-released)、[CogVLM2 公推差分](https://github.com/zai-org/CogVLM2/commit/c01c7f15610701906cfa9aa2609c335af400b2ac.patch)、ChatGLM3/CogVLM/CogVLM2 主线 | 受阻 | 当窗 CogVLM2 局部修复有公开证据。仍缺 2024 研究原目录，当前目录无从补齐。 |
| SRC-BYTEDANCE-SEED | [2024 论文](https://seed.bytedance.com/en/public_papers)、[Research](https://seed.bytedance.com/en/research)、[火山 2024 变更](https://docs.volcengine.com/docs/ark/model-release-announcement-2024?lang=zh) | 受阻 | 报 52／31，实得 47／2。05-29 和 06-04 可见相邻论文，本窗行未回。 |
| SRC-BAIDU-ERNIE | [中文技术入口](https://ernie.baidu.com/blog/zh/)、[千帆日志](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj)、ERNIE 主线、[Bot](https://pypi.org/pypi/erniebot/json)及 [Qianfan](https://pypi.org/pypi/qianfan/json) | 已检查 | 历史日志未见当日项目，已检查主线及两分发 0。可见范围不支撑全量历史结论。 |
| SRC-XIAOMI-MIMO | [任务组研究首页](https://mimo.xiaomi.com/)与 [初代精确版](https://arxiv.org/abs/2505.07608v1) | 不适用 | 登记 MiMo 家族首见于 2025-05。 |
| SRC-MINIMAX | [英文旧分页](https://www.minimax.io/api/news?page=9&locale=en)、[中文旧分页](https://www.minimaxi.com/api/news?page=9&locale=zh)、[组织](https://github.com/MiniMax-AI)与 [Agent 技术博客](https://agent.minimax.io/docs/techblog) | 受阻 | 双语翻至第 10 页变空，不能重建 2024-06 的历史技术入口。 |
| SRC-ARXIV | [05-31T16:03Z 原页](https://web.archive.org/web/20240531160328id_/https://arxiv.org/list/cs/new)、[06-01T05:02Z](https://web.archive.org/web/20240601050229id_/https://arxiv.org/list/cs/new)与 [15:02Z](https://web.archive.org/web/20240601150235id_/https://arxiv.org/list/cs/new)、DataCite/OAI 周末正反控 | 已检查 | 普通公告 0。各回放仍署 Friday，808 个 ID 完全同集，同榜栏目维护不重复。 |
| 表外：[PositionCoupling](https://github.com/HanseulJo/position-coupling/tree/0cc57daf05bb658445d2d3ea8d4f732e38dee590) | [06-01 11Z 原公开事件](https://data.gharchive.org/2024-06-01-11.json.gz)与固定 SHA 的实际仓树、配置和源文件。 | 已检查 | 原 README 论文为 TBD，工件与正式到榜分开。 |

[本窗实际来源、日期及差分回执](../_sources/daily-20240602/SOURCE_EVIDENCE.md)

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [CogVLM2 修正示例 LoRA 评估的 ZeRO 额外参数](https://github.com/zai-org/CogVLM2/commit/c01c7f15610701906cfa9aa2609c335af400b2ac.patch) | 2024-06-01 | 示例计算验证损失时，不再把运行时 ZeRO stage 派生的布尔值当模型 forward 形参。重要修订，不重复评分 | 深入完成 | 仅报告 |
| [Position Coupling 初始公开实现](https://github.com/HanseulJo/position-coupling/tree/0cc57daf05bb658445d2d3ea8d4f732e38dee590) | 2024-06-01 | 十进制合成加法可保原 token 顺序，同时给相同位权分配相同结构坐标。2+2+2=6 | 标准完成 | 仅报告 |

## 4. 证据与知识整合

### [CogVLM2 修正示例 LoRA 评估的 ZeRO 额外参数](https://github.com/zai-org/CogVLM2/commit/c01c7f15610701906cfa9aa2609c335af400b2ac.patch)

[04Z 整小时公开事件](https://data.gharchive.org/2024-06-01-4.json.gz) 中 `38903724503` 是当时 THUDM/CogVLM2 主支 PushEvent，`public:true`，时间 06-01T04:40:39Z。主分支从 `2d58b1d…` 到 `c01c7f1…`。精确补丁中，`finetune_demo/peft_lora.py` 不再从 DeepSpeed 配置抽取 stage 为 `is_ds_zero_3`，对 `eval_dataloader` 的 `torch.no_grad()` 评估经 `accelerator.unwrap_model(model)` 调用模型时也少该参数。训练的直接调用原本就不带此旗标。原配置文件加载、`DeepSpeedPlugin`、`Accelerator.prepare` 及标签仍保留。[已发布模型固定源码](https://huggingface.co/zai-org/cogvlm2-llama3-chat-19B/blob/9f600cfc163c089d188722a615a6150a3340f6ca/modeling_cogvlm.py#L598) 对应 `CogVLMForCausalLM.forward` 无该关键字及任意关键字参数，这是固定模型签名的静态错配。README 新指向不证明推理运行差异。

仅报告。未实际运行 PEFT／Accelerate 包装、ZeRO-3 分布式完整梯度步或其它远端模型版本；此次删除只证模式配置与模型形参的分工。Books 的 ZeRO 与适配器面已有 owner，本地修复未改变通信或状态语义。

### [Position Coupling 初始公开实现](https://github.com/HanseulJo/position-coupling/tree/0cc57daf05bb658445d2d3ea8d4f732e38dee590)

[06-01 11Z 公开事件原档](https://data.gharchive.org/2024-06-01-11.json.gz)两次 public PushEvent 于 11:19:40Z 和 11:22:57Z（北京 19:19:40、19:22:57）更新同一作者主仓。后一次 `0cc57daf…` 的公开树实际含 [add 配置](https://github.com/HanseulJo/position-coupling/blob/0cc57daf05bb658445d2d3ea8d4f732e38dee590/configs/task/addition_coupled.yaml)、[数据代码](https://github.com/HanseulJo/position-coupling/blob/0cc57daf05bb658445d2d3ea8d4f732e38dee590/src/data/addition.py#L166)和接收 `position_ids` 的训练/模型路径。配置的合成加法按位权对齐两个操作数与结果字符的 position IDs，输出倒序时相应 ID 倒序，原 token 因果次序与共享坐标分开。配置还把 1–40 位训练和 100 位验证任务分开，均属设定。固定 README 的 paper link 明示 TBD。这里采用首次可证的代码交付及静态机制，未执行训练，未采用后到论文的准确率或可解性证明。长期表示约束见 [Ch13](../../../../books/part-02-model/13-position-encoding.md)。

仅报告。本日许可公开的代码、模型支持的额外 position ID 与后到科学评测各有证据，不以合成加法构造推广自然语言或通用位置外推。

## 5. 缺口与下一步

- 本窗终态保留项。OpenAI Research、Moonshot、智谱、Seed、MiniMax 的目标日完整官方历史来源仍不可得。若得到该日原发布入口、可读精确正文或 Seed 的实缺 5 篇论文和 29 个博客的带日期索引，单独重开对应身份。Anthropic/Meta 的原榜覆盖已知显示范围，没有将精选入口视作完整目录。
- 腾讯混元整源及同身份按用户要求继续停止，只在授权恢复或拿到可处理原件时重开。已知挑战验证项保持停止。各项不用于正面证据、Books 或无遗漏断言。
- `2405.19672` 同一 Friday 榜中一次栏目维护，原论文和评分仍由真正所在日处置。后一个工作日 06-03 的直接原榜另日处理，不从周末的回放传递成新的候选。

## 6. 复核

复核者：/root（非本日作者）

结论：通过

独立复算四份实际 Friday 原榜的同一 808 个唯一身份和下一 Monday 654 个身份，核零登记、旧 OAI 对象及已见目录边界。复看 CogVLM2 UTC 公推记录、原补丁和固定模型签名，只支持评估代码路径上的兼容纠错。抽查文档替换和 OAI 维护更新两种排除，历史目录缺口和暂停身份按 §5 隔离。后来定点重开 Position Coupling。同一非作者核两条公开事件和 `0cc57daf…` 匹配，实读固定归档中的加法配置、位权数据路径与起始位置限制，只通过代码和配置的证据；科学评测按后窗归属。两家族配对均通过，0 Books 改动。V3、相对链接和两侧 Git 空白通过。
