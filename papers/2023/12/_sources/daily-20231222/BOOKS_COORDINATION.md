# 2023-12-22 Daily：Books 写前协调请求

本文件由日报作者整理，不是独立复核、写入授权或写后回执。只请求主线程按共享 ownership 指定实际写入者和非写入 POST 复核者；其他日期的 Ch23 / Ch24 提案不在本文件处理。

| 事件 | 已有章节的真实论点与区别 | 建议的唯一落点与边界 |
| --- | --- | --- |
| [StreamDiffusion exact v1](https://arxiv.org/pdf/2312.12491v1) §3.1 / Fig. 3、§4.1/4.3 / Table 3 | [Ch24 Diffusion Serving](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#diffusion-serving-不能直接复用-ar-token-queue) 已分责可变 denoising 进度、同 step forward 与 AR token queue。缺少的具体分支是**同次 kernel/模型调用中，队列里不同输入帧各推进自己的阶段**；一个稳态输出节奏不是一个帧的完成时延。 | `MULTIMODAL-GENERATIVE-PARADIGMS`，上述短节的同一步批次说明之后。只说模型/固定形状允许合批时，每帧携带时步、独立等待与提交；保同论文 1 步对照几乎无改善、4 步更明显，另记近似 CFG/帧跳过与小 VAE/编译不同，不授实时 SLO、对等质量或任意并发。若不能使用同一模型一次执行不同阶段或批次未装满，保原串行/小批方式。 |
| [DMD exact v1](https://arxiv.org/pdf/2312.13252v1) §§2–4 / Fig. 6 / Tables 5、7、10 | [Ch23 射线、场景网格与几何注入](../../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#射线场景网格与几何注入) 已声明单目相对深度不是米制、标定和深度是独立身份。窄差额是 **已知垂直 FOV 可以条件化预测本身；训练 FOV 扩展不等线上 FOV 已准确**，同一输出协议在错误视野条件下可退步。 | `MULTIMODAL-REPRESENTATION`，上述短节首段之后或共享 owner 指定相邻位置。论文已有 ZeroDepth 等前序做过内参条件，不把 DMD 写成首创；本例强调合并增广/条件证据及错 FOV 对照，保长视野分布外失败，不授单目绝对深度唯一真值；FOV 未知或失配时别输出已认证米制结论。 |

首批[非作者已核](EVIDENCE_RECHECK.md)。StreamDiffusion Table 3 的 1 步 img2img 10.65／10.70 ms 与 §4.3 正文第一项写 10.98 ms 的差，以表中受控行比较；书稿机制不需发布这组速度。DMD Table 10 的 DIML Outdoor 确版反侧：真值 FOV 换估计值，NK .300→1.490、MIX .190→1.049；约 28° 为该切片的估计误差，不是产品阈值。拥有关联张量坐标或扩充训练视场都不能代替本次 FOV 资格。

待办顺序：主对话独立决定实际书稿位置和授权写入者；保存后由非写入者复查实际段落、两侧正文和来源标记，再由报告作者同步处置、由非作者签 §6。未完成协调不把暂缓伪装成外部不可得。
