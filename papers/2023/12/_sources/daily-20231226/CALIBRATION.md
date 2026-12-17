# 2023-12-26 Daily：首批独立准入校准

复核者：`01a25b22-0d3a-7032-a3dc-dc7be61cbeec`（独立作者组，负责 12-21～12-25，不是本日作者）。
检查时间：2026-12-09T22:15:24+08:00。
结论：首批贡献判断可继续；**日期推导有三处须修正，InternVL 首正文归属须定点厘清**。这是对 [DISCOVERY 首批](DISCOVERY.md) 的校准，不是最终 §6 复核；不签证据深度、Books 或报告完成。

## 窗口与实际覆盖

- 报告日 2023-12-26，来源窗为 12-25 BJT，即 UTC `[12-24 16:00, 12-25 16:00)`。按 [2023-12-19 日程原件](https://raw.githubusercontent.com/arXiv/arxiv-docs/f5ae15ba6afd7151d45e950355595a2fc0875458/source/help/availability.md)，12-24 周日 20:00 EST 是本窗 09:00 BJT 正常槽。12-25 周一 EST 假日影响 12-26 BJT，不否定本窗真实公告。
- 独立重放 [05:02:28Z](https://web.archive.org/web/20231225050228id_/https://arxiv.org/list/cs/new)、[15:48:05Z](https://web.archive.org/web/20231225154805id_/https://arxiv.org/list/cs/new)，两份均 HTTP 200，三个标题均为 Mon, 25 Dec 23。提取到相同的 510 个序号/ID 序列，新稿 1–309、交叉 310–349、修订 350–510；本页没有下一页。这是一期 CS 榜，500 余条不等于逐项题摘资格已审、跨机构已覆盖或其他分类全部覆盖。
- 独立执行 [DataCite 本窗查询](https://api.datacite.org/dois?query=doi%3A10.48550%2Farxiv.2312.%2A%20AND%20registered%3A%5B2023-12-24T16%3A00%3A00Z%20TO%202023-12-25T16%3A00%3A00Z%7D&page%5Bsize%5D=1000)，得到单页 772 个 DOI、登记集中在 12-25 02 UTC 时段；只是登记人口。主题词分组和新命名标题补检符合合同边界；仅核了已记录样本，尚未核全主题停止点、重要修订、机构目录或触发源。后续可复用同一榜和已校准身份，不要把 772 条当逐项关闭队列。

## 须修正

1. **InternVL、Parrot 不是有效的登记组合阳性。** 两者精确 v1 分别在 12-21 13:59:31 和 13:46:46 EST 提交，均在周四 14:00 前。最早 12-21 20:00 EST = 12-22 01:00Z 首槽，至 12-25 的 DOI 登记上界跨 BJT 日。新稿榜 #40 / #37 仍确认 12-25 arXiv 公告；保留准入理由但把日期依据改为实榜。真正的组合阳性是 CAD、OT Attention、Pangu-Agent：独立抽取三个精确 DOI 的 `arxiv.content/findable`、唯一 v1、`registered`，算得下界 12-25 01:00Z，上界依次 02:20:54Z、02:32:38Z、02:34:00Z，与当日实榜一致。
2. **WaveCoder 的最早界还要提前一天。** 12-20 09:02:29Z 是周三 04:02:29 EST，最早 12-20 20:00 EST = 12-21 01:00Z，不是 12-22 BJT。至 12-25 登记仍跨日，已由新稿榜 #9 关闭 arXiv 公告日的悬项；首批表中的“待恢复”应注明被后文替代。
3. **InternVL 首正文未因实榜而自动闭合。** [作者站](https://internvl.github.io/blog/2023-12-12-InternVL-1.0/) 显示名义文章日期 12-12，同时明确列权重 12-22；[网站仓库](https://api.github.com/repos/InternVL/InternVL.github.io) 的创建时间是 2024-05-14，故当前站页版本不是同期发布原件，既不能拿页眉确认 12-12，也不能排除迁站前的原文。[原 artifact 历史](https://huggingface.co/OpenGVLab/InternVL-14B-224px/commits/main) 12-22 初始版本的 [README](https://huggingface.co/OpenGVLab/InternVL-14B-224px/blob/56dcc06884ee08b9991b46fa8de2cd9bb01dc70f/README.md) 仅许可，[12-23 README](https://huggingface.co/OpenGVLab/InternVL-14B-224px/blob/253108a079b1f5ba8a10772447d43b04418d0a49/README.md) 是用法示例。按正文/权重分事件，先定点找同期已经公开的完整同核心正文；不能直接以 repo 创建、权重上传、当前博客页眉或提交日搬移论文归属。
4. **Hazards 的首发另有确定窗外依据。** 新榜 #250 与 [OpenReview 官方同题同作者档案和 PDF](https://openreview.net/forum?id=QbXf5BqyXp) 一致，OpenReview 标示 10-23 公开、11-28 修改，摘要同核心风险与治理取舍；本次不再记首次公开。不能仅因非实证排除风险论点；若实质修订带来新部署约束才另开，本次题摘未见此信号，不保存操作细节。

## 准入与代表排除

- 核了 DISCOVERY 两表共 **14 项拟入选的题名、同窗新榜身份与完整题摘**（版面题摘与可开的精确 v1；论文的完整验证留后续）。同意 Parrot（训练数据与过滤代理的错配）、CAD（复现范围与质量/额外前向折中）、OT Attention（有界正则与长度变动条件）、Pangu-Agent（可训练决策模块）的贡献门槛；InternVL 的权重/首正文待分事件，不否定递进对齐及视觉骨干复用这一贡献理由。
- 同意 WaveCoder（构造/检查角色与任务覆盖）、BIPIA（只审授权隔离与防御局限，不记录攻击实现）、Deep de Finetti（条件下的隐主题解释）、VCoder（额外感知输入与评估身份）、Generative AI Beyond LLMs（文本瓶颈排序不直接迁移）、Non-Denoising Diffusions（不同构造路径）、CUT（反馈粒度）、Turbulence（有判分器的变体测试）、NPHardEval（分层与刷新而非用复杂度代现实实例难度）的准入。不是认可作者结果或认可所有章节定位。
- 抽核五个排除样本，覆盖范围外的中子通量项目、仅综述的 RLHF、未跨越玩具验证的 Equivariance、未分离机制增量的 Aurora，以及上述需必核的 Hazards；支持前四项排除，最后一项以先前正文为主判据。不把五项抽核称所有排除均复核。
- YAYI 2 仍是定点待判，不在已校准候选数。未收口剩余候选、修订与日级机构入口；以后仅复核新增或受更正影响的部分，未变化的首批贡献理由不重校。
## 追加三项独立准入

复核者：Codex `01a25b22-0d3a-7032-a3dc-dc7be61cbeec`，非本日报作者。仅核 [追加候审](DISCOVERY.md#抽检替换段与追加候审) 的三个事件，复用既有 arXiv 批次和分类边界；不签 §6。

| 条目 | 原件、日期与准入 |
| --- | --- |
| [YAYI 2 v1 · §2.4.3](https://arxiv.org/html/2312.14862v1#S2.SS4.SSS3) | **机制够门槛，但全球首正文归属暂隔离。** 数据配比在训练前编码进全局文件索引并按设备分配；改变静态、动态内容的索引频次只支持机制，未给等训练预算消融，不能保证每步 token 比例、恢复后重放一致、吞吐或减少幻觉。#286 证 arXiv 公告在 12-25 BJT；[版史](https://arxiv.org/abs/2312.14862v1) 12-22T17:34:47Z 是提交，按同期常规日程下界 12-25 01:00Z，[精确 DOI 登记](https://api.datacite.org/dois/10.48550/arxiv.2312.14862) 02:33:38Z 与实榜一致。外部较早线索实际核到：作者 [12-21 中文确版](https://raw.githubusercontent.com/wenge-research/YAYI2/6bdd4bea91c040fcf79dd57c84455f6526e76d90/README.md) 仍称技术报告待出，[12-25 中版](https://github.com/wenge-research/YAYI2/commit/18476e86236769940cbd6ed1817c7717de1cc3fc.patch) 与[英版](https://github.com/wenge-research/YAYI2/commit/4a9a407dfaddf2a544a105172013ee99f1b3d60d.patch) 才把这句替换为 arXiv 链接；[公开推送记录](https://data.gharchive.org/2023-12-25-2.json.gz) 34392562366 / 34392583922 分别 02:14:26Z / 02:17:03Z。作者 [2024-01-12 补记](https://github.com/wenge-research/YAYI2/commit/e5fe71a8f0410b02bf09d992f42bbabe008b0ee2.patch) 宣称 12-22 已发布，却只指向同一 arXiv 记录；没有当时承载机制的独立正文。另[作者 12-25 官文](https://www.wenge.com/cityMini/site/a/202511/19/details_53_4626.html) 回顾的 12-15 是模型发布，不披露本项索引细节。故不把回顾日期当正文证据，不挪日期、先不计首发；获得作者同期 12-22 正文/有效快照或能解释回顾日期与精确版对应的官方说明再重开。 |
| [Qwen GPTQ #863](https://github.com/QwenLM/Qwen/pull/863) | **准入为局部产物兼容变更。** 官方 PR 12-25 10:58:54Z 已公开，12:24:58Z 合并 main，确版 `ea86f613...`。两个 README 和一份脚本是改动范围；确版脚本以 Qwen 对话格式制作校准数据、委托现有 AutoGPTQ、输出 safetensors 和 tokenizer；合并 LoRA、复制匹配的模型/生成配置与调整权重文件名仍是文档的手工交接，不存在代码自动识别所有 loader 的证据。所指 [AutoGPTQ #495](https://github.com/AutoGPTQ/AutoGPTQ/pull/495) 当窗只是已公开的兼容 PR，2024-01-26 才合并；不能默认 Docker 所 pin 的 0.4.2 有此修正。建议就本次发行约束核脚本、依赖、产物与 loader 身份；不采新量化方法、无损、加速或已跑通结论。 |
| [Qwen-VL-Plus MathVista](https://github.com/QwenLM/Qwen-VL/commit/a02e349d563e3b7e0790771e1f86e69759c1d7f6.patch) | **代表排除，保留文档纠错信号。** [GH Archive](https://data.gharchive.org/2023-12-25-9.json.gz) 公开 PushEvent 34396881696，2023-12-25T09:55:44Z，`refs/heads/master` 的 head 与补丁相同。README 一文件五加五删：除 41.0→43.3 的 MathVista testmini 单元格，还改 OCR/分辨率/推理描述与 Seed-Bench 名称；pixel-only 说明未改。没有模型、数据切片、evaluator 或重测依据，不能采改后分数或推断模型变化，也不另列发布家族。以后有确版评测/更正说明才定点重开这一单元格。 |
