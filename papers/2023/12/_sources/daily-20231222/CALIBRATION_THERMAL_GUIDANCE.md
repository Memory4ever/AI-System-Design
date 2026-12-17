# 2023-12-22 独立补筛：热状态与分段引导

复核者：Nearest（非日报作者）。窗口 BJT 2023-12-21，UTC `[2023-12-20T16:00:00Z, 2023-12-21T16:00:00Z)`。[早档](raw/arxiv-cs-20231221044904.html)和[右缘档](raw/arxiv-cs-20231221153547.html)均见 New #21 和 #33，核两篇完整题摘及下列 exact-v1 的实验与反侧。不重做[第二批证据回执](EVIDENCE_REVIEW_SECOND.md)、[两处实际写后](BOOKS_POST.md)；未运行模型或设备。

| 当窗原件 | 窄准入、确版证据与采用边界 |
| --- | --- |
| #21 [Quantized LLM on Smartphones v1](https://arxiv.org/html/2312.12472v1#S4) | **准入 `2+1+2=5`，Ch56 仅报告一种端侧测量边界。** 同 iPhone 14 Pro、orca_mini_v3_7B 的 Q3_K_S 约 2.95 GiB，§4 Fig.1 的 fair/serious/critical 由 Xcode 条件化得到，是 OS 热状态而不是摄氏温度；fair 到 serious 的生成 infer throughput 与采样、prompt 处理并不同时同幅变化。Fig.2 又是 5 秒间隔不同迭代数的测试：本实验至三轮仍 nominal，再增轮数可观察到 fair/serious。跨机型结果刻意用暖机、固定单提示、重置 context、三次各三轮规避高热，不存在持续热稳态或 TTL/p95，90 秒等待只说明机内休息能改变状态，不是可用会话 SLO。没有量化/未量化同机对照，不从压缩精度推出热因果、温度曲线或实际电量。 |
| #33 [Adaptive Guidance v1](https://arxiv.org/html/2312.12487v1#S5) | **准入 `2+2+2=6`，Ch24 限不同阶段的 CFG 取舍。** §4/Figs.3–4 用基准输出和 NFE 成本搜索 step policy，LDM 搜索用 10k 对、5 epochs，不是整篇没有调参成本。§5 的部署关掉对齐后的无条件支，不等于少走原求解器迭代；§5.1 的 LinearAG 以历史分数仿射近似早期若干调用、允许偏离，是另一分支。T1 的 1,000 OUI prompts、5 熟练评阅人，40 次对 `29.6±1.3` NFE、502 对 498 多数票，检验未检出总体审美偏好差，不能写成逐图相同、统计等效、语义严格等质或实际时钟加速。Fig.8 只保留开端五步完整引导时的明显退化是一条反侧。Intro 的无/有 CFG A100 时间不是 AG 的等质 A/B；T1 栏标 `EMU-756` 与方法段的 `EMU-768` 要分述，不将原表标签写成另一个实测分辨率。 |

止于以上两项。仍有其他主题命题、日期去重与可执行来源核查，不能据此签 §6。
