# 2024-W40：来源回执与代表性排除

窗口 2024-09-29～2024-10-05 BJT，七份实际 Daily 窗口、完成和 §6 逐份对应。GitHub 和 PyPI 是两个时钟，不用其中之一断言另一个。时钟均来自原入口，不从 PR 日、tag 目标 commit 或依赖发表日期倒推。

## 可复用时钟

### GitHub B 实见对象

| 北京日期 | 对象 | 官方 published_at UTC | Release ID |
| --- | --- | --- | --- |
| 2024-10-03 / 2024-W40 | KServe [v0.14.0-rc1](https://github.com/kserve/kserve/releases/tag/v0.14.0-rc1) (RC) | `2024-10-03T08:44:00Z` | 178158027 |

### PyPI 首件

| 北京日期 | 精确 PyPI 版本 | 首件 UTC | Yanked |
| --- | --- | --- | --- |
| 2024-10-03 | [kserve 0.14.0rc1](https://pypi.org/pypi/kserve/0.14.0rc1/json) | `2024-10-03T08:44:31.829680Z` | 否 |

Ai2 官方报告署日 October 2, 2024，仅作为本稿的可核公开日。KServe 2 个时钟见上表，都是 RC1，不用后来正式发行替代。

## 代表性排除

- [SGLang v0.3.2](https://github.com/sgl-project/sglang/releases/tag/v0.3.2)只补正式 Release 时钟；同包运行代码已在 W39 分发，标准技术证据不重复收录。
- FLUX1.1 已被同周 Daily 以缺同负载/质量等价及未披露执行机制处置，API 发布事实不补成独立系统候选。
- KServe RC1 实见本地控制器；在该 tag 的 ServingRuntime／Predictor 类型里未见 WorkerSpec。后出 #3871 是 API，#3972 才有完整的另版实现信号，均不补当前。
- Ai2 测的是已有 OLMo 7B 0724 checkpoint 序列，未重发权重、未单独干预训练或证明稳定性原因。

## SGLang 0.3.2 同版复核

- A 正式对象 ID `178059312`，UTC `2024-10-02T17:19:13Z`，北京 10-03。[W39 原候选](../../2024-W39/README.md#4-证据与知识整合)则是 09-25 北京分发（首件 `06:17:36.273183Z`），已处理 prefill 的两类 token 预算。
- [官方 wheel](https://files.pythonhosted.org/packages/72/8a/323510d2efca4e5912edea6896f8476ad033beeb340a2288ea0bf12ef492/sglang-0.3.2-py3-none-any.whl) SHA-256 `c1960d2887e66002fbf014f337b31c3f303a0c31b00b377e334e23dc5d65ee2a` 与 PyPI JSON 相符；[官方 tag ZIP](https://codeload.github.com/sgl-project/sglang/zip/refs/tags/v0.3.2)本次 SHA-256 `ff19f12892902f1bb7b11080f73960c5dda9f7ee6027e2bc384e733fc48163de`。对齐 tag 的 `python/sglang/**/*.py` 与 wheel 的 `sglang/**/*.py`（含包根），两侧各 130 个文件，新增/删除/字节差分均为 0；未安装执行。发布说明的后端、采样和 response-prefill 条目不能证同名工件此周新增代码。没有据此判断仓库非 Python 内容或所有主线活动。

