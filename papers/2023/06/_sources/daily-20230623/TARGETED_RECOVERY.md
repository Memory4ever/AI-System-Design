# 2023-06-23 Daily：#255 与 #358 定点恢复

作者回执；不是独立准入、证据复核或整日验收。只核此两项，窗口仍为北京时间 2023-06-22。2026-12-22T11:45:03+08:00 复算留存原件并重开两篇精确原文。两项已具可交审证据，不再作为来源失联缺口，也不增加候选数。

## Cross #255：2306.11764v1

- **榜与版本。** [本地同期 CS 原榜](ARXIV_CS_NEW_20230622014621.html.gz) Cross #255；[06-22 01:18:25Z 同期 eess 综合主榜](https://web.archive.org/web/20230622011825id_/https://arxiv.org/list/eess/new)在 New #2（New/Cross/Replace 为 31/21/30，回放正文 171,266 bytes，SHA-256 `6d63285ef38402129582bf6f2eb7b785fe27822f9c0fe3e02c7d1b8fe05b51f4`）。[06-21 15:48:49Z 上一主榜](https://web.archive.org/web/20230621154849id_/https://arxiv.org/list/eess/new)三段均无此 ID（84/60/82，474,458 bytes，SHA-256 `6b39dd8dcb9660332e544a4b590d8b90244ed41ddae2b9c84daa9b43858f38b6`）；只检查此 ID，不把对照榜变为另一个扫描窗口。
- **日期权限。** [arXiv 历史](https://arxiv.org/abs/2306.11764v1)只有 v1，主分类 eess.AS，提交字段 06-20 09:52:59Z；[同一 DOI 的 DataCite](https://api.datacite.org/dois/10.48550/arXiv.2306.11764)登记方 `arxiv.content`、`findable`、`registered=2023-06-22T01:03:10.000Z`。北京 06-22 的直接依据是主榜，不以 CS cross-list 或 DataCite 登记单独认定首公开；按名义公告排程从提交往后推的可能区间跨日，不取它与本窗的交集。未见有具名窗前正文推翻该归属；后续会议版不回填这次证据。
- **证据边界。** [v1 §§III–V、Figs. 3–4、Tables II–III](https://arxiv.org/html/2306.11764v1)：随机森林 probe 读的是设备信息在各轴统计中的可辨识性，不是固定因果通路。Table III 的 SFC 仅输入、λ=0.9，未见设备 61.50% 对 43.35%，已见设备 A 73.84% 对 82.22%；Table II 的预训也使用 SFC 的一行减轻了已见设备下降，但未见设备收益也小于只在后阶段使用。λ 为所测选择，不是可跨硬件移用的常数；PDF 5 页、1,208,333 bytes，SHA-256 `b235775409e344ba713efa8882d86c15810b3aaca13654e836229d0e69e57e39`。
- **停点。** 维持 [日报](../../23/README.md)的 5 分、标准审阅、仅报告。审到两个日榜、确版和关键反侧即停；只在取得更早同核心作者全文、主榜冲突或更正当前比较人口的原始说明时重开相应判断。不追公告秒值，不扩扫 eess。

## Replace #358：2211.13224v2

- **榜与版本。** [本地同期 CS 原榜](ARXIV_CS_NEW_20230622014621.html.gz) Replace #358。[arXiv 历史](https://arxiv.org/abs/2211.13224)仅两版：v1 提交 2022-11-23 18:59:05Z、v2 提交 2023-06-21 12:35:16Z；精确身份与当天 Replace 榜共同支持 06-22 公告。提交日期、PDF 页脚和捕获时间都不当公告时刻；这不是旧论文首次公开，也不为它补 2022 日报。
- **有界原件恢复。** 普通端点的临时 4 MB PDF 缺 EOF；[官方 HTML v2](https://arxiv.org/html/2211.13224v2)可按 §3.6、§4、附录 C/D 定点读；[arXiv export 精确 PDF v2](https://export.arxiv.org/pdf/2211.13224v2)有 EOF，可解析 25 个物理页，35,490,672 bytes，SHA-256 `95baa24e06156fbbccd688b00125e70c856abef080278c369c1ec7a886bbed08`；页面 comments 标 19 页，不用该简述替 PDF 实体校验。比较端 [v1 PDF](https://arxiv.org/pdf/2211.13224v1)可解析 19 页、13,336,324 bytes，SHA-256 `09730b18707f1c6b5714750a565204e277cd0b3414d6a89c74f5f32307e6ce1b`。摘要可读本身不足以关闭实质修订，已补齐正文。
- **仅比较变更。** 共享旧主线是用冻结扩散先验按图优化 alpha mask。v1 §6/Tables 1–2 是改造过的 RefCOCO-C / VOC，v2 §4/Tables 1–2 重新定义 RefCOCO 评价且 VOC-C 仍是裁剪集；加入 LSeg 对照和基于 MiDaS 深度的双边变体。RefCOCO 同一 v2 表内 Depth Bilateral 0.204、RGB Bilateral 0.163、GroupViT 0.112、LSeg 0.235 mIoU；不拿 v1 表的 0.24 与 0.204 算退化。附录 C 每张 200 次优化，D 有错误选中背景的反例；算法 1 的伪代码构造 composite 却用原图 embedding，不能用它补全实装、梯度路径或重现相同结果。
- **停点。** 维持 06-22 重要修订、不重复评分、仅报告。已有确版与改变结论的比较证据，不再轮询 PDF 镜像或扫描旧家族；只有具名更早的 v2 同内容公开、评估样本协议的原始更正、或 HTML/PDF 对采用结论的实质冲突才重开对应事实。是否采用实现不属当前报告判断。
