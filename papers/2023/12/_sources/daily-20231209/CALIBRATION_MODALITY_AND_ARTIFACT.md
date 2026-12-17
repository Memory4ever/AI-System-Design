# 2023-12-09 四项多模态与 Qwen-Audio 制品独立回核

复核：批次协调者（非日报作者）。接[第二轮作者证据](EVIDENCE_AUTHOR_SECOND.md#多模态条件与评价)与[作者制品恢复](FOLLOWUP_3.md#作者制品恢复qwen-audio-chat)，复用各自原榜与日期。不代整日复核。

- **#25 MoPE：请改组合标签，然后仅报告。** [v1 §3/§4/T2–3](https://arxiv.org/html/2312.03734v1#S4)路由的是动态 prompt 权重，与跨模态映射、static prompt 分开。SNLI-VE 的 static+dynamic 是 **66.92%**，dynamic+mapped 才是 **71.81%**，三者 73.85%；dense/sparse 73.85/73.00。前两行不可交换以归因映射收益。Swin-B/BERT-base 冻结、分数据集线性头另调，参数量不是运行时间，不泛化跨模态任意路由。
- **#54 DreamInpainter：仅报告。** [v1 §3/§4.4/T3](https://arxiv.org/html/2312.03771v1#S4.SS4)在 COCOEE 把对参考局部 token 的选择与训练解耦正则分开。R-FID 17.34/10.33/10.68 与 F-CLIP 75.02/74.62/76.17 的三行不支持逐项单调改善；K 和参考域影响可用细节，不能把保参考外观等同遵循文本或真实身份。
- **#188 VRPTEST：仅报告。** [v1 §2–3/T2–3](https://arxiv.org/html/2312.04087v1)用表面改变检查任务语义保持时答案能否稳定；2,275 是图题对，174 独立原图与 2,088 个变体不同母数，不能拿摘要的 images 说严格独立样本。Web/API 的输入可观察性和有效列不同，答案抽取与拒答规则是自动检查不是真实用户测量。不要从该设置推视觉模型全面鲁棒。
- **#273 Prompt Highlighter：仅报告。** [v1 §§3–4/Eq.6/T3](https://arxiv.org/html/2312.04302v1)窗口里含/减弱高亮信息的两路条件预测，另有注意系数改动；受测 MMBench dev 67.7/68.5/69.5/69.7 属同一消融表。其它 T7 超参的 dev/test 工作点不能和 T3 拼成一个配置。两路引导耗调用、状态与缓存，并非权重训练或可验证执行。维持已有适用范围，不写书。
- **Qwen-Audio-Chat：准入并完成制品差额复核，建议 2+1+2=5，仅报告。** [确切原补丁](https://huggingface.co/Qwen/Qwen-Audio-Chat/commit/373d137e440655a9a5d7c593d7babf62f7c22c75.diff)实得旧/新 audio_start_id 155164→155163，tokenizer 仅保文本特殊符号+音频符号的约束，配置 8192→2048 及 FlashAttention true→auto；[后补丁](https://huggingface.co/Qwen/Qwen-Audio-Chat/commit/a52fffad1964a463791eb6a10d354b6de31a069d)只删旧配置和 `.bin` 权重索引。两项同一制品串联，价值是混搭 tokenizer、配置、loader 版本可能不符合预期，不是新模型、FlashAttention 运行支持、权重相同的逐字节证明或实际最大窗口。正式报告只记录版本一致性，未执行代码。
