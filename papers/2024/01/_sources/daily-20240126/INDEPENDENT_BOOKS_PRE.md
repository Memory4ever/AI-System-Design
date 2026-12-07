# 2024-01-26 Daily：远端 GPU 准入写前复核

复核者：主协调者（非日报作者）。来源窗北京时间 2024-01-25。核官方原榜 New #152 与 [GPU API Remoting 精确 v1](https://arxiv.org/html/2401.13354v1)；限本项必要证据及 Books，整日其它候选另验。

- §§2–4 及 Fig. 5 的状态依赖允许少量本来有同步等待的资源操作经本地影子状态桥接；只有能返回正确句柄、维持前后依赖及确认状态的调用有效，不能一道把所有 API 都改成异步。延迟在真正可重叠段才可隐藏，跨网络字节、等待、错误处理和回退需拆账。
- §5 Table 5 的 GPT-2 单卡工作负载中，batch=1 的本地/普通 RDMA/组合优化 83.7/368.3/71.3 ms；batch=512 对应 385.4/625.3/393.4 ms。前者的优势随 workload 可反向，且优化路径不是只改 RTT。Fig. 10 的 RTT 敏感曲线不代表生产并发、长窗、通过外部链路的共同调度或 p99/SLO。未复现、未用原论文的单 workload 直接给多 GPU collective。
- [Ch63「Cross-API Sharing」](../../../../../books/part-06-ai-infrastructure/63-gpu-scheduler.md#cross-api-sharing-要同时拥有-scheduling-domain-与-address-space)已有同卡共享与硬隔离退路，紧邻的 placement 逻辑应先定义候选是否合法，才允许排序。批准一个差额：当候选设备在远端，先验 API 依赖链里暴露的同步 RTT、必要跨网数据及可隐藏段是否满足执行预算，并核 allocation/release 和错误时 state；再把合法远端视作可放置选项。不是新增 network fabric 章节，不把 remoting 与 PD 拆分或跨 GPU collective 同义；本地/整卡仍是可审计基线。

只在 Ch63 对应段落附近落一个短段并同步日报；写入必须经非写者检查。其它日报工作不以本件代替。
