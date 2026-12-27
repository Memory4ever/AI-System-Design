# 08-13 作者证据索引

仅 2025-08-12 BJT。给非作者定点复核，不是独核收据；复用既有准入与已闭合撤回，不要求重读全文或非必要附件。正选与 Books 处置仍以[日报 §3–4](../../13/README.md#3-候选与判断)为准。

## 已放行尾批

### 07747 GSD

[v1 §4](./07747v1.html#S4)／[§5](./07747v1.html#S5)／[Table 1](./07747v1.html#S5.T1)／[Table 2](./07747v1.html#S5.T2.fig1)。作者在 Lumina-mGPT 7B、768×768、top-k 2000、温度 1 的设置做随机生成；不含 greedy。§5 报实验服务器配 8 张 RTX 3090，不用之推每例实际并行卡数或线上吞吐。

| 原表和人口 | 对照 | Latency (s) | NFE | FID | CLIP |
| --- | --- | ---: | ---: | ---: | ---: |
| Table 1 MS-COCO 2017 | SJD | 55.26 | 1058.6 | 30.78 | 31.308 |
| Table 1 MS-COCO 2017 | GSD G=10 | 33.79 | 701.35 | 33.12 | 31.25 |
| Table 2 Parti | SJD | Not Reported | 1035 | Not Reported | 32.090 |
| Table 2 Parti | 静态码本距离 | Not Reported | 913.80 | Not Reported | 32.081 |
| Table 2 Parti | draft 概率分组 | Not Reported | 685.31 | Not Reported | 31.791 |
| Table 2 Parti | target 概率分组 | Not Reported | 636.24 | Not Reported | 32.056 |

§4 将同一组内的 target/draft token 概率分别加总作为接受依据，接受时不证明组内成员仍按原 target 概率出现。概率邻近是受阈值限制的代理，不是视觉语义同义证书。Table 2 静态分组仍有有限 NFE 下降，不支持写作“实测零加速”；该表没有秒数，也不与 Table 1 混用。仅报告局部速度/质量换取，不改变 Ch48 验收契约。

### 08110 HuBERT 对照

[v1 §4.1–4.2](./08110v1.html#S4)／[§5.1–5.3](./08110v1.html#S5)／[Fig. 1 作者原图](./08110v1-fig1.png)。同 HuBERT-base 交叉比较标准/对比损失与一、二轮，每轮新初始化并各训 250k 更新（LibriSpeech-960h）。第一轮 MFCC 100 簇，第二轮用前一轮隐层 500 簇，标签来源和簇数改变不正交；wav2vec2 500k 是累计更新数对照，不是同架构、同 FLOPs 对照。

实际读回原图的三面板：末层两种目标的二轮模型保留更高的词/音素 CCA，说话人 CCA 较低；第三轮词相关继续升，但音素曲线不构成普遍再提升。LibriSpeech dev-clean 上用层级特征与类别 one-hot 做投影加权 CCA，每项九个估计来自三次抽样各做三个拆分，不是九个模型训练种子。仅报告受限表征，不签 ASR、隐私、跨语种迁移或全成本节省。

## 重要修订读回

| Replacement | 精确前后版本及新增原证 | 只核到这里 |
| --- | --- | --- |
| #194 Meta-Reasoner | [v3 §5 Fig.2](./meta-reasoner-v3.html#S5.F2) 对 [v4 §5.4](./meta-reasoner-v4.html#S5.SS4)；v4 [时延 Fig.4a](./meta-reasoner-v4-fig4a.png)、[4b](./meta-reasoner-v4-fig4b.png) 和 [token Fig.5a](./meta-reasoner-v4-fig5a.png)、[5b](./meta-reasoner-v4-fig5b.png) 均已实际读图。 | Fig.4 的 GPT-4o-mini 同行依次比较 Meta/ToT/zero-shot：43.8/64.1/4.2 秒与 18.6/27.1/1.9 秒。Fig.5 两图 Meta/ToT/zero-shot 分别是 4108/6024/365 和 1729/2536/154 个平均 token；Fig.5 有 o1 两条 token 参考线，但不能借给 Fig.4 当 o1 时延。未得同运行身份、等准确率、等调用预算；API 平均时延不是 v3 归一化 token 的前后倍率。 |
| #142 GlobalCom² | [v4 §4](./2501.05179v4-compare.html#S4) 对 [v5 §4.3](./2501.05179v5-compare.html#S4.SS3)、[Table 2](./2501.05179v5-compare.html#S5.T2)、[Table 3](./2501.05179v5-compare.html#S5.T3)。 | v5 视频机制用跨帧与帧内池化打分，图像 crop 方法不再计首发；Table 3 是 4 张 A100 的 Qwen2-VL-7B 对照，25% token 预算下 LongVideoBench 56.0→51.4，保真的迁移代价。不由保留率推出线上时延。 |
| #185 SageServe | [v1 §7](./2502.14617v1-compare.html#S7) 对 [v2 原 PDF](./2502.14617v2-compare.pdf#page=18)，并保存 [第 18 页原件渲染](./2502.14617v2-p18.png)。 | Fig.14 加 Llama‑4 Scout 为第五模型；画的是 P75 TTFT/E2E 与 instance-hour 两侧。Fig.15 把 FCFS/EDA/PF/DPA 的分型 P75 TTFT 与 IW 的 SLA violation 分开；不能将 v1 的 P95 或线上生产观测与模拟曲线相减。 |
| #266 CAOTE | [v3 §3](./2504.14051v3-compare.html#S3) 对 [v4 精确 HTML](https://arxiv.org/html/2504.14051v4) 附录 B–C、Tables 6–7。 | 附录 B 明说单 token 假设在 prefill 多驱逐会失效，继续独立记分只是近似。附录 C 名叫 Inference Latency，原式和表却是 FLOPs；4k prefill 的两列标作 1.6e-4 / 8.9e-5，而 1024 generation 为 0.15 / 0.087。Table 7 caption 还沿用 prefill 措辞，不直接引用为墙钟百分比或设备净开销。 |

不读取与这些差额无关的提示附件、攻击或旧撤回证据；四组修订只用固定旧/新版本，不借后续稿补。

## 机构补查

| 来源 | 本轮新增原证、范围及停止条件 |
| --- | --- |
| OpenAI | [8/09 Research](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2025/08/_sources/daily-20250813/openai-before.html) 与 [8/18 Research](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2025/08/_sources/daily-20250813/openai-after.html)原件都保留 GPT-5 8/7 主发布、System Card 与同组安全说明链接。后档的 8/12 字段落在 `pageSeo.updatedAt`，不是研究首发。另存 [Model Release Notes](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2025/08/_sources/daily-20250813/openai-model-release-notes.html)，与已有 [Help 历史原档](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2025/08/_sources/daily-20250813/openai-notes-after.html)区别：8/12 手动档位、配额是产品控制，未披露模型训练/系统机制，不作研究候选。Help 后档仍只界定 8/13 07:13 UTC 已可见。只签跨窗 Research 可见切片，重开需有新报告、当日实质修订或一条改变系统约束的发布原件。 |
| Google | [官方 Publications 年度控件](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2025/08/_sources/daily-20250813/google-pubs-current.html)只有 Year/Team/Research Area；[year=2025 的普通 GET 原件](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2025/08/_sources/daily-20250813/google-pubs-year2025.html)仍是 797 页的默认服务器响应，无逐日日期。没有把这个 GET 当成年度查询成功。现有历史首屏和 [八月 Blog 原表](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2025/08/_sources/daily-20250813/google-research-2025-08-blog.html)只支持已签博客界线及 AMIE 同核。重新核需要带公开日期的历史学术目录或具名 paper/官方首发页，不重扫全年论文。 |
| Z.ai | [HF commits API](./zai-glm45v-hf-commits.json) 给 `8a49973` 为 8/12 11:15:04 BJT；[8/11 卡](./zai-glm45v-aug11-card.md)与[8/12 卡](./zai-glm45v-aug12-card.md)实际两处差异为换链接和空行。[GitHub PDF 文件史](./zai-glm45v-pdf-history.json)显示首次提交 `c8e6780` 的 author/committer 都是 8/11 13:10:37 UTC（21:10:37 BJT）；[同 commit README](./zai-glm45v-aug11-repo.md)正文已宣布 GLM‑4.5V、相对路径直接链接该 PDF。[固定 40 页 PDF](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2025/08/_sources/daily-20250813/zai-glm45v-aug11-report.pdf)首屏确含 GLM‑4.5V 和 GLM‑4.1V 两家族，SHA-256 `02a63952c42ee624155d57e7bd7d84a2edd674dc70f91dc06c002a29d0b6c2c2`。不把 Git 时间当全网精确上架分钟；仓内发布公告和 PDF 共在窗前，所见 8/12 卡变动不新增机制。不读 8/13 之后 arXiv 正文；[版本史](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2025/08/_sources/daily-20250813/zai-glmv-report-abs.html)只定界，此次不补全 Research 的无命中。 [FP8 同日卡差分](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2025/08/_sources/daily-20250813/zai-glm45v-fp8-aug12-commit.html)也换链接并补框坐标说明，但该说明已经出现在窗前 BF16 卡第 92 行；两处提交均只改 README，不是新权重或接口首发。 |
| MiniMax | [官方 News 页面](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2025/08/_sources/daily-20250813/minimax-news-index.html)加载[公开分页模块](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2025/08/_sources/daily-20250813/minimax-news-module-7012.js)，使用 `/api/news?page=N&locale=en`；[第 5 页](./minimax-news-en-p5.json)末尾 8/22，[第 6 页](./minimax-news-en-p6.json)六条依次跨过 8/12 BJT，[第 7 页](./minimax-news-en-p7.json)从 7/14 开始。核 [8/11 竞赛原帖](./minimax-agent-challenge-20250811.html)是活动而非算法、[8/7 Speech 2.5 原帖](./minimax-speech25-20250807.html)为另一发布切片、非当窗。这个 News 目录并未列出 Speech 2.5，不能代表全部技术博客。[中文 News 8/9 回放](./minimax-cn-news-20250809.html)只界窗前，缺窗后技术目录；Research/Agent Tech 按原来的受阻处理。 |

## 给非作者的入口

- 六个正选的行与正文一一对应，[首批四项的原证索引](HANDOFF_AUTHOR_20261123.md#首批作者正文)复用，不重开准入。此轮请只查上述尾批数值/证据边界与 Books 处置、重要修订覆盖和仍缺机构源。
- [后批五项](INDEPENDENT_ENTRY_20261123.md#后批五项准入--08-12-bjt)已经非作者准入；作者按以下精确位置归并证据。现有外缺、旧版本隔离和不采用依据沿用日报 §2/§5。

## 后批五项正文入口

| 条目 | 必核原件及新增反侧 | Books 处置 |
| --- | --- | --- |
| 06533 | [§3.4 固定预算及回路](06533v1.html#S3.SS4)、[§4.3 与 Tables 5–6](06533v1.html#S4.SS3)。UniMix/AdaptMix 的宏平均 token/word 同为 1.97，且平均 perplexity 103.39/104.28；Malayalam 与 Punjabi 异向。20 次重新训练是总费用，不是 20 次轻量评分。 | Ch11 只加上一轮切片反馈给下一轮采样，冻结已有训练曝光/评价分责。 |
| 06753 | [§III-B 数据布局](06753v1.html#S3.SS2)及 [§IV-C](06753v1.html#S4.SS3)、[Fig. 8 原图](06753v1-fig8.svg)。固定批量和机器后对照仍改变位宽与运行时；dummy 和真 QAT 分列，数字不绑定同精度。 | Ch44 有真实消费者和完整验收，CPU 图只是有限例证，仅报告。 |
| 06974 | [§3.2 变换及其导数](06974v1.html#S3.SS2)、[Fig. 3 原图](06974v1-fig3.svg)、[Table 4](06974v1.html#S4.T4) 与 [Table 5](06974v1.html#S4.T5)。已收敛浮点开始训练，名义一位只交导出；原模型与低位模型的任务反退及尺度单独对照都保留。 | Ch28 只加同一软变换的前后向过渡，不重复 MSQ 的逐级离散降位。 |
| 07375 | [§3.2 交错](07375v1.html#S3.SS2)、[Table 3](07375v1.html#S3.T3) 与 [§4 的续段验证](07375v1.html#S4)。从回合首块开始交错，文本损失和时机不能用最佳总分隔离；转录 judge 与 turn-taking 相关不是真实首包或打断。 | Ch23 已分责文字时序与 runtime 播放/取消；离线结果仅报告。 |
| 07675 | [§II 错配代理](07675v1.html#S2)、[§IV 离线观测](07675v1.html#S4)、[§V 更新](07675v1.html#S5)、[Fig. 2 原图](07675v1-fig2.png)。图 2(f) 平均 15.5/29.2 次切换，图 2(c) 仍有略高 regret；运行时间列不是生成 API 时延。 | Ch45 只加缓存政策影响成本观测、刷新新项需重填，不新开风险章或替代正确性门。 |

三个[拟文与相邻位置](BOOKS_PRE_20261123.md)均按授权落入实际 owner，已过[非作者实际 POST](INDEPENDENT_BOOKS_POST_20261123.md)；DAY 未签。
