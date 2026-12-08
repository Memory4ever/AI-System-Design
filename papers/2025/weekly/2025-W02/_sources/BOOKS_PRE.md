# Books PRE：NCCL 2.24.3 的运行期健康查询

状态：W02 作者 Erdos 提案，主执行者独立写前核对原文、Ch68 小节及 Ch67/69 交接；Raman 按权限写入 Ch68，主执行者独立读回实际段落、相邻历史快照和章末证据。采用记录见 [周报 §6](../README.md#6-复核)。

## 目标与采用边界

- Owner：`PLATFORM-LOGGING`，[Ch68 · Collective Timeout 需要冻结 Participant-local History](../../../../../books/part-06-ai-infrastructure/68-logging.md#collective-timeout-需要冻结-participant-local-history)。加在该节现有最后一段“官方 fleet 比例不能外推成任意集群的 root-cause 先验”之后、下一二级标题之前。现有段落保存超时前 rank-local 历史及离线对齐，保留不改。
- [NCCL 2.24.3 RAS](https://docs.nvidia.com/deeplearning/nccl/archives/nccl_2243/user-guide/docs/troubleshooting/ras.html)的 Principle of Operation、RAS Queries 与 Sample Output 支持独立运行期查询、响应缺失和一次计数不一致的反侧。没有运行本地复现、规模性能或自动恢复实验；不采文档中未量化的开销主张。
- 仅采用观测时间和来源的分责。算法配置失败的另一项发行变更由 [Ch36 现有 Collective Policy](../../../../../books/part-04-training-system/36-distributed-training.md#从静态通信配置到受验证的-collective-policy) 承载，rank 和 process group 身份沿 [Ch40](../../../../../books/part-04-training-system/40-megatron.md)；不复制到多个 owner，也不为版本开新章。

## 建议逐字正文

> 超时后的历史快照与运行中的健康查询回答不同问题。[NCCL 2.24.3 的 RAS](https://docs.nvidia.com/deeplearning/nccl/archives/nccl_2243/user-guide/docs/troubleshooting/ras.html)在通信初始化时为每个进程启动观测线程，通过 bootstrap 的带外网络交换存活信息和 communicator 状态；训练未退出时即可查询哪些进程没有响应。一次 collective 计数不一致可能只是采样时各 rank 未到同一位置，持续重复且不前进才值得调查。该通道返回当前视图，不是各 rank 的因果历史；查询慢或缺项不证明根因或恢复成功。仍需按 group、sequence 和设备身份对齐 Flight Recorder、系统日志与网络观测，再分别验收重启及 checkpoint 恢复。

写后确认原有 watchdog、ring buffer 和离线对齐保留，新增文字将 `MISMATCH` 与同一 communicator 的多次采样区别，保留查询不完整和日志/恢复独立验收，不将带外通道当成不受故障影响。
