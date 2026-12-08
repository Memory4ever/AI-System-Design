# 2024 Weekly：官方 PyPI 分发时间切片

执行 2026-12-08T13:10:19+08:00。在每个 [PyPI 项目 JSON](https://docs.pypi.org/api/json/) 的 `releases` 数组下，以精确版本的首件可见工件 `upload_time_iso_8601` 为分发时间，换算北京时间自然日，按 2023-12-31～2024-12-28 过滤。此处读取的是当前仍可见的项目登记全集，无分页；只有至少含一个具文件名与上传时间的版本才可判日。晚传的系统／ABI 工件不另计新的版本事件。

这份索引只承担包分发源的真实边界，不代表 GitHub Official Release、主线提交、早期作者发布、其它包索引或已删除的工件。当窗有包发行时，仍须对照具体官方 release、准确版本与必要实现，不能依据时间表决定贡献、跳过撤回说明或宣称跨平台可用。此处不单列 nightly、不扫描每日来源。

实得 14 个项目与 222 条窗内版本分发记录。不同包（如 NCCL CUDA 11/12）可以同属一个实现家族；此计数只用于查分发，不是候选数。

## 实取响应与止点

| 来源 | 项目 JSON | 可判日版本 | 窗内 | 窗前与窗后最邻近日期的可见版本 | 原响应 SHA-256 |
| --- | --- | ---: | ---: | --- | --- |
| SRC-PYTORCH | [torch](https://pypi.org/pypi/torch/json) | 52 | 9 | 2023-12-15 `2.1.2`；2025-01-30 `2.6.0` | `d701ff3e0226814ef0fcdf5a4e8f8cb6167aead26ae304a90631bb5bad9b3289` (895766 B) |
| SRC-MEGATRON-LM | [megatron-core](https://pypi.org/pypi/megatron-core/json) | 398 | 5 | 2023-12-14 `0.4.0`；2025-02-18 `0.10.0` | `bac5ccf97059076254c814d7c0477b28643eb67a65d1f9b5e1c16a47db8b8d3e` (1875021 B) |
| SRC-DEEPSPEED | [deepspeed](https://pypi.org/pypi/deepspeed/json) | 137 | 20 | 2023-12-21 `0.12.6`；2025-01-22 `0.16.3` | `20e4e28c246425b63a98245f06c3ac66523d783bc9e86c1b19044c2e6ece4937` (153406 B) |
| SRC-VERL | [verl](https://pypi.org/pypi/verl/json) | 20 | 3 | 本响应无；2025-02-16 `0.2` | `77b08977a57513ef5ca36fded96e2e6722bfadc9aa912203b9dd4f09f8c2aa56` (79301 B) |
| SRC-VLLM | [vllm](https://pypi.org/pypi/vllm/json) | 102 | 30 | 2023-12-18 `0.2.6`；2025-01-28 `0.7.0` | `b6ed03d733ed615a8cb9e42b90421562b38fc133bb65a6c5e972eb6fda5bf9e1` (266084 B) |
| SRC-SGLANG | [sglang](https://pypi.org/pypi/sglang/json) | 161 | 64 | 本响应无；2024-12-30 `0.4.1.post2` | `13eb4d8e3ed5b5f04eb145d23b4043150a0c01d93d46f857d42afe7426d5d804` (369181 B) |
| SRC-TRITON-LANGUAGE | [triton](https://pypi.org/pypi/triton/json) | 23 | 5 | 2023-09-01 `2.1.0`；2025-01-23 `3.2.0` | `2664bdb2c9da4439eb5b3b4e9c0edef3eddd774690cec5e7d2e8745d6931d625` (175279 B) |
| SRC-FLASHINFER | [flashinfer-python](https://pypi.org/pypi/flashinfer-python/json) | 126 | 0 | 本响应无；2025-01-09 `0.2.0.post1` | `96514c342c4068120eb46b1d638f9571ef45393dacc455190b2878066a7907de` (184976 B) |
| SRC-NCCL | [nvidia-nccl-cu11](https://pypi.org/pypi/nvidia-nccl-cu11/json) | 10 | 2 | 2023-10-25 `2.19.3`；本响应无 | `b7cf7f98c8ea66826e5875615d52867d0bd4bbd0200019c36a3af6fc3e74af0e` (11806 B) |
| SRC-NCCL | [nvidia-nccl-cu12](https://pypi.org/pypi/nvidia-nccl-cu12/json) | 35 | 5 | 2023-10-25 `2.19.3`；2025-01-07 `2.24.3` | `52b51d0435c01fc58ceeb060c6ee1a1c1879303e08bb23eee43a9f368c82515d` (57348 B) |
| SRC-HF-TRANSFORMERS | [transformers](https://pypi.org/pypi/transformers/json) | 259 | 38 | 2023-12-19 `4.36.2`；2025-01-10 `4.48.0` | `e7ee59ebf73fa48e92f24944271af6e8cdf3dd66190f16906a176f1e67ee15b1` (434016 B) |
| SRC-KSERVE | [kserve](https://pypi.org/pypi/kserve/json) | 57 | 11 | 2023-12-25 `0.12.0rc0`；2025-01-28 `0.15.0rc0` | `8fad31452a33ef868c4ac7c5afc747919e25effa96e2e60296a073e05cee1943` (102350 B) |
| SRC-RAY | [ray](https://pypi.org/pypi/ray/json) | 142 | 24 | 2023-12-21 `2.9.0`；2025-01-23 `2.41.0` | `de99ef9f233e1b12fbe8c62126c76e9dbf2736285c69e0c3c679ca739177b67b` (1754562 B) |
| SRC-MCP | [mcp](https://pypi.org/pypi/mcp/json) | 73 | 6 | 本响应无；2025-01-03 `1.1.3` | `dbf6d84210b202e6bdeecd90e6c386c41c4727d4f4bbafe7807eccf464f5f204` (120104 B) |

## 窗内分发清单

按每条分发在北京时间的日期路由到周，不拿仓库创建时间、tag/备注或文件名替代。在此清单没有任何行的周，仅可说本次上述 PyPI 项目中没有可见的首次上传，不代其余入口。`yanked` 是当前响应的状态，不能倒推当时主动撤回。

### 2024-W01

| 北京日期 | 精确 PyPI 版本 | 首件 UTC | Yanked |
| --- | --- | --- | --- |
| 2024-01-04 | [vllm 0.2.7](https://pypi.org/pypi/vllm/0.2.7/json) | `2024-01-04T02:00:15.174765Z` | 否 |

### 2024-W02

| 北京日期 | 精确 PyPI 版本 | 首件 UTC | Yanked |
| --- | --- | --- | --- |
| 2024-01-10 | [triton 2.2.0](https://pypi.org/pypi/triton/2.2.0/json) | `2024-01-10T03:11:56.576448Z` | 否 |

### 2024-W03

| 北京日期 | 精确 PyPI 版本 | 首件 UTC | Yanked |
| --- | --- | --- | --- |
| 2024-01-16 | [sglang 0.1.3](https://pypi.org/pypi/sglang/0.1.3/json) | `2024-01-16T05:56:37.988006Z` | 否 |
| 2024-01-17 | [sglang 0.1.4](https://pypi.org/pypi/sglang/0.1.4/json) | `2024-01-16T23:50:25.226544Z` | 否 |
| 2024-01-18 | [sglang 0.1.5](https://pypi.org/pypi/sglang/0.1.5/json) | `2024-01-18T02:39:39.696678Z` | 否 |
| 2024-01-19 | [ray 2.9.1](https://pypi.org/pypi/ray/2.9.1/json) | `2024-01-19T00:23:03.084904Z` | 否 |
| 2024-01-20 | [deepspeed 0.13.0](https://pypi.org/pypi/deepspeed/0.13.0/json) | `2024-01-19T23:27:57.595291Z` | 否 |

### 2024-W04

| 北京日期 | 精确 PyPI 版本 | 首件 UTC | Yanked |
| --- | --- | --- | --- |
| 2024-01-21 | [sglang 0.1.6](https://pypi.org/pypi/sglang/0.1.6/json) | `2024-01-21T09:46:55.802774Z` | 否 |
| 2024-01-21 | [sglang 0.1.7](https://pypi.org/pypi/sglang/0.1.7/json) | `2024-01-21T10:31:44.028685Z` | 否 |
| 2024-01-22 | [transformers 4.37.0](https://pypi.org/pypi/transformers/4.37.0/json) | `2024-01-22T11:13:41.587765Z` | 否 |
| 2024-01-24 | [deepspeed 0.13.1](https://pypi.org/pypi/deepspeed/0.13.1/json) | `2024-01-23T23:02:47.965429Z` | 否 |
| 2024-01-24 | [sglang 0.1.9](https://pypi.org/pypi/sglang/0.1.9/json) | `2024-01-24T11:37:10.277877Z` | 否 |
| 2024-01-25 | [transformers 4.37.1](https://pypi.org/pypi/transformers/4.37.1/json) | `2024-01-24T16:12:39.715959Z` | 否 |
| 2024-01-27 | [kserve 0.12.0rc1](https://pypi.org/pypi/kserve/0.12.0rc1/json) | `2024-01-27T14:10:59.612122Z` | 否 |

### 2024-W05

| 北京日期 | 精确 PyPI 版本 | 首件 UTC | Yanked |
| --- | --- | --- | --- |
| 2024-01-30 | [transformers 4.37.2](https://pypi.org/pypi/transformers/4.37.2/json) | `2024-01-29T16:11:13.625425Z` | 否 |
| 2024-01-30 | [sglang 0.1.10](https://pypi.org/pypi/sglang/0.1.10/json) | `2024-01-30T15:40:10.973100Z` | 否 |
| 2024-01-31 | [torch 2.2.0](https://pypi.org/pypi/torch/2.2.0/json) | `2024-01-30T17:28:30.325206Z` | 否 |
| 2024-01-31 | [vllm 0.3.0](https://pypi.org/pypi/vllm/0.3.0/json) | `2024-01-31T10:02:47.312416Z` | 否 |
| 2024-02-03 | [sglang 0.1.11](https://pypi.org/pypi/sglang/0.1.11/json) | `2024-02-03T10:53:15.471710Z` | 否 |

### 2024-W06

| 北京日期 | 精确 PyPI 版本 | 首件 UTC | Yanked |
| --- | --- | --- | --- |
| 2024-02-06 | [ray 2.9.2](https://pypi.org/pypi/ray/2.9.2/json) | `2024-02-05T22:50:44.223800Z` | 否 |

### 2024-W07

| 北京日期 | 精确 PyPI 版本 | 首件 UTC | Yanked |
| --- | --- | --- | --- |
| 2024-02-11 | [sglang 0.1.12](https://pypi.org/pypi/sglang/0.1.12/json) | `2024-02-11T14:45:55.273711Z` | 否 |
| 2024-02-13 | [deepspeed 0.13.2](https://pypi.org/pypi/deepspeed/0.13.2/json) | `2024-02-12T17:20:29.466347Z` | 否 |
| 2024-02-17 | [vllm 0.3.1](https://pypi.org/pypi/vllm/0.3.1/json) | `2024-02-17T01:15:05.054714Z` | 否 |

### 2024-W08

| 北京日期 | 精确 PyPI 版本 | 首件 UTC | Yanked |
| --- | --- | --- | --- |
| 2024-02-21 | [transformers 4.38.0](https://pypi.org/pypi/transformers/4.38.0/json) | `2024-02-21T13:39:58.756661Z` | 否 |
| 2024-02-22 | [vllm 0.3.2](https://pypi.org/pypi/vllm/0.3.2/json) | `2024-02-21T21:13:34.157271Z` | 否 |
| 2024-02-22 | [transformers 4.38.1](https://pypi.org/pypi/transformers/4.38.1/json) | `2024-02-22T00:24:30.578953Z` | 否 |
| 2024-02-23 | [torch 2.2.1](https://pypi.org/pypi/torch/2.2.1/json) | `2024-02-22T19:14:18.188848Z` | 否 |
| 2024-02-23 | [ray 2.9.3](https://pypi.org/pypi/ray/2.9.3/json) | `2024-02-22T19:42:56.687493Z` | 否 |
| 2024-02-24 | [deepspeed 0.13.3](https://pypi.org/pypi/deepspeed/0.13.3/json) | `2024-02-23T22:59:36.596468Z` | 否 |

### 2024-W09

| 北京日期 | 精确 PyPI 版本 | 首件 UTC | Yanked |
| --- | --- | --- | --- |
| 2024-02-26 | [kserve 0.12.0](https://pypi.org/pypi/kserve/0.12.0/json) | `2024-02-25T17:18:23.673262Z` | 否 |
| 2024-02-26 | [megatron-core 0.5.0](https://pypi.org/pypi/megatron-core/0.5.0/json) | `2024-02-25T21:48:43.152963Z` | 否 |
| 2024-02-27 | [deepspeed 0.13.4](https://pypi.org/pypi/deepspeed/0.13.4/json) | `2024-02-26T23:53:30.430494Z` | 否 |
| 2024-03-01 | [transformers 4.38.2](https://pypi.org/pypi/transformers/4.38.2/json) | `2024-03-01T03:24:16.271123Z` | 否 |
| 2024-03-02 | [vllm 0.3.3](https://pypi.org/pypi/vllm/0.3.3/json) | `2024-03-01T22:41:10.059631Z` | 否 |

### 2024-W10

| 北京日期 | 精确 PyPI 版本 | 首件 UTC | Yanked |
| --- | --- | --- | --- |
| 2024-03-06 | [deepspeed 0.13.5](https://pypi.org/pypi/deepspeed/0.13.5/json) | `2024-03-06T01:17:22.260500Z` | 否 |
| 2024-03-06 | [nvidia-nccl-cu12 2.20.5](https://pypi.org/pypi/nvidia-nccl-cu12/2.20.5/json) | `2024-03-06T04:30:20.663548Z` | 否 |
| 2024-03-06 | [nvidia-nccl-cu11 2.20.5](https://pypi.org/pypi/nvidia-nccl-cu11/2.20.5/json) | `2024-03-06T04:30:49.930634Z` | 否 |
| 2024-03-08 | [deepspeed 0.14.0](https://pypi.org/pypi/deepspeed/0.14.0/json) | `2024-03-08T01:11:46.865466Z` | 否 |

### 2024-W11

| 北京日期 | 精确 PyPI 版本 | 首件 UTC | Yanked |
| --- | --- | --- | --- |
| 2024-03-11 | [sglang 0.1.13](https://pypi.org/pypi/sglang/0.1.13/json) | `2024-03-11T12:50:45.684381Z` | 否 |

### 2024-W12

| 北京日期 | 精确 PyPI 版本 | 首件 UTC | Yanked |
| --- | --- | --- | --- |
| 2024-03-21 | [transformers 4.39.0](https://pypi.org/pypi/transformers/4.39.0/json) | `2024-03-21T01:18:22.567575Z` | 否 |
| 2024-03-22 | [ray 2.10.0](https://pypi.org/pypi/ray/2.10.0/json) | `2024-03-21T18:35:24.336830Z` | 否 |
| 2024-03-23 | [transformers 4.39.1](https://pypi.org/pypi/transformers/4.39.1/json) | `2024-03-22T16:56:50.271857Z` | 否 |
| 2024-03-23 | [sglang 0.1.14](https://pypi.org/pypi/sglang/0.1.14/json) | `2024-03-22T20:44:04.872030Z` | 否 |

### 2024-W13

| 北京日期 | 精确 PyPI 版本 | 首件 UTC | Yanked |
| --- | --- | --- | --- |
| 2024-03-28 | [torch 2.2.2](https://pypi.org/pypi/torch/2.2.2/json) | `2024-03-27T21:06:18.921769Z` | 否 |
| 2024-03-29 | [transformers 4.39.2](https://pypi.org/pypi/transformers/4.39.2/json) | `2024-03-28T17:30:58.705609Z` | 否 |

### 2024-W14

| 北京日期 | 精确 PyPI 版本 | 首件 UTC | Yanked |
| --- | --- | --- | --- |
| 2024-03-31 | [vllm 0.4.0](https://pypi.org/pypi/vllm/0.4.0/json) | `2024-03-31T03:46:25.590476Z` | 否 |
| 2024-04-02 | [transformers 4.39.3](https://pypi.org/pypi/transformers/4.39.3/json) | `2024-04-02T09:36:00.871869Z` | 否 |
| 2024-04-03 | [nvidia-nccl-cu12 2.20.3](https://pypi.org/pypi/nvidia-nccl-cu12/2.20.3/json) | `2024-04-02T16:04:49.764457Z` | 否 |
| 2024-04-03 | [nvidia-nccl-cu12 2.21.5](https://pypi.org/pypi/nvidia-nccl-cu12/2.21.5/json) | `2024-04-03T15:32:57.427233Z` | 否 |
| 2024-04-03 | [nvidia-nccl-cu11 2.21.5](https://pypi.org/pypi/nvidia-nccl-cu11/2.21.5/json) | `2024-04-03T15:33:12.879896Z` | 否 |
| 2024-04-04 | [vllm 0.4.0.post1](https://pypi.org/pypi/vllm/0.4.0.post1/json) | `2024-04-03T17:18:29.685114Z` | 否 |
| 2024-04-05 | [triton 2.3.0](https://pypi.org/pypi/triton/2.3.0/json) | `2024-04-05T02:47:42.984432Z` | 否 |

### 2024-W16

| 北京日期 | 精确 PyPI 版本 | 首件 UTC | Yanked |
| --- | --- | --- | --- |
| 2024-04-16 | [deepspeed 0.14.1](https://pypi.org/pypi/deepspeed/0.14.1/json) | `2024-04-15T19:52:37.790434Z` | 否 |
| 2024-04-18 | [ray 2.11.0](https://pypi.org/pypi/ray/2.11.0/json) | `2024-04-17T21:01:45.760885Z` | 否 |
| 2024-04-18 | [transformers 4.40.0](https://pypi.org/pypi/transformers/4.40.0/json) | `2024-04-18T13:59:33.427708Z` | 否 |
| 2024-04-20 | [megatron-core 0.6.0](https://pypi.org/pypi/megatron-core/0.6.0/json) | `2024-04-19T23:50:11.237825Z` | 否 |

### 2024-W17

| 北京日期 | 精确 PyPI 版本 | 首件 UTC | Yanked |
| --- | --- | --- | --- |
| 2024-04-21 | [kserve 0.12.1](https://pypi.org/pypi/kserve/0.12.1/json) | `2024-04-21T13:38:01.752495Z` | 否 |
| 2024-04-24 | [transformers 4.40.1](https://pypi.org/pypi/transformers/4.40.1/json) | `2024-04-23T22:01:10.479363Z` | 否 |
| 2024-04-24 | [deepspeed 0.14.2](https://pypi.org/pypi/deepspeed/0.14.2/json) | `2024-04-23T23:26:47.909011Z` | 否 |
| 2024-04-24 | [vllm 0.4.1](https://pypi.org/pypi/vllm/0.4.1/json) | `2024-04-24T04:37:09.923934Z` | 否 |
| 2024-04-24 | [torch 2.3.0](https://pypi.org/pypi/torch/2.3.0/json) | `2024-04-24T15:43:59.579025Z` | 否 |
| 2024-04-26 | [ray 2.12.0](https://pypi.org/pypi/ray/2.12.0/json) | `2024-04-25T20:08:48.362557Z` | 否 |

### 2024-W18

| 北京日期 | 精确 PyPI 版本 | 首件 UTC | Yanked |
| --- | --- | --- | --- |
| 2024-05-02 | [ray 2.20.0](https://pypi.org/pypi/ray/2.20.0/json) | `2024-05-01T20:47:00.381770Z` | 否 |

### 2024-W19

| 北京日期 | 精确 PyPI 版本 | 首件 UTC | Yanked |
| --- | --- | --- | --- |
| 2024-05-05 | [vllm 0.4.2](https://pypi.org/pypi/vllm/0.4.2/json) | `2024-05-05T07:14:31.077582Z` | 否 |
| 2024-05-07 | [transformers 4.40.2](https://pypi.org/pypi/transformers/4.40.2/json) | `2024-05-06T16:07:56.121833Z` | 否 |
| 2024-05-07 | [kserve 0.13.0rc0](https://pypi.org/pypi/kserve/0.13.0rc0/json) | `2024-05-07T10:12:23.706044Z` | 否 |
| 2024-05-09 | [ray 2.21.0](https://pypi.org/pypi/ray/2.21.0/json) | `2024-05-08T20:29:44.911705Z` | 否 |

### 2024-W20

| 北京日期 | 精确 PyPI 版本 | 首件 UTC | Yanked |
| --- | --- | --- | --- |
| 2024-05-13 | [sglang 0.1.15](https://pypi.org/pypi/sglang/0.1.15/json) | `2024-05-12T21:29:37.536437Z` | 否 |
| 2024-05-14 | [sglang 0.1.16](https://pypi.org/pypi/sglang/0.1.16/json) | `2024-05-14T00:30:44.335148Z` | 否 |
| 2024-05-15 | [ray 2.22.0](https://pypi.org/pypi/ray/2.22.0/json) | `2024-05-14T23:39:50.227685Z` | 否 |
| 2024-05-18 | [transformers 4.41.0](https://pypi.org/pypi/transformers/4.41.0/json) | `2024-05-17T16:28:24.727617Z` | 否 |

### 2024-W21

| 北京日期 | 精确 PyPI 版本 | 首件 UTC | Yanked |
| --- | --- | --- | --- |
| 2024-05-21 | [kserve 0.13.0rc1](https://pypi.org/pypi/kserve/0.13.0rc1/json) | `2024-05-21T09:59:04.295011Z` | 否 |
| 2024-05-23 | [transformers 4.41.1](https://pypi.org/pypi/transformers/4.41.1/json) | `2024-05-22T20:36:40.891664Z` | 否 |
| 2024-05-23 | [ray 2.23.0](https://pypi.org/pypi/ray/2.23.0/json) | `2024-05-22T22:51:23.992127Z` | 否 |

### 2024-W22

| 北京日期 | 精确 PyPI 版本 | 首件 UTC | Yanked |
| --- | --- | --- | --- |
| 2024-05-28 | [triton 2.3.1](https://pypi.org/pypi/triton/2.3.1/json) | `2024-05-27T21:44:18.740873Z` | 否 |
| 2024-05-31 | [transformers 4.41.2](https://pypi.org/pypi/transformers/4.41.2/json) | `2024-05-30T17:59:20.944587Z` | 否 |
| 2024-06-01 | [vllm 0.4.3](https://pypi.org/pypi/vllm/0.4.3/json) | `2024-06-01T04:29:44.284977Z` | 否 |

### 2024-W23

| 北京日期 | 精确 PyPI 版本 | 首件 UTC | Yanked |
| --- | --- | --- | --- |
| 2024-06-05 | [kserve 0.13.0](https://pypi.org/pypi/kserve/0.13.0/json) | `2024-06-05T13:38:55.765039Z` | 否 |
| 2024-06-06 | [torch 2.3.1](https://pypi.org/pypi/torch/2.3.1/json) | `2024-06-05T16:39:11.615367Z` | 否 |
| 2024-06-06 | [megatron-core 0.7.0](https://pypi.org/pypi/megatron-core/0.7.0/json) | `2024-06-05T23:09:03.912120Z` | 否 |
| 2024-06-07 | [ray 2.24.0](https://pypi.org/pypi/ray/2.24.0/json) | `2024-06-06T18:13:49.463921Z` | 否 |
| 2024-06-08 | [sglang 0.1.17](https://pypi.org/pypi/sglang/0.1.17/json) | `2024-06-08T02:54:30.413242Z` | 否 |

### 2024-W24

| 北京日期 | 精确 PyPI 版本 | 首件 UTC | Yanked |
| --- | --- | --- | --- |
| 2024-06-12 | [vllm 0.5.0](https://pypi.org/pypi/vllm/0.5.0/json) | `2024-06-11T23:05:48.302219Z` | 否 |
| 2024-06-13 | [deepspeed 0.14.3](https://pypi.org/pypi/deepspeed/0.14.3/json) | `2024-06-12T18:15:57.979949Z` | 否 |
| 2024-06-14 | [vllm 0.5.0.post1](https://pypi.org/pypi/vllm/0.5.0.post1/json) | `2024-06-14T06:10:04.685728Z` | 否 |

### 2024-W25

| 北京日期 | 精确 PyPI 版本 | 首件 UTC | Yanked |
| --- | --- | --- | --- |
| 2024-06-19 | [nvidia-nccl-cu12 2.22.3](https://pypi.org/pypi/nvidia-nccl-cu12/2.22.3/json) | `2024-06-19T03:24:33.785882Z` | 否 |
| 2024-06-21 | [ray 2.30.0](https://pypi.org/pypi/ray/2.30.0/json) | `2024-06-20T22:56:54.598914Z` | 否 |
| 2024-06-22 | [deepspeed 0.14.4](https://pypi.org/pypi/deepspeed/0.14.4/json) | `2024-06-21T17:34:35.846780Z` | 否 |

### 2024-W26

| 北京日期 | 精确 PyPI 版本 | 首件 UTC | Yanked |
| --- | --- | --- | --- |
| 2024-06-27 | [ray 2.31.0](https://pypi.org/pypi/ray/2.31.0/json) | `2024-06-26T21:45:32.336712Z` | 否 |
| 2024-06-27 | [transformers 4.42.0](https://pypi.org/pypi/transformers/4.42.0/json) | `2024-06-27T15:47:24.745417Z` | 否 |
| 2024-06-28 | [transformers 4.42.1](https://pypi.org/pypi/transformers/4.42.1/json) | `2024-06-27T17:45:34.784920Z` | 否 |
| 2024-06-28 | [transformers 4.42.2](https://pypi.org/pypi/transformers/4.42.2/json) | `2024-06-28T06:42:22.156399Z` | 否 |
| 2024-06-28 | [transformers 4.42.3](https://pypi.org/pypi/transformers/4.42.3/json) | `2024-06-28T15:35:32.960803Z` | 否 |

### 2024-W27

| 北京日期 | 精确 PyPI 版本 | 首件 UTC | Yanked |
| --- | --- | --- | --- |
| 2024-07-03 | [ray 2.32.0rc0](https://pypi.org/pypi/ray/2.32.0rc0/json) | `2024-07-03T06:29:06.657918Z` | 否 |
| 2024-07-04 | [sglang 0.1.18](https://pypi.org/pypi/sglang/0.1.18/json) | `2024-07-04T06:31:29.197720Z` | 否 |
| 2024-07-06 | [vllm 0.5.1](https://pypi.org/pypi/vllm/0.5.1/json) | `2024-07-06T02:32:58.721936Z` | 否 |

### 2024-W28

| 北京日期 | 精确 PyPI 版本 | 首件 UTC | Yanked |
| --- | --- | --- | --- |
| 2024-07-09 | [sglang 0.1.19](https://pypi.org/pypi/sglang/0.1.19/json) | `2024-07-09T09:25:39.843641Z` | 否 |
| 2024-07-11 | [ray 2.32.0](https://pypi.org/pypi/ray/2.32.0/json) | `2024-07-10T16:45:11.439524Z` | 否 |
| 2024-07-12 | [transformers 4.42.4](https://pypi.org/pypi/transformers/4.42.4/json) | `2024-07-11T17:09:33.960772Z` | 否 |

### 2024-W29

| 北京日期 | 精确 PyPI 版本 | 首件 UTC | Yanked |
| --- | --- | --- | --- |
| 2024-07-14 | [sglang 0.1.20](https://pypi.org/pypi/sglang/0.1.20/json) | `2024-07-14T00:29:45.620366Z` | 否 |
| 2024-07-16 | [vllm 0.5.2](https://pypi.org/pypi/vllm/0.5.2/json) | `2024-07-15T19:22:43.999829Z` | 否 |
| 2024-07-16 | [sglang 0.1.21](https://pypi.org/pypi/sglang/0.1.21/json) | `2024-07-15T20:30:26.823587Z` | 否 |
| 2024-07-20 | [triton 3.0.0](https://pypi.org/pypi/triton/3.0.0/json) | `2024-07-19T20:56:41.483317Z` | 否 |
| 2024-07-20 | [sglang 0.1.22](https://pypi.org/pypi/sglang/0.1.22/json) | `2024-07-20T10:40:59.122253Z` | 否 |

### 2024-W30

| 北京日期 | 精确 PyPI 版本 | 首件 UTC | Yanked |
| --- | --- | --- | --- |
| 2024-07-23 | [vllm 0.5.3](https://pypi.org/pypi/vllm/0.5.3/json) | `2024-07-23T08:55:15.460530Z` | 否 |
| 2024-07-23 | [transformers 4.43.0](https://pypi.org/pypi/transformers/4.43.0/json) | `2024-07-23T15:06:16.908311Z` | 否 |
| 2024-07-23 | [transformers 4.43.1](https://pypi.org/pypi/transformers/4.43.1/json) | `2024-07-23T15:50:29.927189Z` | 否 |
| 2024-07-24 | [vllm 0.5.3.post1](https://pypi.org/pypi/vllm/0.5.3.post1/json) | `2024-07-23T17:26:49.768830Z` | 否 |
| 2024-07-24 | [torch 2.4.0](https://pypi.org/pypi/torch/2.4.0/json) | `2024-07-24T15:26:35.668548Z` | 否 |
| 2024-07-24 | [transformers 4.43.2](https://pypi.org/pypi/transformers/4.43.2/json) | `2024-07-24T15:50:47.856713Z` | 否 |
| 2024-07-25 | [sglang 0.1.24](https://pypi.org/pypi/sglang/0.1.24/json) | `2024-07-24T22:56:08.187996Z` | 否 |
| 2024-07-25 | [sglang 0.1.25](https://pypi.org/pypi/sglang/0.1.25/json) | `2024-07-25T10:04:59.438022Z` | 否 |
| 2024-07-25 | [sglang 0.1.26](https://pypi.org/pypi/sglang/0.1.26/json) | `2024-07-25T10:48:06.810835Z` | 否 |
| 2024-07-25 | [sglang 0.2.0](https://pypi.org/pypi/sglang/0.2.0/json) | `2024-07-25T15:03:59.832167Z` | 否 |
| 2024-07-26 | [ray 2.33.0](https://pypi.org/pypi/ray/2.33.0/json) | `2024-07-25T20:18:31.793266Z` | 否 |
| 2024-07-26 | [sglang 0.2.1](https://pypi.org/pypi/sglang/0.2.1/json) | `2024-07-26T11:28:08.003328Z` | 否 |
| 2024-07-26 | [transformers 4.43.3](https://pypi.org/pypi/transformers/4.43.3/json) | `2024-07-26T15:30:30.235357Z` | 否 |
| 2024-07-27 | [sglang 0.2.2](https://pypi.org/pypi/sglang/0.2.2/json) | `2024-07-26T17:55:16.026373Z` | 否 |
| 2024-07-27 | [sglang 0.2.3](https://pypi.org/pypi/sglang/0.2.3/json) | `2024-07-26T19:37:28.444406Z` | 否 |
| 2024-07-27 | [sglang 0.2.4](https://pypi.org/pypi/sglang/0.2.4/json) | `2024-07-26T19:49:04.404338Z` | 否 |
| 2024-07-27 | [sglang 0.2.5](https://pypi.org/pypi/sglang/0.2.5/json) | `2024-07-26T19:56:58.955653Z` | 否 |

### 2024-W31

| 北京日期 | 精确 PyPI 版本 | 首件 UTC | Yanked |
| --- | --- | --- | --- |
| 2024-07-28 | [sglang 0.2.6](https://pypi.org/pypi/sglang/0.2.6/json) | `2024-07-28T03:29:52.861045Z` | 否 |
| 2024-07-29 | [kserve 0.13.1](https://pypi.org/pypi/kserve/0.13.1/json) | `2024-07-28T17:22:27.179960Z` | 否 |
| 2024-07-30 | [sglang 0.2.7](https://pypi.org/pypi/sglang/0.2.7/json) | `2024-07-30T10:41:38.539087Z` | 否 |
| 2024-07-31 | [ray 2.34.0](https://pypi.org/pypi/ray/2.34.0/json) | `2024-07-30T19:55:37.356535Z` | 否 |
| 2024-08-02 | [sglang 0.2.8](https://pypi.org/pypi/sglang/0.2.8/json) | `2024-08-01T21:18:49.677690Z` | 否 |
| 2024-08-02 | [sglang 0.2.9](https://pypi.org/pypi/sglang/0.2.9/json) | `2024-08-02T08:46:15.581479Z` | 否 |
| 2024-08-03 | [sglang 0.2.9.post1](https://pypi.org/pypi/sglang/0.2.9.post1/json) | `2024-08-02T19:08:26.263130Z` | 否 |

### 2024-W32

| 北京日期 | 精确 PyPI 版本 | 首件 UTC | Yanked |
| --- | --- | --- | --- |
| 2024-08-05 | [sglang 0.2.10](https://pypi.org/pypi/sglang/0.2.10/json) | `2024-08-04T23:53:16.153831Z` | 否 |
| 2024-08-05 | [transformers 4.43.4](https://pypi.org/pypi/transformers/4.43.4/json) | `2024-08-05T10:55:56.757701Z` | 否 |
| 2024-08-06 | [vllm 0.5.4](https://pypi.org/pypi/vllm/0.5.4/json) | `2024-08-05T23:46:53.142239Z` | 否 |
| 2024-08-07 | [transformers 4.44.0](https://pypi.org/pypi/transformers/4.44.0/json) | `2024-08-06T18:39:24.740868Z` | 否 |
| 2024-08-07 | [sglang 0.2.11](https://pypi.org/pypi/sglang/0.2.11/json) | `2024-08-07T12:48:25.436339Z` | 否 |

### 2024-W33

| 北京日期 | 精确 PyPI 版本 | 首件 UTC | Yanked |
| --- | --- | --- | --- |
| 2024-08-12 | [sglang 0.2.12](https://pypi.org/pypi/sglang/0.2.12/json) | `2024-08-12T11:00:00.154545Z` | 否 |
| 2024-08-13 | [megatron-core 0.8.0](https://pypi.org/pypi/megatron-core/0.8.0/json) | `2024-08-13T11:14:53.914711Z` | 否 |
| 2024-08-16 | [sglang 0.2.13](https://pypi.org/pypi/sglang/0.2.13/json) | `2024-08-15T17:51:12.576070Z` | 否 |
| 2024-08-16 | [deepspeed 0.14.5](https://pypi.org/pypi/deepspeed/0.14.5/json) | `2024-08-15T18:06:11.203918Z` | 否 |

### 2024-W34

| 北京日期 | 精确 PyPI 版本 | 首件 UTC | Yanked |
| --- | --- | --- | --- |
| 2024-08-21 | [transformers 4.44.1](https://pypi.org/pypi/transformers/4.44.1/json) | `2024-08-20T17:51:45.066993Z` | 否 |
| 2024-08-23 | [transformers 4.44.2](https://pypi.org/pypi/transformers/4.44.2/json) | `2024-08-22T16:56:29.207126Z` | 否 |
| 2024-08-23 | [deepspeed 0.15.0](https://pypi.org/pypi/deepspeed/0.15.0/json) | `2024-08-22T22:48:05.491687Z` | 否 |
| 2024-08-24 | [vllm 0.5.5](https://pypi.org/pypi/vllm/0.5.5/json) | `2024-08-23T19:28:39.295449Z` | 否 |

### 2024-W35

| 北京日期 | 精确 PyPI 版本 | 首件 UTC | Yanked |
| --- | --- | --- | --- |
| 2024-08-26 | [sglang 0.2.14](https://pypi.org/pypi/sglang/0.2.14/json) | `2024-08-26T14:28:49.950955Z` | 否 |
| 2024-08-28 | [ray 2.35.0](https://pypi.org/pypi/ray/2.35.0/json) | `2024-08-27T22:09:04.241977Z` | 否 |
| 2024-08-28 | [sglang 0.2.14.post1](https://pypi.org/pypi/sglang/0.2.14.post1/json) | `2024-08-28T11:17:16.226937Z` | 否 |
| 2024-08-29 | [sglang 0.2.14.post2](https://pypi.org/pypi/sglang/0.2.14.post2/json) | `2024-08-28T18:46:59.621060Z` | 否 |

### 2024-W36

| 北京日期 | 精确 PyPI 版本 | 首件 UTC | Yanked |
| --- | --- | --- | --- |
| 2024-09-01 | [kserve 0.14.0rc0](https://pypi.org/pypi/kserve/0.14.0rc0/json) | `2024-08-31T23:36:21.735591Z` | 否 |
| 2024-09-02 | [sglang 0.2.15](https://pypi.org/pypi/sglang/0.2.15/json) | `2024-09-02T05:23:02.503273Z` | 否 |
| 2024-09-04 | [sglang 0.3.0](https://pypi.org/pypi/sglang/0.3.0/json) | `2024-09-03T20:32:45.911478Z` | 否 |
| 2024-09-05 | [torch 2.4.1](https://pypi.org/pypi/torch/2.4.1/json) | `2024-09-04T19:10:42.948656Z` | 否 |
| 2024-09-05 | [deepspeed 0.15.1](https://pypi.org/pypi/deepspeed/0.15.1/json) | `2024-09-05T01:33:59.889060Z` | 否 |
| 2024-09-05 | [vllm 0.6.0](https://pypi.org/pypi/vllm/0.6.0/json) | `2024-09-05T04:26:12.098403Z` | 否 |

### 2024-W37

| 北京日期 | 精确 PyPI 版本 | 首件 UTC | Yanked |
| --- | --- | --- | --- |
| 2024-09-12 | [vllm 0.6.1](https://pypi.org/pypi/vllm/0.6.1/json) | `2024-09-11T22:18:35.478070Z` | 否 |
| 2024-09-12 | [nvidia-nccl-cu12 2.23.4](https://pypi.org/pypi/nvidia-nccl-cu12/2.23.4/json) | `2024-09-11T23:29:56.861605Z` | 否 |
| 2024-09-13 | [vllm 0.6.1.post1](https://pypi.org/pypi/vllm/0.6.1.post1/json) | `2024-09-13T05:01:49.161505Z` | 否 |
| 2024-09-14 | [vllm 0.6.1.post2](https://pypi.org/pypi/vllm/0.6.1.post2/json) | `2024-09-13T18:56:23.463124Z` | 否 |

### 2024-W38

| 北京日期 | 精确 PyPI 版本 | 首件 UTC | Yanked |
| --- | --- | --- | --- |
| 2024-09-15 | [sglang 0.3.1](https://pypi.org/pypi/sglang/0.3.1/json) | `2024-09-15T14:03:38.819007Z` | 否 |
| 2024-09-17 | [ray 2.36.0](https://pypi.org/pypi/ray/2.36.0/json) | `2024-09-16T19:58:14.595488Z` | 否 |
| 2024-09-17 | [sglang 0.3.1.post1](https://pypi.org/pypi/sglang/0.3.1.post1/json) | `2024-09-17T08:47:57.037498Z` | 否 |
| 2024-09-19 | [sglang 0.3.1.post2](https://pypi.org/pypi/sglang/0.3.1.post2/json) | `2024-09-19T09:04:04.495409Z` | 否 |
| 2024-09-21 | [sglang 0.3.1.post3](https://pypi.org/pypi/sglang/0.3.1.post3/json) | `2024-09-21T03:18:10.636894Z` | 否 |

### 2024-W39

| 北京日期 | 精确 PyPI 版本 | 首件 UTC | Yanked |
| --- | --- | --- | --- |
| 2024-09-24 | [ray 2.36.1](https://pypi.org/pypi/ray/2.36.1/json) | `2024-09-23T18:54:19.225579Z` | 否 |
| 2024-09-25 | [ray 2.37.0](https://pypi.org/pypi/ray/2.37.0/json) | `2024-09-24T23:30:46.831160Z` | 否 |
| 2024-09-25 | [sglang 0.3.2](https://pypi.org/pypi/sglang/0.3.2/json) | `2024-09-25T06:17:36.273183Z` | 否 |
| 2024-09-26 | [transformers 4.45.0](https://pypi.org/pypi/transformers/4.45.0/json) | `2024-09-25T18:10:28.929701Z` | 否 |
| 2024-09-26 | [vllm 0.6.2](https://pypi.org/pypi/vllm/0.6.2/json) | `2024-09-25T22:36:49.460921Z` | 否 |
| 2024-09-27 | [transformers 4.45.1](https://pypi.org/pypi/transformers/4.45.1/json) | `2024-09-26T18:06:57.772473Z` | 否 |

### 2024-W40

| 北京日期 | 精确 PyPI 版本 | 首件 UTC | Yanked |
| --- | --- | --- | --- |
| 2024-10-03 | [kserve 0.14.0rc1](https://pypi.org/pypi/kserve/0.14.0rc1/json) | `2024-10-03T08:44:31.829680Z` | 否 |

### 2024-W41

| 北京日期 | 精确 PyPI 版本 | 首件 UTC | Yanked |
| --- | --- | --- | --- |
| 2024-10-08 | [transformers 4.45.2](https://pypi.org/pypi/transformers/4.45.2/json) | `2024-10-07T17:42:51.572227Z` | 否 |
| 2024-10-09 | [sglang 0.3.3](https://pypi.org/pypi/sglang/0.3.3/json) | `2024-10-08T19:59:06.836187Z` | 否 |
| 2024-10-10 | [deepspeed 0.15.2](https://pypi.org/pypi/deepspeed/0.15.2/json) | `2024-10-09T17:47:57.730742Z` | 否 |
| 2024-10-11 | [sglang 0.3.3.post1](https://pypi.org/pypi/sglang/0.3.3.post1/json) | `2024-10-11T14:56:46.548922Z` | 否 |

### 2024-W42

| 北京日期 | 精确 PyPI 版本 | 首件 UTC | Yanked |
| --- | --- | --- | --- |
| 2024-10-15 | [triton 3.1.0](https://pypi.org/pypi/triton/3.1.0/json) | `2024-10-14T16:05:32.106954Z` | 否 |
| 2024-10-15 | [vllm 0.6.3](https://pypi.org/pypi/vllm/0.6.3/json) | `2024-10-14T21:27:11.484337Z` | 否 |
| 2024-10-16 | [kserve 0.14.0](https://pypi.org/pypi/kserve/0.14.0/json) | `2024-10-16T11:16:58.274506Z` | 否 |
| 2024-10-17 | [torch 2.5.0](https://pypi.org/pypi/torch/2.5.0/json) | `2024-10-17T14:44:26.636565Z` | 否 |
| 2024-10-18 | [vllm 0.6.3.post1](https://pypi.org/pypi/vllm/0.6.3.post1/json) | `2024-10-17T18:04:37.300240Z` | 否 |
| 2024-10-19 | [sglang 0.3.4](https://pypi.org/pypi/sglang/0.3.4/json) | `2024-10-19T15:18:04.652829Z` | 否 |

### 2024-W43

| 北京日期 | 精确 PyPI 版本 | 首件 UTC | Yanked |
| --- | --- | --- | --- |
| 2024-10-22 | [sglang 0.3.4.post1](https://pypi.org/pypi/sglang/0.3.4.post1/json) | `2024-10-22T04:17:07.468153Z` | 否 |
| 2024-10-23 | [deepspeed 0.15.3](https://pypi.org/pypi/deepspeed/0.15.3/json) | `2024-10-22T21:15:07.828453Z` | 否 |
| 2024-10-24 | [ray 2.38.0](https://pypi.org/pypi/ray/2.38.0/json) | `2024-10-23T19:27:39.784451Z` | 否 |
| 2024-10-24 | [transformers 4.46.0](https://pypi.org/pypi/transformers/4.46.0/json) | `2024-10-24T08:15:07.522175Z` | 是 |
| 2024-10-24 | [megatron-core 0.9.0](https://pypi.org/pypi/megatron-core/0.9.0/json) | `2024-10-24T10:42:06.446612Z` | 否 |
| 2024-10-26 | [sglang 0.3.4.post2](https://pypi.org/pypi/sglang/0.3.4.post2/json) | `2024-10-25T18:07:43.860557Z` | 否 |

### 2024-W44

| 北京日期 | 精确 PyPI 版本 | 首件 UTC | Yanked |
| --- | --- | --- | --- |
| 2024-10-29 | [transformers 4.46.1](https://pypi.org/pypi/transformers/4.46.1/json) | `2024-10-29T15:50:00.119544Z` | 否 |
| 2024-10-30 | [torch 2.5.1](https://pypi.org/pypi/torch/2.5.1/json) | `2024-10-29T17:32:34.081220Z` | 否 |
| 2024-11-01 | [verl 0.1rc0](https://pypi.org/pypi/verl/0.1rc0/json) | `2024-11-01T04:48:15.041966Z` | 否 |

### 2024-W45

| 北京日期 | 精确 PyPI 版本 | 首件 UTC | Yanked |
| --- | --- | --- | --- |
| 2024-11-04 | [sglang 0.3.5](https://pypi.org/pypi/sglang/0.3.5/json) | `2024-11-03T21:48:37.893951Z` | 否 |
| 2024-11-06 | [transformers 4.46.2](https://pypi.org/pypi/transformers/4.46.2/json) | `2024-11-05T18:21:50.811512Z` | 否 |
| 2024-11-09 | [deepspeed 0.15.4](https://pypi.org/pypi/deepspeed/0.15.4/json) | `2024-11-08T16:31:30.123383Z` | 否 |

### 2024-W46

| 北京日期 | 精确 PyPI 版本 | 首件 UTC | Yanked |
| --- | --- | --- | --- |
| 2024-11-13 | [ray 2.39.0](https://pypi.org/pypi/ray/2.39.0/json) | `2024-11-12T21:31:10.506308Z` | 否 |
| 2024-11-14 | [sglang 0.3.5.post1](https://pypi.org/pypi/sglang/0.3.5.post1/json) | `2024-11-13T18:27:38.293668Z` | 否 |
| 2024-11-15 | [vllm 0.6.4](https://pypi.org/pypi/vllm/0.6.4/json) | `2024-11-15T07:49:05.081144Z` | 否 |
| 2024-11-15 | [sglang 0.3.5.post2](https://pypi.org/pypi/sglang/0.3.5.post2/json) | `2024-11-15T14:54:26.936234Z` | 否 |
| 2024-11-16 | [vllm 0.6.4.post1](https://pypi.org/pypi/vllm/0.6.4.post1/json) | `2024-11-15T18:43:28.287308Z` | 否 |

### 2024-W47

| 北京日期 | 精确 PyPI 版本 | 首件 UTC | Yanked |
| --- | --- | --- | --- |
| 2024-11-19 | [transformers 4.46.3](https://pypi.org/pypi/transformers/4.46.3/json) | `2024-11-18T22:12:57.024571Z` | 否 |
| 2024-11-20 | [mcp 0.9.1](https://pypi.org/pypi/mcp/0.9.1/json) | `2024-11-20T11:37:34.333286Z` | 否 |
| 2024-11-22 | [sglang 0.3.6](https://pypi.org/pypi/sglang/0.3.6/json) | `2024-11-22T11:27:56.950157Z` | 否 |

### 2024-W48

| 北京日期 | 精确 PyPI 版本 | 首件 UTC | Yanked |
| --- | --- | --- | --- |
| 2024-11-25 | [mcp 1.0.0](https://pypi.org/pypi/mcp/1.0.0/json) | `2024-11-25T14:27:34.367301Z` | 否 |
| 2024-11-26 | [deepspeed 0.16.0](https://pypi.org/pypi/deepspeed/0.16.0/json) | `2024-11-25T20:11:51.018237Z` | 否 |
| 2024-11-26 | [sglang 0.3.6.post1](https://pypi.org/pypi/sglang/0.3.6.post1/json) | `2024-11-26T01:32:01.437597Z` | 否 |
| 2024-11-27 | [sglang 0.3.6.post2](https://pypi.org/pypi/sglang/0.3.6.post2/json) | `2024-11-27T11:35:57.615663Z` | 否 |
| 2024-11-30 | [sglang 0.3.6.post3](https://pypi.org/pypi/sglang/0.3.6.post3/json) | `2024-11-29T17:41:38.457072Z` | 否 |

### 2024-W49

| 北京日期 | 精确 PyPI 版本 | 首件 UTC | Yanked |
| --- | --- | --- | --- |
| 2024-12-04 | [sglang 0.4.0](https://pypi.org/pypi/sglang/0.4.0/json) | `2024-12-03T19:56:05.917589Z` | 否 |
| 2024-12-04 | [mcp 1.1.0](https://pypi.org/pypi/mcp/1.1.0/json) | `2024-12-03T22:39:17.880529Z` | 否 |
| 2024-12-04 | [ray 2.40.0](https://pypi.org/pypi/ray/2.40.0/json) | `2024-12-03T23:45:31.565509Z` | 否 |
| 2024-12-06 | [transformers 4.47.0](https://pypi.org/pypi/transformers/4.47.0/json) | `2024-12-05T17:29:27.956412Z` | 否 |
| 2024-12-06 | [deepspeed 0.16.1](https://pypi.org/pypi/deepspeed/0.16.1/json) | `2024-12-05T21:47:00.094077Z` | 否 |
| 2024-12-06 | [sglang 0.4.0.post1](https://pypi.org/pypi/sglang/0.4.0.post1/json) | `2024-12-06T14:08:43.419873Z` | 否 |

### 2024-W50

| 北京日期 | 精确 PyPI 版本 | 首件 UTC | Yanked |
| --- | --- | --- | --- |
| 2024-12-09 | [mcp 1.1.1](https://pypi.org/pypi/mcp/1.1.1/json) | `2024-12-09T14:45:41.584359Z` | 否 |
| 2024-12-12 | [verl 0.1rc2](https://pypi.org/pypi/verl/0.1rc2/json) | `2024-12-11T16:00:32.131779Z` | 否 |
| 2024-12-12 | [verl 0.1](https://pypi.org/pypi/verl/0.1/json) | `2024-12-11T16:10:40.665995Z` | 否 |
| 2024-12-13 | [mcp 1.1.2](https://pypi.org/pypi/mcp/1.1.2/json) | `2024-12-12T17:16:42.117828Z` | 否 |

### 2024-W51

| 北京日期 | 精确 PyPI 版本 | 首件 UTC | Yanked |
| --- | --- | --- | --- |
| 2024-12-17 | [transformers 4.47.1](https://pypi.org/pypi/transformers/4.47.1/json) | `2024-12-17T15:42:35.100450Z` | 否 |
| 2024-12-18 | [vllm 0.6.5](https://pypi.org/pypi/vllm/0.6.5/json) | `2024-12-18T00:02:45.582048Z` | 否 |
| 2024-12-19 | [deepspeed 0.16.2](https://pypi.org/pypi/deepspeed/0.16.2/json) | `2024-12-18T17:52:34.448889Z` | 否 |
| 2024-12-21 | [sglang 0.4.0.post2](https://pypi.org/pypi/sglang/0.4.0.post2/json) | `2024-12-21T13:16:58.567185Z` | 否 |

### 2024-W52

| 北京日期 | 精确 PyPI 版本 | 首件 UTC | Yanked |
| --- | --- | --- | --- |
| 2024-12-24 | [mcp 1.2.0rc1](https://pypi.org/pypi/mcp/1.2.0rc1/json) | `2024-12-23T16:46:43.712599Z` | 否 |
| 2024-12-25 | [kserve 0.14.1](https://pypi.org/pypi/kserve/0.14.1/json) | `2024-12-25T04:24:19.762718Z` | 否 |
| 2024-12-26 | [sglang 0.4.1](https://pypi.org/pypi/sglang/0.4.1/json) | `2024-12-25T23:15:15.422860Z` | 否 |
| 2024-12-27 | [vllm 0.6.6](https://pypi.org/pypi/vllm/0.6.6/json) | `2024-12-27T00:47:10.274775Z` | 否 |
| 2024-12-27 | [vllm 0.6.6.post1](https://pypi.org/pypi/vllm/0.6.6.post1/json) | `2024-12-27T07:09:03.642586Z` | 否 |
| 2024-12-28 | [sglang 0.4.1.post1](https://pypi.org/pypi/sglang/0.4.1.post1/json) | `2024-12-27T16:11:33.290433Z` | 否 |
