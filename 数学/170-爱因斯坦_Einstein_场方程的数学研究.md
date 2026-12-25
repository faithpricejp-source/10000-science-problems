# 爱因斯坦 (Einstein) 场方程的数学研究

The Mathematical Study of Einstein's Field Equations

《10000 个科学难题·数学卷》第 170 篇。原文不在本仓库，下面是核查记录。

> **现状**：部分解决（核查日期 2026-12-25，把握 medium）

爱因斯坦方程描述引力怎样弯曲时空。成书时已经知道：在空无一物的平直时空上加一点小扰动，扰动会散掉，时空保持完整。文章接着问几件更难的事。最具体的一件是黑洞：把一个不转的（Schwarzschild）黑洞轻轻推一下，它会不会重新安定下来？这在成书后已经证明：Klainerman、Szeftel 等人 2021–2022 年贴出、2023–2024 年发表的一组论文证明，不转或慢转的黑洞受小扰动后会安定成一个（慢转的）Kerr 黑洞，外部时空保持完整。另外两件没有解决：在挖掉一块、带内边界的空间上，什么样的边界条件能保证得到完整的时空，目前连短时间的理论都还在建立；旋转星体（如中子星）怎样演化的数学理论，也只有慢转稳态模型等局部成果。整篇因此记「部分解决」。

| 子问题 | 状态 | 进展 |
|---|---|---|
| 带内边界的真空 Einstein 方程整体解 | 未解决 | 只有短时间的适定性结果：Fournodavlos–Smulevici 对全测地类时边界（2021 年发表）；An–Anderson 2025–2026 年研究共形–平均曲率等边界条件的线性化问题，并称是否存在合适的几何边界数据空间是长期未决问题。没有查到整体完备性的一般定理。 |
| Schwarzschild 时空的整体非线性稳定性 | 已解决 | 肯定的解决：初值足够接近即可。Klainerman–Szeftel（2021 年 4 月预印，2023 年发表）及配套论文证明小角动量 Kerr 族在没有对称性假设下的非线性稳定性，Schwarzschild 附近的一般小扰动包含在内，终态一般是慢转的 Kerr 黑洞；Dafermos 等人 2021 年另行证明终态恰为 Schwarzschild 的那部分初值。 |
| 旋转星体演化的数学理论 | 开放方向（无明确判据） | 慢速匀速旋转的稳态气体星已有严格构造（Makino，2018 年发表），但与外部真空解的拼接按作者所说仍未解决；快速旋转的情形和动态演化没有查到严格理论。 |

**目前进展到哪一步**：（1）黑洞稳定性：Dafermos、Holzegel、Rodnianski、Taylor 2021 年的预印本证明 Schwarzschild 族的（余维 3 的）非线性稳定性；Klainerman–Szeftel（Pure Appl. Math. Q. 2023）与 Giorgi–Klainerman–Szeftel（同刊 2024）、Shen 合起来证明慢转 Kerr 族（含 Schwarzschild 附近的一般小扰动）的稳定性，综述已当作既成事实。An、He 2025 年的预印本进一步解出这类扰动时空里的表观视界。对转得快的全部亚极端 Kerr 黑洞，Hintz（2026 年 6 月）和 Szeftel（2026 年 9 月）各自贴出证明，尚未见评审发表；这超出原文问的 Schwarzschild 情形。（2）带内边界的问题：Fournodavlos–Smulevici 2021 年对全测地的类时边界证明了短时间适定性；An–Anderson 2025–2026 年仍在研究哪种几何边界数据能给出短时间适定性，并称「是否存在这样的边界数据空间」是长期未决问题。没有查到对一般内边界给出整体、测地完备解的定理。（3）星体：Makino 2017–2018 年构造了慢速匀速旋转气体星的度量，但指出内部解与外部真空解的拼接问题仍未解决；快速旋转、旋转星体的演化与塌缩没有查到严格理论。2026 年 10 月有预印本讨论球对称液体星的线性稳定性，仍是不旋转的情形。（4）正宇宙常数：Hintz–Vasy（Acta Math. 2018）证明慢转 Kerr–de Sitter 黑洞的整体非线性稳定性，是原文末句所说推广的里程碑。

**来源**

