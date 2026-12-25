# 梯度方法能否用于求解 Dirac 方程？

Is the Gradient Method Appropriate for the Dirac Equation?

《10000 个科学难题·物理学卷》第 231 篇。原文不在本仓库，下面是核查记录。

> **现状**：未解决（核查日期 2026-12-25，把握 medium）

原文问：靠「让能量不断下降」来求解的梯度方法，能不能用到相对论的 Dirac 方程上——因为它有负能解，直接下降会一路掉进「Dirac 海」。今天的答案是能，但要改造。只是这一点在成书前就已做到：1989 年已有人用类似的迭代法在三维格点上解 Dirac 方程，2007 年Gögelein 和 Müther 已在允许三轴形变的立方盒子里用改进的梯度方法（虚时间步）解了它，原文作者小组 2009 年 5 月也解了球形情形，原文没有提到前两项。成书后的进展是更直接、更快的算法（2010 年逆哈密顿量方法、2015 年起的三维形变核计算、2020 年带过滤函数的共轭梯度法）。按现行做法，答案早于成书的记「未解决」。

| 子问题 | 状态 | 进展 |
|---|---|---|
| 梯度类方法能否用于求解 Dirac 方程（含形变情形） | 未解决 | 今天已有通行答案（能，改造后可行），但首次做到是在成书前。成书前：1989 年 Bottcher 等用阻尼松弛法在三维直角格点上解 Dirac 方程；2007 年 Gögelein 和 Müther 把虚时间步法（他们说明这是梯度方法的改进）用到大分量的「有效 Schrödinger 方程」上，在立方盒子里解允许三轴形变的 Dirac 方程，用于中子星壳层物质；2009 年 5 月原文作者小组用同样思路解球形情形，并在数值上看到直接套用会掉进 Dirac 海。成书后：2010 年 Hagino 和 Tanimura 让哈密顿量倒数的期望值取极大，直接求解而不掉进 Dirac 海；2015 年推广到三维网格上的形变核；2017 年谱方法消除离散化假解；2020 年带过滤函数的预条件共轭梯度法（PCG-F）收敛更快。这些方法已在多篇论文中常规使用。 |

**目前进展到哪一步**：（1）直接求解：2010 年逆哈密顿量方法。Dirac 哈密顿量减去取在两片海之间的参考能量后再取倒数，倒数最大的态正是 Dirac 海上方最低的态，所以沿这个方向迭代不会掉下去。（2）形变核：2015 年三维网格计算算出 16O、24Mg、28Si；2017 年谱方法把单粒子能量误差降到 10⁻⁴ MeV 以下，并用于轴对称、非轴对称和八极形变势。（3）效率：2020 年 PCG-F 比逆哈密顿量方法收敛快得多，2023 年实现为自洽计算并用于 110Zr 的四面体形状，2026 年用于 Zr 同位素。（4）余下的事：带对关联的相对论 Hartree-Bogoliubov 方程（弱束缚奇特核需要它），2020 年时直接套用梯度方法仍受 Dirac 海中准粒子态阻碍，论文只说 PCG-F 有希望解决；三维情形后来做成没有，查了一次没有查到。

**来源**

