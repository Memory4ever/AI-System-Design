# W17：复用入口与具名发行查漏

北京时间 2025-04-20～04-26、周日 04-27 汇编。已逐份核对 [04-21](../../../04/21/README.md)、[04-22](../../../04/22/README.md)、[04-23](../../../04/23/README.md)、[04-24](../../../04/24/README.md)、[04-25](../../../04/25/README.md)、[04-26](../../../04/26/README.md)、[04-27](../../../04/27/README.md) 的路径、标题、前日窗口、§6 通过及完成状态。

`2040758` 旧周稿用 04-21～04-27。旧稿的 gpt-image-1 已有 [04-24 日报](../../../04/24/README.md#openai-gpt-image-1-images-api)的实际接口证据和处置；不再当架构原件或新候选。后续按日记里的具名缺口和当前源组继续，不继承旧表的分数、日期或「验收」标签。

| 来源 | 已取入口、实际日期及下一步 |
| --- | --- |
| SGLang | [0.4.5.post2](https://pypi.org/pypi/sglang/0.4.5.post2/json)首 wheel `04-20T21:12:57.926856Z`（BJT 04-21），[post3](https://pypi.org/pypi/sglang/0.4.5.post3/json) `04-22T01:16:42.034401Z`；官方 post2 tag 页没有普通 Release changelog，下一步是比相邻真实 wheel。旧稿所列 [v0.4.6](https://github.com/sgl-project/sglang/releases/tag/v0.4.6) Release `04-27T21:47:10Z` 与 [首 wheel](https://pypi.org/pypi/sglang/0.4.6/json) `04-27T21:07:31.068814Z` 都是 BJT 04-28，窗外；只有明确本窗独立发布的机制才另外筛查，不以正式名次回填。 |
| PyTorch | [v2.7.0 Release](https://github.com/pytorch/pytorch/releases/tag/v2.7.0) `04-23T16:16:06Z`（BJT 04-24），[PyPI 首个实际 wheel](https://pypi.org/pypi/torch/2.7.0/json) `04-23T14:30:40.537341Z`（BJT 04-23），首件是 cp313t Linux x86_64，不推其它 wheel 已同刻齐全。公告 Beta Mega Cache、prototype Context Parallel、FlexAttention 推理与 Inductor 的不同边界，另记 CUDA 12.2 driver 上 NCCL init 回归；初筛应按确版的 cache、编译执行路径、归约兼容进行，不整版逐个 PR 重读或承诺部署。 |
| Sand.ai | [Research](https://sand.ai/research/)三张 04-21 卡区分 MAGI-1 技报、推理代码/权重、MagiAttention 代码。先对照当期精确制品、日报（及 1 月 MAGI 论文的不同身份），分别判事件与真正新增，不按站点的日签声称 BJT 精确时刻，不从同名推版本同一。 |

恢复：按当前来源清单补剩余周源，逐项去重及首批准入、证据、Books、独立复核。这份起点不表示已有完整周报；不领下周、不恢复暂停来源、不用 Catchup。
