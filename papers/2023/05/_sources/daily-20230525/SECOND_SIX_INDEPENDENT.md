# 05-25 第二批六项确版独立证据复核

主协调，非日报作者。2023-05-24 北京时间来源窗。下列位置与实际日报一致，均来自当窗 New；只收所列证据，不扩大到 42 项主题补检或整日报。

- [#33 cuSync v1](https://arxiv.org/pdf/2305.13450v1#page=5)：§IV 的 stage order 与 tile dependency 不同；§V 单 wave 条件和 §VI V100 32GB/CUDA 11.2、20 次测量不含 host/device 搬运的 1.05～1.19× 均核对。Ch49 唯一实际段已过 [POST](CUSYNC_POST_INDEPENDENT.md)，写权释放。
- [#66 LMCor v1](https://arxiv.org/pdf/2305.13514v1)：CoNLL-14 Table 1 的 PaLM 59.92、LMCor single 62.47/multiple 62.48 与 rerank 58.87、oracle 63.88 同一 F0.5；不能拿不同目标 E2E 的 source-ablation 推 GEC。训练和额外生成各计费，无长期写入。
- [#112 MQ-VAE v1](https://arxiv.org/pdf/2305.13607v1#page=7)：Tables 6–7 的 FFHQ 同分辨率对比，25→50% adaptive MASK 的 rFID 4.79→5.31、FID 7.67→8.36、码本使用率反向增加；采样时间由 Fig.6b 的 RTX-1080 Ti 路径另测。不把 codebook 更活跃、少 token 当不损画质或同模型生产值。
- [#226 人类分歧 v1](https://arxiv.org/pdf/2305.13788v1)：表 1/2 区分 accuracy 与 JSD/DCE，MCR 频率与读取 LPR 的可见字段不同。报告不能以输出相关度“复现人群”；保输入、人数抽样、提示和成本限制。
- [#333 受限语法 v1](https://arxiv.org/pdf/2305.13971v1)：Table 1 的 33B 两样本 9.1→32.1 F1；Table 3 长度归一、解析支持和前置候选制备责任各异，合法 token 不能代语义校验。已核 Ch51 后者已有覆盖，未重写。
- [#425 PEQA v1](https://arxiv.org/pdf/2305.14152v1)：固定冻结整数权重、更新 scale，一路 quantization artifact，不是 LoRA 的另加低秩残差。表 2 只取 W3 LLaMA-7B 的 QAT 6.14、PEQA 6.19、LoRA+OPTQ 19.47；表 3 的 65B 另分条件，不能据此报速度、等精度或热切 SLO。

结论：六项接受；未验收其它仍需读回的主题和版本。
