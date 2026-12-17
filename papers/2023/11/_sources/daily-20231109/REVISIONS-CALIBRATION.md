# 2023-11-09｜六项修订与 #214 的非作者独立回执

复核者：本对话，非 11-09 作者。范围限[实际 §3–4](../../09/README.md#3-候选与判断)已列六项修订与 ChatGLM3 #214；不复核 New、Cross、未入表修订、其余机构或共享 Books，不签整日 §6。与[作者来源发现](DISCOVERY.md)和[父子版记录](REVISION_REVIEW.md)对读。来源窗为 BJT 2023-11-08、UTC `[11-07T16:00Z, 11-08T16:00Z)`；重放 [15:17Z 同期榜](https://web.archive.org/web/20231108151700id_/https://arxiv.org/list/cs/new) 的[原件 gzip](raw/arxiv-cs-20231108151700.html.gz)，按六个 Replacement 号位和对应 ID 定点核原件，不用 arXiv 提交日代公告日。

## 六项已落修订

| 号位 / 精确父子版 | 独立判断与作者续点 |
| --- | --- |
| #470 LD4LG [v1](https://arxiv.org/pdf/2212.09462v1#page=4) → [v2 表 3/4](https://arxiv.org/html/2212.09462v2#S5.T4) | **窄准入成立，正文须补速度的分母。** v1 已在连续 BART 潜空间生成并做 SST/AG News 类条件，不重计。v2 的 ROCStories 压缩对照为 1.0×/3.86×、PPL `46.8→30.6`、diversity `0.424→0.331`、memorization `0.304→0.441`。§5.2 的 3.86× 是达到未压缩 BART-Diffusion 的峰值验证 MAUVE 所需的**训练墙钟时间比**，并非单步算子、解码吞吐或通用推理倍率。QQP 的 Random、MBR-5/10 与 Oracle-5 预算及选择信息不等，不拼排名或速度。 |
| #493 Explicit Planning [v3 C.6 PDF](https://arxiv.org/pdf/2303.15714v3#page=19) → [v4 C.6/表 8](https://arxiv.org/html/2303.15714v4#A3.T8) | **通过，限评价修订。** v3 已有规划和改 proof score 的消融；PrOntoQA 最终 GPT-3.5 核验输入由扩展 theory 改为 reasoning path，与内部搜索打分不是同一个接口。CoT 基线深度 3 从 `0.57→0.72`；v4 同一表内 System A modified/original 在深度 3 `0.81/0.79`、深度 5 `0.70/0.74`，仅作点估计反向（区间重叠），不证显著或同协议收益。System B 的独立行是用 Entailment Bank 训练 verifier 后迁移；不把这行归给 System A 的一次改动。 |
| #534 ODE/SDE Training Weight [v1 §3.7/旧 MNIST 附录](https://arxiv.org/pdf/2306.02063v1#page=10) → [v2 §3.7/App. I.3](https://arxiv.org/html/2306.02063v2#S3.SS7) | **窄准入成立，正文须分清旧训练权重与新实证。** v1 不只已有脉冲时刻反例，还已用 data-driven、default、noise-driven 三种权重在 MNIST 做训练对照。v2 真正新增的是 CIFAR-10：在同 trial、同精度内固定初始化和其它超参，noise/data 两路总 score-matching loss 接近而 FID 分离，noise 也不一致优于 default。不要把不同精度或随机初值拼成单因素比较，也不把 FID 当 ODE/SDE 对独立真分布的距离证明。仅报告这个额外条件，不据此新增 Ch24 通用权重规则。 |
| #600 RMT [v3 表 7](https://arxiv.org/html/2309.11523v3#S4.T7) → [v4 表 7](https://arxiv.org/html/2309.11523v4#S4.T7) | **通过，限结果更正。** ADE20K RMT-B + UperNet 同列为 83M/1051G，mIoU `51.5→52.0`；RMT-B + FPN 为 57M/294G、`50.4` 不变。未见本行有配套重跑说明或不确定性，不把同列修数说成新机制、统计优势或确定的复现收益。 |
| #633 LITE [v1 §5.5 PDF](https://arxiv.org/pdf/2310.18581v1#page=9) → [v2 Fig.1/B.8 表 4](https://arxiv.org/html/2310.18581v2#A2.SS8) | **通过。** v1 已有 7B 的 `37.86%`、中间监督/置信早退和普通指令微调的质量反侧；v2 真新增 13B 四数据集 `43.60/45.62/50.84/45.35%`（均值 `46.35%`，对本模型末层），以及对应选定层阈值。普通 IT 的新版案例不当成反侧首证。是作者 FLOPs 估算与 Claude 评判，不是跨模型固定阈值、真实服务时延或已实现的投机核验。 |
| #638 Atom [v1 Tables 1–2](https://arxiv.org/html/2310.19102v1) → [v2 Tables 1–2/Fig.11](https://arxiv.org/html/2310.19102v2) | **通过，限结果更正。** WikiText2 W3A3 7B/13B PPL `12.86/9.10→15.07/9.29`，7B W4A4 六项平均 `61.50→61.78`、BoolQ 却 `72.05→69.79`，7B FP16 平均也由 `64.10→64.04`。Fig.11 旧有区分为实线实测、虚线显存不足区估计；保留本次精确表值，不判新 kernel、重测原因、精度普遍提高或端到端新吞吐。 |

**会议同版边界。** [LD4LG 会稿](https://proceedings.neurips.cc/paper_files/paper/2023/file/b2a2bd5d5051ff6af52e1ef60aefd255-Paper-Conference.pdf#page=8)实有同一压缩表，[ODE/SDE 会稿](https://proceedings.neurips.cc/paper_files/paper/2023/file/6a27ee6f66d13557f15f070274c51721-Paper-Conference.pdf#page=43)实有同一 CIFAR-10 段。两套 OpenReview 具名历史记录（`NKdtztladR`、`1mJQq6zYaE`，官方 API v2）返回 HTTP 403 验证页；不以今天能读的会稿、PDF 编制日期或会务月份证明当时公开。无需撤掉已证的当窗 arXiv 修订事件，也不能宣称该增量全球首次；若取到带公开时点且含同一表或实验的更早固定版本，只复核对应增量和去重。

## ChatGLM3 #214

**通过，限局部行为修复。** 实取 [GitHub PR API](https://api.github.com/repos/zai-org/ChatGLM3/pulls/214)：`2023-11-08T07:03:46Z` 公开开帖、`07:04:36Z` 合并 `main`（BJT `15:03:46/15:04:36`），只改一个文件，提案和合并归一个事件。[合并差分](https://github.com/zai-org/ChatGLM3/commit/0cfa9ab09e2711fa5c4deb0642c264d43fea6d78.diff)与[固定客户端](https://raw.githubusercontent.com/zai-org/ChatGLM3/0cfa9ab09e2711fa5c4deb0642c264d43fea6d78/composite_demo/client.py) SHA-256 `d7add713f6f4374b563388efabc451166f871209ae2e7198a33e726974e8750e` 对上：读取局部输入张量长度，在追加 history 后、调用流生成前给出两类普通消息并 `return`。按原比较符独立复算：配置/模型上限 `8/10` 时，8 不被新分支拒绝，9/10 给配置提示，11 给模型提示；`10/10` 的等号也只是通过该守卫，不保证后续还能输出 token。无需把另一路 `utils.py` 的早期修订合成同事件。静态核查，不加载模型、不运行客户端，不认证 API 错误、全局长度预算、安全保证或机构目录覆盖。

**本批处置：** 四个已落修订和 #214 通过；#470/#534 仍可窄收，待作者收紧实际 §4 文字并回看。七项合计，不含本日其它候选、来源或 Books，不构成 §6 或整日验收。
