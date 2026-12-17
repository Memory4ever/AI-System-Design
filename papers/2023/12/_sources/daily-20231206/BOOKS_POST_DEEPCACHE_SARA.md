# 2023-12-06 DeepCache / SARA-RT 独立 Books 写后复核

复核者：本对话（非本日报作者，未写这两段 Books）。范围限于 [写前回执](BOOKS_PRE_DEEPCACHE_SARA.md) 授权的实际正文、紧邻内容与精确原件，不代日报 §6。

结论：通过

## DeepCache｜Ch24

- 实读 [Cache 小节首段](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#cache-误差是沿生成轨迹演化的状态)。[v1 §§3.2–3.3、式 (4)–(6)、Fig. 3](https://arxiv.org/html/2312.00858v1#S3.SS3) 为完整前向缓存较深的上采样块输出；中间步用当步输入重算浅路径，与旧深层输出合流后继续当步更新。书稿正确区分少走去噪步和同一步少算网络分支，未把复用写成整步跳过、轨迹不变或质量无损；浅层成本、缓存间隔和原少步采样器的退路均在段内。
- 紧接的 Block Caching 仍保按块刷新、另训随时间变化的通道缩放/偏移，以及同一 LDM-512/DPM 下无缓存少步、仅缓存、缓存加校正三路的受限 FID 对照和费用。与 [既有写后回执](../daily-20231208/BOOKS_POST.md) 对读，原论点未被 DeepCache 接管；下一段 FRDiff 仍另分直接复用完整预测与部分重算。没有把三种方法折成同一个缓存快路径，也未把 PRE 的实验数字搬入章正文。

## SARA-RT｜Ch26

- 实读 [提前退出小节末段](../../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#提前退出须区分视觉前缀动作专家和去噪步数)。前段是 DySL-VLA 的跳层与触发重算；本段补保留层数和动作接口、替换视觉编码器内部注意力并用任务数据重新适配；后续小节转到 Action Diffusion 的复用状态。落点没有把注意力替换写成删层、等价 kernel 或去噪步数变化。
- 独读 [v1 §§II-C、III](https://arxiv.org/html/2312.01990v1#S2.SS3) 与 [§IV-B、Table I](https://arxiv.org/html/2312.01990v1#S4.SS2)：RT-2 实验改 PaLI-X 的视觉 ViT，未试 fuser；相同单帧、旧 tokenizer、196 个视觉 token 时，作者报告 TPU 控制器前向 53.2→45.7 ms。三帧加新动作表示是另一设定；固定接口也不保证动作输出不变。书稿未把 §III 的有条件近似结论写成部署 ReLU 变体的精确等价，没有将控制器前向当作整闭环时延或安全证明，并保留真实任务回归不合格时退回原 attention 与控制路径的边界。

工作树快照：两条正文的 source-family 标记各只出现一次。段落（含末尾换行）的 SHA-256：DeepCache `58c36c8bb6e6faf19355547c8aaa0a60a6a6e467672f89353ca780c5d13c853e`；SARA-RT `32ae01824e4fe2d3188d4da3a67963fb1620671ed88aca1af6d40cde3529cb0f`。本回执不复核其余候选或全日来源覆盖。
