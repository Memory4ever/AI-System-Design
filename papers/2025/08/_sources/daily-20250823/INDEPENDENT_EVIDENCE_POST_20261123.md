# 08-23 · 首批实际证据与三处 Books 写后复核

主会话，非日报作者。只核 [日报本窗首批八项 §3/4](../../23/README.md#4-证据与知识整合)、精确 v1、原书三个写入位置及直接邻接。不签后批、来源全域、DAY 或 FINAL。

- **#64 SSS，仅报告。** [v1 §§3、B.2、Table 4](https://arxiv.org/html/2508.15044v1#A3.T4) 理想偏好目标下由比值及拒绝残差改变生成分布；精确性依赖比值相等、归一和对应 draft，不证明任意两个底座成立。OPT-6.7B BoN-5 对 SSS 为 22.7→7.8s、640→115 个目标前向；Llama-3-8B 同另组对标准 SD 10.7 vs 7.6s。现稿保持比较方向，不拿未分离奖励作为安全或质量证明。Ch48 的原目标精确协议不动。
- **#137 SparK，整合 PASS。** [v1 §4.3 与 Table 2](https://arxiv.org/html/2508.15212v1#S4.SS3) 对应 SnapKV 的同 20% token 组，实际正文写的是近似 K 和统计/临时展开全费，不把原值恢复或按同字节算。实读 [Ch45 书稿](../../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#spark-key-channel-reconstruction) 符合 PRE：接 LeanK 的直接窄点积、再引出码本 K/V 重建；同 token/裁剪率、漂移、TTFT、短输入和保完整路径均保留。段落来源标记和 Review note 对应。
- **#164 DeepConf，整合 PASS。** [v1 §3.3/Table 2](https://arxiv.org/html/2508.15260v1#S3.SS3) 热身同题，AIME25 原始 97.1→97.9% 及 token 节省只代表所表设置，HMMT25 反退；[Ch44 书稿](../../../../../books/part-05-inference-system/44-decode.md#deepconf-trace-admission) 保固定门、追加完整窗口及单轨迹最低分的限定，与之前的 request-local sensor、之后重复告警继续执行都不冲突。Ch56 的总投票控制邻接引用可定位，不动全局停止或已提交输出。
- **#219 CM-ASD，仅报告。** [v1 PDF Tables I–IV](https://arxiv.org/pdf/2508.15371v1) 的 4.7×/28.91 对 SpecDec k=25 的 5.1×/28.93 都在 EN-DE 同标称基线，Table IV 为不同任务、不能拼成共得。正文式与文字给置信不确定时门的方向相反，稿明确不使用实现规则，不造成 Ch48 的无损错误。
- **#241 模态冲突评价，仅报告。** [v1 Table 1 与 §5](https://arxiv.org/html/2508.15407v1#S4.T1) 的音频单源/一致/不一致/无关数均读实际准确率，不混 Norm=114.3，代理置信度不能替独立复查。只签非操作测量和防御判断，不提取构造、实例或可用攻击流程；保 Ch23 的冲突管理已覆盖原则，不另入书。
- **#321 TurboMind，仅报告。** [v1 §§3.4、4.1–4.4、5.3](https://arxiv.org/html/2508.15601v1#S5.SS3) 两种低位执行和隔离数据布局，早版源码仍已有能力，当前稿不称是本窗新版本；四台架型号的 8B/32B 吞吐/TTFT 组、A100 单 kernel 指令/时间和 INT8/FP8 KV 各有分母，不能互证。Ch49 仍负责执行计划与布局。
- **#364 SparseLoCo，整合 PASS。** [v1 §§3.2–3.3、Tables 2/4](https://arxiv.org/html/2508.15706v1#S4.T4) 2.72→3.39 来自固定密度叠加外动量；稿内分训练同步与压缩消耗。[Ch36 书稿](../../../../../books/part-04-training-system/36-distributed-training.md#sparselo-co-outer-momentum) 实际落在外层更新和内层记忆时钟间，残差不当全局动量的数学替代，保恢复身份、支持并集和全部费用，方向冲突只认作者推测。两侧原有机制和来源未覆盖。
- **#368 StreamMem，已有覆盖。** [v1 Tables 2–4](https://arxiv.org/html/2508.15717v1#S5.T4) 6K 的总体分微升但多细节反退，真 query 是诊断而非在线可得。在线 LLaVA 与离线 Qwen 不可拼；两段对原型插入序号说法不同，不给实现路径。Ch45 相邻未知 query 留存的状态所有权与不可逆误删已承载，不加一段。

三处实际正文和本地链接均可定位；未对所引论文之外的长窗、训练吞吐或部署效果作验证。其余整体按日级合同继续。
