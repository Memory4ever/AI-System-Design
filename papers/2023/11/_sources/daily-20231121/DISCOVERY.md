# 2023-11-21｜来源发现与首批准入

- 来源窗：北京时间 2023-11-20，UTC [2023-11-19T16:00:00Z, 2023-11-20T16:00:00Z)。检查于 2026-12-11 11:22 +08:00 开始；无既有正文。主题入口是模型、训练、推理/缓存/算子/编译、生成多模态/具身、Agent/检索和评价/防御；按清单 CL/LG/DC/AI/CV/RO/AR/PL/OS/PF/IR/MA 收窄，不把宽榜当逐项待办。
- [Exact CDX](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&matchType=exact&from=20231120&to=20231120&output=json&filter=statuscode%3A200)有 53 个 UTC 日索引，其中 36 个早于 16:00Z；不以索引数计覆盖。实取 [01:26:06Z](https://web.archive.org/web/20231120012606id_/https://arxiv.org/list/cs/new)闭合 1,308,096 字节，仍为 11-17 旧榜 409/41/187；[05:08:20Z](https://web.archive.org/web/20231120050820id_/https://arxiv.org/list/cs/new)已见 Mon, 20 Nov 23 页头与 New 1–192，但正文传输中断；[15:20:49Z](https://web.archive.org/web/20231120152049id_/https://arxiv.org/list/cs/new)闭合 856,404 字节、SHA-256 `fd0ea7acfdafb7c099ebee2cb906f57d4db0152a3ed65c9a35f9f9b482723317`，三个栏头均 Mon, 20 Nov 23；1–236 New、237–274 Cross、275–429 Replace，止于 429/单页。按[同期名义时钟](https://raw.githubusercontent.com/arXiv/arxiv-docs/f5ae15ba6afd7151d45e950355595a2fc0875458/source/help/availability.md)，美东周日 20:00 → BJT 11-20 09:00；01:26Z 所见旧榜是实际回放边界，不倒推出单篇实际秒级时刻。另两档 04:02:44Z 与 15:52:38Z 仅前 148 条，不称副本完整。

## 首批拟准入：原榜完整题摘

| 原榜及精确身份 | 原约束 → 具体增量 → 应重验的选择 |
| --- | --- |
| New 10 [Automatic Engineering of Long Prompts](https://arxiv.org/abs/2311.10117v1) | 长提示搜索空间大；以 beam 局部贪心与历史辅助变异对照遗传搜索；比较预算分配，而非把 8 个 BBH 任务泛化到任意 prompt。 |
| New 14 [MetaDreamer](https://arxiv.org/abs/2311.10123v1) | 2D 先验的多视角一致性与纹理可能互相妨碍；先几何再细化几何/纹理，用两种先验；核质量与每对象优化时间的适用条件。 |
| New 16 [I&S-ViT](https://arxiv.org/abs/2311.10126v1) | ViT 的 Softmax 与 LayerNorm 激活分布对同一低比特标尺敏感；分别改标尺与阶段化的粒度优化；对同位宽质量比较，并检查误差改善是否依赖运行时支持。 |
| New 23 [Improving Unimodal Inference with Multimodal Transformers](https://arxiv.org/abs/2311.10170v1) | 部署不一定有训练时的多模态输入；联合训练各单模态支路和多模态分支，部署仍可用单支路；核固定推理输入下增益来源。 |
| New 46 [Think Twice / SimToM](https://arxiv.org/abs/2311.10227v1) | 推理上下文可能包含角色从未获知的信息；先分出角色可见事实再回答；重验信息权限与推理答对是不同成功条件。 |
| New 100 [FIKIT](https://arxiv.org/abs/2311.10359v1) | 作业级共享不能控制同 GPU 上的 priority interference；识别高优先作业 kernel 之间可填的间隔，允许低优先 kernel 在可承受窗口执行；按同机压力核 JCT/低优成本而非当 SLO 保证。 |
| New 104 [Exploring the Relationship between In-Context Learning and Instruction Tuning](https://arxiv.org/abs/2311.10367v1) | 参数不更新不等表征不变；用映射和干预研究 ICL 与指令微调的隐表征收敛；不能把有限 LLaMA2 对照称函数/权重等价。 |
| New 235 [SelfEval](https://arxiv.org/abs/2311.10708v1) | 外部 CLIP 对文本绑定等细类偏差可能失配；用生成模型的条件图像打分反转到判别任务，再与人评核对；应分别评内部理解与真实采样质量。 |

## 代表排除及恢复任务

- New 52 `2311.10242` 完整题摘为 GAN/GPT/扩散/AE 的一般综述，未给校准或纠正现有设计的比较；New 170 `2311.10537` 现为临床任务多角色提示组合，未见控制变量证明一般多 Agent 协议增量（不以“临床”一词机械排除）。New 171 `2311.10538` 与 Replace 278 `2201.05613` 先留编号和风险/范围标记，限制为非操作性防御或排除，未记录可能促成攻击的材料。
- Emu Video #236 [arXiv v1](https://arxiv.org/abs/2311.10709v1)确在 11-20 原榜；同一官方 [Meta 公告](https://ai.meta.com/blog/emu-text-to-video-generation-image-editing-research/)和[官方账户时钟](https://x.com/AIatMeta/status/1725182736904712520)在更早北京时间 11-17 公开同方法。需只点验对应首发论文链接与 v1 的核心命题，无实质差额则不把之后 arXiv 收录重列。PixelDance `2311.10982` 不在该闭合 cs 榜，登记上界另跨入 11-21；只定点补相邻日期的该身份，不把缺席扩作所有首发渠道不存在。
- 智谱重点线索：11-20 BJT [3bd8f6e](https://github.com/zai-org/ChatGLM3/commit/3bd8f6e2b62a8be801b9dc4e54e54c5810f13a0a)不是首次添加新的技术文档正文：同一 Feishu wiki 此前已在 README 头部，diff 只是移位并添查询参数。文档若有同期正文修订需恢复具体公开版本，不能倒填后来的 2024 技术报告；CogVLM 同日当前默认分支下多笔「update chat & vqa model reformat inference code」需合并为一个候选事件后核模型接口是否实际变化。
- 下一步：独立首批校准、继续当日机构入口（以上尚非覆盖闭合）与其余候选题摘，定点核 New 64/109/116/147/185/200/212/224/234 及 Replace 315/338/354/376/399/403/406/421/425/426 等具体原件和旧版差额。没有明确命题映射 Ch39/45 前不申请写入或按章名收材料；必要时先查现有论述。作者未签 §6。

## 机构补查与兼容性审阅停点

- OpenAI [10:21:09Z Resource Research payload](https://web.archive.org/web/20231120102109id_/https://openai.com/research/_payload.js)实际 HTTP 200、gzip 解码 202,353 字节、SHA-256 `a480a72a22c9edcedfbb9523f89cd252dff0c0869edecdb2c813ef898db60e18`；静态抽取 `publicationDate` 20 项，最新 2023-10-03，无落窗。另两同日回放 10:20:55Z、15:56:52Z 为 429；只采成功回放的目录切片。Anthropic、Google Pubs、DeepMind Research、Meta FAIR、Moonshot、智谱、Seed Research、ERNIE、MiniMax 已请求 11-20 指定路由 exact CDX，成功载荷为空数组而非技术内容零命中。Seed 2023 US HTTP 200 29,248 字节，再核 11/声明 12、没有后页；同一目录未把 PixelDance 的 11-18 标签直接归成 11-20。当前五个 GitHub 默认支精确窗 API 均 403；下方改用实际可读 git 原件，不沿用相邻日期结果。
- **CogVLM：HF 接入公告与模板兼容性变化，同一家族，不算模型首次发布。** [#111 合并](https://github.com/THUDM/CogVLM/commit/b80161407524235dc8226a68d3a8a75a237e6fa3)（11-20 14:51:12 BJT）新增 Transformers 入口，给 chat、grounding 与 base 多配件；[HF chat 历史](https://huggingface.co/api/models/THUDM/cogvlm-chat-hf/commits/main)同日只加 README，[11-17 精确模型树](https://huggingface.co/api/models/THUDM/cogvlm-chat-hf/tree/4c1034a5570cf30211f5da9f69aaa96fc188e90b)已有 `modeling_cogvlm.py`、config 和八个权重分片，并不据 Git 时间断言更早首个公共部署。当天 [a6ea8a9](https://github.com/THUDM/CogVLM/commit/a6ea8a9d808088e41ed80883fea6fcba784e7943)的 SAT 调用侧实改 tokenizer `signal_type` 和对话历史序列化：加 vqa，旧 chat 指令结构换为问题/回答角色前缀，输出分隔不同。不是单 README 文字；推理必须绑定 checkpoint、模板、图像输入和结果解析，旧缓存不能因模型名相同复用。后续 HF chat-v1.1 是次日的变更，不把其权重带入本窗。拟 `2+2+1=5`，按接口兼容深入，待独立核 #111 / a6ea8 及与 HF 树的边界；未运行不同 checkpoint 或评价。Ch45 [先固定状态身份](../../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#先固定状态身份再扩大复用范围)已有 token 前缀、model revision、adapter、位置与执行身份条件，且下文已有多模态复用与跨块重算；本轮未见 CogVLM 新的 KV 管理实现，不拟向 Ch45 写入。
- **ChatGLM3 #377：具名兼容路径，待校准。** [准确合并](https://github.com/zai-org/ChatGLM3/commit/35f21dda9f567abdacf3389259c97dd53c996ab1)（11-20 15:42:49 BJT）相对第一父提交改多个 demo 与 API，默认 CUDA 不可用会选 CPU，让若干非 CUDA 入口先转 FP32 再迁移；部分 CLI 可指定 CUDA 编号。其 API demo 的 `.float()` 与旁边备注的 Float16 不符，以代码为准；旧 helper 仍有 CUDA 假设，不能升级成实测 CPU/MPS/XPU 兼容矩阵，也不增加权重或调度机制。待核差异到底是具名工具的兼容性契约还是仅示例范围；不为 Ch39/45 造写入理由。

## 正文与定点复核

- 已生成 [进行中正文](../../21/README.md) 并通过 V3。六个项目默认分支 API 重新取 `since=2023-11-19T16:00:00Z&until=2023-11-20T15:59:59Z&per_page=100`：Qwen、Qwen-VL、DeepSeek-Coder、CogVLM、ChatGLM3、ERNIE 均 HTTP 403（明确 API rate limit），只保留已取的本窗 Git/模型工件证据。
- #236 [确版 arXiv v1](https://arxiv.org/pdf/2311.10709v1)实取 29 页，SHA-256 `5042bcca7e4239435d9328493c8ea7d49b55a5b7567a6ff91b9c820ddad0d692`；[作者官网更早可见原稿](https://web.archive.org/web/20231116194946id_/https://emu-video.metademolab.com/assets/emu_video.pdf)也是 29 页，SHA-256 `8f78483c953beaf31443c7e26ff369431e49dc34affffc52415f052451519e22`。取出整稿文字，归一题头、引用号及自动断行，实验结构和首帧条件相同；具名新引文为 MCVD，并非新增主方法或试验。这不称 PDF 二进制或每个图像元素相同；author exclusion 待非作者核。
- Orca 2 [微软官文](https://www.microsoft.com/en-us/research/blog/orca-2-teaching-small-language-models-how-to-reason/)的 `article:published_time`／`datePublished` 均 `2023-11-21T02:04:33+00:00`，可见标签 Nov 20 对应当地 18:04:33−08:00；BJT 11-21 10:04:33 已窗外。[HF 7B](https://huggingface.co/api/models/microsoft/Orca-2-7b/commits/main)／[13B](https://huggingface.co/api/models/microsoft/Orca-2-13b/commits/main)两仓初始提交皆 `2023-11-21T01:49:01Z`，不以提交时刻冒充精确发布。[DataCite](https://api.datacite.org/dois/10.48550/arxiv.2311.11045)同家族 `arxiv.content`／`findable` 的登记上界 `03:11:21Z`，本窗原榜没有该 ID。PixelDance [DataCite](https://api.datacite.org/dois/10.48550/arxiv.2311.10982)同登记者/状态上界 `2023-11-21T03:09:54Z`；本窗原榜无该 ID，但这不排除更早官方稿。两个线索不据美国日级标签移动。

## 材料版本差额

- 已点验十对版本：Replace #315 `2303.17491v2→v3` 与 #376 `2310.11248v1→v2` 实质内容已写正文。RCI v3 App. Table 17 是无外部反馈的新边界，不拼合 Table 1；CrossCodeEval v1 的仓库数存在正文/表冲突，Table 1 的 471/239/193/99 与所列示例数两版一致，旧方法早有同样的 The Stack exact-file 过滤，v2 另有 OpenAI ada。须分别复核越界推断和分母，没有 Books 写后任务。
- 高信号排除：#338 [CLIP OOD v1](https://arxiv.org/pdf/2306.06048v1)/[v2](https://arxiv.org/pdf/2306.06048v2) 主要增引用及格式，ImageNet-O、OpenImage-O 与 App. B.3 早见 v1，不算新增 OOD 人口；#354 VisIT `2308.06595v2→v3` 28 页正文抽取的变化是作者名拼写与版头，未见评价变动；#399 [Circuit Probing v1](https://arxiv.org/pdf/2311.04354v1)/[v2](https://arxiv.org/pdf/2311.04354v2) 标题和摘要将宽泛的 causal 改为 intermediate，但相同 §3 的 GK/语言对照、随机消融和适用限制未变；只在来源记录保留这一过强措辞的修正，不重计机制。#403 Benchmark Contamination `2311.06233v1→v2` 的摘录差异在引文和附录版式，主评估未变；#406 ICV `2311.06668v1→v2` 主要修正相关工作比较，删除对竞品额外训练的概括，转为模板假设差异，未改主方法或公布可配平的新对照；#421 CDMPP `2311.09690v1→v2` 的 Alg. 1 在两版均有，Fig. 10 与计算对照的排布不支持重新计入 v1 结果；#425 PsyBench `2311.09861v1→v2` 只见页眉标志，#426 监测 `2311.09930v1→v2` 的改动为页眉和既有结论段的移动。以上文字比对不宣称图片或 PDF 字节相同。
- #377 [exact `basic_demo/web_demo2.py`](https://github.com/zai-org/ChatGLM3/blob/35f21dda9f567abdacf3389259c97dd53c996ab1/basic_demo/web_demo2.py#L43-L50) 的清除分支已用 `is_available` 守护。有此局部条件不证整个兼容面；仍待独立定性这两个兼容事件。

## 新材料证据切片与下一步

- 已入 §3/4 的 exact v1 族：New #6 VideoCon、#13 Video-LLaVA、#28 TAPA-CS、#39 Stella Nera、#64 BERT energy、#67 Continual DST、#76 FedFish、#116 Bias A-head、#147 Loop Invariant、#200 TabPFN、#212 Attention substitution、#224 DROC、#234 alternating unimodal。总计 13 首版、2 重要修订。拟独立核查时优先分清 #6 合成/人写/困难人写字幕分母，#13 Table 5 混合数据不是仅投影变化，#28 300 MHz 不等吞吐、#39 为布局后仿真，#64 CodeCarbon 修正系数和两个生命周期账，#147 保持候选与形式验证权限分开。未为这些材料改 Books。
- 具名排除：#2 对比同时换了单价值 zero-shot 与多价值 few-shot，未验证其提出的完整并行机制；#7 LLM 为未见关系编码提供嵌入并供旧式图预测，本文只验该任务，不改变主线生成/检索条件；#40 主动推断类比非 Agent 反馈执行验证；#106 代码模型综述未在完整题摘提出可配平的跨模型因果比较；#112 领域音乐应用无特有检索机制；#124 的 User-Agent 是 HTTP 浏览器头，与本项目模型 Agent 无关；#127 主分析是 fMRI 相关解释，不作语言模型计算的可迁移干预或脑机制认定；#222 代表性结果是仿真科学参数估计，暂缓不作多模态模型普遍边界；Cross #258 为一般工业调度的数值模拟，不是 GPU 或模型 runtime。
- 智谱文档定点：当窗 [b40c5d7](https://github.com/zai-org/ChatGLM3/commit/b40c5d7) 已将同一 Feishu wiki 加到 README 顶部，其后 `3bd8f6e` 把展示位置和参数改写，[f223c68](https://github.com/zai-org/ChatGLM3/commit/f223c68) 只把错误的图像 Markdown 改为文本链接。较早的 README 入口并非正文制品；只在获得可定日同版 wiki 正文且有新技术变化时重开，不将上线日期移入本窗。CogVLM [32b5995](https://github.com/THUDM/CogVLM/commit/32b59952b93329c168318b4fd6598884e41e2ad9) BJT 23:04:27 的同名后续只改 README 四行，不是第二次 tokenizer 实现；实质差异仍定位 `a6ea8a9`。
- 首批八项的确版复核位置：#10 v1 Tables 2–3 同为 50 次训练评估预算但不等 token；#14 §§4–5/Table 3 只在指定 A100 与按对象优化口径核；#16 §§3–4/Tables 1–3 确认 W/A 位宽并区分 ImageNet 与 COCO；#23 §§2–3/Table 1 对部署所见单模态分别评价；#46 v1 Tables 1–2 对角色可见重述与后续回答，新增一次调用不是同成本；#100 读 Fig. 8 等测量的硬件、同机干扰/优先级口径；#104 核表示映射和行为比较，区分同模型干预与参数等价；#235 v1 §3 与 Table 1 核图/文本两个方向，区分判别分数和采样质量。非作者校准仍未落盘，正式证据池不以这些定位冒充已校准。

- REST 403 的精确替代：官方 GitHub 提交页 `commits/?since=2023-11-19T16%3A00%3A00Z&until=2023-11-20T15%3A59%3A59Z` 六站实返 HTTP 200；读取 `react-app.embeddedData` 的 `commitsRoute`，日期回显、无 timeout，`hasNextPage=false`。Qwen `main`、Qwen-VL `master`、DeepSeek-Coder `main`、ERNIE 当前 `release/v1.5` 各 `commitGroups` 空（HTML SHA-256 首 12 位顺序 `8332a68ff6fb` / `1ff1321aac00` / `9fbd616e7f9b` / `1385f33f544a`）。[ChatGLM3 当前 main](https://github.com/zai-org/ChatGLM3/commits/?since=2023-11-19T16%3A00%3A00Z&until=2023-11-20T15%3A59%3A59Z) 实返九条（`c786232fad0c`），包含两条 BJT 11-19 上午，按 `committedDate` 剔除后七条；不假定页面严格按 UTC 秒切。[CogVLM 当前 main](https://github.com/zai-org/CogVLM/commits?since=2023-11-19T16%3A00%3A00Z&until=2023-11-20T15%3A59%3A59Z) 六条皆落窗（`b7d6daaf227e`）。仅为指定当前分支可枚举祖先，不覆盖旧分支、未合并事件、机构公开切片或上线。
- Git 路径补核：ChatGLM3 `42cb23e` 相对第一父显示大范围代码变更，但第二父 `13bfdec` 是窗外 remote main；相对第二父仅 README 两文件差额，不能把已并代码再计。`#377` 合并与 `c6449859`/`0b18f4b9` 源提交一族。CogVLM `30ea887` 归并了 SAT 支路与已有 #111 同窗主支，`#83` 对 `web_demo.py` 仅改单词标签拼写；不列新机制。保留场外目录、官网准确公开时钟及 #377/#111 的独立证据检查。
- 高信号排除：#109 [Near-Memory SpMV v1](https://arxiv.org/pdf/2311.10378v1) §IV/Figs. 3–6 的不规则合并确有加速设计，但比较是 Ara 等工程栈的通用 SpMV 数据流，没有模型稀疏语义、decode 路径或可配平的模型工作负载，不映射到本项目 KV 或稀疏推理章。#185 [LUNA-CIM v1](https://arxiv.org/pdf/2311.10581v1) Tables II–III、§§IV–V 以 65 nm 电路/阵列仿真分析多精度乘法分解，未取得完整网络质量与服务数据通路对照，不由 SRAM 面积结果推出新的训练/推理系统机制。
- 安全改判：旧 #171 风险留位中，作者仅纳入 [v1](https://arxiv.org/abs/2311.10538v1) §§3–6 的动作前拦截与人工事后复核分责；受控阳性不证明现场没有未观察错误。未提取任何对抗行为、目标、复现或运行流程。#278 只作非操作性排除。正文现在 16 项（14 首版、2 重要修订），待复核。

### 首批准入独立复核入口

只校准下列仍未计入正文的 10 项，同时复核有安全或日期差异的代表排除（#171/#236/#278、Orca 2、PixelDance）；不等所有可能的机构历史档。

| 项 | 定点复核 |
| --- | --- |
| #10 长提示优化 | v1 Tables 2–3 同一训练评分次数（50）与 3 次试验，不等相同输入/输出 token；判断 beam 局部改动与历史变异是否形成不同预算策略。 |
| #14 MetaDreamer | v1 §§4–5/Table 3 的 A100 单对象优化与几何、纹理条件，不等可复用文本到 3D 单次推理成本；保两阶段的消融边界。 |
| #16 I&S-ViT | v1 §§3–4、Tables 1–3 同位宽评价区分 softmax 映射与 LN 粒度；硬件友好措辞不替代真实吞吐。 |
| #23 单模态部署 | v1 §§2–3/Table 1 推理仍读同一个模态，对照联合训练和同模态模型；训练可获取多模态、在线不保证任意模态缺失可忍受。 |
| #46 SimToM | v1 Tables 1–2 分两次调用：可见事实重述和回答；BigTOM/ToMI 各自按真假信念分人口，不能把整体提升归给真实社会状态理解。 |
| #100 FIKIT | v1 §§3–4 区分测量阶段与启用阶段，比较高优先作业关键路径和低优先作业的 JCT；已运行 kernel 并未变成可随意抢占。与 Ch56 既有优先级/阻塞原理具体比较后再定 Books，不拟写 Ch39/45。 |
| #104 ICL vs IT | v1 §§2–4/Figs. 3–8 多数分析的是最后输入 token 的特定层表征；相似性和锚点变化都不能认定函数、层或训练路径等价。 |
| #235 SelfEval | v1 §3/Table 1 把扩散模型对真实图文配对的相对分数用于检索/匹配，区分选图和选文；正确配对不保真实采样、高质图像或评分已校准。 |
| CogVLM / ChatGLM3 | §4 与本文件 Git 补核给出 exact 父链。前者按接入与模板兼容一族、非模型首发；后者只核具名 demo 的设备/dtype 差额。Ch45 已覆盖 token 前缀、模型身份和多模态复用边界，不拟写。 |

### 作者稿冻结

- [独立校准](CALIBRATION.md) 的八项与两个兼容族已写入 [正文 §3–5](../../21/README.md#3-候选与判断)，不再有未定的首批去留。26 家族 = 22 首版 + 2 重要修订 + 2 兼容事件。FIKIT `3+2+2=7`，唯一 owner `PLATFORM-GPU-SCHEDULER` 已有覆盖；CogVLM 兼容族 `2+2+1=5`，Ch45 已有覆盖；ChatGLM3 #377 同分、仅报告，保留自动 MPS 被移出默认分支及 LangChain 只改路径的反证。没有 Books 写入或写后事项。
- 终核可并行复用首批准入、同期原榜及 #236 的日期去重。需独立点验全部正文处置、高信号排除，以及先前按风险留位的 #171 是否仅保非操作性防御判断，并核外部保留项不作为入选或无遗漏证据。作者不签 §6；正式完成由主对话与非作者协调，不因 V3 通过提前完成。
