# 2023-07-21：FABRIC 实际书稿复核

复核者：主协调者（非作者、非写稿者）。对照 [写前决定](FOLLOW_ON_INDEPENDENT.md#fabric-写前判断)，读回 [Ch24 实际正文](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#连续高斯去噪迁往离散文本时采样路径也要重验)，完整核正文一段及直接前后文。只有一处 FABRIC 正文归属标记。

结论：通过。现文接在完整候选经 verifier 转成负文字之后，改问“能否直接存回该轮图像”，然后才交给下一段的中间预览可否评分。读取并区分正负参照的额外前向／K/V 与模型更新，不把参考图当固定且免费的缓存。原 [v1 pp.4–9](https://arxiv.org/pdf/2307.10159v1#page=4) 所见时步加噪、模型相关的读取、多样性反侧和 HPS LoRA 底座均在实际段落；“相应 self-attention 层”不扩大为通用 checkpoint 保证。无新增吞吐承诺或真实用户验证声明，也不另立知识 owner。
