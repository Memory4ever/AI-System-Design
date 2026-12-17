# 2023-12-29 Daily：非作者验收发现，待作者吸收

复核者：Codex 01a25b22-0d3a-7032-a3dc-dc7be61cbeec（本日非作者）。源窗 BJT 12-28；复用[首批校准](CALIBRATION.md)。本阶段不签最终验收，不改作者稿。

## 须处理的可执行证据

[qianfan Python SDK 0.2.5](https://pypi.org/project/qianfan/0.2.5/#files) 的 [PyPI 原始 metadata](https://pypi.org/pypi/qianfan/0.2.5/json) 列 wheel/sdist 上传时间 12-28T15:59:32.721483Z / 15:59:34.176929Z，均在本窗右界前 28 秒内。实际下载 wheel 与 12-21 上传的 [0.2.4](https://pypi.org/project/qianfan/0.2.4/#files) 对读，SHA-256 分别为 `cb1d90e02888ee7a5d8cc40112f67e052f0921657d44249b4f59117906f3e5a2` 和 `58fa339cf10dcb57dfed344cf89f8cb06293148da2f7f007bed572e615854f02`，均与索引吻合。未安装、运行或请求服务。

- **Token 端点不能称该日首次可用。** 两个 wheel 的 `qianfan/resources/tools/tokenizer.py` 完全一致；至少 [0.2.2 wheel](https://pypi.org/project/qianfan/0.2.2/#files) 已有 remote 计数实现。静态可恢复客户端一条契约：提交 prompt 字段、读取 amount，0.2.4/0.2.5 客户端模型白名单也一致；这是 SDK 接线，不证明早期服务已成功响应、原平台模型全集、配额或账单。正文应改为「12-28 逐日发布表公布，较早 SDK 已有远程客户端」，而非把服务端计数绝对写成首度新增。旧服务列表细节仍未恢复；`resources/console/service.py` 两版相同，只看到 create/get，不能由旧 SDK 证明 list 当时的 schema。
- **同窗 SDK 不是空范围。** [主支历史](https://github.com/baidubce/bce-qianfan-sdk/commits/main/?since=2023-12-27&until=2023-12-29) 的 [#155](https://github.com/baidubce/bce-qianfan-sdk/commit/21b20590a7cc14f30790099b0664859c03545b61) 和 wheel `resources/llm/base.py` 证明 client 的 worker 参数由必填正值变为可省；异步省参不创建 SDK semaphore，仍有远端策略与实际资源约束，不得写无穷并发或服务器批调度升级。同步路径按本批任务数配置本地池。该变化影响调用方并发预算，是具体发布约束，不宜作纯版本号跳过。
- [#158](https://github.com/baidubce/bce-qianfan-sdk/commit/c6775130550a6b21c576c983323066b083e39271) 与 wheel `trainer/actions.py` 新增 `EvaluateAction`：接具名模型/版本或服务、用 evaluation manager 运行并将结果交回 workflow。恢复路径重跑 evaluation，不批准 exactly-once、结果对象持久化、同模型身份自动得到公平对照或评估发布资格。旧版已存在 evaluation manager，不能称首次评价能力。
- [#157](https://github.com/baidubce/bce-qianfan-sdk/commit/f590059b66b31a7cc2e5c283d6d48dbfa0fa3652) 的 Python wheel 实有 console entrypoint，普通交互客户端新增调用面，不等服务器模型或 kernel 机制。相邻 [#149](https://github.com/baidubce/bce-qianfan-sdk/commit/e40b2e5b671d3051fff907009ab9e4bd4fbf7e47) 是对已命名工具的接线，本回执不把它推断为自动化授权或运行保证。建议将这些放在同家族的独立 SDK 事件下定点准入或写代表排除；不把同一事件的 wheel、Git 和发布文档重复计数。

## 已复核边界

回查原千帆 12-21/12-28 逐日行，维持 trainType/评估存储 API 不重计；tao-8k 仍只作平台接入。复查 Qwen 72B（15 条）、DeepSeek 67B-Chat（7 条）实际 model 工件履历，原 UTC 切片均无本窗事件；只限具名工件。独立重试 Meta Blog 和 Anthropic Index 的 12-27～28 UTC exact CDX 都为 HTTP 200 空，旧 Service List 同路径也空；Meta 先前 503 要更新为可运行但该切片无记录，不写机构零。书稿 Ch62 的预算/资格分开继续适用于发布表；SDK 并发与评估变化需由作者各自比较现有章节并定处置。

仍需作者吸收 SDK 实物、重新比较 Token 声明以及新增 SDK 事件，随后独核变化范围；不能把可执行的 SDK 版本对照继续列作终态外部缺口。
