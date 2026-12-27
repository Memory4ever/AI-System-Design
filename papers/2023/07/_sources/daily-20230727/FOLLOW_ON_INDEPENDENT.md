# 2023-07-27：后批证据、实际书稿及日级复核

复核者：主协调者（非本日报与两段书稿作者）。

- **#99 CQNV / #111 ODM：** [CQNV v1 Tables 1–3](https://arxiv.org/pdf/2307.13295v1#page=4) 同 1.1 kbps 两种码分配的 ViSQOL 3.123/3.030，跨过 3 kbps Encodec 的 3.083 反侧；标准码量不等链路费，MUSHRA 不等该自动指标。[ODM v1 Tables 4/5](https://arxiv.org/pdf/2307.13337v1#page=8) 同 215.1T BitOPs 的 30.97/31.49，原 FP32 32.10；PSNR 和代理算量都不能变成执行吞吐。两项沿 eess 同 ID 去重。
- **#301 低秩价值函数：** [v1/v2](https://arxiv.org/pdf/2201.09736v2#page=12) 定点比 §V-D，DQN batch 1/32 和回报曲线确为新增证据，不是墙钟或每样本成本。v2 Eq.26 仍呈负号，与 Bellman 定义不合，正文隔离一致性，不采给 model-free 或多动作设置；旧 SVD 示例不重算。
- **实际 Books 写后：** [Ch49 QuIP 段](../../../../../books/part-05-inference-system/49-tensorrt-llm.md#未来补偿能力决定当前舍入的代价)位于 SchurReplay 后、Kernel 成本前，只保有限格夹紧可能翻转排名与有约束随机分支；[Ch22 RetNet 段](../../../../../books/part-02-model/22-long-context.md#将历史压入状态先定义读写再讨论容量)位于有序 scan 与有限卷积之间，只保块首状态、块内遮罩和可测的因果反侧。两段各有唯一正文记录，实际两侧均读回；无实验实现、低精度等价或推理加速的扩张。结论通过。
- **来源与排除：** 独立提取同窗 CS 两份 463、eess 66、stat 77 与各尾 ID；RSS 1,487 条只有联合声明，Meta 垫日 3 条复到目标 UTC 范围 0、GLM/GLM2 两仓 1/3 个变更保 README/表口径、Seed 英语 Blog 年筛真末页。#233 的 GH Archive 公共 PushEvent 时间与当前窗不同，HEAD 的早 README 已有同核心；#112 和 #176 缺能消解正式公开日的原件，不用于候选、Books 或覆盖保证。核 #18/#70/#195 的不同范围/贡献排除及 #308/#380/#428/#445/#446/#451/#455 重要版差，撤回版本不用于证据；不扩大到完整分类/机构年表。
