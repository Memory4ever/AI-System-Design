# 2023-12-19 Daily：两项 Books 写前复核

复核者：主对话，非当日报正文作者。仅核来源窗 2023-12-18 BJT 两项准确版本及章节，不签 §6。候选身份与当日榜沿 [独立首准入](CALIBRATION.md)；DeepMind 的 12-15 目录与独立正文公开凭据仍分别标注，不把现页书签当首发钟，也不改其他日期。

- [Faster Diffusion v1](https://arxiv.org/pdf/2312.09608v1) §§3.1–3.3、Figs. 4–5、Tables 1/3–4：复用的是当窗早期架构下的 encoder 层级特征；仍消费 decoder，近似按组并行不是精确保持旧跨步依赖。COCO 2017 10K/SD-DDIM50 的同九个 anchor，均匀 II `21.54`、非均匀 II `35.25`、非均匀 IV `21.08` FID；这是反对“把 anchor 计数当质量控制”的实证，不证明所有非均匀都更差或归因给某一次单独刷新。Table 4 的初始噪声注入另分，不混入静态刷新结论。`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24 Cache 误差](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#cache-误差是沿生成轨迹演化的状态)已有沿轨迹漂移、分别选刷新位置、质量/路径成本和全量退路；本次只是旧 SD 具体样本。保日报、不重写书稿。
- [Challenges v1](https://arxiv.org/pdf/2312.10029v1) §3 两定理、§4.1/Fig. 2、App. A.2。目标可有同损失而含不同读出的解；第二个数学结果仅在作者对称化目标，构造存在不保证固定线性探针能表达任意函数。Chinchilla/IMDb 受控干扰使真实标签成绩约随机，部分 CCS 种子却能精确读出无关 cue，表现有双峰；这不是所有现有探针失效或任何内部表征不包含真值的证明。`PLATFORM-EVALUATION-SYSTEM` [Ch66 正确性 sensor](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#正确性-sensor-的特征不是独立真值)已有一般“特征不是证明”，可补一致性目标为何没有选中真值的局部反例，以及将目标标签与无关属性分开变化、分别核验的工程检查。仅一段，不给普适裁判保证，保独立真值/Unknown，以及持出回归和标注费。

未运行代码、CCS 或扩散推理。实际 Ch66 写入另交非作者核；Faster Diffusion 此轮无写入，自动状态不代最终验收。
