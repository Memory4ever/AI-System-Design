# 2023-09-02 Daily：2023-09-01 来源窗

独立执行起点：2026-12-12T11:23:08+08:00。只处理北京时间 2023-09-01，UTC `[2023-08-31T16:00:00Z, 2023-09-01T16:00:00Z)`，不继承其他日报的筛选或复核结论。不访问暂停的混元，不用 Catchup，不写共享书稿。

## 同期 arXiv 公告

- 实取用户给出的 [CS new 原样回放](https://web.archive.org/web/20230901120742id_/https://arxiv.org/list/cs/new)；失败重试后解析完整 HTML，1,019,292 bytes，SHA-256 `bafb25e4d74b0f2220540260bb7c4104c29b3c024e96a432225d83bd36b00031`。快照 09-01 12:07:42Z（北京 20:07:42）；New、Cross-lists、Replacements 三栏都标 Fri, 1 Sep 23，分别解析 268 / 51 / 197 行（516 行，宽榜原始数，不等于项目候选或全 arXiv 日统计）。[当期官方日程](https://raw.githubusercontent.com/arXiv/arxiv-docs/5f9f48f0258fb8d961674381e3e532062b1c6ea4/source/help/availability.md)的美东周四 20:00 EDT 对应北京周五 08:00；快照不是精确公告时钟。
- [DataCite 同窗 2308 登记](https://api.datacite.org/dois?query=doi%3A10.48550%2Farxiv.2308.%2A+AND+registered%3A%5B2023-08-31T16%3A00%3A00Z+TO+2023-09-01T16%3A00%3A00Z%5D&page%5Bsize%5D=1) 725 条，首条 `2308.16209` 于 01:16:39Z 登记；同条件 2309 为 0。前窗 2308 同谓词 707。这里是全学科 v1 登记旁证，不代替公告、不用于 Replace 归属。
- 从完整榜抽题名、栏目、ID、分类作发现。对 cs.CL/LG/DC/AI 与 CV/RO、AR/PL、OS/PF、IR/MA 按语言模型、训练/压缩、GPU/推理/并行、平台调度、多模态/世界模型/VLA、Agent/检索等组查找；主题词包括 attention、prefill、GPU、quantiz、inference、foundation、instruction、diffusion、video、robot、retriev 等。按 ID 合并跨类发现，范围外题名不形成逐篇任务。当前完成三栏提取与初次主题命中；精确 v1／重要替换别名及贡献尚未全部核完，见末尾停点。

## 首批准入样本（待独立校准）

以下保留作者首次送校时的理由；主协调者随后校准：SARATHI 8 分通过，Qwen-VL 仅工件兼容修订通过，TouchStone 旧协议/榜单不得按首次。后到原件与处理见下，旧拟评分不继承。

| 材料 | 落窗与最小贡献 |
| --- | --- |
| [SARATHI v1，2308.16369](https://arxiv.org/abs/2308.16369v1) | 在当天 New 栏，v1 提交为 08-31 00:03:02Z，不采用提交日。长 prefill 和逐 token decode 资源用量不均匀；题摘的设计是等长切 prefill、每批放一个 chunk 再填 decode，使两类工作混合而非让长 prompt 独占，另提出对 pipeline microbatch 负载差异的影响。拟 `INFER-CONTINUOUS-BATCHING`；`2 + 3 + 3 = 8`。9 月日版只核 v1，不将后来的 Sarathi-Serve、模拟与实测或 decode-only 与端到端倍率混为同一证据。 |
| [TouchStone v1，2308.16890](https://arxiv.org/abs/2308.16890v1) 与 [评测作者仓](https://github.com/OFA-Sys/TouchStone) | 当天 New 栏和 [Qwen-VL 09-01 公告](https://github.com/QwenLM/Qwen-VL#news)可定位同一评测事件，不把模型早期提及、同日论文和评测仓计三项。实际取得完整 v1 摘要：细粒度图像注释转文字后交纯文本 LLM 评判开放回答，覆盖 5 类能力、27 个子任务；作者声称与偏好相符，未核对照的分母及限制。文本代理看不到未转录的视觉证据。拟 `PLATFORM-EVALUATION-SYSTEM`，`2 + 2 + 2 = 6`。此前确版请求失败已由直取标题/摘要恢复；较早的同协议公开、评测对照及数据身份是普通待核，不是外部缺件。 |
| [Qwen-VL 分发工件修订](https://huggingface.co/Qwen/Qwen-VL-Chat-Int4/commit/3e5e249dcd6d3bda33d6400d6a51f4e81a3da0e3) | 在同一已公开模型家族内处理重要修订一次：Int4 的模型加载映射指向包含相对导入 `.visual` 的文件，但窗前快照只列权重和入口、没有 `visual.py`；窗内明确补上它及随后字体。Base/Chat 同日把字体回退从可视化实例路径移到模块级，会改变离线导入与资源边界。同日报研问题是精确制品何时闭合到实际运行入口；不是模型、词表或量化算法新首发。拟 `PLATFORM-MODEL-REGISTRY`，重要修订深入，不重计家族评分；前序家族记录待定点核。 |

### Qwen-VL 日期、前后版本和反例

- [作者变更史](https://github.com/QwenLM/Qwen-VL#news)列 Base/Chat 08-22 发布、Int4 08-31 发布、TouchStone 09-01。模型论文 [2308.12966](https://arxiv.org/abs/2308.12966) v1 08-24 提交，下一 v2 为 09-14，不作 09-01 论文新稿。此处 08-22/08-31 归属的是作者记载的模型发布事件，不以仓创建或技术报告提交替代工件可运行性。
- [Int4 分发提交 API](https://huggingface.co/api/models/Qwen/Qwen-VL-Chat-Int4/commits/main)：`9585e2a7` 08-31 15:09:08Z（北京 08-31 23:09），五片权重及 index 的文件名已在[确版树](https://huggingface.co/api/models/Qwen/Qwen-VL-Chat-Int4/revision/9585e2a7bb123967a0a773cbed0cf803e6713532)，不在这里核完整权重字节。该版 `visual.py` resolve HTTP 404；其[模型源码](https://huggingface.co/Qwen/Qwen-VL-Chat-Int4/resolve/9585e2a7bb123967a0a773cbed0cf803e6713532/modeling_qwen.py)第 47 行实际有 `from .visual import VisionTransformer`，`config.json` 映射到自定义模型。首个[后版树](https://huggingface.co/api/models/Qwen/Qwen-VL-Chat-Int4/revision/3e5e249dcd6d3bda33d6400d6a51f4e81a3da0e3)的 `visual.py` 原件返回，记录为 08-31 17:27:04Z（北京 09-01 01:27:04）；[后一树](https://huggingface.co/api/models/Qwen/Qwen-VL-Chat-Int4/revision/e7cc2ab7babe6c90653baf762caa1a63c1f90b2b)于 17:28:57Z 加字体。只支持快照内依赖闭合变化，不保证全部权重/依赖可用或加载成功。
- Base [`db0c725e`](https://huggingface.co/Qwen/Qwen-VL/commit/db0c725e4e808218c69cc194f660cb5b6da7f04c) 09-01 03:50:08Z、Chat [`96a960aa`](https://huggingface.co/Qwen/Qwen-VL-Chat/commit/96a960aacb911cd09def34dc679bdb81f60e6110) 03:49:02Z；分别和紧邻 `e0175b57`、`313f3a08` 的实际 `tokenization_qwen.py` 做差分，都是新增模块级字体解析/回退，替换 `Visualizer` 内的路径取值。未改该差分的切词正则、词表或图像 token 协议。无现成字体时增加导入期网络及写目录条件，非模型加载或结果实测。
- 代表性排除：作者 repo 的 [`9a2ffaf` diff](https://github.com/QwenLM/Qwen-VL/commit/9a2ffaf5730e7d01399f49d4f1dd61b5a2d8b6bc.patch)仅移除 Quantization 表标点；`7e21b36` 只触及三份 README 头部链接，不拿提交时间当模型发布。New 的 [2308.16259](https://arxiv.org/abs/2308.16259)按标题明确为材料属性预测，属于暂缓科学应用。[2308.16361v1](https://arxiv.org/abs/2308.16361v1)完整题摘是以已有模型和提示方法做数据挖掘预处理并报告任务成本，未披露可改判本项目训练数据基础设施的机制；这是范围/贡献排除，不是日期排除。
- 语言模型主仓的 [`e7a059d` diff](https://github.com/QwenLM/Qwen/commit/e7a059d1f87566d2097e10b5748cb77780cba735.patch)确实变更 `transformers` 固定版本 4.31.0 → 4.32.0，非新模型；目前原变更未写受影响 API/错误，旧新兼容范围与公开 push 时钟待定点核，不仅凭 Git 时间或升级版本号列入候选。五个作者 HF 发行分支本窗实际只命中 Base/Chat tokenizer；Int4 的两个依赖件另按其独立分发分支记录。

## 校准后确版回对

### SARATHI v1 证据与 Ch46 差额

- 实读 [exact v1 §§3.1–3.3、4.2–4.5、5.1–5.4、6](https://arxiv.org/html/2308.16369v1)，含表 2–4 与相关图说明。表 2 以不同构造的纯批/混合批拆线性与 Attention 时间，不把差分当作独立 decode 完整耗时；§5.1.1 同一 prefill 宽度差分才是图 8 的边际口径。实测是 nanoGPT 上作者实现、xformers Attention、按最大序列长预分配 KV 的 LLaMA 配置；Orca 情形也是作者同实现中的 best/worst-case 调度，不是实跑其已发布二进制。实测每批同输入/输出长度（跨实验改变长度/P:D），不是实际到达负载，部署精度/量化、真实并发 arrivals、尾 SLO 与重复误差未在所查精确 v1 实验位披露。
- 图 12/§5.3：64 张 80GB A100 分在 8 台 InfiniBand 节点；同布局 TP8×PP8 的 Orca-style vs SARATHI 才是 1.91 倍总完成时间对照。纯 TP8 副本的可容纳 batch 11，不等 TP+PP 27；不同布局的 1.48 倍不能都归给调度。8 卡单节点实测只作模拟误差校验。§5.4 的反侧是 A6000/LLaMA-13B 下，chunk=64 的纯 prefill 约 3 倍 Attention 时间、约 5 倍总 prefill 时间；256/512 总 prefill 损失约限制在 20%/10%，非可泛化默认参数。支持处理混合批的权重摊销，并不支持总线流量实测、零干扰、通用吞吐及成本承诺。
- 实比 [Ch46](../../../../../books/part-05-inference-system/46-continuous-batching.md#一个-iteration-小例子) 的 A/B/C 轨迹、权重摊销及 KV token 账，另读 Ch43 的等长 chunk 反侧与 Ch56 的 SLO 分工。Ch46 轨迹已有“能混”，未具体说明固定一块锚定时 Linear/Attention 分责与 P:D 失配何时回退。建议一个小段：同模型兼容行可在线性层统一过权重，Attention 仍按各请求位置和历史读取；同长、满槽、零排队近似下 `P/C ≈ D/(B-1)`，偏离时纯批或复测 chunk，不应用作普遍排队政策。先交独立证据/写前判断，不写书。

### TouchStone 差额而非首次

- 实取 [Qwen-VL exact v1](https://arxiv.org/pdf/2308.12966v1#page=8) §4.4、表 8–9；[TouchStone exact v1 PDF](https://arxiv.org/pdf/2308.16890v1#page=7) 17 页、13,049,489 bytes，并取 [exact v1 源包](https://arxiv.org/src/2308.16890v1) 的 `template.tex` 回对。前者明确已用 GPT-4 作开放式英中评测；后者图 5 英文七项总分复现 488.5、531.7、552.4、590.1、602.7、605.4、645.2，沿用旧榜。§3 图 3 详细化人工图像注释、GPT4-HA 参考回答、文本裁判双顺序平均；不把补写协议视为首次。§4.1 图 4 的人评对照在窗前确版 §4.4/两表未见，因此仅供新增验证准入判断。
- 对照用 InstructBLIP、LLaVA 和 Qwen-VL 各跑同一组 200 题，600 个问题/回答单元；三位评人给 1,800 票，多数作参考，意见分歧增第四位。模型对人 72.2% 和报告的人评自己一致 78.4%，不同难度/模型不同，未披露逐小类计数、置信区间或可复核的逐票及第四票分母，不把多数票当视觉真值。未看到同条件 raw-image judge vs text proxy 的消融；文本所漏细节、双顺序评审成本、人工注释/校准成本和同模型类别的参考生成/评分依赖都保留。§4.3 表 2 是 GPT-4 读人工描述后给的 H-score，未增加独立幻觉真值。Ch66 的参考使用/顺序与独立标签、信息通道已有覆盖，本轮只提待复核的历史对照，不写共享章节。

### Qwen-VL 确版路径与 tag

- [GitHub 官方用法](https://github.com/QwenLM/Qwen-VL#-modelscope)的原示例实际 pin 的 `v1.0.0` 是 **ModelScope `qwen/Qwen-VL-Chat`**，不是 GitHub 仓 tag，也不是 HF revision。公开 Git refs 查询当前未列 GitHub/HF tags；不由此否定历史。ModelScope [Base tags](https://modelscope.cn/api/v1/models/qwen/Qwen-VL/revisions) / [Chat tags](https://modelscope.cn/api/v1/models/qwen/Qwen-VL-Chat/revisions) / [Int4 tags](https://modelscope.cn/api/v1/models/qwen/Qwen-VL-Chat-Int4/revisions) 的服务器 `CreatedAt` 转 BJT：
  - Base/Chat 初始 `v1.0.0` 分别指 `c6ef603d2`、`e7bcb2740`，08-21 22:49:12 和 22:48:55；只是 tag 元数据，不替代作者 08-22 首发。两份原树都有根 `SimSun.ttf` 与 `visual.py`，旧 `tokenization_qwen.py:422–423` 用 `model_dir/SimSun.ttf`。[原 Chat 确版源码](https://modelscope.cn/api/v1/models/qwen/Qwen-VL-Chat/repo?Revision=v1.0.0&FilePath=tokenization_qwen.py)
  - Base/Chat `v1.0.2` 于 08-25，绘图内已查 HF Chat cache；09-01 的 `v1.0.3`（Base `245b49498` 20:26:41、Chat `1f942bd56` 19:22:57）tokenizer 与各自窗内 HF 提交均 21,524 bytes、SHA-256 前缀 `c8532593ece37c`。路径并非动态读取 snapshot 根：先在模块级查 `Qwen/Qwen-VL-Chat` 的 Hub cache，仅 `None` 后再查 CWD，若不存在发 HTTP 并写 CWD。这不是所有缓存状态都会下载；也不能从 tag 树带字体认定模块实际选中它。[Chat v1.0.3 源码](https://modelscope.cn/api/v1/models/qwen/Qwen-VL-Chat/repo?Revision=v1.0.3&FilePath=tokenization_qwen.py)
  - Int4 的 ModelScope `v1.0.0` 为 `79c6d96ee`、09-01 07:02:23，有五片权重文件名、索引、根字体及 `visual.py`。[Int4 确版树](https://modelscope.cn/api/v1/models/qwen/Qwen-VL-Chat-Int4/repo/files?Revision=v1.0.0&Recursive=true) 此为同家族的渠道区别，不把作者 08-31 Int4 发布挪日。
- HF Int4 两个窗内 commit 不改 `tokenization_qwen.py`（三版同为 21,254 bytes，SHA-256 前缀 `4e46506c6e0ddc`）；保留绘图实例阶段查 Chat cache 的代码。窗内第一版 `visual.py` 是可取原件，后一版树中 `SimSun.ttf` 在根，HTTP Range 实取 206／128 bytes，总字节数 10,499,104；`assets/SimSun.ttf` 不存在。根字体存在 ≠ 该 tokenizer 实际从这里取字体。以 [Transformers v4.32.0 loader](https://github.com/huggingface/transformers/blob/v4.32.0/src/transformers/dynamic_module_utils.py#L280-L362) 校语义：本地目录取相对 Python 文件，Hub 路径在对应 revision 解析并缓存依赖；这不是对任意 loader/缓存、离线政策或安装的实测。08-31 家族已在 [09-01 日报](../../01/README.md#qwen-vl-chat-int4)处理，本日不重计、不修改其归属。Ch59 已有可执行组成、不可变 manifest 和消费者环境兼容证据：本例支撑已有要求，不构成另起机制。

## 后续主题题摘（未送校）

重新取同期榜，从 New 中定点读取 22 个完整摘要。暂不把这一层改写成证据审阅或最终候选数：

- 优先核前序同机制原件及确版：`2308.16271` CRATE（监督条件下部件/整体分割涌现，挑战必须自监督的解释）、`16274`（head 稳健/捷径特征与 oracle 剪头是否混杂）、`16463` Sparkles（词级交错多图对话监督）、`16475` TCSP（全 Transformer 共享窄 residual 子空间还是局部低秩）、`16512` MVDream（联合多视图先验；核作者原页是否更早）、`16692` SpeechTokenizer（RVQ 层分工、语义/声学与下游条件）、`16898`（一层 Attention 在不同参数化下的最大间隔隐式偏置，待核假设）。
- 其余有明确增量、尚需窄查归属或决定准入：`16379` 状态/回报联合预测和行动表示（仅静态轨迹控制证据）、`16493` 冻结 VLM 的 IMU 对齐、`16534` 无额外训练的软逻辑引导、`16582` 比率适配与重叠拼块去噪、`16689` 语义软标签和困难负样本、`16741` 多模态解释指标与人工偏好脱钩、`16753` 训练期重写替代在线 LLM 检索开销、`16797` 等义扰动及多语评价、`16824` 代码语言之间的 SFT 迁移、`16905` 接触先验引导交互预测、`16911` 点云与语言对齐。此层分别保留，尚不承认推广或证明。
- `16474` 暂只见同子任务并跑多个既有模型，再用 LLM 挑选的组合；待定点看是否有计算预算固定的选择机制/反证。Meld（`16710`）为粒子物理数据框架、BeeFlow（`16517`）为通用 edge serverless 争用、HPAC-Offload（`16877`）为非模型 HPC 近似指令范围；完整题摘未给模型系统转移条件，不因分布式/GPU 标签入选。

## 日频恢复补记

- 首轮 Wayback CDX 对 §2 所列路径（`from=20230831&to=20230902`）报 TLS 错误，不能读作空数组。替代 Archive.org availability 对 `20230901080000` 返回最近指针：Anthropic Research 09-04、Google Research Publications 08-30、Meta Research 08-31 11:06:54Z、DeepSeek 11-07、Kimi 12-09；Z.ai、Seed 与 MiniMax 为后年。除另取得的具名窗口原件，不借窗外指针断言没有发布。
- [OpenAI RSS](https://openai.com/news/rss.xml)取 1,459 项，`pubDate` 换 BJT；08-29～09-07 之间只有 08-31 和 09-06 的条目，09-01 无。结论限现存发行档。
- [Anthropic 新闻档](https://www.anthropic.com/news?subjects=alignment)与近邻 Research 指针分开；[Google Research 月档](https://research.google/blog/2023/09/)最早到 09-06，[DeepMind 近邻刊目](https://deepmind.google/research/publications/page/9/)跨 08-31 和 09-04，本窗漏缺的具体档仍是 Google Research Publications 日切片。不能用博客覆盖代替出版。
- [Meta 官方出版目录第 24 页](https://ai.meta.com/results/?content_types%5B0%5D=publication&page=24)实际取到 08-24～09-21，近邻 08-30 与 09-03；未见 09-01 目录项。CodeLlama 7B/13B/34B 具名作者 HF 主分支 API 返回 26/17/17，按 UTC 本窗均无条目。不外推其它工件。
- [Z.ai Research](https://www.zhipuai.cn/zh/research)为后年条目；ChatGLM2-6B、其 32K 版及 ChatGLM-6B 的作者 HF 主分支 API 实取 50/9/50 条，本窗无；不替智谱独立研究档。[Seed](https://seed.bytedance.com/en/public_papers)、[DeepSeek](https://www.deepseek.com/)及 [Kimi 平台](https://platform.kimi.com/blog)当前目录未给本窗历史条目。
- [文心一言当窗 10:21:44Z 快照](https://web.archive.org/web/20230901102144id_/https://yiyan.baidu.com/)实际取得，有页面标题和脚本入口，未见研究正文；[千帆功能档](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2023%E5%B9%B49%E6%9C%88)最早 09-03，不能前移。文心独立研究仍缺。
- [小米原始披露](https://ir.mi.com/static-files/ad8fe815-6b9f-4ee5-bd3c-5a83c1c76f9a#page=3)核 MiMo 于 2025-04 推出，只判此项目不适用。

## 上轮停点

- SARATHI/Qwen-VL 已完成作者确版审阅并提出 Books 处置，交实际独立证据复核。TouchStone 仅核新增人评对照，原协议和榜单去重，追加准入待独立。其余 New 从上节已读摘要续核早发与准入，不重读无变化题摘；Cross 的主题初筛已回看医学图像相关命中和 Interspeech 语音质量 RAMP，此类仅领域评价不入；继续范围内查漏，不以抽样作全栏目零命中。
- Replace 窗内栏已定点回对：SCOTT `v3→v4` 和 PYoCo `v1→v2` 标题/摘要不变，后者 comments 多 ICCV 录用；SCOTT 已有 [ACL 2023 正式稿](https://aclanthology.org/2023.acl-long.304/)，不能按窗内首次。MMVP `v1→v2` 的摘要只去代码/数据链接尾句，其余机制/结果相同；若确版正文有改动信号再重开。按相同摘要暂不提升 PYoCo，尚不主张正文无变化。
- [When2Ask v3](https://arxiv.org/pdf/2306.03604v3) 主结果只 MiniGrid，[v4 §IV-C/表 III](https://arxiv.org/pdf/2306.03604v4) 新增 Habitat Pick&Place 模拟，用视觉观测经状态描述与 Vicuna-7B 规划，报分阶段完成率和交互次数；原“何时询问”RL mediator 不是新机制或真实机器人验证。继续核同预算基线和新增结果范围，未纳入已准入项。SRDP [v1](https://arxiv.org/pdf/2307.04726v1) 的 §5 已有 bandit、D4RL AntMaze/Gym-MuJoCo；[v2](https://arxiv.org/pdf/2307.04726v2) 改版并有同类任务，不能只按页数/摘要判为新证据；下一次只对关键表与对照版本，若无实质差额则停止。
- 日频机构时钟与档案路径依 §2 各完成度续办；不把未扫完的源记外部终态。§6 不自签，只写本日文件。

## 本轮具名差分

以下为 2026-12-16 对原停点的更新；有新增证据的判断以下文为准。

- **SARATHI 书稿写后。** 主会话已实际核写前证据和 owner，写入 [Ch46 混合轮算例](../../../../../books/part-05-inference-system/46-continuous-batching.md#一个-iteration-小例子)末两段。非书稿作者的日报续写者读取实际两段及相邻 A/B/C、nano-vLLM，对照 [v1 §4.3](https://arxiv.org/html/2308.16369v1#S4.SS3)、[§4.4](https://arxiv.org/html/2308.16369v1#S4.SS4)、[§5.1.3](https://arxiv.org/html/2308.16369v1#S5.SS1.SSS3)，书中两个原文锚点也可解析。局部通过：一 prefill 块占一槽，Linear 共用、Attention 分路；固定等长整分时为块数 × 剩余请求槽数。实例另按第 2、3 轮实排的 `7+5` 两个非等长块计数，只带 B 的 `b2`、`b3`，未用 `12/C_chunk` 硬套。符号与请求 `C` 分开，小块代价与失配回退成立，没有新增延迟、SLO 或加速断言。只验本 hunk 及直接衔接，其它 Ch46 diff 未审。
- **TouchStone 差额独立通过。** 初次限缩后，主会话独立读 [standalone v1 PDF §4.1/图 4–5](https://arxiv.org/pdf/2308.16890v1#page=7)及 [Qwen-VL v1 §4.4/表 8](https://arxiv.org/pdf/2308.12966v1#page=8)日期和内容，确认旧协议/榜单不重新准入，新增人评对照保留。600 题答单元、1,800 初票和第四人规则分开，原文不提供第四人触发分母或足以重算的人评一致性规则；72.2% 与 78.4% 不是等效性检验。以重要修订深入完成，Ch66 已有参照、scorer、可见证据分责，不需要写入；不是整日签。
- **Qwen-VL 与语言 Qwen 分开。** 再次从三个 [HF Int4 确版树](https://huggingface.co/api/models/Qwen/Qwen-VL-Chat-Int4/revision/9585e2a7bb123967a0a773cbed0cf803e6713532)对出补 `visual.py`、补根字体的顺序，实读窗前 `modeling_qwen.py:47`、窗后 `tokenization_qwen.py:518` 和 [Chat 确版 tokenizer 29–35 行](https://huggingface.co/Qwen/Qwen-VL-Chat/blob/96a960aacb911cd09def34dc679bdb81f60e6110/tokenization_qwen.py#L29)。两版 Transformers 均检查相对模块并解析确版，`try_to_load_from_cache` 在两版 `transformers.utils` 都有导出；Int4 不会仅因主仓把依赖升到 4.32.0 而凭空获得遗漏文件。仍属静态证据，保留缓存命中、CWD、直接 HTTP 与本地文件写入边界，不声称离线加载或渲染已修。
- **语言 Qwen pin：已有技术线索，未提升为本日事件。** [e7a059d](https://github.com/QwenLM/Qwen/commit/e7a059d1f87566d2097e10b5748cb77780cba735)仅改 requirements，作者/提交者时钟分别为 09-01 10:05:36/10:05:41Z；[同树 README](https://github.com/QwenLM/Qwen/blob/e7a059d1f87566d2097e10b5748cb77780cba735/README.md#-transformers) 建议低于 4.32.0 手工挂载 Qwen-7B-Chat 的 generation config，另对 AutoGPTQ 用法要求 ≥4.32.0。对比 Transformers [4.31.0](https://github.com/huggingface/transformers/blob/v4.31.0/src/transformers/modeling_utils.py#L2930-L2955)和 [4.32.0](https://github.com/huggingface/transformers/blob/v4.32.0/src/transformers/modeling_utils.py#L3118-L3140)，两个 `from_pretrained` 路径都尝试加载 `GenerationConfig`；4.31.0 还捕获 `TypeError` 后回到模型配置，4.32.0 增加路径非空守卫且只捕获 `OSError`。未证实 README 所述差异在一份固定 checkpoint 上是何种异常，也无公开 push/发行时钟；不以 Git 字段/提示语冒充当窗 release，不合并进 Qwen-VL。
- **When2Ask**：同期 Replace #110，按 [v3](https://arxiv.org/pdf/2306.03604v3) MiniGrid 与 [v4 §IV-C/表 III](https://arxiv.org/pdf/2306.03604v4#page=10)实际差分。新增 Habitat Pick&Place，不是 asking policy 首发：专家 translator 将机载视觉观察转成物体描述，Vicuna-7B 决策，三种低层 RL option 预训后冻结，分阶段交接可失败。10 个训练 seed 取最佳 policy，随后 250 个测试 trial；学得策略最终阶段 35.6%、交互数 7.99，hard-coded 2.0%/1.00，random 1.2%/295.60。调用预算不等，未报告等调用数随机基线、完整测试方差、端到端时间或真实机器人回归。不据此给策略单因素因果或“更少调用必然更好”。保留模拟下跨任务手递手失败的局部边界，交重要修订准入，不重复计原 mediator。
- **SRDP**：同期 Replace #131。[v1 表 1](https://arxiv.org/pdf/2307.04726v1#page=8) vs [v2 表 I](https://arxiv.org/pdf/2307.04726v2#page=6)，重叠的 6 个 AntMaze 和 9 个 Gym-MuJoCo 行及其 Diffusion-QL 对照和 SRDP 均值/误差全部相同（组均值仍是 75.4→80.1 与 89.3→89.6，按 5 seeds）。v2 删除原表 Adroit、Kitchen 两组（原稿这两组均值有反退），未新增 D4RL 性能证据；保留 v1 反侧，不把子集表当更强泛化。2D bandit、重构项辅助区分状态的结论已在 v1；不按页数、重排或保留子集做候选。
- **MMVP**：同期 Replace #197，[v1](https://arxiv.org/html/2308.16154v1) 与 [v2](https://arxiv.org/html/2308.16154v2) 各自页面 PDF 链接指向对应版本，归一化对比六个正文一级 section 的文本相同；摘要只去尾部工件链接的原判断不变。不逐像素比较图或把正文相同断言为工件没变。**SCOTT** 的 [v3](https://arxiv.org/html/2305.01879v3#S3) 与 [v4](https://arxiv.org/html/2305.01879v4#S3) 则 **不能** 因摘要相同排除：§2 贪心 argmax 改成 log 在正概率下不改排序；§3.1 的 argmax 是与已经取 log 的对比项相加，因此基础项从 `P` 改 `log P` 不等价，同时公式省去候选集合符号 `A`。窗前 ACL 版及作者实现见下次定点，不能据 HTML 文本差异断言训练结果一定改变。

### Replace 二次确版回对

- **SCOTT**：Replace #91，只交公式勘误准入。[ACL 原 PDF 式 (3)–(4)](https://aclanthology.org/2023.acl-long.304v1.pdf#page=4)及 [ACL 第二版同处](https://aclanthology.org/2023.acl-long.304v2.pdf#page=4)都保留旧式。作者 [8 月快照](https://github.com/wangpf3/consistent-CoT-distillation/blob/1b294e6adb9619f9abf15a3b94c887cdad4a4f63/contrastive_decoding_rationalization.py#L42-L65)已用两路 log-softmax 后插值相减，另有 temperature、插值系数和 stop 分支。说明同尺度打分在该代码快照已存在，不证明精确等于 v4 公式或用于原训练。两 arXiv 版本实验节文字相同，未发现新效果声明；不重复收录 ACL 机制或结果。拟归 `TRAIN-SFT` 的 teacher 轨迹制备，日报保留版本勘误；[Ch29](../../../../../books/part-04-training-system/29-sft.md)未引用旧错式，不建议为此改书。
- **PYoCo**：Replace #99，实取 [v1](https://arxiv.org/pdf/2305.10474v1#page=4)、[v2](https://arxiv.org/pdf/2305.10474v2#page=4)，均查看第 4 页实际渲染的式 (4)，非文本解析异常。v1 印出的上一步系数 `α/(1+α²)`、创新协方差 `I/sqrt(1+α²)`，v2 改为 `ρ=α/sqrt(1+α²)` 和 `I/(1+α²)`。若上一步协方差为 `I` 且创新独立，v2 的 `ρ² + 1/(1+α²)=1` 保持单帧边缘单位方差，v1 印式一般不保持（α=1 时为 `1/4+1/sqrt(2)`）。这是印式纠错，不证明论文重新训练。v2 同页新增表 1：同视频/异视频的逐帧反演噪声余弦分别为 0.206±0.156、0.001±0.009。仅为特定图像模型反演的描述性对照，表内未交代有效配对数或 ± 定义；不证明运动因果、最优 AR 系数或生成质量。共享 UCF/MSR-VTT 模型行和训练消融读数不变，v2 主表新增若干外部基线，非同预算重训。只交纠错与量化诊断差额。拟归 `MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)，书中已有方差保持的 AR(1) 和同边缘不等于独立，不把原印式写入。

## 本轮主题分流

- 同期 New/Cross/Replace 快照重取，1,019,292 bytes 且 SHA-256 和首轮相同；只在目标主题范围按题名和类别去重、读需要的确版全摘要。New 有 26 份 v1 摘要实取；部分是原来读过的 22 份，不能相加计数。仍先做局部校准，不把本段拟项挪到 §3 或先声称已通过。
- [CRATE 监督分割 v1，New #12](https://arxiv.org/html/2308.16271v1#S3)明示所用白盒结构继承[窗前原架构 2306.01129](https://arxiv.org/abs/2306.01129v1)。只交“监督分类 + 该结构，在给定评测能涌现分割”的证据差额，非架构首发；续核相同训练控制和 MaskCut 的作用。New #260 [Attention SVM v1](https://arxiv.org/html/2308.16898v1#S3)不得重复 06 月[同作者 token 最大间隔](https://arxiv.org/abs/2306.13596v1)：拟保限单层、指定 head/损失和可分性时，直接参数化 `W` vs 分解 `KQ^T` 的正则路径分别偏向 Frobenius/nuclear norm；不把该全局定理等同局部 GD 或真实 LLM token 选择。续核旧稿明确参数与适用假设及 Ch14 具体覆盖。
- New #80 [Sparkles](https://arxiv.org/abs/2308.16463v1)按词级多图交错监督分流；当前 [作者仓 08-20～09-03 记录](https://github.com/HYPJUDY/Sparkles/commits/main/?since=2023-08-20&until=2023-09-03)显示该分支所选时段无条目，不能排除其它早期渠道。续核采用交错表示还是训练样本增加为主因，并比对 GPT 系生成训练/评测的依赖。New #88 [TCSP](https://arxiv.org/html/2308.16475v1#S4)确版方法章节已定位共享 residual 子空间及权重融合；[OpenReview 稿](https://openreview.net/pdf?id=SJw4Da8BuR)的 NeurIPS 投稿说明不能当公开日期，API 返回 challenge 未取可核时钟。若同稿公开记录存在再作差额，否则只采用同期公告的有限证据；实际稠密加速不能用参数压缩比代替。
- New #105 [MVDream](https://arxiv.org/html/2308.16512v1#S3)的作者页 [CDX](https://web.archive.org/cdx/search/cdx?url=mv-dream.github.io/&matchType=exact&from=20230801&to=20230907&output=json)返回 09-01 08:25:56Z，落窗；不是首次公开时刻。当前[项目页](https://mv-dream.github.io/)确与论文一致；项目页仓与代码仓 08-20～09-03 的当前 main 均无 commit 条目，并不否认当时网页可读。另 New #178 [SpeechTokenizer](https://arxiv.org/abs/2308.16692v1)有作者 HF 主支 [First model version 确版](https://huggingface.co/OpenMOSS-Team/SpeechTokenizer/tree/793c3ac97eeb36463bdbb5e1d5e9a6b16cc656) 09-01 06:31:42Z，支持同窗工件线索，不替代论文公告。续核 semantic 教师、RVQ 层消融及等 codec/TTS 条件；MVDream 核同预算 2D SDS 和联合多视图反侧。
- New #87 [ESP §3.2/§4](https://arxiv.org/html/2308.16474v1#S3.SS2)补读确认在 HuggingGPT 路线上按下载/点赞/热度选多个候选、同参数并行运行，再给 LLM 结果及余弦相似度做单选。对 HuggingGPT 的对照不匹配工具数量/调用成本，未见固定预算下表征或选择边界；单收任务指标不足，本轮不入选。其余上一批未核的 New 保留原具名位置，尤其多目标 DT、IMU adapter、软逻辑引导、tiled diffusion、CAR 与等义扰动，不重跑已作差额的版本。
- Cross 读完 51 行题名，再实取 #1/#4/#23/#37/#44/#50 完整 v1 摘要。#1 OLISIA 有 [04 月前稿](https://arxiv.org/abs/2304.11073v1)，后续只问当窗版本有无明显机制差额；#4 [Deep Video Codec Control](https://arxiv.org/abs/2308.16215v1)将下游视觉任务纳入标准 codec 的码率控制，继续判断能否转移到本项目多模态输入表示；#23 [RAMP](https://arxiv.org/abs/2308.16488v1)是检索增补语音 MOS 代理、信心控制融合，不证明人评真值，按原范围排除；#37 按公共健康的特定部署案例扫设计超参，未建立大模型评价转移；#44 RKKS/AAK 插值待核对主线是否有可执行交点；#50 空间分离的麦阵处理不等于语言多模态表示，未发现相关迁移证据。其余明确领域题目不组成待办；#4/#44 仍有限定问题，不把 Cross 称全量零命中。

**MVDream 档案回读更新：** id_ 初次失败后，实取[同一窗内回放正文](https://web.archive.org/web/20230901082556/https://mv-dream.github.io/)；题名和 Paper 链接与 New #105 一致。可证明当窗作者页与论文同时可见，不把快照时刻作全球首发；当前 Git 分支为空不能推翻快照。

## 本轮日频档案恢复

- **Anthropic**：exact CDX 回到有效 JSON，08-28～09-06 只有 [09-04 14:54Z /research](https://web.archive.org/web/20230904145405id_/https://www.anthropic.com/research)。实取正文，最新研究 08-08；实际解压读 [09-06 /index](https://web.archive.org/web/20230906010347id_/https://www.anthropic.com/index)，最新显示 08-23；[2024-01-17 /news](https://web.archive.org/web/20240117110819id_/https://www.anthropic.com/news)确认其档案 08-23 后直接隔到 09-07 Claude Pro，含 09 月其余日期，无目标日。按这三份作者目录覆盖本窗，不由近邻快照外推所有渠道。
- **Google**：08-30 出版 HTML 指向不可变 [JSON](https://web.archive.org/web/20230831124817id_/https://research.google/static/data/publications-1643d00dc8c0967ea9086053986aca633102a3420365cf3da215683261fa6c26.json)，实得 20,499,246 bytes，SHA-256 与文件名哈希一致。共 15,104 条，其中 385 条为 2023 年，字段有 `year`、题名、摘要、venue、BibTeX 等，无日级发布字段；实际资产留档 08-31 12:48:17Z，早于本窗 UTC 起点。查 exact /pubs/ 的 08-30～09-06 CDX 只有 08-30 页面；查 08-31～09-04 JSON 前缀只有该资产，旧 `research.google.com/pubs/` exact 返回空。把更晚的真实数据集或可定日的作者/论文原件作为下一步，不重复拿这份 JSON 做日级归零。
- **DeepSeek、Z.ai、Baidu**：DeepSeek-Coder 的 Git commits 查询截至 09-03T00Z 返回空；ChatGLM2-6B Git、PaddlePaddle/ERNIE Git 在本窗也为空。均仅对应具名主支，与当前作者站不同。百度[原发布说明](https://www.youtube.com/watch?v=RinbIh5NU4E)说面向公众日期是 08-31；[国图合作方](https://www.nlc.cn/enweb/dsb_zx/gtxw/20231101_2636447.shtml)记录 09-01 为签约，所述版本是已存在的 ERNIE 3.5，不能把两事件合成当窗研究。千帆仍按上一轮档尾，未恢复独立研究列表。
- **Seed、Moonshot、MiniMax**：GitHub 组织元数据分别为 2025-03-12、2023-03-28、2025-01-14（UTC），仅说明所指组织入口的年龄，不解决当窗研究。Moonshot 同名仓查询为 404，不作无记录；Seed 的 MVDream 转上节核对，按一家族去重；MiniMax 的后年组织不替代原技术档。恢复此三家要按原时期作者入口或具名 release/model card，不访问暂停的来源。

## 保存停点

- 已落盘的局部复核见 [日报 §4](../../02/README.md#4-证据与知识整合)：SARATHI 的 Ch46 写后通过；TouchStone 仅新增人评对照通过；主会话已直接在日报记录 Qwen-VL 的第二人复核。恢复时不重读这些已通过范围，不把任一局部回执当日级验收。
- 按 [日报 §5](../../02/README.md#5-缺口与下一步)恢复。优先交 When2Ask v4 的模拟边界及 [SCOTT/PYoCo 的确版差额](#replace-二次确版回对)做独立准入，再处理未闭的 New/Cross/Replace 和 §2 日频档案。SRDP 主表复用、MMVP 正文归一后相同，不重复当新机制审。仍可继续的来源不记终态，整日未签收。

## 续核正向证据与局部复核入口

2026-12-16 重取同一[同期 CS new 回放](https://web.archive.org/web/20230901120742id_/https://arxiv.org/list/cs/new)，读 `announced Fri, 1 Sep 23` 和 `Replacements for Fri, 1 Sep 23`。MVDream、SpeechTokenizer 为原榜 New #105、#178；SCOTT、PYoCo、When2Ask 为原榜总序 #410、#418、#429（Replace 栏内 #91、#99、#110）。确版 `abs` 历史与此公告匹配，版本提交时钟不作公开时刻。三条修订各只记录受影响命题，不重复评分；此前三个局部通过项目不在本次复核申请范围。以下为作者续核，并非取得新的独立回执。

- **When2Ask v4 / SCOTT v4 / PYoCo v2**：把已有[确版差分](#本轮具名差分)与[公式原件核对](#replace-二次确版回对)落入日报 §3–4。When2Ask 仅新增 Habitat 模拟的状态翻译和调用决策边界；SCOTT 仅印式尺度纠错，旧代码已用 log 尺度，不能宣传新部署；PYoCo 印式可推出保持单帧单位方差，但不确认代码或训练改动。独立核查先看这三项日期、准入和采用边界。
- **MVDream v1**：[确版 §3–5](https://arxiv.org/html/2308.16512v1#S3)在带相机条件的联合多视图扩散中跨视图读特征，再将该联合去噪器作为冻结先验优化同一 NeRF；不同于独立抽取单视图监督。Table 1 在训练集抽 1,000 个主体，以 DDIM 为采样器，主要是二维外观/文本代理；图 6/8 的 text-to-3D 对照改变扩散先验、几何表示或后处理，并非同条件只换跨视图 attention。图 7 显示某些风格改动可损害文字对应，§6 只支持 256 分辨率的本阶段结果。作者页同期回放已证，不把回放当实际首发时分；无具体早期同正文权限冲突，不再追空 Git 分支。只把 MVDream 在 arXiv/Seed 两路归并一次。
- **SpeechTokenizer v1**：[确版 §3、§4.2、§5/Table 3–4](https://arxiv.org/html/2308.16692v1)以冻结 HuBERT 指导第一级量化后表示，其余层保重构所需残差；平均层、L9 与离散 units 是不同的监督方式。Table 3 的文本预测 WER 与重建 WER 人口不同；HuBERT avg 首层对加齐八层的两列 WER 反向，不能用单一数值概括表达质量；发音内容和音色读出也非严格隔离。Table 4 是完整 USLM 与 VALL-E 系统对照，不能隔离 tokenizer 的贡献。同期固定作者工件和原榜分记，不运行模型，不引入语音身份重建的操作细节。

- **CRATE 监督分割 v1 / Attention SVM v1**：另从同一个 [CS new 回放](https://web.archive.org/web/20230901120742id_/https://arxiv.org/list/cs/new)重取 #12 和 #260 两个实际链接；[CRATE 提交史](https://arxiv.org/abs/2308.16271v1)的 08-30 19:02:17Z 和 [Attention SVM 提交史](https://arxiv.org/abs/2308.16898v1)的 08-31 17:57:50Z 都只标版本身份，公开日用榜，本轮不打开后来修订。CRATE 的[6 月 v1](https://arxiv.org/html/2306.01129v1)给稀疏率压缩架构，不重报该机制；[当窗 §3–4](https://arxiv.org/html/2308.16271v1#S3)新对同预训设置的 S/8 骨干做分割读出与模块对照，Fig. 4 的 DINO 对照保留为反侧，Table 2 的 COCO 评估按附录 B.4 删去 CRF 而 Table 1 的管线含后处理，不合并两表。Attention SVM 的[同作者 6 月 v1 §2](https://arxiv.org/html/2306.13596v1#S2)已给向量最大间隔，《Transformers as Support Vector Machines》[当窗 v1 §3](https://arxiv.org/html/2308.16898v1#S3)只采用两种矩阵参数化的正则路径差额。其 Fig. 7 使用合成 cross-attention 特征和归一化 GD，不能代替定理的可分性假设或证明实际大模型训练会取得同一方向。

## 复核交接：具名候选及排除

2026-12-16 重取 [CS new 回放](https://web.archive.org/web/20230901120742id_/https://arxiv.org/list/cs/new)，原榜 New #80、#88 对应 Sparkles、TCSP；Cross 原榜总序 #269、#272、#312（栏内 #1、#4、#44）。以下为作者的定点增量，不是独立复核。

- **Sparkles**：[精确 v1 PDF](https://arxiv.org/pdf/2308.16463v1)第 5、8、10–12 页。原 v1 只按 MiniGPT-4 基座，不用后来版本的 LLaVA-v1.5 验证。Table 3 同一 SparklesChat 从相似交错格式的描述／推理数据换成多轮对话，BISON 52.0／52.7→56.7、NLVR2 48.0／54.0→58.0；不能把变化唯一归给位置交错或数据量，取样、格式重生成及 GPT 参与评判的边界见 §4。没有同期独立人评回执。
- **TCSP**：[精确 v1 §4、Table 1、Table 3、附录 F.6](https://arxiv.org/html/2308.16475v1)。校准的是拼接不同层的激活，不是每个权重矩阵独立低秩；T5/BERT 每任务从训练集抽 2,000 实例定投影，随后用全训练集再适配。约 44% 的比例是 hidden、head/FFN 各 25% 的复合口径，不归给 hidden 单轴；MNLI 的 0.16 小时仅投影压缩，另有 2 小时微调，不与不同基线/硬件的时间横比。[论坛](https://openreview.net/forum?id=SJw4Da8BuR)和 [v1 API](https://api.openreview.net/notes?id=SJw4Da8BuR)、[v2 API](https://api2.openreview.net/notes?id=SJw4Da8BuR)仍为验证挑战，匿名 PDF 可识别同主题但无可验早期公开时钟。只收带日期的 arXiv v1 事件；若取得更早公开事件原件才重开首发。
- **OLISIA，Cross #1**：实取 [v1](https://arxiv.org/pdf/2304.11073v1) 和 [v3](https://arxiv.org/pdf/2304.11073v3)，PDF 正文文本差分中 §4 的 ASR/DST 接口、§5 的组合和 JGA 结果保持原样。变动包括作者顺序、断行和 Table 2 勾选符号可提取，未见新的 ASR 接口、适应机制或评测结果。Cross 与后续 [DSTC 正式刊目](https://aclanthology.org/2023.dstc-1.12/)不让 04 月正文变成新家族。
- **Deep Video Codec Control，Cross #4**：[完整 v1 题摘](https://arxiv.org/abs/2308.16215v1)是让标准视频码率控制优化分割和光流，指标只涵盖所测两类视觉任务；没有多模态主干的 token 分工、传输到模型的时钟／质量合同或生成消费验证，作为范围排除，不否认其视频系统贡献。**RKKS/AAK，Cross #44**：[v1](https://arxiv.org/html/2308.16754v1)的增量是核空间插值、激活与噪声下近似插值的构造，不是 Transformer 训练、表示交接或模型部署的可迁移对照；只作数学方向排除，不以 `math.FA` 标签代替判断。
- **日源恢复差额：** [Availability](https://archive.org/wayback/available) 对目标日查询 `timestamp=20230901120000`，MiniMax 英文 `www.minimax.io/blog` 与中文 `www.minimaxi.com/blog` 的最近快照分别为 2026-06-01 01:50:52Z、2026-06-03 04:39:13Z，Kimi 现行平台博客为 2026-03-30 17:09:39Z；Google Publications 仍指向 08-30 页面和既有窗前数据。均非同期产品或研究负证。Google 可用同期带日期作者记录定点补入，不重跑同一个年份级资产；MiniMax 需同期作者入口或具名发布。

- **训练期 CAR，New #204**：读 [v1 §3–5](https://arxiv.org/html/2308.16753v1#S3)。与同文引用的在线 Query2Doc 分开，已知相关段落是训练监督，测试用原始 query；Table 4 是重排而非找漏文。长文版本选段后有改善，不能把其成绩与段落成绩、或其它模型的峰值合并。限这套任务，未获得端到端成本和 RAG 引用质量。
- **冻结 VLM 的 IMU 扩展，New #98**：[v1 §3.2–5](https://arxiv.org/html/2308.16493v1#S3) 引用已有 ImageBind 对齐思路，特有实现是把 resampler 输出线性合并再进冻结 Otter。Table 1 的 74.46% 则是拼接原 encoder 输出训练的线性探针，数字不能移给 Otter 生成；生成证据是图 3 的两示例提示，没有相对离散活动描述等预算定量对照。按当前确版不纳入冻结生成消费者的机制／能力证据，交独立抽核该排除。
- **PointLLM，New #268**：[精确 v1](https://arxiv.org/abs/2308.16911v1) 与原榜匹配，[现行作者 News](https://github.com/Sage-PhysicalAI/PointLLM#news)却把同名论文和 demo 标 08-31，未注明时区；代码、权重和数据另有后出事件。仓库元数据、早期主线与 Releases 查询均返回 403，不是历史空。只在得到同期回放或带 UTC 的公开事件后定点重开；不改任何日期，不把后续更新后的指标回填到 v1。

下一步以日报 §5 为准：按本节和上节交其余十项的独立复核；Cross 上述三项不重新作者初筛。抽样必须区分局部通过、尚未判断的主题和真正缺原件的日期／来源；不把这一批当整日签收。
## 本轮三项定点交接

- 同一[同期 CS new](https://web.archive.org/web/20230901120742id_/https://arxiv.org/list/cs/new) New 实际 #14 [DiverseViT v1](https://arxiv.org/html/2308.16274v1)、#200 [Socratis v1](https://arxiv.org/html/2308.16741v1)、#268 [PointLLM v1](https://arxiv.org/html/2308.16911v1)。只定 09-01 北京公告日，没有移动旧候选。三项用精确 v1；未采用晚版新增对照。
- [PointLLM 主线历史日切片](https://github.com/Sage-PhysicalAI/PointLLM/commits/master/?since=2023-08-29&until=2023-09-02)这次返回正文，共七提交。最早 [c6e1bf0 README](https://github.com/Sage-PhysicalAI/PointLLM/blob/c6e1bf04492d62275e6996c62665272af9240082/README.md)的精确 patch 为 `2023-09-01T04:57:30+08:00`，新闻行只写月份，paper 链接为空；直到 05:38:51 的确版 README 仍为空。现行 README 的 08-31 标日不是上述工件的日级公开时钟；旧仓站回放近邻 11-15，不能核更早 demo 可见性。保留已定日原榜事件；若有早于本窗同核心正文再重开首公开层。
- 最小非作者复核：DiverseViT §§3–4／Tables 1–2 的训练与选头对照；Socratis §4 Tables 1–3 的投票分母与指标偏离；PointLLM 原榜 #268＋README 确版差异及 v1 §§3–5 的点云接口与非等条件。新三段为作者侧，不以既有 SARATHI POST 签新材料。

## 原榜余项和日源收尾

- 重取同一 [Fri, 1 Sep 23 CS new](https://web.archive.org/web/20230901120742id_/https://arxiv.org/list/cs/new)，SHA-256 保持不变。上轮具名 New 余项已逐一回对确版：#46 MO-DT、#117 Neuro-symbolic Diffusion、#140 Any-Size-Diffusion、#177 ViLTA、#221 DialEvalML、#232 CodeM、#264 InterDiff。作者审阅位置和反例见日报 §4；不把宽榜 516 行当候选数，也不以日期绑定替代贡献核验。#98 IMU 的线性探针／生成断层和 #87 ESP 的调用预算已在上文排除，不回收为候选。
- Replace 总序 #335 [Mixed Precision v1→v2](https://arxiv.org/html/2206.07741v2) 与 #377 [Collage Diffusion v1→v2](https://arxiv.org/html/2303.00262v2) 新增差额入表；二者在快照的实际标记都是 `(replaced)`。#414 [ONCE v3](https://arxiv.org/html/2305.06566v3)→[v4](https://arxiv.org/html/2305.06566v4) 归一比对：七表仅表 7 文字注与单位呈现变化，未改行数值；§5 的 GENRE 四步与训练/应用角色已在 v3，原方法不重报。#512 [WALL-E v1](https://arxiv.org/html/2308.15962v1)→[v2](https://arxiv.org/html/2308.15962v2) 一张实验表归一相同，段落差集中在源/视频指针，不从换链接推出动作或控制差额。#450 SRDP 继续复用已有两版主实验，非版式即无差异的泛化规则。当前仅按相关主题筛选并对具名修订核差；无关 Cross 不补做逐篇审阅。
- Seed [英文年份筛选](https://seed.bytedance.com/en/public_papers?order_desc=true&publish_year=2023&offset=0)的 SSR 数据 `total=11,has_more=false`；北京时间目录标日相邻为 08-28、09-09，MVDream 独立由本日原榜与当窗作者页入选，反证现行目录不是同期全集。旧研究与技术博客恢复需当期作者快照或带日期原件。
- 百度 [PaddleNLP develop](https://github.com/PaddlePaddle/PaddleNLP/commits/develop/?since=2023-08-31T16%3A00%3A00Z&until=2023-09-01T16%3A00%3A00Z) 内嵌分组共 14 行、无下页，服务器同时返回 08-31，按提交 BJT 独立裁到目标日七条。确版 [#6895](https://github.com/PaddlePaddle/PaddleNLP/commit/354e85d9ddcefbb7fb31c0fc49bb6b9c7dd9e6ce.patch)改本地数据读取与 lazy 参数，未新增恢复/分片契约；[#6894](https://github.com/PaddlePaddle/PaddleNLP/commit/40918aa8e0d105053d92b64ec24e712ea678ab30.patch)让 LLaMA PP 在有 position IDs 时索引 RoPE 缓存、缺省沿用长度切片；[#6882](https://github.com/PaddlePaddle/PaddleNLP/commit/78583b2f37b871560a2ac9d19a05e6d2f6e160ae.patch)区分 cache 的键并按 beam 重排，相关 ChatGLM-v2 测试仍显式跳过。后两项是已有状态契约的实现修复，不宣称新调度、支持所有模型或跑过。两项 styles、版本兼容及 Gradio 接入按提交标题/范围不作研究候选；目标分支之外不作结论。
- Google：[OpenAlex 机构与日级交集](https://api.openalex.org/works?filter=institutions.ror:https%3A%2F%2Fror.org%2F00njsd438,from_publication_date:2023-09-01,to_publication_date:2023-09-01&per-page=100)一页 14 项，原始出处权限另核。TSMixer 的确切核心已见 [3 月 v1](https://arxiv.org/abs/2303.06053v1)；Fathom 是通用数据中心网络观测，[作者原页](https://research.google/pubs/fathom-understanding-datacenter-application-network-performance/)摘要不限定模型通信或调度。Lightwave Fabrics 直接相关，仍不准入：[Crossref 出版字段](https://api.crossref.org/works/10.1145/3603269.3604836)为 2023-09，`created=2023-09-01T16:16:29Z` 已越过本窗且不是公开时钟；[会议录像](https://www.youtube.com/watch?v=uMQUkBnIh9o)明标 09-07，只证明后邻公开材料。需要同题全文的同期回放或出版者带时区的可见记录。
- Moonshot：[旧站默认 master 精确窗](https://github.com/MoonshotAI/moonshotai.github.io/commits/master/?since=2023-08-31T16%3A00%3A00Z&until=2023-09-01T16%3A00%3A00Z) 返回有效 `currentOid=4501715f7ca55f891990701e91a8bc58b37a7656`、`commitGroups=[]`、无下页。只限制该 ref 的可见提交，不充当历史部署或发布日志。

### Any-Size-Diffusion 写前交接

Owner：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24 的目标、条件与数值修正](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#同一路径上的目标条件与数值修正)，现正文以 PixelRush 说明重叠 patch、浅反演、seam blend 与噪声分责，下一段是粗视频上采样后的全图/移动局部双路径。可放于两段之间；不是再写一次重叠去噪。

候选段：已有粗构图后，局部细化也能让相邻区域在不同去噪步交换支持：每步移一个不重叠的 tile 网格，没覆盖的外缘保留上步状态。这样把单步显式重叠的重复去噪换成跨步传播，不等价于全图注意力，也不能保证边界永远被充分更新。局部固定与随机移位并非各指标同时最优；须在相同构图、分辨率和步数下一起验边界、未刷新外缘、整体质量和完整采样时间，收益或质量不合时保显式重叠或原全图路径。

## 09-02 最小独立复核清单

- **直接复用三项：** SARATHI（含 Ch46 POST）、TouchStone 新增对照、Qwen-VL 静态工件及 Ch59。不要重跑或复签这三项。
- **本日未签候选：** 在 [§4](../../02/README.md#4-证据与知识整合) 核五项确版修订 When2Ask、SCOTT、PYoCo、Collage、Mixed Precision；六项先前 New 为 MVDream、SpeechTokenizer、CRATE、Attention SVM、Sparkles、TCSP，另核 CAR；三项定点交接为 DiverseViT、Socratis、PointLLM；本轮七项是 MO-DT、Neuro-symbolic Diffusion、Any-Size-Diffusion、ViLTA、DialEvalML、CodeM、InterDiff。合计 22 项；逐项只需核列出的核心方法、对照、反侧和 Books 处置，不重读全部附件。
- **必须核的修订/纠错信号与抽样边界：** 对照本节两条新增 Replace 和三条无新增分流、上节 SCOTT/PYoCo 的原式边界，及 PointLLM 的更早公开碰撞。代表性检查可从 New 的 IMU/ESP、Cross 的 OLISIA/Deep Video Codec、Paddle 的 PP/beam 和两项机构日期排除取样；说明实际抽到的数量与未查分层，不把这份抽样建议写成完成。
- **Books 决策未签：** TCSP 的 Ch17（跨层残差基永久缩窄、非层内剪枝，必须再适配），及上面的 Ch24 移动网格。由主会话选择；凡采用，必须有真实书稿写入及非书稿作者 POST。外部保留项和未闭日源见 [§5](../../02/README.md#5-缺口与下一步)。本节是作者交接，不授权代签。

## 最小清单分项回读

本轮是续写者对原件的定点复核，不是整日报或本轮新增文字的独立签收；不重读三项既有回执。复解析同期快照仍为 268/51/197，SHA-256 `bafb25e4d74b0f2220540260bb7c4104c29b3c024e96a432225d83bd36b00031`。五个 Replace 总序按实际锚点核对为 #335、#377、#410、#418、#429，不拿提交日当公开日。

- **When2Ask #429**：[v3 PDF](https://arxiv.org/pdf/2306.03604v3)没有 Habitat 章节；[v4 §IV-C / Table III](https://arxiv.org/html/2306.03604v4#S4.SS3) 的末阶段是 2.0% / 1.2% / 35.6%（固定规则 / 随机 / 学得询问），同序调用 1.00 / 295.60 / 7.99。十种训练初始化后选优跑 250 个测试 trial；单一模拟任务，未将三条路径配平调用预算。专家视觉转译和冻结低层技能不代表端到端学得视觉规划或实机放行。
- **SCOTT #410**：对读 [v3 §3.1](https://arxiv.org/html/2305.01879v3#S3.SS1) 和 [v4 §3.1](https://arxiv.org/html/2305.01879v4#S3.SS1) 的 Eq. (3)/(4)。对比项已是概率比的对数；基础项从 `P` 改成 `log P`，这会改变复合打分排序，不等于 §2 的单项单调变换。旧代码的两条支路已经 `log_softmax`；差额限印式，不给训练、代码或结果新增落款。
- **PYoCo #418**：回看两版 PDF 实际式 (4) 与 v2 表 1；取 α=1 时 v1 的方差系数不是 1，v2 以独立创新和单位边缘方差为前提才保持 1；没有消除跨帧相关。0.206±0.156 与 0.001±0.009 是反演噪声余弦的同／异视频组，不是最优 α 或训练收益。
- **Collage #377**：[v1](https://arxiv.org/html/2303.00262v1)已有区域噪声及反演；[v2 §4.3/§5.4](https://arxiv.org/html/2303.00262v2#S5.SS4)才把 ControlNet 的增益按图层空间化。新增表 2 是六个场景、每场景十个种子、每图五次评分的 GH/CA/TI/LN 对照；全组合相对 GH 的空间/外观为 0.77→0.93 / 0.24→0.77，和谐度 0.93→0.88。表题末尾把场景也写成 seeds，按方法段分开；不把该表转授新增 ControlNet。
- **Mixed Precision #335**：[v1](https://arxiv.org/html/2206.07741v1)已有可微位宽和梯度修改；[v2 App. A.5](https://arxiv.org/html/2206.07741v2#A1.SS5)才加入单 MAC 综合结果、按层位宽相加的估时。App. A.2 的反传 wall-clock 是另一种测量；2 bit 的反侧、A.4 采用 BF16 计算存储的假设、A.9 阶段比较不能用来证明端到端推理延迟。仅保新增估算条件与训练证据界限。
- **TCSP / Any-Size-Diffusion 的 Books 边界**：Ch17 479 起的已有三条路径分别保等宽、暂不处理后恢复旧坐标、缩到粗子空间再延拓。TCSP §4/App. C 则把跨层校准的共同基折入实际权重、永久窄残差，截断的 Norm 需近似；BERT-base 表 1 的 SQuAD2 F1 `75.8→11.2→76.6` 分别是原始、仅裁 25% 未适配、裁后任务适配，不能写成直接裁宽无损。Ch24 1959 起已有 PixelRush 的单步重叠和视频全局/移动局部两路径；[Any-Size-Diffusion v1 PDF](https://arxiv.org/pdf/2308.16582v1) FSTD 及附录算法 2 的差额是仅在选中 tile 更新、其余取上一步 latent，不靠本步重叠融合或全局指导。表 4 显式重叠与移动随机网格为 166.8 s / 75.19 s，PSNR 27.49 / 27.53 是该实验口径；固定移位反而有更低 FID（21.37 对随机 22.25），不把论文口号当普遍无缝。两项差额均真实，保留现有提议交主会话，不改 Books。

### 其余既有候选的确版核点

以下是原清单其余 15 项的续写者回读；加上上段的五项修订及两项 Books 差额，覆盖原清单 22 项。来源日期仍只认同期公告及已有工件证据，不因此更新三项先前通过的回执。

- **MVDream #105 / SpeechTokenizer #178**：前者 v1 §3/§5.1 联合去噪，再以冻结先验优化同一 3D 表示；Table 1 从训练集抽 1,000 个物体、四视图，图像分数不测真几何，且图 6/8 的旧系统对照多处联变。后者 v1 §3/Table 3 的 HuBERT avg 首层到八层，文本预测 WER 15.58→16.03、重建 WER 9.57→5.04；Ch23 首层额外监督与重建责任足够，Table 4 是系统比较。
- **CRATE #12 / Attention SVM #260**：前者 v1 Fig. 4/Table 2 的受监督 VOC 14.1（ViT）／23.9（CRATE），两混合模型 22.0／18.4，自监督 DINO 27.0；读出与检测器不互换，六月原结构不重算。后者 v1 §3 Theorem 2 的两条全局正则路径在同一可行间隔问题、指定损失与唯一最优 token 下，分别指向 Frobenius 解与因子宽度所限的核范数解集；原定理单列 (m=d) 的无秩约束分支，不是任意 GD。Ch14 已分开因子尺度与消费者证据。
- **Sparkles #80 / CAR #204**：前者实际 v1 PDF pp. 5, 10–11，Table 3 的同模型三类已交错训练数据，BISON 52.0／52.7→56.7、NLVR2 48.0／54.0→58.0；每任务抽 150 题，重生成规则与 GPT 评价均留边界，不采用晚版骨干。后者 v1 §3/Table 4 仅训练时期借相关性先验改写，TREC-DL 2020 段落 nDCG@10 0.288→0.383 是候选内排序，非召回和服务延迟。维持 Ch23 已有覆盖、CAR 仅报告。
- **DiverseViT #14 / Socratis #200 / PointLLM #268**：v1 DiverseViT Table 1 的 OOD 四格为 56.87／62.26／64.40／70.08；切勿把有 OOD 标签的选头当无标签部署。Socratis v1 Table 1 的 382 个多数判断以 500 个抽样为母体，91／233／47／11 分别是机器／人工／同好／同差；人优组的机器解释 CLIPScore 0.76 高于机器赢组 0.74，指标本身不是配对偏好真值。PointLLM v1 §3/§4 的 660K 短描述和基于 15K 已有人写描述构造的约 70K 复杂项目服务两个训练阶段，不能与图像系统隔离表示因果；作者窗内最早 README 和其后确版的空论文链接仍不能定更早 demo。三项仅报告。
- **MO-DT #46 / Neuro-symbolic Diffusion #117**：前者 v1 Table 1 在 Hopper medium-replay 的 MO-DT 低于借用的 DT 结果，额外分区的 MO-TRDT 才更高；新行是十种子，不能假定旧基线配平。后者 v1 Tables 2–3 的白葡萄酒对照使用文中指定的 Langevin 和拒绝采样人口，部分列的边际差约 0.13／0.15，高于拒绝采样自身约 0.05 的量级；边际接近也不证联合分布或硬约束。Ch25 的 MO-DT 留报告，Ch24 已覆盖软条件与数值修正。
- **ViLTA #177 / DialEvalML #221 / CodeM #232 / InterDiff #264**：ViLTA v1 §§3.2–3.3/Table 6 证软标签／动态难负例分工，加 WordNet 的 VQAv2 test-dev 从 74.93 退到 74.71。DialEvalML v1 Tables 2–4 分开多语和扰动人口，鲁棒赛道整段仍落后 AM-FM；Ch66 已覆盖不变性，不认竞赛排名为构念。CodeM v1 §§2–3/Tables 1–2 大约每语 9K，HTML 不在下游单测，和其它语言的种子改写制法不同；跨语收益不能当语言因果。InterDiff v1 BEHAVE 修正分支表 1 中 MPJPE 140→140、平移 123→123，而旋转 256→226、穿透 228→164；真值事后择样不能用于在线、实体安全或控制批准。

### 有界机构原档复查

CDX 对北京时间 09-01 取 `from=20230831160000&to=20230901155959&filter=statuscode:200`，19 个精确 URL 都实得 HTTP 200 与 `[]`：OpenAI Research 有/无末尾斜杠；DeepSeek `www` 根、裸域根、`/en/`；智谱 `/zh/research`、`/research` 与当前开发者发布说明；MiniMax 中英文 Blog；Qwen 语言仓根、Releases、pin 的确切 commit URL 与官网根；Google Research 和 DeepMind 各一出版入口；ERNIE Blog；Seed Research 与 Public Papers。索引空是没有恢复到对应回放，不是目录空。语言 Qwen 的 4.32.0 pin 仍缺与确版绑定的当窗公开事件，旧版也有自动尝试加载行为；不再将这条线索保持成开放式搜索，不重开 Qwen-VL。DeepSeek/Z.ai 的早期分支已有定点检索，只有具名当窗作者原件或同期可枚举目录出现再重开。没有访问混元。

## 三栏有界补检与收口

再次按 [原样 09-01 榜](https://web.archive.org/web/20230901120742id_/https://arxiv.org/list/cs/new) 的实际编号回对正向与反侧，优先补评测、压缩、连接器、部署与生成系统中的具体贡献；New 和 Cross 不按提交时间重新归日；Replace 只比较原榜事件对应版本与其前版，晚版不参与。以下编号统一为跨栏总序；不把 516 行视为独立候选或逐篇全文审过。

- **四项入日报 §3–4，待独立签**：New #253 [Belebele v1 §3、Tables 7–8](https://arxiv.org/html/2308.16884v1)只收共享阅读题与逐书写系统对照，[同名作者 HF 数据仓](https://huggingface.co/api/datasets/facebook/belebele)的 `createdAt=2023-09-01T18:27:13Z` 在窗后；Meta 以原榜论文去重。New #146 [Sparse Double Descent v1 §§4–5/Tables 1–2](https://arxiv.org/html/2308.16596v1#S5)只收含软目标的剪枝恢复及早停差额。Replace #397 [RECLIP v1](https://arxiv.org/pdf/2304.06028v1)对 [v2](https://arxiv.org/pdf/2304.06028v2) pp. 8、10：v2 特有 LVIS Table 4、等图像序列长度 Table 10，不复收旧主训练结论；作者为 Google DeepMind 与 UC Riverside，按原榜版本去重。Replace #332 [DALL-Eval v2](https://arxiv.org/html/2202.04053v2)对 [v3 §4.2.3/Appendix C.2 Table 18](https://arxiv.org/html/2202.04053v3#A3.SS2)：人评对照中的相同人脸裁剪、不同颜色测量，不复收已有的 PaintSkills 或 MST。独立抽核优先检查这两条 Replace 的旧版反侧及不同报告分母。
- **New 排除抽核两条**：#98 [IMU v1 §§3.4–5](https://arxiv.org/html/2308.16493v1#S3.SS4) 的 74.46% 是原 encoder 拼接的线性探针，进入冻结 Otter 的输入是不同的重采样映射；定性生成图不替这条路径给定量证据。#87 [ESP v1 §§3.2–4](https://arxiv.org/html/2308.16474v1#S3.SS2) 按热度扩候选、实际执行再整合，比较未配平执行次数或费用，保留不准入，不再以榜面提升回收。
- **Cross 排除回对三条**：#269 OLISIA 两确版已保存对照，本轮回读记录不重作整篇；#272 [Deep Video Codec Control v1 PDF](https://arxiv.org/pdf/2308.16215v1)实取完整 22 页。H.264 的可微替身只在训练用，实部署保标准 codec；表 1/2 在较紧带宽容差改善可用性，却不是所有容差下分割或光流分都更好。没有视觉 token 接口或多模态模型消费者对照，保持范围排除。#312 [RKKS/AAK v1 §6](https://arxiv.org/html/2308.16754v1#S6)是数学构造与矩阵 permanent、特定函数插值及 shrinkage 示例，不把复用插值形式视为现有 Transformer 压缩的可执行证据。
- **Paddle 和机构日期排除四个抽样**：回读 #6894 的 PP 默认长度切片和有 position IDs 的索引分支、#6882 的两种缓存名和 beam 重排；ChatGLM-v2 相关测试仍跳过，没有运行时结论。另抽 Lightwave Fabrics（Crossref 的月份、越过窗终点的建档和后续会议视频）及百度公开开放／国图签约（窗前开放、当窗签约），均不把邻点改写成当窗宣布。未复跑 Qwen-VL。
- **具名来源续筛后不入选**：New #37 [数据预处理 v1 §3.5/Table 3](https://arxiv.org/html/2308.16361v1)的单提示多记录分摊已在窗前 [Batch Prompting](https://arxiv.org/abs/2301.08721v1)；Adult 错误检测局部 4.07→1.49M tokens、4.76→1.60 小时，不是新请求调度，但同稿表 2 的 few-shot 对照也有反退，保同一结论不升格。#157 [LLM-KG-Bench v1 §§3–4/Appendix A](https://arxiv.org/html/2308.16622v1)为可解析后再按规范化 triples 判分，实取论文直链的 [Zenodo 实验版](https://zenodo.org/api/records/8250646)：`created=2023-08-16T09:24:37Z`、声明发布日期 08-15、存档题名明确对应同文实验和日志；代码概念 DOI 当前指向 2025 版本，不用该页面推代码首发。只记研究稿入口，不把同实验和一般双门评测当窗首证。#249 [HPAC-Offload v1 §4/Table 1](https://arxiv.org/html/2308.16877v1#S4)是 OpenMP 通用近似和科学/HPC 工作负载精度交换，不证明模型核表现。
- **邻近主题定点筛选**：New #61 [流式 ASR v1](https://arxiv.org/abs/2308.16415v1)的训练期非流式教师分支已有 [Interspeech 同名同贡献论文](https://www.isca-archive.org/interspeech_2023/shim23_interspeech.html)（[会议 08-20～24](https://www.isca-archive.org/interspeech_2023/)），无新增消费者证据。#103 [RecAgent v1 §4](https://arxiv.org/html/2308.16505v1#S4)把既有目录检索、排序和规划组合，100 次模拟和 500 个合成单轮分别评估，用户假设和组合联变不提供通用工具执行差额；留来源。#129 [MuTAP v1 §§3–6](https://arxiv.org/html/2308.16557v1#S4)在单元测试生成中用变异测试反馈补缺；保测试工作流本地证据，不把单一普通软件任务的变异覆盖率当模型系统评价或安全验收。#220 [同团队多语对话评价](https://arxiv.org/abs/2308.16795)及 [ACL 正式稿](https://aclanthology.org/2023.sigdial-1.11/)是翻译质量筛选来拟合 encoder；[作者仓](https://github.com/johndmendonca/DialEvalML)明确两篇共享 encoder 路线，只在 #221 记赛道的评分器组合和扰动证据，不把 #220 的训练结果合成同一对照或另收基座。#266 [StyleInV v1 §§3–4/App. B–C](https://arxiv.org/html/2308.16909v1#A3)在已有非自回归视频 GAN 路线替换运动生成，固定首帧适合主体相近序列，作者自身报告全局运动限制、且表 4 的帧数与全训练成本不配平；不引为开放场景视频机制或效率证据。
- **Replace 负例**：#440 [C-PMI v1、§5 Table 1](https://arxiv.org/html/2306.15245v1#S5)对 [v2 同表](https://arxiv.org/html/2306.15245v2#S5)：455 样本和八项标签口径及 §4 公式不变，FED+C-PMI 平均 23.6→23.9、Relevant 13.5→12.8；未说明更换了哪一实验条件，无新的采用边界。更晚的 v3 提交至 09-01T16:11:40Z 已越窗，不据它为这行补证。SRDP 与 MMVP 沿用上段已保存的否定确定范围，不回做作者侧证据。

**收口边界**：以上公开入口与具名条目停止普通搜索，不按标题或档案空列表作全覆盖。尚无同期目录的机构按 §2 的具体恢复条件处理。主会话须独立检查本批四项新增、原 22 项的清单分层和两条 Books 取舍，确认是否需补查同类型候选；当前续写者不代签 §6。

独立复点补正：Meta [Belebele 作者仓 09-01 08:24:57Z 回放](https://web.archive.org/web/20230901082457id_/https://github.com/facebookresearch/belebele)显示 README 及其论文和数据链接，与 #253 同族。README 不证明 ZIP 已可下载或确切首发。#146 只取 Table 2 的联合读数，三月 [2303.01213v1 §§4.2–4.3](https://arxiv.org/pdf/2303.01213v1#page=6) 已用两类教师；不重计软目标。TCSP 的归一化限制是 BERT LayerNorm 近似，T5 的等式只对已投影量成立，以上面旧手记的概括不得替代现稿。

## 终审复点

- RECLIP 保留原候选的 `2023-09-01`、Replace #397 和 [v2](https://arxiv.org/pdf/2304.06028v2) 版号，不迁日；[OpenReview 回放](https://web.archive.org/web/20230928205549id_/https://openreview.net/forum?id=Ufc5cWhHko)于 09-28 抓取，保留的发布字段 `pdate` 对应北京 08-29 07:59:53.503。[同一 TMLR 正文](https://openreview.net/pdf?id=Ufc5cWhHko#page=1)已给 Table 10 的 112×112 像素缩图与图像 token 数配平的掩码对照（75.8／72.9，不代表同墙钟），Table 4 的 LVIS 32.0／32.1 也不是等价试验。两条例证窗前已公开，本窗 v2 不重计，原作者侧拟入记录由此条覆盖。
- CodeM 的约 9K 是 7B 主要试验，15B Python 支线是 108K；HTML 不在下游单测。回对 [v1 §3.2](https://arxiv.org/html/2308.16824v1#S3.SS2)而非按语料总规模倒推。