- [Dafermos, Rodnianski: Lectures on black holes and linear waves（arXiv:0811.0354，2008 年）](https://arxiv.org/pdf/0811.0354)（2008）：成书时的基线：黑洞非线性稳定性未解决。
  > the non-linear stability of the black hole spacetimes themselves as solutions to the Einstein equations, one of the central open problems of general rel- ativity.
- [Klainerman, Szeftel: Kerr stability for small angular momentum（arXiv:2104.11857；Pure Appl. Math. Q. 19 (2023) 791–1678）](https://arxiv.org/abs/2104.11857)（2021）：一手来源：慢转 Kerr（含 Schwarzschild）的非线性稳定性。
  > This is our main paper in a series in which we prove the full, unconditional, nonlinear stability of the Kerr family $Kerr(a, m)$ for small angular momentum
- [Giorgi, Klainerman, Szeftel: Wave equations estimates and the nonlinear stability of slowly rotating Kerr black holes（arXiv:2205.14808；Pure Appl. Math. Q. 20 (2024) 2865–3849）](https://arxiv.org/abs/2205.14808)（2022）：一手来源：补完证明的最后一篇。
  > This is the last part of our proof of the nonlinear stability of the Kerr family for small angular momentum
- [Dafermos, Holzegel, Rodnianski, Taylor: The non-linear stability of the Schwarzschild family of black holes（arXiv:2104.08222，预印本）](https://arxiv.org/abs/2104.08222)（2021）：另一个小组对 Schwarzschild 族的证明。
  > We prove the non-linear asymptotic stability of the Schwarzschild family as solutions to the Einstein vacuum equations in the exterior of the black hole region
- [Van de Moortel: The strong cosmic censorship conjecture（Comptes Rendus. Mécanique 353 (2025) 415，综述）](https://comptes-rendus.academie-sciences.fr/mecanique/item/10.5802/crmeca.271.pdf)（2025）：作者以外的学者在评审综述里当作既成定理，并在后文用它推出别的结论。
  > the proof of stability of the Kerr black hole exterior (3.5) was obtained in the case |a| ≪ M in the work of Giorgi, Klainerman, Shen and Szeftel [77,78,145–148]
- [Chen, Klainerman: Regularity of the future event horizon in perturbations of Kerr（Duke Math. J.，2026 年在线）](https://projecteuclid.org/journals/duke-mathematical-journal/volume--1/issue--1/Regularity-of-the-future-event-horizon-in-perturbations-of-Kerr/10.1215/00127094-2025-0052.full)（2026）：评审期刊论文以该定理为出发点（作者之一是证明者）。
  > the event horizons of the spacetimes constructed by Klainerman and Szeftel in the proof of the nonlinear stability of slowly rotating Kerr spacetimes
- [An, He: On Kerr black hole formation with complete apparent horizon（arXiv:2505.11399，预印本）](https://arxiv.org/abs/2505.11399)（2025）：原文提到的表观视界：在这些稳定性时空中已被解出。
  > we also solve the apparent horizon in Kerr black hole formation spacetimes (including Klainerman--Szeftel's Kerr stability spacetimes)
- [Hintz: Nonlinear stability of subextremal Kerr black holes（arXiv:2606.28253，2026 年 6 月，预印本）](https://arxiv.org/pdf/2606.28253)（2026）：2026 年的进展：全部亚极端 Kerr 黑洞（声称，未见评审发表）。
  > This settles the Kerr stability conjecture in the full subextremal range.
- [Szeftel: Kerr stability in the full subextremal range（arXiv:2609.40068v2，2026 年 11 月，预印本）](https://arxiv.org/abs/2609.40068)（2026）：同一结论的另一份证明（沿 Klainerman–Szeftel 的路线推广）。
  > thereby completing the proof of the Kerr stability conjecture.
- [An, Anderson: Well-posed geometric boundary data in General Relativity, III（arXiv:2503.12599v3，2026 年 6 月 18 日）](https://arxiv.org/pdf/2503.12599)（2026）：带类时边界的 Einstein 方程，连合适的几何边界数据是否存在仍未决。
  > It is a longstanding open question whether there is a boundary data space B for which such a parametriza- tion Ψ of E exists at all.
- [Fournodavlos, Smulevici: The initial boundary value problem for the Einstein equations with totally geodesic timelike boundary（arXiv:2006.01498；Commun. Math. Phys. 2021）](https://arxiv.org/abs/2006.01498)（2020）：带边界问题的代表性进展（特殊边界条件）。
  > We prove the well-posedness of the initial boundary value problem for the Einstein equations with sole boundary condition the requirement that the timelike boundary is totally geodesic.
- [Makino: On slowly rotating axisymmetric solutions of the Einstein-Euler equations（arXiv:1705.07392；J. Math. Phys. 59 (2018) 102502）](https://arxiv.org/pdf/1705.07392)（2018）：旋转星体内外解的拼接仍未解决。
  > It is the so-called ‘matter-vacuum matching problem’. This is very important but is still open.
- [Hao, Xu: Linear Stability and a Turning Point Principle for Barotropic Liquid Stars with a Free Boundary in General Relativity（arXiv:2610.32138，2026 年 10 月，预印本）](https://arxiv.org/abs/2610.32138)（2026）：2026 年相对论星体的严格工作仍在球对称、线性层面（一例）。
  > We study the linear stability of spherically symmetric, asymptotically flat steady states of the Einstein-Euler system describing a liquid star surrounded by vacuum.
- [Hintz, Vasy: The global non-linear stability of the Kerr-de Sitter family of black holes（Acta Math. 220 (2018) 1–206）](https://arxiv.org/abs/1606.04014)（2016）：带正宇宙常数的推广：里程碑。
  > We establish the full global non-linear stability of the Kerr-de Sitter family of black holes, as solutions of the initial value problem for the Einstein vacuum equations with positive cosmological constant, for small angular momenta

备注：整篇的部分解决只靠 Schwarzschild 稳定性一条撑着：它是原文用问句单独提出、并且点名（「所谓 Schwarzschild 时空的整体非线性稳定性问题」）的问题，成书时文献称黑洞非线性稳定性是广义相对论的中心未决问题之一，不是里程碑或背景。最容易被反对的一点是这个问题有两种读法。读法一（采用）：按原文自己给它的名字「Schwarzschild 时空的整体非线性稳定性」，问的是扰动后的黑洞外部是否整体存在并安定下来，文献用扰动初值的演化、完备的未来类光无穷远和事件视界来表述，答案已证明，记 solved。读法二：照冒号后的字面，问的是以表观视界为内边界、保持表观视界的边值问题，没有查到以这种形式写出的定理（An–He 是在 Klainerman–Szeftel 的时空里找出表观视界，不是边值定理），那样这一条和整篇都是 unsolved。采用读法一，是因为原文用「所谓……问题」明确指向文献里的这个问题，后面的话是作者对它的转述。
原文「可以推测此时解在表观视界上一定退化」是作者的推测，指坐标表达式的退化，不单列。
稳定性一条记 solved 的依据：论文已在评审期刊发表，独立作者的评审综述（Van de Moortel 2025）写明已证明并继续使用。期刊信息取自 Smulevici 同刊综述的文献表。证据里引的是 arXiv 摘要页。慢转 Kerr 定理要求 |a|≪m，Schwarzschild 附近的小扰动落在其中，是核查者按定理范围作的说明，Hintz 2026 年的历史小节也这样排列各结果。
带内边界的问题里，「Klainerman–Nicolò 型的外区稳定性」（从初值的外部区域出发、以类光锥为界）不是原文要的带边界条件的整体完备解，没有当作解决。没有找到专门说「一般内边界的整体问题仍未解决」的综述，状态是由局部理论仍未完成推断的。
星体部分：原文说内外解的拼接「是一个重要的问题」，随后说旋转星体的演化理论「公开而困难」，两句说的是同一个理论，合成一条；它没有限定完成判据，记 open_direction。该方向的近年来源只查到相关个例，没有查到近年综述直接写明现状。
末句「更具有现实意义的是将上述研究推广到带正宇宙常数的方程」是展望，没有说哪件事未做成，不单列；Kerr–de Sitter 稳定性写进进展。
Minkowski 时空稳定性是原文所说成书前已有的结果。
没有读到的页面：link.springer.com/10.1007/s00205-026-02173-9 返回 503。

---

本记录由 AI 起草，未经领域专家逐条核对，结论以所引的原始文献为准。

记录文件：[`data/status/math/170.json`](../data/status/math/170.json)。发现错误或有新进展，请提 issue 或直接改记录文件发 PR，见 [CONTRIBUTING.md](../CONTRIBUTING.md)。
