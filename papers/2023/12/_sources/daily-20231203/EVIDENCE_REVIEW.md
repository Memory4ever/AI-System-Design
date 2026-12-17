# 2023-12-03 Daily：AirLLM 独立证据与 Books 复核

复核者：`01a25b22-1b90-7ee0-b169-d41976d98a09`，不是本日报作者。
范围：日报现有的 AirLLM 2.0.0 候选与 Books 不改判断；日级最终签收未执行。

- 独立读取 [PyPI 版本 JSON](https://pypi.org/pypi/airllm/2.0.0/json)、验证 wheel SHA-256 后解包只读。该 wheel 与 sdist 的发布日为 12-02 BJT；不以项目 README 的 12-01 版本标签替代 registry 工件日期。
- 复读 wheel `airllm/airllm.py` 内 `split_and_save_layers`、`compress_layer_state_dict`、`load_layer`/ `uncompress_layer_state_dict`、`move_layer_to_device` 和 forward 的分层调度。2.0.0 将 4/8 bit 存储与 CUDA 解量化、运行 dtype 安装分开；`move_layer_to_device` 并不是原生 int8 kernel 接口。支持作者仅采存储/搬运/重构分责，不采速度、最低显存或质量等价。原项目 3x 声明不满足同 workload、模型、I/O、硬件与质量对照。机器上未安装、未跑模型。
- 对照 [Ch54 扩展层级](../../../../../books/part-05-inference-system/54-gpu-memory.md#扩展层级容量读取窗口与恢复) 的等待公式、重叠窗口、少读不等少等待；[Ch49 冷启动](../../../../../books/part-05-inference-system/49-tensorrt-llm.md#冷启动的执行计划要包含加载和解包)确实已有存储格式与计算格式分开、转换参与关键路径的命题。这里是较早的 CUDA/磁盘层案例，不给出超出两章论证的独立机制或净代价证据；支持 Ch54 唯一归属且不改 Books。
- 发现链接细节：日报目前的 Ch54 fragment `#扩展层级` 不是完整标题锚点，应改为 `#扩展层级容量读取窗口与恢复`；Ch49 锚点匹配。作者工作期间不改其稿。
- 本次 `python3 scripts/validate_research.py --report papers/2023/12/03/README.md` 结构通过。不能用于 §6 签收：§2 的 OpenAI、Anthropic、DeepSeek、Moonshot、Z.ai、百度、MiniMax 仍标为可执行的未完成项；§5 尚未将确实不可得的覆盖分别写成可定位的终态保留项。其余日期不等本日。
