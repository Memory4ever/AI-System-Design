# 2023-06-28：具名制品、论文增量与尾部交接

2026-12-22，北京时间。仅定点查 #180/#296/#541/#543，不扩原榜。原榜日期不变；以下是作者证据或拟裁，不代独核。

## #180 H2O：窄收论文对照

[早仓与确版差额](H2O_DELTA.md)已支持日报只采用 v1 p.9 Table 4 的 OPT-30B 5-shot COPA。早仓已公开机制、同任务脚本与吞吐；Local/H2O 48/84 同为 20% KV 预算，Full 85 不是同预算。不把已见仓范围扩成互联网绝对首发。[独立读回](H2O_READBACK_INDEPENDENT.md)通过实际正文和 Ch45 已有覆盖，此项关闭。

## #296 MobileSAM：早制品已证，拟只交 v1 的蒸馏对照

- [06-26 早期 README 的精确提交](https://github.com/ChaoningZhang/MobileSAM/blob/58ffa0457a632ef673af1c20e743dd3c4eab2443/README.md)已描述 TinyViT 换图像编码器而保其余管线和接口、并给出原作者运行数字；不把提交日期单独当公开事件。[第三方 Issue #1](https://github.com/ChaoningZhang/MobileSAM/issues/1) 原始创建为 `2023-06-26T15:30:11Z`（北京 06-26 23:30:11，窗外），涉及实际 clone/notebook，明确问小编码器是否仍用原 SAM 解码器。故不再收编码器替换、接口兼容或其早公开数字。
- [确版 v1 §3.2 与 Table 2](https://arxiv.org/html/2306.14289v1) 的可分离训练问题仍可独核：蒸馏图像 embedding 后，原 mask decoder 不必联合训练；ViT-B preliminary 的 0.72/0.75 是 200 项同提示的 teacher-mask 一致性。128/2 GPU、11M/11K 数据、训练步数和批量均不一致；不认作等预算因果、人工真值或 TinyViT 的端侧收益。仅比较表格和早仓已知范围，先不入主稿。

## #541 LongCoder：当窗公开实现与拆分消融

- [06-12 转档 PR](https://huggingface.co/microsoft/longcoder-base/discussions/1)锚到 [06-08 确版完整根树](https://huggingface.co/api/models/microsoft/longcoder-base/tree/d7ce2671b43b69abca215495dc8d1f7b573d23ea)，八个文件为 checkpoint、配置、分词文件和训练参数等，没有实现或评估表。实际读 [config.json](https://huggingface.co/microsoft/longcoder-base/raw/d7ce2671b43b69abca215495dc8d1f7b573d23ea/config.json)：LongformerModel、`is_decoder_only`、12 层窗口字段为 1024、`max_position_embeddings=4098`，未写 bridge/memory 的选择规则。配置窗口字段与论文单侧窗口不可直接当同单位；不从文件未写说明推没有实现，也不把早存权重重收为当窗首发。[06-27 `Add LongCoder` 提交](https://github.com/microsoft/CodeBERT/commit/7831e8df6b678a3060eeeb7de28a6caca65892c6)实际新增 README、模型、parser 与运行脚本，提交时刻仍不是公开推送时刻。
- [独立核验](LONGCODER_INDEPENDENT.md)实取公共 PushEvent `30026107140`，UTC `2023-06-27T06:15:36Z`、`refs/heads/master`、HEAD `7831e8df6b678a3060eeeb7de28a6caca65892c6`，证明此目录在本窗公开推入。它不证明早权重之前不能运行该机制，也不验证吞吐。
- [v1 §§4、5.2／Table 6](https://arxiv.org/html/2306.14893v1)：只收无预训练消融如何分开周期聚合 bridge 与语法选出的 memory；Java Edit Sim 完整 60.81、无 bridge 57.48、无 memory 60.35，等间距 memory 60.42。512 局部窗口与最大 592 个历史 KV 是论文配置额外边界，不当各消融实际等驻留、等训练量或吞吐验证。已按独立回执入 §§3–4，6 分仅报告；不另计权重发布。

## #543 RVT：原版 PDF 核查

06-26 21:00:42（北京）第一作者的[公开视频](https://www.youtube.com/watch?v=mIQN4f3KSA8)在窗外；[同期早项目页](https://web.archive.org/web/20230626205340/https://robotic-view-transformer.github.io/)（北京 06-27 04:53:40）已列主结果并链接作者 PDF。用精确 CDX 定点发现该 PDF 有 [06-26 21:00:39Z 的原件摄取](https://web.archive.org/web/20230626210039id_/https://d1qx31qr3h6wln.cloudfront.net/publications/RVT_Arxiv_2023.pdf)（北京时间 06-27 05:00:39），实际取回 5,973,001 字节、16 页，SHA-256 `ee73af0b7caefb943436101f6e137dfc0126795deca802161357fb4d325ec089`；PDF 内日期不是公开时刻。

实际读早 PDF 第 7 页 Table 2 左半和第 16 页逐任务表：其正交／透视五视角对照已有 62.9/40.2，三视角 60.2；与[确版 arXiv v1 Table 2 左半](https://arxiv.org/html/2306.14896v1)数值一致。因此不能称 arXiv 新增独立证据。若独核同意，可按本窗作者 PDF 首次可证日期 **06-27** 只收一次受控视角证据，既不把视频、官网和 arXiv 算三个事件，也不声称作者 PDF 实确首发时刻。窗外视频机制、两份同期网页的主结果都不是这条命题；窗外视频是否包含该表需独立定点，不把未核当缺席。

## 余下普通队列与分工

原 21 条中 #88/#90/#252/#337/#444 的[五项独核](FIVE_MODEL_INDEPENDENT.md)已处理；#296 已有确版切片、待非作者。其余 **15 条**：此前留出的生成 #240/#358/#456/#501；行为六项独立切片 #181/#197/#207/#302/#310/#414；行为另五项 #111/#170/#223/#536/#544。分组不改变已列日期；正式处置以 §3–5 为准。
