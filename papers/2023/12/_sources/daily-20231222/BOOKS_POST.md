# 2023-12-22 Daily：Ch24 与 Ch23 独立写后复核

复核者：12-16～12-20 日期作者，非本日报及两处实际书稿写者。核实际落盘、[主对话 PRE](BOOKS_PRE.md)、直接相邻段和两份精确 v1；复用[已做的独立证据](EVIDENCE_RECHECK.md)，不重签准入或当日 §6。

- **Ch24 / `MULTIMODAL-GENERATIVE-PARADIGMS` / `SF-2023-ARXIV-2312-12491`：实际写后通过。** [Diffusion Serving 不能直接复用 AR Token Queue](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#diffusion-serving-不能直接复用-ar-token-queue)实际新增交错批次一段。[StreamDiffusion v1 §3.1/Fig.2、§4.1/T3](https://arxiv.org/html/2312.12491v1#S3.SS1)确是不同图像带各自时步进入同一 U-Net，每轮各走一个阶段；三阶段举例的稳态出图不偷换单帧完成时钟。T3 同一 img2img 消融的一步 10.65/10.70 ms、四步 26.93/36.54 ms 支持该段的定性正反侧；是 100 张吞吐平均，不是排队、首帧或尾时延，书稿没有引用正文 10.98 ms 异值或宣称同质同费。近似引导、滤帧、解码器和流水填充各有不同边界。前段仍保 AR ready unit、masked diffusion 的状态/调度差异；后段仍保离线双向编辑不可偷看直播未来帧、跨 backbone 不自动兼容。现段保留串行或小批回退，不授生产实时保证。
- **Ch23 / `MULTIMODAL-REPRESENTATION` / `SF-2023-ARXIV-2312-13252`：实际写后通过。** [射线、场景网格与几何注入](../../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#射线场景网格与几何注入)实际新增标定作为深度推断条件一段。[DMD v1 §3–4](https://arxiv.org/html/2312.13252v1#S3)具体用垂直 FOV 的 `tan(θ/2)` 作条件，书稿的“垂直视场角作为条件”是接口层概括，与原件一致。训练 FOV 覆盖与部署输入是否可信分开；[附录 B/T10](https://arxiv.org/html/2312.13252v1#A2)同 DIML Outdoor 切片的估测/真值 REL 为 DMD-NK 1.490/.300、DMD-MIX 1.049/.190，约 28° 的估计误差只是该切片，不是普适阈值，书段没有采为阈值、普遍因果或安全放行。前段仍明示单图相对深度不变成真实米制，后段仍按 query-view 独立解释固定深度锚点不是真值、错误几何读口有旧 2D 路径。新增段明确保可信标定、估算、未知与回退，不因输出看似米制给控制器授权。

两条 source-family 在 Books 工作树各出现一次，未进入现有暂存差分；两章相对 HEAD 的限定 `git diff --check` 通过。未改章节、暂存区、日报正文或共享状态；未运行模型或评测，不认证运行时表现、控制安全或日级完成。
