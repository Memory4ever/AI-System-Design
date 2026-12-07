# 06114 v1：定点理论/参数化反例

作者 actual 仅用 Python math 做以下无害解析算式，无模型/采样实现或实验复现，不构造任何外部动作。

取论文许可的1维标准Gaussian数据与独立标准Gaussian噪声，线性路径 alpha=t、sigma=1-t。令 q(t)=t²+(1-t)²，则边缘分布 x_t 的variance=q，Bayes velocity v*(x,t)=(2t-1)/q*x，posterior mean m_t(x)=t/q*x。在 t=.5，v*=0，m=x，故输出m的variance=.5而数据variance=1。精确边缘ODE解 x_t=sqrt(q(t))*z（z为原始噪声），终点为z；其本身的端点与jump仍不同。因此**conditional pair的直线路径**不使**conditional expectation的边缘vector field**成为常向量，更不保证posteriormean jump保持目标样本分布或精确ODE终点。不能从Prop12的straightness部分推出TJS必精确。

同一forward joint下的MMSE正交分解仍可成立，U(.5)=.5；但若比较同一ODE初始噪声的真实终点，jump误差是(1-sqrt(.5))²≈.085786，不是.5。这区分重构joint与实际ODE coupling，不否定有明确joint下的标准条件期望恒等式；一般conditionalnoise也不必Gaussian，A2那句Gaussian并非恒等式所需条件。

Eq4与A1自身给线性FM x0hat=x_t+(1-t)*v，但主T2I设置写SD3.5M x_t-sigma*v。取x_t=.5、t=.5、v=1，前者1、后者0。若checkpoint使用反时间velocity，必须显式改变所用velocity与clock定义；此v1未唯一绑定，不能替作者私修成已验recipe或冒已核实现。

actual stdout：

```text
Gaussian_t 0.5 vstar_coefficient 0.0 posterior_mean_coefficient 1.0
TJS_output_variance 0.5 data_and_exact_flow_endpoint_variance 1.0
forward_posterior_MSE_U 0.5
same_ODE_initial_noise_endpoint_MSE 0.08578643762690492
linearFM_decoder_eq4 1.0 main_S3p5_printed_minus 0.0
```

A6 actual已读：Euler误差给的是上界≤，不能从TJS上界减Euler上界，推出TJS−Euler的上界或严格优越；C_alpha_sigma=0时其严格优越条件要求U<−2epsilon，本身不可能，却文字称unconditionallysuperior。主Th11取h=1/N、t*=Nh又等1，不是所称早退。只隔离这些受影响保证与执行配方，不把它们代成“更正后算法已复现”，也不为排除具体反例扩读全部134K原件/无关实验。

普通可读部分包括已给模型的clean-estimate截断接口、条件分布下的MMSE恒等式及有限作者经验；究竟能否作独立正面命题，需要其与现有Books具体比较并由same sole独核，当前本文件不预签整familyH/I/NC。主表严格单调与Turbo/SDXL部分反向不一致、主文CIFAR30-v40步口径也须保留，不拼通用速度/质量保证。
