# DisCo-CLIP：Ch36 实际写入交接

- 主协调通过[独立 PRE](DISCO_PRE_INDEPENDENT.md)，只授权 `TRAIN-DISTRIBUTED-TRAINING` 的 Ch36 单段。实际磁盘段唯一标记 `SF-2023-ARXIV-2304-08480`，位于隐式／显式 collective 比较之后和原 `SF-2024-ARXIV-2410-17243` 环式 Inf-CL 段之前；作者核对该段和原有相邻段，未改环式正文。
- 实际段以两个方向均只保本地 anchor 行、仍驻留全局特征为第一个工作点，保原配对分母、远端贡献归还和低精度误差；当特征驻留不可行再过渡到环式分片／重算而不宣称两者实测排序。日报与 PRE 的 Table 4 同时修正时计口径，不用 author readback 代独立 POST。
- 主协调已独立核实际磁盘段、唯一标记及相邻原话，见[实际 POST](DISCO_POST_INDEPENDENT.md)。对应授权位置已释放；不代整日通过、不继续写 Ch36。
