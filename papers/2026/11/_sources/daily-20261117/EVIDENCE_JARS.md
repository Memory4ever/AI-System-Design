# 2611.18024v1 — JaRS defensive localization

JaRS: Contrast-Free Localization of Memorized Regions in Diffusion Models via Jacobian Row Sums；exact https://arxiv.org/html/2611.18024v1 / RAW_html_18024.gz，Mon16资格既有。2+1+2=5：低denoiser对角敏感度可能是平滑非记忆→逐channel signedrowsum在meanpreserving局部平均保近1而固定区域趋0，无null/早checkpoint也可定位→memory诊断须分局部平均/响应收缩与实际copy证据，不能单低曲率授泄漏。隐私/版权防御测量，不读AppK生成干预，不采提取私密内容。

实际完整题摘/§3–6、AppE所有同调参baseline/T7、J完整成本/T11；未全A–D/F–I/K/代码或复现。scaledclean-denoiser J与posteriorcov identity只oracle；真实网络J可不对称，backprop columnsum不等forwardrowsum。原称biasfree即局部Jx恒等需齐次等额外条件，本文不采泛biasfree定理。signedsum低也可能相消，非零矩阵/低variance唯一识别；genericmeanpreserving在intermediatenoise所测近似，不是所有真实图像恒等。

Prop1同亮度Gaussianprior均匀region，g=Nα²τ²/(σ²+Nα²τ²)，只是analytictoy；τ²小非必训练记忆，普通predictablestudio背景也假阳。highnoise两类都近0/lownoise都趋1故调步数必要，最终step JaRS不佳。两阶段imagegate可减falsemask却DiT gate反降All .909→.869，RVAll .849劣nullcontrast .951；无reference不等无labeledcalibration：localizationstep/detectionstep仍需memorizeddev，只有threshold可由ordinarydev设，不自动test5%FPR。

SD1.4/2.1/RV5.1真实benchmark、unconditionalDiT FFHQ70k中人为watermark/duplicate训练后采样选300WM300N139nearcopy，controlledcopy不等现实隐私泄漏率。20/80 indexsplit包含prompt/seeds/templates分组但是否避免一切template相关未另核；balancedcategory每次subsample一次非自然prevalence。GT用既有官方代码，T1评价clip/log/minmax后**用评估集mIoU最优pixelthreshold**，开发集选择ℓ/d/τ不消testpixeloracle；部署必须另外校准，不把高mIoU当落地固定threshold已验证。

T1原baselinefinalstep/noimagegate而oursdevtuned，E同调参补充8/10 best但保SD1.4All/RVAll两反侧；同devAUROC大量1.0使tie规则选择早step，test可reject真copy。每prompt4seeds平均prompt检测与每samplepixel定位不同分母，AUC .946SD1.4落后scorecontrast .969，earlyd5不授所有seed检测保障。未给independent重训seed/CI，不称显著赢8/10。

AppJ oneA6000，JaRS fp32/TF32禁用保finite-diff准确，基线官方fp16或DiTfp32，FLOPs节省3–5x不等wall同倍。平均两阶段.62–.75s vsnull .69–.81s，仍慢rawdiag .43–.50；接受率50–67%决定均费，acceptedboth .83–.92，整图1.69–1.84s另付。一个batchedcall仍8forward等效非一NFE；dev额外每model1–16min加generation1–6min，baselineSD无此开发费。precision差不是无效实验但不能拼纯算子胜负/净部署SLO。

拟Only：保无reference局部诊断替代与真实假阳/评价oracle边界，未有固定部署阈值、自然人口与真实sourcecopy验证支持下不升privacycertificate/发布gate。不是现书已完整覆盖本统计量，也不因理论toy/旧模型否贡献。未来独立memorizationGT/预冻结pixelthreshold与自然prevalence/受控成本可定点重开；当前不采用AppK缓解配置或泄漏提取操作。
