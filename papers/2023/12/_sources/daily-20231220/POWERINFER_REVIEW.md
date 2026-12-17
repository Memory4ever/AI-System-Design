# 2023-12-20 Daily：PowerInfer 独立证据与 Books 判断

主对话非本日报作者；只核这一个家族，不代日级 §6。沿用[已验证的公开仓事件](CALIBRATION.md)和作者报道，另取 [IPADS 12-19 原稿](https://ipads.sjtu.edu.cn/_media/publications/powerinfer-20231219.pdf)读 §§4–6/Figs.4/8 与 §8/Figs.12–14/T2。

- **足够的机制证据**：离线按激活频率和资源预算把热行放到 GPU；在线活跃却未驻 GPU 的冷行由 CPU 用主存上的权重计算，传的是计算输入/贡献并需聚合，并非 DMA 这些冷权重。和定量化把模型全驻 GPU 是不同选择；活动预测直接省计算时准确性不由 cache hit 支持。原稿 §8 区分 PC-High INT4 的 13.20 token/s 平均与单模型值，不用平均作 OPT-175B 速度，亦不同于不量化平均。活动并集及 CPU 数据路径的代价会随 batch/prompt 改变；只采用作者工作负载（包括图 14 的 Falcon-40B/PC-High），不以当前 GPU、任意并发或完整 SLO 外推，未跑实现。T2 的部分任务退步也不支持摘要的笼统无损说法。
- **已有覆盖，不再写 Ch54**：[相关小节](../../../../../books/part-05-inference-system/54-gpu-memory.md#expert-是另一种按需物化单位)实际先写 CPU 能直接执行时 miss 不必变成 GPU 搬运，随后有专门的 ReLU 稀疏神经元热驻留、冷行 CPU 执行、预测漏活跃改变实际计算与同步依赖段；它还独立列出后续的 PowerInfer-2 闪存读路径。12-19 原稿支持这些已有边界，不足以再添加另一套通用解释。
