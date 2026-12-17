# 2023-12-25｜独立首批准入校准

复核者：12-16～12-20 日期作者，未参与本日报告。仅审 [SCREENING](SCREENING.md) 与具名原件，窗口 2023-12-24 BJT，即 UTC `[2023-12-23T16:00:00Z,2023-12-24T16:00:00Z)`；不是 §6、日级来源覆盖或最终证据复核。

- [两份早档](raw/arxiv-cs-20231224050223.html)全文件 SHA-256 `e5b9227a23cba2d3842269d65a2ee82f22aa5134ab4badf646ffed38a02b7ee5`，[晚档](raw/arxiv-cs-20231224154727.html) `8a943bc101c69613da3530643eba30dce5642b4cb67c9dbed980124029dc7fed`；三份条目行 SHA 均 `4705db3e94aa9da1ea624c2ebd876d84a5f99e85b12530ccd691c365077f39e8`。Fri 22 旧榜 554 条。成立的是本窗可见常规公告无新批；[当期规则](raw/arxiv-schedule-20231219.md)周日 20:00 EST 下一 BJT 日且 12-25 ET 假日影响后续批次，不能提前作用本窗。[DataCite](raw/datacite-window-p1.json)精确登记谓词确 0，仅辅助。
- [Seed US](raw/seed-2023-type-1-US.json)12 声明／11 实有、终端空 token，不能抹掉缺失项。[千帆](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2023%E5%B9%B412%E6%9C%88)12-21 到 12-26 中无 12-24 表行，只说明产品表。其余机构和日期边界留待证据复核，不以这些样本宣布完整覆盖。

**ChatGLM3 CLI 准入限局部接口。** [下游实际补丁](https://github.com/zai-org/ChatGLM3/commit/55b3a89f2c1a5bbdf3132b50bc134c249ca49431.patch)取 engine config 与 artifact，`max_output_len` 由 CLI 配额和 builder 配额共同限制，tokenizer 是另一路径；既不是训练引擎，也不替上游 compile。更实质的静态边界：用原始 `tp_size` 做 num_heads/num_kv_heads/hidden_size 分片，但 engine 文件模式和 `Mapping` 的 TP 参数都使用 `world_size=tp_size*pp_size`，后者没有传 PP。两条路径只在 PP=1 时不会因这项计算而相背，仍须正确命名和版本，不保证 PP=1 普遍可运行。MPI 总 rank 数匹配不验证 per-rank 映射或引擎命名。

[上游 TensorRT-LLM v0.7.0 ChatGLM README](https://raw.githubusercontent.com/NVIDIA/TensorRT-LLM/v0.7.0/examples/chatglm/README.md)明确三种 ChatGLM3 模型已有构建与运行说明，Support Matrix 中 TP 为 Y 而 PP 留白。上游首次支持与通用性能主张继续排除。应针对实际提交 55b3a89 与目录移动 503111f 分账，核消息的主线可见性和最终文件路径，不把原分支提交时钟、标签说明或后版文档替换本窗证据。此处可作 Ch49 执行计划消费者的历史事实，不需凭单个 CLI 写新 Books；须按该精确命题校对既有 Chapter。

**PowerInfer 演示排除维持。** [作者项目记录](https://github.com/Tiiny-AI/PowerInfer#news)标 12-24 的在线 Gradio 为 Falcon(ReLU)-40B-FP16 入口，未在该条给可与 [12-19 技术原稿](https://ipads.sjtu.edu.cn/_media/publications/powerinfer-20231219.pdf)配平的调度、精度或执行时延变化；只记录发布时间口径和演示事实，不算新增机制。

核一拟入、两个相关边界及 arXiv/机构有限抽样；无可用 GPU 实跑或兼容测试，不签 §6。
