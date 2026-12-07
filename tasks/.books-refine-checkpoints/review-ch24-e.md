# Ch24-e 独立语义复核收据

2026-11-17；owner `MULTIMODAL-GENERATIVE-PARADIGMS`。仅写 Ch24 本段与本收据；未用作者结论、旧收据或 todo 代替判断。

## 实际范围与语义判断

连续逐段实读当前 L1567–2269（266280 bytes），包含七个完整自然单元：

1. 同一路径上的目标、条件与数值修正
2. 反向核与训练状态分别约束哪些误差
3. 连续高斯去噪迁往离散文本时，采样路径也要重验
4. Timestep Embedding 也是可写入的控制通道
5. Continuous 与 Discrete Flow 的等价是有条件的
6. Velocity 目标的混合表示与 Transport 分支身份需要分开
7. 预测空间也可以从 Flat Vocabulary 改为树上的条件分支

实读直接前文的局部编辑/条件与数值路径交接，以及 Ch23 正文末 L5025–5070、Ch25 开篇至 state ownership 接口。前者交出 codec/time/provenance 身份，本段区分目标、条件、源、求解器与提交；后者才拥有 action-conditioned transition、observed/belief/imagined state，不把本段视频/运动控制的观感当真实环境转移。

平方回归条件均值、time-only 与 endpoint 重权、coupling 两端边缘、oracle 访问下界、有限步/初始化/支持误差、连续文本读出与 likelihood bound、continuous/discrete 条件等价，以及 mixture 表示与固定/随机路由的不同责任已顺读核因果。已有反侧、成本与回退有效，通顺处未改；没有将 source 名称、低 loss、较低 NFE 或局部指标提升当成无损/净速证据。

## 两处最小修改与必要原件

- L1607：定义固定时间/外部条件下的 `Y`（当前状态）、`Δ`（配对 velocity 标签），补非负权、相关矩可积和 `E[w|Y]>0`，使加权平方回归比值及其适用域可读。保留原比值、target tilt、原人口/部署支持与完整费用边界；这是原公式的条件解释，不扩写论文结果。
- L2184：将“只有可测尺度恢复等充分性成立才相等”纠为条件噪声均值相等的判据，并明确精确尺度恢复仅为充分条件，保留渐近≠有限维同 risk、C=1 失效等限制。只为此窄核 [2606.20416v1 §3 Thm3.1(3)/3.2](https://arxiv.org/html/2606.20416v1#S3)：前者是 measurable-map sufficient condition，后者仅给高维概率恢复。没有全量重审本段旧论文、复现实验或改变其数值结论。

## 保存、读回与保全

修改前全章实际快照 `/private/tmp/ch24-e-before-20261117.md`：2317734 bytes，SHA256 `112ecd5e3723d9e616d218d912713543a302fa4b5e2a9850ef5377adb2bb783a`。

修改后全章实际快照 `/private/tmp/ch24-e-after-20261117.md`：2317918 bytes，SHA256 `377df97d9d150f23c6bc9a72a57a3d34d9535bbc101499a2b0170e1b89dc5186`；当前章与保存后快照逐字节相同。双侧快照的两处原段、新段及前后文均实际读回，完整双侧 diff 仅 L1607/L2184 两行替换；行数不变、范围前缀/后缀逐字节保留，全部 headings、source-family/semantic-body-binding 和 URL 序列相同，原公式与有效机制/反侧/证据未删。

本轮起始基线仍为 `/private/tmp/books-semantic-review-20261117-rNcFM5/books`，持久归档见共同 plan 的 `baseline-before-independent-20261117.tar.gz`；本收据不将临时文件当永久基线，也不以本轮双侧核对补足首轮完整原稿缺失。

机械 QA：46 围栏配对闭合；10 个本地链接路径、4 个本地 anchor 检查无缺；限定 working/cached `git diff --check` 均通过。机械检查仅作保存/结构验证，不代替上述语义实读。未 stage、commit、push，未写共享文件或邻章，研究仍暂停。

## 精确续读点

下一完整未审单元为 L2270 `### 可逆条件密度与连续时间 Flow 不是同一种“流”`。曾读取其开头作边界探查，不授该单元复核。L2270 以后仍未完成，真正章末 `## Review notes` 在 L5370，未把中途 source/binding 注释当章末；本收据不授全章或全书通过。
