# 2025-03-07：两段 Books PRE 候选

这是写前稿快照。两项已获明确 PRE，后按批准范围各写入一个段落；下文保留写前文字和原肩位，不作写后复核回执。实际 [Ch38](../../../../../books/part-04-training-system/38-pipeline-parallel.md#interleaving-为什么引入-virtual-stages)采用定性对照并保 Fig. 9 链接，[Ch23](../../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#局部可读全局正确与风险代理)明确先筛整体视觉注意量，再筛非 sink 比例。两处实际写后结论见[独立复核](INDEPENDENT.md#ch38-和-ch23-单段写前复核)。

## ChronosPipe：Ch38

Owner：`TRAIN-PIPELINE-PARALLEL`。位置：[Ch38 的 Interleaving 小节末尾](../../../../../books/part-04-training-system/38-pipeline-parallel.md#interleaving-为什么引入-virtual-stages)，紧接当前第 142 行，置于第 144 行小节标题之前。核对本章已暂存/未暂存差异：新增 SkipPipe 位于后部路径近似段，不触及本位；[03-05 PipeOffload](../daily-20250305/BOOKS_HANDOFF.md#pipeoffload--train-pipeline-parallel--ch38) 尚未写书，计划位置是之前 1F1B 小节的生存期段末，且只讲给定时序下按峰值挑可按时回取的卸载子集。此处只讲重排 virtual chunk 的产消时间改变峰值，回取仅作为选择边界；[03-06 Chunk Flow](../../06/README.md) 为已有覆盖，不要求写入。未发现这两个肩位的其他日报写入，不代表取得共享章写权限。

**上肩（原文）：** Interleaving 不是免费把 bubble 归零；收益依赖 micro-batch、virtual stage 数和 communication/computation 比例。

**候选正文（一段）：**

即使 micro-batch 数和 virtual stage 数不变，也不能只按 bubble 选时序。若浅层 chunk 很早产生激活，却等到更晚才完成反向，多份激活会在同一设备上叠成峰值，短 bubble 并不会缩短这段等待。另一种同步调度先重排各 chunk 合法的前向和反向次序，减少长寿命激活的同时驻留，再把适合重算的浅层激活留到反向前重建；若选择卸载，仍须在消费前取回，并与原有流水线通信争用带宽。[ChronosPipe 首版](https://arxiv.org/html/2503.03182v1#S6.SS2)的 PP8/TP8 对照中，同为名义 50% 重算时，重排结合重算保留的激活少于 1F1B；再加入卸载的整套配置，激活与模型状态占用为该基线的 64.6%，吞吐为 97.58%。这说明在该 32 GB HBM 设置下可以用少量吞吐换容量，不等于重排单项提速，也不证明完整训练同收敛。应把每个 chunk 的最后消费者、反向依赖、P2P 等待和回取截止点放在同一条时间线上；如果通信不能重叠、回取错过消费或重算推迟完整 step，原 1F1B 加本地 checkpoint 仍是合理选择。<!-- source-family:SF-2025-ARXIV-2503-03182 -->

**下肩（原小节标题）：** `## 分块、保存与重算怎样共同选择`。其首段开头为“当长序列的主要计算落在无参数的 Attention 核，继续整层切 stage 会让这部分仍主导填充与排空”。那里接下一问题：如何改变切分单位，不重复这里的既定 chunk 调度。

## Visual Attention Sink：Ch23

Owner：`MULTIMODAL-REPRESENTATION`。位置：[Ch23 局部可读、全局正确与风险代理](../../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#局部可读全局正确与风险代理)当前第 5056 行起 DIYSink 段后、BOS 方向干预段之前，即 `SF-2025-ARXIV-2510-08510` 注释与“多模态特殊token的sink还可能在适配中形成”之间。当前 Ch23 的 UniTok/配对条件 KL 未提交改动在别节；03-05 AdaptVis 是仅报告，03-06 KiVA/MuCR owner 为 Ch66；未在本位发现其他日报改动。此处不新增 sink 分类或通用 attention 优化，只说明如何检验视觉位置是否真正影响语言读出。

**上肩（原文定位）：** “视觉高范数候选进入语言模型后，还要追踪它来自哪里、由谁读取，而不把所有attention sink当成同一种状态”；段末 source-family `SF-2025-ARXIV-2510-08510`。该段讲来源、分组和位置，不检验被读视觉边的贡献。

**候选正文（一段）：**

分清来源之后，还要分清“权重大”和“对文字输出有用”。某个图像位置可能被文字查询分到很大权重，但乘上 value 并经过输出投影后，写回 residual stream 的贡献仍小。不能用另一张热图证明它不重要：可以固定模型和问题，屏蔽文字查询通向这些位置的注意边，再与屏蔽相同数量随机视觉位置比较，并直接观察 residual 写入。[Visual Attention Sink 首版的 Fig. 3](https://arxiv.org/html/2503.03321v1#S4.SS2)在 LLaVA-1.5-7B 的 POPE 设置中报告，遮住按基座异常维度识别的 sink 影响小，遮随机位则退；随机位置逐层独立抽样，因此只把它当该比较下的反证。把部分权重转给非 sink 图像位置也必须限定在按图像读入比例选出的 heads：论文 Table 4 中不选 head 的对照未得到有效输出。这里改变的是读边和权重，不是删除视觉 token 或释放 KV；更换基座、层或输入类型需重验识别阈值、任务结果和执行开销。出现原任务退步时保留原 attention 与独立视觉证据校验，而不是把 sink 检测变成默认压缩。<!-- source-family:SF-2025-ARXIV-2503-03321 -->

**下肩（原文定位）：** “多模态特殊token的sink还可能在适配中形成，而不是只有预训练BOS这一处。”段末 source-family `SF-2025-ARXIV-2510-22603`。下文解释另一种 sink 来源与方向干预，不承担视觉边的遮蔽对照。

## 不提交 Ch26 的理由

[Ch26 Safety envelope](../../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#safety-envelope)已经写明独立控制权限、软 reward 不等 hard shield、低风险计数与任务成功要联合验收；并在 SafeVLA-Bench 段落实全集/成功且违例/成功条件违例的分母区别。SafeVLA 的确有单独期望累计 cost、乘子更新和阈值反侧，但证据限 AI2THOR 模拟，不能改变现有 controller、硬界或实机验收判断。二次判断为仅报告其训练分支和反侧，不占 SafeVLA-Bench 或 03-05 STAR-Gen 的位置。
