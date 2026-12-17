# 2023-12-22 共享章节写前核验

主对话消费 [独立分批原文复核](EVIDENCE_RECHECK.md)与[作者申请](BOOKS_COORDINATION.md)。核两处实际 owner 和前后文，不改报告、不签整日。

- [StreamDiffusion v1 §3.1/Fig.2、§4.1、T3](https://arxiv.org/html/2312.12491v1#S3.SS1)：在 Ch24「AR serving 的 ready unit」与直播未来帧边界之间补交错 pipeline。统一 U-Net 仍接每图自己的噪声时步，单帧要走全部接受的阶段，稳态每轮可出一帧不等单帧一步。不搬运 RCFG/SSF/VAE/TRT 的独立效果；一轮样式的实验几乎无合批改善，无生产实时或严格等价承诺。
- [Field-of-View Conditioned DMD v1 §3–4、附录 B/T10](https://arxiv.org/html/2312.13252v1#S3)：在 Ch23「射线、场景网格与几何注入」原相对深度说明之后、query-view 几何之前，补视野作为**推断条件**和训练 FOV 覆盖与线上标定的区别。受测 DIML Outdoor 错配相对于真 FOV 明显恶化，不把实验角误差作阈值；不说单图足以确定唯一米制答案。

实际写后另由非作者核对本次落盘和相邻边界。
