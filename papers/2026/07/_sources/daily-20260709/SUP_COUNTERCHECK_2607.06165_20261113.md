# EAGOR Eq6：log-score 与概率矩的受限反例

<https://arxiv.org/html/2607.06165v1#S3> §3.2 Eq2把f定义为累积log-posterior score，Eq6却以∫fω/||∫fω||读方向并令R=||∫fω||/∫f∈[0,1]。以下只反后一个概率/置信度资格，不否定SH有限带宽场的旋转闭合、逐项加和或作者有限方向结果，不核模型代码/运行。

取f(ω)=−2+ω_z。它只有L0/L1成分，故完全落在L7内；可由ℓ(ω)=exp(−2+ω_z)−ε、ε=.001得到，ℓ在[0,1]内且log(ℓ+ε)=f。∫f=−8π，∫fω=(0,0,4π/3)，印式R=−1/6，不在[0,1]。给同一logscore整体加常数不改变其归一化exp(f)对应的概率分布/峰位，却会改变印式R，进一步说明它不是概率规范下的不变量。未私自替作者将f改exp(f)后授原实现/结论；球面向量均值、intrinsic Fréchet mean与mode/MAP本也需要各自定义/资格，unimodal本身不保证一律相同。

实际Python纯标量积分解析值重算（非论文实现/机器人动作）：

```text
{'field': 'f(omega)=-2+omega_z=log(exp(-2+omega_z))', 'likelihood_range': (0.049787068367863944, 0.36787944117144233), 'integral_f': -25.132741228718345, 'moment_norm': 4.1887902047863905, 'Eq6_resultant_length': -0.16666666666666666, 'shifted_logscore_f_plus_3_integral': 12.566370614359172, 'shifted_resultant_length': 0.3333333333333333}
```

上述output的likelihood_range为ℓ+ε，实际ℓ减去.001仍合法。只把本文几何score-state路径留作采用，posterior校准/MAP/Fréchet与R置信度子保证隔离；需要精确定义/规范/验证后定点重开，不因此扩扫无关版本或全部附件。

