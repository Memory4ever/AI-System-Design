# 2023-12-07 Daily：Cross 四项独立准入

复核者：Pascal（非本日作者）。只核 [FOLLOWUP 的 Cross 提议](FOLLOWUP.md#cross-主题筛选)和两条代表排除；不复核用户已领的 #441/#475/#528，亦不签 §6。

北京来源日 2023-12-06。独立对读 [04:32:53Z](https://web.archive.org/web/20231206043253id_/https://arxiv.org/list/cs/new) 和 [15:17:16Z](https://web.archive.org/web/20231206151716id_/https://arxiv.org/list/cs/new) 两份已取原榜，627 个位置，两份的四个候选及两条排除的编号、arXiv ID/Cross 类别一致。复取具名 DOI 均为 `arxiv.content / findable`，登记 UTC 分别为 [#374 02:15:53](https://api.datacite.org/dois/10.48550/arXiv.2312.02277)、[#381 02:18:50](https://api.datacite.org/dois/10.48550/arXiv.2312.02401)、[#391 02:23:39](https://api.datacite.org/dois/10.48550/arXiv.2312.02605)、[#396 02:27:06](https://api.datacite.org/dois/10.48550/arXiv.2312.02753)；匹配本窗 arXiv 事件，不用 Cross 栏单证全球首公开，也不把登记当精确公告时刻。

| 原榜与精确版本 | 独立准入及采用限制 |
| --- | --- |
| #374 [ALEXR v1 §§3–5、6.3、7](https://arxiv.org/html/2312.02277v1#S4) | **准入。** 对有限和耦合复合目标，用抽中的块更新对偶、以近端步骤更新原变量，不把每步换成全块或另套内层循环。§6.3 的 CVaR 比较须区分单步 oracle 成本与达到精度的迭代数：SMD 迭代界较优但单步 `O(n)` oracle，ALEXR/OOA 在该比较为 `O(1)`；ALEXR 对 OOA 的迭代优势仍取决于条件。§7 下界限定所定义的一阶分块随机算法、特定实例和内批量，不证任意非凸优化、RL 或训练墙钟。 |
| #381 [Harmonizing Global Voices v1：检测](https://arxiv.org/html/2312.02401v1#Sx3.SSx2)、[人评方法](https://arxiv.org/html/2312.02401v1#Sx5.SSx2.SSS0.Px3) | **准入，仅防御评价。** 模型对谁的违规标签更贴合与当地审核者偏好哪条解释须分验。分类用内部预筛后的 podcast 片段，主要有美、英、澳、加标注；澳洲数据上本地模型 AUC 0.918，英国模型 0.925，作者未认定澳洲本地模型显著更好。解释评测每个主地区 20 条，审核者盲排本地与三种外地模型解释；英美各 3 人、澳加各 2 人。不移植具体内容案例，不从地区解释偏好推出统一政策正确、开放域误报率或部署安全。 |
| #391 [Accelerating Learnt Video Codecs v1 §§II–III／T I–II](https://arxiv.org/html/2312.02605v1#S3) | **窄准入，限 Ch23 相邻的传输 codec。** 结构剪枝用可衰减梯度代理，受同一全局稀疏目标约束；阶段选中层做蒸馏，并非把各子模块独立剪后接受拼接。T I 的 DCVC-HEM 75% 目标稀疏下，MAC 2.55T→0.84T，HD P 帧 519→265 ms（RTX 3090，含 i7-12700 算术编码、不含磁盘 I/O），UVG/MCL-JCV 分别少 0.24/0.29 dB BD-PSNR 且 BD-rate 多 10.9%/11.51%；不能写成码率也改善或吞吐同倍率。T II 的全蒸馏在 25% 时略优于自适应逐层（0.89% vs 0.90% BD-rate 增量），不报全面支配。仅比较像素码流的 decoder，不作 VLM tokenizer 或生成潜变量证据。 |
| #396 [C3 v1 §§2–3、5.1–5.2、6](https://arxiv.org/html/2312.02753v1#S5.SS2) | **窄准入，限 Ch23 相邻的传输 codec。** 逐实例拟合并非 C3 首创（COOL-CHIC 已有）；新对照是量化感知优化与视频局部上下文配合轻解码的工作点。UVG-1k 的 7 个 HD 视频以 RGB PSNR 评估，约 4.4k MAC/pixel 与 VCT 率失真相近，较 HiNeRV/MIMT 率失真仍差；MAC 不是该组视频的真实解码时间。V100 上不同补丁／配方约 29–457 秒/千次优化，不是同尺寸倍率或完整编码时间。可讨论一次编码、多次播放的摊销，不声称达实时或可直接替换模型内部 codec。 |

代表排除：[#383](https://arxiv.org/abs/2312.02430v1) 的确是指定随机控制定理及证明的反例，不是无实质变化；但没给出本项目能消费的模型、控制接口或部署方法，仅保原题定位，不复用为控制安全结论。另核 [#400](https://arxiv.org/abs/2312.02828v1) 题摘，含偏差、无统一方差上界和异步条件的随机逼近结果并非通用训练配置对照；不外推 Adam 或流水线，不妨碍 #374 对具名 GDRO 目标的窄采用。

四项可进入作者证据与最终 Books 判断。这份回执不关闭 New、Replace、机构渠道或全日覆盖。
