# 2023-09-03 Daily：2023-09-02 来源窗

独立执行：2026-12-12T11:06:58+08:00。只查北京时间周六 2023-09-02，UTC `[2023-09-01T16:00:00Z, 2023-09-02T16:00:00Z)`，对应 `America/New_York` 周五 09-01 12:00 至周六 09-02 12:00，不含右界。不读改 09-04 日报，不访问暂停的混元，不用 Catchup。

## arXiv：同期公告与窗内原件

- 重新取得 [2023-08-03 的官方 availability 确版](https://raw.githubusercontent.com/arXiv/arxiv-docs/5f9f48f0258fb8d961674381e3e532062b1c6ea4/source/help/availability.md)，当期周五/周六无常规公告，节假日表列美东 09-04 周一，未列本窗日期。常规机制涵盖 New、Cross、Replace、撤回、期刊参考。前一常规批美东 08-31 20:00 对应北京 09-01 08:00，后一周日批的通常时刻为北京 09-04 08:00；解释的是日程，不是各条确切公开时刻。
- [CS recent exact CDX](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Frecent&matchType=exact&from=20230901&to=20230904&output=json&filter=statuscode:200)实返回 09-01 12:08:20Z、09-02 14:36:02Z 两个条目；[后者回放](https://web.archive.org/web/20230902143602/https://arxiv.org/list/cs/recent)是**窗内** 22:36:02 BJT，HTTP 200 / 54,018 bytes，最新栏头 `Fri, 1 Sep 2023 (showing first 25 of 319 entries)`。同谓词 `cs/new` 只有 09-01 12:07:42Z，`cs.CL/new` 空。只核栏头、停止在最新栏头；不扫旧 319 项，不能排除未留档的例外事件。
- [DataCite 2309 当窗](https://api.datacite.org/dois?query=doi%3A10.48550%2Farxiv.2309.%2A+AND+registered%3A%5B2023-09-01T16%3A00%3A00Z+TO+2023-09-02T16%3A00%3A00Z%5D&page%5Bsize%5D=1)与同谓词 `2308` 总数均 0（后端查询含右界）；用 [周末之后登记阳性切片](https://api.datacite.org/dois?query=doi%3A10.48550%2Farxiv.2309.%2A+AND+registered%3A%5B2023-09-03T16%3A00%3A00Z+TO+2023-09-04T16%3A00%3A00Z%5D&page%5Bsize%5D=1)作查询对照，返回 617，首件 `2309.00132` 登记为 09-04 01:07:48Z。只证 DOI 登记切片，不单独排除迟登、Cross、Replace 或撤回。

- [官方 Blog 的有界日期 API](https://blog.arxiv.org/wp-json/wp/v2/posts?after=2023-09-01T16:00:00&before=2023-09-02T16:00:00&per_page=100)返回 HTTP 200 与空数组；[同期状态页路径](https://status.arxiv.org/history/2023/september)及 `/history` 回 404，不把 Blog 空列表当完整状态记录。规则适用于清单的 12 个类别；模型、训练、推理、平台、Agent 与多模态只查实际出现的具名线索，不把同一旧榜当 12 个重跑队列。
- 具名补检：实际取得 [09-06 CS new 快照](https://web.archive.org/web/20230906231553/https://arxiv.org/list/cs/new)（200，3,018,318 bytes），只查三条 ID 和分栏；`2309.00810`、`2309.00952`、`2309.00986` 都在该页 Wed, 6 Sep 23 的 New 段内，Cross/Replace 开始于它们之后。是具名日期反证，不扫 09-06 名单，不创建其它日报。

## 首批送校

### 校准入选：deep_training 的 rellama 位置配置兼容修订

- [GH Archive 09-02 15 UTC 原始小时包](https://data.gharchive.org/2023-09-02-15.json.gz)已完整读取；只保留 `repo.name=ssbuild/deep_training`、`type=PushEvent` 且 `public=true` 的两件。事件 `31555335555`：`2023-09-02T15:21:03Z`（北京 23:21:03），`refs/heads/dev`，`before=d4becb3c49a73e07a674ecf479458102cb1e0546`、`head=0b976632384a2d511a264e5924404cbf1a1acad3`；事件 `31555412811`：`2023-09-02T15:32:34Z`（北京 23:32:34），同一 ref，`before=0b976632384a2d511a264e5924404cbf1a1acad3`、`head=8c27649c13dc7b2377719b644909a7655da02245`。两次为同一家族。依据是公开 push 事件时钟，不是可自行设定的 Git 提交时钟。
- [首个实际 diff](https://github.com/ssbuild/deep_training/commit/0b976632384a2d511a264e5924404cbf1a1acad3.patch)在 `src/deep_training/nlp/models/rellama/modeling_llama.py` 中引入 linear/dynamic RoPE scaling 分支、改缓存构造；[第二个 diff](https://github.com/ssbuild/deep_training/commit/8c27649c13dc7b2377719b644909a7655da02245.patch)只在 causal LM 入口补缺字段。主协调人核过确切补丁及公开 push 日期，准入接受一个家族 `2 + 1 + 2 = 5`，限于配置兼容，不是公开稳定版、普遍行为或作者原创算法。Owner `MODEL-POSITION-ENCODING`。仅记录独立准入回执，不记最终复核。
- 另一日期证据立场：[PR #31](https://github.com/ssbuild/deep_training/pull/31)页面原始 `datetime` 为 UTC 09-02 19:44:42Z（开）和 19:44:50Z（并），北京时间已是 09-03；[PyPI JSON](https://pypi.org/pypi/deep-training/json)的 0.2.1 wheel 上传是 `2023-09-02T19:37:47.311647Z`（北京时间 09-03 03:37），不是本窗稳定发布。README 的 `2023-09-02` 标签本身不能提供这个区别，亦不可把 08-16 GLM rope 修复误接到这条 Llama 记录。

### 标准审阅和兼容核对

| 精确位置 | 采用证据与限制 |
| --- | --- |
| [前序 `d4becb3c`](https://github.com/ssbuild/deep_training/blob/d4becb3c49a73e07a674ecf479458102cb1e0546/src/deep_training/nlp/models/rellama/modeling_llama.py#L85) 的 rotary 构造与 [attention](https://github.com/ssbuild/deep_training/blob/d4becb3c49a73e07a674ecf479458102cb1e0546/src/deep_training/nlp/models/rellama/modeling_llama.py#L152) | 前序直接用固定 RoPE，`LlamaRotaryEmbedding(..., base=10000)` 的缺省值承担基数，不读取两个新配置字段。该版 `inv_freq` 用默认的持久化 buffer，cos/sin 表不持久化。 |
| [首个窗内 `0b976632` 的 attention](https://github.com/ssbuild/deep_training/blob/0b976632384a2d511a264e5924404cbf1a1acad3/src/deep_training/nlp/models/rellama/modeling_llama.py#L231)、[causal LM](https://github.com/ssbuild/deep_training/blob/0b976632384a2d511a264e5924404cbf1a1acad3/src/deep_training/nlp/models/rellama/modeling_llama.py#L748) | 在无字段 guard 的情况下调用 `LlamaModel`；attention 读取 `config.rope_theta` 并由 `_init_rope` 判 `config.rope_scaling`。真正缺属性且已满足前置字段的配置会在相应访问处失败。新版本还使用 `num_key_value_heads` 等其他字段，不把此症状写成此前所有版本均能载入该配置对象。 |
| [后续 `8c27649c` 的 guard](https://github.com/ssbuild/deep_training/blob/8c27649c13dc7b2377719b644909a7655da02245/src/deep_training/nlp/models/rellama/modeling_llama.py#L748)、[模型层构造](https://github.com/ssbuild/deep_training/blob/8c27649c13dc7b2377719b644909a7655da02245/src/deep_training/nlp/models/rellama/modeling_llama.py#L566)、[分类构造](https://github.com/ssbuild/deep_training/blob/8c27649c13dc7b2377719b644909a7655da02245/src/deep_training/nlp/models/rellama/modeling_llama.py#L950) | `LlamaForCausalLM` 在 `super` 和共享 `LlamaModel` 之前原地补字段，经层构造进入 attention；直接 `LlamaModel(config)` 或经分类头没有通过该 guard，此补丁也不处理显式 `None` 的 theta、非法 scaling 或缺失的其他字段。 |
| [后续 rotary 缓存构造/分派](https://github.com/ssbuild/deep_training/blob/8c27649c13dc7b2377719b644909a7655da02245/src/deep_training/nlp/models/rellama/modeling_llama.py#L88)、[历史 KV 读写](https://github.com/ssbuild/deep_training/blob/8c27649c13dc7b2377719b644909a7655da02245/src/deep_training/nlp/models/rellama/modeling_llama.py#L325) | linear 缩放位置 `t`、dynamic 在超过原配置长度并重建三角表时能改基数和 `inv_freq`；注意力只旋转本步 Q/K，再与原样旧 Key 拼接。由此只识别可能的相位不匹配条件，不声称测出长窗数值误差。新版把 `inv_freq` 设为不持久化；表初始化用默认 dtype，扩展时用输入 dtype，返回也投到输入 dtype。表缓存不同于 KV；不能凭相同默认基数承诺历史权重/缓冲区载入或 logits 等价。 |

**隔离检查。** 从 `8c27649c` 原始源码 AST 提取并核对两个 `hasattr` 语句和实际 `_init_rope`；执行时将配置换成 `SimpleNamespace`、三个 rotary 构造换成只记录调用参数的替身。9 项断言通过：全缺 → fixed 10000；仅缺 scaling → 保留 50000；仅缺 theta＋显式 linear → 10000 且保留 factor；显式 dynamic＋theta 完整保留；显式 theta 为 `None` 不被覆盖（替身记录参数，不声称真实构造接受它）；不执行 guard 时缺 theta／scaling 各报 `AttributeError`；缺 factor 报 `KeyError`；未知类型报 `ValueError`。没有运行远端完整模块，没有加载模型/tensor/权重；本地检查未找到 PyTorch/Transformers。原件无可比性能与长窗质量对照，不报性能、兼容率或数值回归。

**排除复核。** 本次重新读取 arXiv 三个题摘与版本历史、实际重取 09-06 New 分栏（3 个 ID 均出现在 Cross/Replace 之前）；9 月 2 日提交或 README 日期不能取代 New 公告，ModelScope-Agent 的 v1 提交按北京时区也已在 09-03。实际复读 PR HTML 的开/并时间和 [精确版 PyPI](https://pypi.org/pypi/deep-training/0.2.1/json)、[`llm` 0.9a0](https://pypi.org/pypi/llm/0.9a0/json)上传字段，均仍在 09-02 16:00Z 右界之后。依旧只用这些作具名日期反例，不扩扫其他日，源级负面结论仍限于所列入口。

**Books 对照。** Ch13「工程约束」已有 RoPE 配置与 checkpoint 绑定、历史 KV 的位置变换和 position ids 必须相容，以及仅改长度配置不够；「从共同频谱到内容条件坐标」已覆盖运行时选表和历史 Key 相位复核。当前材料中的缺字段回退是已有抽象的实现例，不提出新的长期知识差额，不写书。

### 排除／反例样本

| 线索 | 依据与处置 |
| --- | --- |
| [Bridge Diffusion Model v1](https://arxiv.org/abs/2309.00952v1) | [HF 卡](https://huggingface.co/papers/2309.00952)标 Sep 2，但 v1 原字段是 09-02 14:30:56Z 提交；[arXiv 的确切 New 栏](https://web.archive.org/web/20230906231553/https://arxiv.org/list/cs/new)是 09-06，[DataCite](https://api.datacite.org/dois/10.48550/arXiv.2309.00952) `registered=2023-09-06T03:08:54.000Z`（`arxiv.content/findable`）相符。题摘所述兼容 Stable Diffusion 生态的非英语 TTI bridge 与主线相关，按日期排除，非按价值排除；[现行作者仓](https://github.com/360CVGroup/Bridge_Diffusion_Model)展示较晚的 AAAI 2025 项目，未发现本窗单列同版正文。 |
| [ModelScope-Agent v1](https://arxiv.org/abs/2309.00986v1) | [作者 README](https://github.com/modelscope/ms-agent#recent-updates)将 09-02 条目链接到同一个 arXiv 预印本，而非独立正文；同处列代码仓初发为 08-07。原 v1 提交 09-02 16:50:30Z（北京已是 09-03），官方 New 栏与 [DOI 登记](https://api.datacite.org/dois/10.48550/arXiv.2309.00986) `2023-09-06T03:09:42.000Z` 对应 09-06。作者仓日历近邻检查中提交北京日期为 09-01 与 09-03，无本窗提交；不把该提交页当 push 完整档。框架与工具交互是主线，非因用途排除。 |
| [RenAIssance v1](https://arxiv.org/abs/2309.00810) | 原题摘说明文本到图像生成的架构与资源综述，没有在本次题摘显示新的机制或可改判证据；v1 的 `2023-09-02T03:27:20Z` 是提交，官方 New 栏和 [DOI](https://api.datacite.org/dois/10.48550/arXiv.2309.00810) `2023-09-06T03:05:35.000Z` 均支持窗外。 |
| [千帆发布记录](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2023%E5%B9%B49%E6%9C%88)、[LLM 0.9a0](https://pypi.org/pypi/llm/json) | 千帆变更史在 2023-09 段的最早日是 09-03，功能不挪入 09-02；PyPI 的 0.9a0 最早文件 `2023-09-02T17:55:46.222288Z`（北京 09-03 01:55）是窗外工件，仅定点核日期，不追其历史。 |
| [专业期刊的 ChatGPT 领域评论](https://doi.org/10.1159/000533967) | 发布日期显示 2023-09-02；按题名和领域定位属于脑血管疾病场景讨论，不作为通用模型机制或系统结果，不采医疗操作内容。 |

## 日频来源：查询、停止范围与限度

Wayback exact CDX 查下列具名路径，参数 `from=20230901&to=20230903&output=json&filter=statuscode:200`，空只代表这个路径无存档对象。GitHub API 定点日窗返回限流，不作零证；改取具名项目的 `/commits/?since=2023-09-01&until=2023-09-03` HTML，读实际 `committedDate` 偏移并按 BJT 过滤，限制为默认分支响应。分发入口 `/api/models/<仓>/commits/main` 按 UTC 当窗过滤；仅告知返回条目。

| 来源 | 实际入口与结果 |
| --- | --- |
| SRC-OPENAI | [News RSS](https://openai.com/news/rss.xml) 1,459 条，XML 的 `pubDate` 转 BJT 后检查 08-29～09-07；仅有 08-31 15:00 [Teaching with AI](https://openai.com/index/teaching-with-ai) 与 09-06 15:00 [DevDay 公告](https://openai.com/index/announcing-openai-devday)，无 09-02 条目。Research 根 exact CDX 空。 |
| SRC-ANTHROPIC | [官方新闻档](https://www.anthropic.com/news?subjects=alignment)看 08-23 Claude 2 on Bedrock 与 09-07 Claude Pro 之间；Research、News exact CDX 都空。[Research 定点回放查询](https://archive.org/wayback/available?url=www.anthropic.com%2Fresearch&timestamp=20230902140000)按 09-02 14:00Z 只返回窗外 09-04 14:54:05Z 指针，未借它推覆盖本窗。 |
| SRC-GOOGLE-AI | [Google Research 博客](https://research.google/blog/2023/09/)读至 09-06 TSMixer；[DeepMind 出版页 9](https://deepmind.google/research/publications/page/9/)08-31 RoboTAP 与 09-04 科学应用之间无 09-02 刊目。两 Research 主路径 exact CDX 空，Google Research Publications 的近窗具名模型、语言和系统检索未恢复可日切目录。第三方临床研究把 Bard 版本标成 09-02，仅为线索；[更新页](https://bard.google.com/updates)转现代 Gemini、历史 exact CDX 空，未指出同日模型机制，不当作候选。 |
| SRC-META-AI | [作者出版目录第 24 页](https://ai.meta.com/results/?content_types%5B0%5D=publication&page=24)直接取正文；跨本日期，有 08-30 和 09-03，无 09-02。Research exact CDX 空；[CodeLlama 7B](https://huggingface.co/api/models/codellama/CodeLlama-7b-hf/commits/main)、13B、34B 的作者 HF 主分支分别返回 26/17/17 条，本窗无。 |
| SRC-QWEN | [Qwen News](https://github.com/QwenLM/Qwen#news)从 08-21 Int4 到 09-12 finetuning；[Qwen Git HTML](https://github.com/QwenLM/Qwen/commits/?since=2023-09-01&until=2023-09-03)显示北京 09-01 18:05:41、14:45:53，[Qwen-VL](https://github.com/QwenLM/Qwen-VL/commits/?since=2023-09-01&until=2023-09-03)显示北京 09-01 18:49:41、14:51:09、14:50:33，无 09-02；HF `Qwen-7B`、`Qwen-7B-Chat`、`Qwen-VL`、`Qwen-VL-Chat`、`Qwen-7B-Chat-Int4` 主分支返回 30/36/33/50/34 条，无窗内提交。官方博客根 exact CDX 空。 |
| SRC-DEEPSEEK | [现站](https://www.deepseek.com/)仅见现代研究，旧根 exact CDX 空；[DeepSeek-LLM 提交页](https://github.com/deepseek-ai/DeepSeek-LLM/commits/?since=2023-09-01&until=2023-09-03)200、`commitGroups=[]`，非早年研究档。 |
| SRC-MOONSHOT | [Platform Blog](https://platform.kimi.com/blog)现列后年；`kimi.moonshot.cn/` exact CDX 空；[Kimi-K2 提交页](https://github.com/MoonshotAI/Kimi-K2/commits/?since=2023-09-01&until=2023-09-03)200、`commitGroups=[]`，不补早期内容。 |
| SRC-TENCENT-HUNYUAN | 用户暂停，不发送请求。 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)及[官方发布说明](https://docs.z.ai/release-notes/new-released)非当期目录，Research exact CDX 空；ChatGLM2-6B、ChatGLM-6B Git HTML 提交组空，作者 HF `chatglm2-6b`、`chatglm2-6b-32k`、`chatglm-6b` 分别返回 50/9/50 条、窗内空。第三方 `deep_training` 不是该机构 release。 |
| SRC-BYTEDANCE-SEED | [Public Papers](https://seed.bytedance.com/en/public_papers)现行列表、该路径 exact CDX 空；[Seed-OSS 提交页](https://github.com/ByteDance-Seed/Seed-OSS/commits/?since=2023-09-01&until=2023-09-03)实际 200、`commitGroups=[]`。不据此排除更早团队名称下的作品。 |
| SRC-BAIDU-ERNIE | [当期功能档](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2023%E5%B9%B49%E6%9C%88)最早 09-03 后进入 08 月段，09-02 无；[PaddlePaddle/ERNIE 提交页](https://github.com/PaddlePaddle/ERNIE/commits/?since=2023-09-01&until=2023-09-03)200、`commitGroups=[]`；[文心 Blog](https://ernie.baidu.com/blog/zh/)现页迁移，exact CDX 空，`yiyan.baidu.com/` 只回 09-01 01:34:01Z、06:22:03Z、10:21:44Z 的窗外索引，不作为本窗研究证据。 |
| SRC-XIAOMI-MIMO | [MiMo](https://mimo.xiaomi.com/)和[小米 Q1 2025 披露](https://ir.mi.com/static-files/ad8fe815-6b9f-4ee5-bd3c-5a83c1c76f9a#page=3)核对 MiMo 于 2025-04 推出，对 2023 本窗列不适用。 |
| SRC-MINIMAX | [英文 Blog](https://www.minimax.io/blog)、[中文 Blog](https://www.minimaxi.com/blog)、[Agent Blog](https://agent.minimax.io/docs/techblog)为后年内容；前两个旧 exact 路径均空。[MiniMax-01 提交页](https://github.com/MiniMax-AI/MiniMax-01/commits/?since=2023-09-01&until=2023-09-03)200，`commitGroups=[]`，不是 2023 的全站发布记录。 |

复核停点：主会话独立重取小时包，核对两个公开推送、兼容性补丁、安装包时间、Ch13 和代表性日期／来源边界；结论见日报 §6。外部史料缺件继续按 §5 隔离，不声称没有其他发布。
