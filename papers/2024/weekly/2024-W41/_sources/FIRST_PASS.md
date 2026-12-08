# W41 作者分窗、确版与待校准范围

来源窗 2024-10-06 ～ 10-12 BJT；10-13 汇编。[七日报](../../_sources/DAILY_REUSE.md#2024-w41)逐份实盘核过题名、前一日窗、完成与 §6；10-08 的定点 OpenReview 复用原受阻条件，不开暂停路径或重新抓七日。

| 原件 | 实核确版、反侧与 Books 方向 |
| --- | --- |
| [DeepSpeed v0.15.2](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.15.2)；A 对象 UTC 10-09 17:46:05Z → BJT 10-10；首包 UTC 17:47:57.730742Z | [#6011](https://github.com/deepspeedai/DeepSpeed/pull/6011.diff)、[engine L3689–3724](https://github.com/deepspeedai/DeepSpeed/blob/v0.15.2/deepspeed/runtime/engine.py#L3689-L3724)及[确版 Stage3](https://github.com/deepspeedai/DeepSpeed/blob/v0.15.2/deepspeed/runtime/zero/stage3.py#L2787-L2928)：engine 入口要求 ZeRO-3 且未启参数 offload，拒绝 NVMe，Stage3 实查精确 FusedAdam 类。按 `include`/已搬出集合处理高低精参数、梯度等类别；连续梯度缓冲区仅存 meta 形状/步长再重建，不当成把有效梯度写到 CPU。确版 reload 的 non-blocking 分支末仍调用 synchronize，不推出无同步重载、checkpoint 原子提交或任意优化器可用。拟深入；Ch41 offload 工作集承载常驻策略，显式手动释放/恢复是否构成长期必要增量待判断，不改书。 |
| [Transformers v4.45.2](https://github.com/huggingface/transformers/releases/tag/v4.45.2)；B 对象和包均 BJT 10-08 | [#33861](https://github.com/huggingface/transformers/pull/33861.diff)、[确版构造](https://github.com/huggingface/transformers/blob/v4.45.2/src/transformers/cache_utils.py#L365-L370)与[更新和长度](https://github.com/huggingface/transformers/blob/v4.45.2/src/transformers/cache_utils.py#L421-L450)：去掉按层数预建空列表，保弃用兼容入口；真正跳过中间层时才留空位置，未写层返回 0。不是 StaticCache、跨 layer KV 同质或不分配内存；不同路径同形状不代表内容已构造。拟按同族兼容性修订深入，比较 Ch45 状态就绪及现有按层身份。 |

以上两件已发送局部准入请求；不等同全周独立回执。[Release A](../../_sources/RELEASES_A.md#正常窗口恢复正式-release-对象清单)本周唯一正式对象为 DeepSpeed v0.15.2。[PyPI](../../_sources/PYPI.md#2024-w41)中 SGLang .3/.post1 按各自北京 10-09、10-11 的已确认分发计；[固定 tag 差分](https://github.com/sgl-project/sglang/compare/v0.3.3...v0.3.3.post1)确认 #1607 device、#1579 批图像、#1634 constrained decoding、#1635 重新引入 DP 等为不同原件，不重复给 W23 已识别的静态 DP 命题计分。后续先核真正消费和失败条件，再判断有无新增。

[机构目录](../../_sources/INSTITUTIONS.md)的具名待办：Mistral 10-09 发布档和 10-16 官博分开，不能以后者提前给 8B 机制或当期服务能力背书；Prime 10-11 开训公告不能预支 11-29 完成结果。日报内与机构目录同家族只据实复用，暂停路径不重访。
