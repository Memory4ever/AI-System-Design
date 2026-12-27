# 2023-07-13：第二批三项证据核验

复核者：当前协调对话，非 07-13 报告作者。复核对应 [07-12 公告](DISCOVERY.md#公告恢复) New #112/#253 及 Replace #385；不代替其余排除和机构来源的整日复核。按实际榜位同版复查，没有移动日期。

- **#112 [Text-to-SQL v1 §§4.2–4.5](https://arxiv.org/pdf/2307.05074v1#page=9)：通过。** Table 1 的 85.0 EX / 83.2 TS 是 Text-davinci 的 pipeline，不能换成 GPT-3.5-turbo 的实跑结论。Fig. 2 的移除简化对照仍作直接样本检索，另一支才移除 revision；Fig. 3 多轮代价不是一次调用。Spider-DK 的 TS 缺值、最易人口弱于 SQL-PaLM，不拿单表替数据库安全或通用执行正确率。只报告。
- **#253 [My3DGen v1 PDF §4.1–4.4](https://arxiv.org/pdf/2307.05468v1#page=6)：通过。** 实取确版 PDF 而非标题错误的 HTML 文本；Table 1 在同对称项下列 0.199 vs 0.157 LPIPS；Table 3 单列测试锚点插值 0.622 vs 0.643，不垫用 Table 2 同训练锚点的值。0.6M 与 31M 是适配规模，不是模型总大小。任务对照不能认证任意人脸、任意新视角或新场景真实几何。仅报告。
- **#385 [Directed Diffusion v1 PDF](https://arxiv.org/pdf/2302.13153v1#page=7)→[v2 PDF](https://arxiv.org/pdf/2302.13153v2#page=9)：通过。** 旧版已展示滑窗移动提示位置；v2 Fig. 5/9 才明示已合成 latent 的分离、搬移及继续去噪，不是换 prompt 从同一起点全部重采样，或新训练 adapter。城堡展示只能支持局部有限外观保持；小场景、多物体/放置不可保证，动作正确或真实几何未验。只记重要修订，不给家族重复评分。