- [Bottcher, Strayer, Umar, Reinhard: Damped relaxation techniques to calculate relativistic bound states (Phys. Rev. A 40, 4182)](https://journals.aps.org/pra/abstract/10.1103/PhysRevA.40.4182)（1989）：成书前的基线：1989 年已用阻尼松弛法在三维直角格点上解 Dirac 方程。
  > As a realistic example, we study the Dirac equation on a three-dimensional Cartesian lattice using the Coulomb potential of a uniform charge distribution.
- [Gögelein, Müther: Nuclear matter in the crust of neutron stars (Phys. Rev. C 76, 024312)](https://arxiv.org/pdf/0704.1984)（2007）：成书前的基线：2007 年已把虚时间步法改用于相对论框架。
  > adaption of the imaginary time step method to be used within this relativistic framework
- [Gögelein, Müther: Nuclear matter in the crust of neutron stars (Phys. Rev. C 76, 024312)](https://arxiv.org/pdf/0704.1984)（2007）：同文：计算允许三轴形变，不限于球形。
  > The symmetries of the WS cell allow the formation of triaxial structures but also include rod- and slab-like structures
- [Gögelein, Müther: Nuclear matter in the crust of neutron stars (Phys. Rev. C 76, 024312)](https://arxiv.org/pdf/0704.1984)（2007）：同文说明虚时间步与梯度方法的关系：截断到一阶即梯度方法，取更高阶是它的改进（缓存文本此处换页，引到这里）。
  > If one truncates the exponential series in the imaginary time step going
- [Hagino, Tanimura: Iterative solution of a Dirac equation with inverse Hamiltonian method (Phys. Rev. C 82, 057301)](https://arxiv.org/abs/1008.4995)（2010）：2010 年：逆哈密顿量方法避免掉进 Dirac 海，重现精确解。
  > By maximizing the expectation value of the inverse of the Dirac Hamiltonian, this method avoids the variational collapse, in which an iterative solution dives into the Dirac sea. We demonstrate that this method works efficiently, reproducing the exact solutions of the Dirac equation.
- [Tanimura, Hagino, Liang: Three-dimensional mesh calculations for covariant density functional theory (Prog. Theor. Exp. Phys. 2015, 073D01)](https://arxiv.org/abs/1411.7804)（2014）：推广到三维网格，克服变分塌缩和费米子加倍两个困难。
  > We overcome these difficulties by developing a novel method based on the ideas of Wilson fermion as well as the variational principle for the inverse Hamiltonian.
- [Tanimura, Hagino, Liang: Three-dimensional mesh calculations for covariant density functional theory (Prog. Theor. Exp. Phys. 2015, 073D01)](https://ar5iv.labs.arxiv.org/html/1411.7804)（2014）：2014 年的说法：形变有限核的协变密度泛函计算此前只用基展开法。（与 2007 年 Gögelein、Müther 在立方盒子里的计算不完全一致，见 notes。）
  > the CDFT calculations for deformed nuclei have been performed only with the basis expansion method
- [Ren, Zhang, Meng: Solving Dirac equations on a 3D lattice with inverse Hamiltonian and spectral methods (Phys. Rev. C 95, 024313)](https://arxiv.org/abs/1612.09429)（2016）：同一方法不加改动用于轴对称、非轴对称和八极形变势。
  > The results obtained by applying this method without any modification to solve the Dirac equations for an axial deformed, non-axial deformed, and octupole deformed potential are provided and discussed.
- [Ren, Zhang, Meng: Solving Dirac equations on a 3D lattice with inverse Hamiltonian and spectral methods (Phys. Rev. C 95, 024313)](https://arxiv.org/pdf/1612.09429)（2016）：说明原文作者小组 2009 年前后的工作只限球形情形，用的是 Dirac 方程的 Schrödinger 等效形式。
  > -equivalent form of the Dirac equation in the spherical case.
- [Li, Ren, Zhao: An efficient solution for Dirac equation in 3D lattice space with the conjugate gradient method (Phys. Rev. C 102, 044307)](https://arxiv.org/abs/2007.09414)（2020）：2020 年：带过滤函数的共轭梯度法求解三维 Dirac 方程。
  > The filtering function is adopted to avoid the variational collapsed problem and a momentum-dependent preconditioner is introduced to promote the efficiency of the iteration.
- [Li, Ren, Zhao: An efficient solution for Dirac equation in 3D lattice space with the conjugate gradient method (Phys. Rev. C 102, 044307)](https://arxiv.org/pdf/2007.09414)（2020）：Hagino、Tanimura 以外的作者把他们的方法当既成事实沿用。
  > Recently, the inverse Hamiltonian method (IHM) has been used to avoid the variational collapse problem [36], and to solve the CDFT in 3D lattice space [37].
- [Li, Ren, Zhao: An efficient solution for Dirac equation in 3D lattice space with the conjugate gradient method (Phys. Rev. C 102, 044307)](https://arxiv.org/pdf/2007.09414)（2020）：余下的限制：带对关联的 RHB 方程还不能直接用梯度方法。
  > a direct application of the gradient method for the RHB equation is inhibited by the quasiparticle states in Dirac sea
- [Zhang, Liang, Meng: Avoid the Tsunami of the Dirac sea in the Imaginary Time Step method (Int. J. Mod. Phys. E 19, 55)](https://arxiv.org/abs/0905.2505)（2009）：与成书同月：原文作者小组用等效 Schrödinger 方程避开 Dirac 海，并看到直接套用会掉进去。
  > after avoiding the "tsunami" of the Dirac sea, i.e., the diving behavior of the single-particle level into the Dirac sea in the direct application of the ITS method for the Dirac equation
- [Xu, Li, Ren, Zhao: Tetrahedral shape of 110Zr from covariant density functional theory in 3D lattice space (Phys. Rev. C 109, 014311)](https://arxiv.org/pdf/2308.08882)（2023）：三维格点上的协变密度泛函计算靠这些方法得以实现，并用于形状奇特的核。
  > It becomes available recently [53] with the help of the inverse Hamiltonian method (IHM) [54] and the Fourier spectral method [55].
- [Xu, Zhao: Mass Probe of Tetrahedral Symmetry in Atomic Nuclei (arXiv:2606.17728)](https://arxiv.org/pdf/2606.17728)（2026）：2026 年仍在常规使用：不加对称性限制直接在三维格点上解 Dirac 方程。
  > the Dirac equation (1) is solved directly on a 3D lattice without imposing any symmetry

备注：二审情况（2026-12-25）：Gemini 盲审判已解决（两条都算：直接演化会掉进 Dirac 海，是否定的回答；2010 年逆哈密顿量法、2020 年 PCG-F 给出可行方案）。主会话回收时的先判也偏向已解决（通行的直接解法多在成书后）。记录按「成书前已有答案」记未解决，这一类整体等用户拍板；GPT 若也同向，这一篇不等拍板先改。
这篇属于「成书前早已做到」一类，不记 solved。关键工作的年份：1989 年（Bottcher 等，阻尼松弛，三维格点）、2007 年（Gögelein、Müther，虚时间步加有效 Schrödinger 方程，三维、允许三轴形变，正是原文列的第三条路线）、2009 年 5 月 15 日（原文作者小组 arXiv:0905.2505，球形，与成书同月）。前两项是从 Hagino、Tanimura 2010 年论文的文献 13、14 追到的，原文没有引用。若按今天有没有公认答案判，这条是 solved、整篇会变成 solved（解法见 frontier：2010 年逆哈密顿量方法、2020 年 PCG-F）。拿不准的地方：若认为原文要的是「直接对 Dirac 方程做梯度演化、并用于形变有限核」，那么 1989 年只算了给定库仑势，2007 年算的是中子星壳层的周期性结构并且改解等效方程，决定性工作就在成书后，应记 solved；2014 年 Tanimura 等也说形变核此前只用基展开法算过。这里从严，因为原文自己把改解等效 Schrödinger 方程列为可接受的方案，并写「上述几种或者其他方案」。同组 2009 年的会议文章「First attempt…」（Chin. Phys. C 33, 113）返回 403，没读到，2017 年同组论文把它与 0905.2505 一起说成球形情形。逆哈密顿量的想法来自 Hill 和 Krauthauser 1994 年。原文「我们并不知道Dirac海上与海下之间是否存在壁垒」没有单列，它是三条备选路线之一，属同一问题的一步；2009 年的数值计算显示直接演化会掉下去。推广到奇异变形核是原文的展望，写在 frontier。沿用者的独立性：Li、Ren、Zhao 与 Hagino、Tanimura 不同组，但前者与原文作者孟杰同在北京大学；没有找到两组以外的综述。

---

本记录由 AI 起草，未经领域专家逐条核对，结论以所引的原始文献为准。

记录文件：[`data/status/physics/231.json`](../data/status/physics/231.json)。发现错误或有新进展，请提 issue 或直接改记录文件发 PR，见 [CONTRIBUTING.md](../CONTRIBUTING.md)。
