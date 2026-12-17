# 2023-12-27 Daily：第二批非作者准入

主对话复核，非本日报作者。只核 BJT 12-26 新增的两个实现或制品；不代日源或最终验收，不重做 #606 已有证据。

- **Qwen-VL-Chat：以串流输出契约准入。** 实取[父版](https://huggingface.co/Qwen/Qwen-VL-Chat/resolve/37124e214e313d50125bad97b23270b64acb012c/modeling_qwen.py)与[本窗末版](https://huggingface.co/Qwen/Qwen-VL-Chat/resolve/6665c780ade5ff3f08853b4262dcb9c8f9598d42/modeling_qwen.py)，`modeling_qwen.py` 的唯一净差分是在既有生成器调用解码时加 `keep_image_special=True`；被采样和累积的 token 过程不变。这是流式消费者能否看到特定标记的局部兼容性变化，按发布契约深核实际 tokenizer 相同版的接收条件与标记范围；没有请求实跑，不推速度、调度或原生 streaming 当日首发。不重计仅改 Web 调用的近邻条目，也不把编解码私有标记当对外 API 的跨版本保证。
- **CogVLM-SFT-311K：作为可读带谱系的发布制品准入。** [精确说明](https://raw.githubusercontent.com/zai-org/CogVLM/54f28da181fa99cbe25180d16a595f0490a0f964/dataset.md)明确两份来源、中文修订/回译和目标商业约束；[分发变更](https://huggingface.co/api/datasets/zai-org/CogVLM-SFT-311K/commits/main)给 `c32a09b…` 上传 `12-26T10:03:17Z`，与 12-08 初始化不同。说明的三项分母 22,464／56,673／76,634 加起来 155,771，不能读成 311,000 个独立图像，也不能据名字和 README 补出语料质量或商业权利。核同版文件身份与发布权限约束，不能扩样本匹配、发布者声明和法律意见；无消融时只支持资料范围及重现边界，不写“有回译即更准”或部署许可。
