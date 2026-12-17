# 2023-12-03 Daily：非作者首批准入校准

复核者：`01a25b22-1b90-7ee0-b169-d41976d98a09`（独立日期作者，负责 12-26～12-31，不是本日报告作者）。
结论：AirLLM 2.0.0 的压缩分片工件准入；仅审分层存储/传输与解码取舍。IIA 是实际机制线索，但不得认作本窗论文首发。这里不是 §6 最终签收。

## 窗口与实际覆盖

- 窗口 2023-12-02 BJT，UTC 左闭右开区间 12-01 16:00–12-02 16:00。11 月有效的 [2023-08-03 官方排程](https://raw.githubusercontent.com/arXiv/arxiv-docs/5f9f48f0258fb8d961674381e3e532062b1c6ea4/source/help/availability.md) 明列 ET 周五不安排常规公告；这解释了预期批次而不是所有事件。
- 独立实取 [05:05:29Z](https://web.archive.org/web/20231202050529id_/https://arxiv.org/list/cs/new) 与 [15:47:43Z](https://web.archive.org/web/20231202154743id_/https://arxiv.org/list/cs/new)，均 200，SHA-256 与作者记录一致；比较条目编号和 arXiv ID 序列一致。三段均标 Fri, 1 Dec 23（385/68/243）。不重筛前一期，所证为正常 CS 榜及具名例外核对；不把叶日期查找、登记 0 或回放两点扩张成全 arXiv/全机构无事件。
- Seed 返回的是有总数而无条目，不是零；千帆逐日表只能封住该平台变更入口；Kimi 的 2024 历史和 GitHub 的 403 都不能证明 2023 无技术发布。尚可做的历史入口恢复仍是待办。最终验收时如有真正外部不可得，§5 指明不支持正面判断、可接受的替代原件和定点重开条件。

## 首批准入

- [PyPI AirLLM 2.0.0 JSON](https://pypi.org/pypi/airllm/2.0.0/json)独立恢复，wheel/sdist 的上传原字段分别为 `03:12:11.156241Z` 和 `03:12:12.956021Z`，都在 12-02 BJT。下载 wheel 静态读取（不安装、不执行），SHA-256 `e82b7895f15d6f027f64667814e8650cbdf42b36bafb3cfada418867926ff60e` 与 registry 一致。
- 工件的 `airllm/airllm.py` 中 `compress_layer_state_dict` 有分块 4/8 bit，`load_layer` 从磁盘读 CPU safetensors 后交 `uncompress_layer_state_dict`；压缩路径在 CUDA 侧解压。因此可审的增量是**量化表示用来搬运权重，具体执行仍要为解压和恢复后的驻留付费**，而非提供原生 4/8 bit 算子或消除质量风险。wheel 已实际依赖并读取 safetensors；不能因线上 README 把另一个 12-02 公告写成已发布，也不能写成 2.0.0 完全无 safetensors。
- Wheel 的 `METADATA` 将可选压缩与“不需要压缩即可使用基础路径”放在同一说明中，带上限式 3x 宣称，但不是绑定硬件、模型、步长、I/O 缓存和精度的受控基准。使用上游量化论文也不替本工程验性能。项目准入不依赖 3x 证实；保留默认未压缩、额外离线写分片和磁盘、传输、解压、输出质量各自的边界，未复现。

## 代表排除

- [IIA DeepMind 目录](https://deepmind.google/research/publications/63806/)显示 12-02，但它是与 [arXiv v1](https://arxiv.org/abs/2312.01057v1) 相同题摘的指针，不能证明目录曾在该日独立刊出核心正文。该 v1 12-02 08:04:29Z 提交（ET 周六 03:04:29），最早常规公告是 ET 12-04 20:00（BJT 12-05）；[同 DOI 原件](https://api.datacite.org/dois/10.48550/arxiv.2312.01057) `arxiv.content/findable`、`registered=2023-12-05T03:13:29.000Z`，结合 [12-05 同期新榜 #109](https://web.archive.org/web/20231205050347id_/https://arxiv.org/list/cs/new#item109) 一致。只在取得 12-02 同核心公开原稿或能独立证该目录同期刊出的原件时重开本窗。绝非“没有机制贡献”或“所有 DeepMind 日期都是提交日”。
- 同意当日社区转述与组织周年/联盟新闻只能作旁证，不是模型/系统的新增贡献。本次抽核对象限 AirLLM 全部拟入选、IIA 的日期反例以及作者举的机构查询覆盖边界；不签其余排除、所有来源、Books 或最终状态。
