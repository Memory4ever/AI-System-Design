# W30 Ch36：独立 PRE

复核者：Erdos（非 W30 作者、非 Ch36 写入者）。PRE 通过；只授权证据采用边界和落点，不替代共享写入分工或实际 POST。W14 的 CollNet 正文、末注及 §6 已验，不改。

## 确版与落点

唯一 owner 为 `TRAIN-DISTRIBUTED-TRAINING`。[Ch36「拓扑映射为什么不能事后处理」](../../../../../books/part-04-training-system/36-distributed-training.md#拓扑映射为什么不能事后处理)已把提交前的链路计划与初始化后的 rank/hostname 核对分开，却没有说明初始化前 Store 与 launcher 的 socket 交接。采用作者在 [EVIDENCE 的窄提案](./EVIDENCE.md#作者补证与-books-判断)：紧接「数学上合法的 rank grid……」之后、RankGuard 所在「因此要分两次检查……」之前，加一个自然段以及一条短末注；两侧原文及 W14 不动。

- [v2.4.0 rendezvous 配置](https://github.com/pytorch/pytorch/blob/v2.4.0/torch/distributed/rendezvous.py#L62-L65)：URL 参数优先于 `USE_LIBUV`，否则默认启用；[两个 handler](https://github.com/pytorch/pytorch/blob/v2.4.0/torch/distributed/rendezvous.py#L190-L250)都读取该值。[创建分支](https://github.com/pytorch/pytorch/blob/v2.4.0/torch/distributed/rendezvous.py#L179-L187)只在普通路径把值传给 TCPStore；复用 agent Store 时参与进程只创建客户端，不据 worker 的环境重配 agent 服务端。
- [直接 Python 构造接口](https://github.com/pytorch/pytorch/blob/v2.4.0/torch/csrc/distributed/c10d/init.cpp#L1393-L1396)注明 socket 已绑定到该端口，且 `use_libuv` 缺省真。启用 libuv 时，[构造器先检查构建支持，再拒绝与 `master_listen_fd` 并用](https://github.com/pytorch/pytorch/blob/v2.4.0/torch/csrc/distributed/c10d/TCPStore.cpp#L285-L310)；[旧后端](https://github.com/pytorch/pytorch/blob/v2.4.0/torch/csrc/distributed/c10d/TCPStoreBackend.cpp#L605-L611)才走 `Socket::listenFromFd`。不把错误提示中的环境变量当成直接构造器参数，不自动回退；可依 [厂商说明](https://docs.pytorch.org/tutorials/intermediate/TCPStore_libuv_backend.html#impact)显式 `use_libuv=False`。

## 可采文字

进程组开始通信前，参与进程还要通过约定的 Store 会合，启动器能否交接端口是单独的兼容条件。以 PyTorch v2.4.0 为例，`tcp://` 或 `env://` rendezvous 自建 TCPStore 时，URL 的 `use_libuv` 覆盖 `USE_LIBUV`，缺省启用 libuv；复用 agent Store 时 worker 只连已有服务。若启动器已绑定端口并通过 `master_listen_fd` 交给直接构造的 TCPStore，libuv 不接管该 FD，须显式传 `use_libuv=False` 使用旧后端，不会自动回退。先用实际启动器验收建组与端口交接，再分别验证 rank 放置和实际 collective；初始化成功或更快不能当作梯度通信或训练吞吐更快。

末注可链接 [W30 §4](../README.md#4-证据与知识整合)与上面的确版选择、拒绝和旧后端入口，记录只采启动协同边界；不推所有 launcher、编译构建、collective 性能或实机结果。

## 余项与写后复核

接受五家族原准入与分档（vLLM、PyTorch、SGLang 各 7，Transformers、Ray 各 6）；SGLang 同族 0.2.1 需补已核分发边界：completion adapter 区分文本/ID，405B FP8 的 KV-head/loader 特判限 `tp_size <= 8`，识别附带 `quantization_config` 属性检查。不另入家族或授权泛化。独立核验仅静态证据，未运行历史二进制。

## 独立 POST

复核者：Erdos（非作者、非写入者）。结论：Ch36 实际写后通过；不代替整周 §6。

回读了 [Ch36 拓扑段](../../../../../books/part-04-training-system/36-distributed-training.md#拓扑映射为什么不能事后处理)实际 L1333 及前后：左侧仍是 rank grid 对慢链路的风险，右侧 RankGuard 仍只核查已初始化后的 rank/hostname。正文的 URL/环境变量与 agent 客户端例外、直接构造的旧后端显式选择均与 v2.4.0 原件相符，未声称自动回退、拓扑已正确或 NCCL 性能获益。[Review notes](../../../../../books/part-04-training-system/36-distributed-training.md#review-notes)实际 L2546 短注可回查确版证据；原 W14 正文 L417、末注 L2548 与相邻推导读回保留。没有改章或复现历史运行；周报候选/处置、作者自读与 §5 仍需对最终落盘稿核对。
