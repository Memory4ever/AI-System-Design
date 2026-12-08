# W11 来源切片与首批准入准备

北京时间窗口 2024-03-10～03-16。[七份已验日报](../../_sources/DAILY_REUSE.md#2024-w11)按原日窗复用，不重读无关原件或移动日期。实触发名单包括两个有结果的 llama.cpp 日级切片、已触发而局部受阻的 OpenReview、一次实际核读的 MLSys；按对应日稿的 §2 和 §5 收束，不能把其中的未触发混作该源全周无边界。

## SGLang 0.1.13：首批拟入选

- [PyPI 项目时刻](https://pypi.org/pypi/sglang/0.1.13/json)首件 `2024-03-11T12:50:45.684381Z`，北京 03-11；[本窗账](../../_sources/PYPI.md#2024-w11)只有这个分发点，不以发布工件版本推出 GitHub 公开合入。
- 静态读取官方 [0.1.12 wheel](https://files.pythonhosted.org/packages/67/c6/c9a5bfd22ee72413dc979f5c5983503a92e60341042b9268e6b10845488d/sglang-0.1.12-py3-none-any.whl) SHA-256 `d1ab525856e736c540dc17c701c3e383546434413ac0a93be66d1cbb1793b8fb` 和 [0.1.13 wheel](https://files.pythonhosted.org/packages/2c/9c/ef2ea3987904a937d0f8540f3aa144fcf3523d0cd7343b28e88e29a833d9/sglang-0.1.13-py3-none-any.whl) SHA-256 `1e695df1b1281a67fcd55301b8122a69577dbdae1104e6819b19bbc2bd984915`，均匹配官方分发页；各有 58 个 `sglang/` Python 文件，差分只读受影响路径，不安装执行。
- 0.1.13 `srt/managers/router/model_rpc.py` L559–569 将返回中的 `completion_tokens`（按可能调整的 input ids、当前 output ids 与原 prompt 长度构造）与 `completion_tokens_wo_jump_forward`（L435、L517 常规首输出/追加路径累计）分开；`infer_batch.py` 保留原 prompt 长度。L406–435 的零 Extend 反侧绕过模型/采样，注入 EOS 后仍计数。两个字段均不直接代表采样实际次数、GPU FLOPs、计费、请求归属或其它 API 兼容。
- 同族小差分：`model_config.py` L17–22 给服务端有效 context 上限显式选择（空则用模型配置），不承诺超过模型能力仍正确；`srt/server_args.py` 将缓存开关和 FlashInfer kernel 开关独立列出、`radix_attention.py` 实际消费后者，不是新注意力算法或首个 FlashInfer 集成。更新 Outlines 旧符号缺失时的 schema 字符串桥接，属于依赖/runtime 兼容；Gemma/Qwen 注册和健康/元数据路由不为本案另建候选。
- 拟 `2+1+2=5`：报告只采用计数分离及传统字段读法的兼容性边界，沿实际 owner Ch51 或 Ch70 比对后处置。还须在本周七份日报查同族、实读后续配对路径并取非作者准入/复核。不把这份初查当已通过审阅。

## 邻近周频的待验区段

- `RELEASES_B` 本窗的常规项目正式对象在两侧夹窗，限账内实际入口。`RELEASES_A` 原公开入口恢复后实得本窗唯一正式对象 [SGLang v0.1.13](https://github.com/sgl-project/sglang/releases/tag/v0.1.13)，`2024-03-11T12:52:58Z`，与 wheel 的 12:50:45 UTC 同为北京 03-11、同名同版同一机制；无第二候选。正式对象与分发的实际范围见[恢复清单](../../_sources/RELEASES_A.md#正常窗口恢复正式-release-对象清单)，旧 NCCL 具名对象仍无公开时钟，范围见[定点回执](../../_sources/RELEASES_B.md#nccl-旧档与受阻)。
- 机构范围见[当期目录](../../_sources/INSTITUTIONS.md#16-家目录实际范围与恢复点)。METR 03-15 有风险和自治主题索引，只检查目录范围和排除理由，不读风险机制，不拿排除改写成“无条目”；不能从当前目录最早条目否定未能恢复的同期档案。
