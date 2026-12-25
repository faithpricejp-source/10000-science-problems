# 一类二阶完全非线性偏微分方程的格林 (Green) 函数

Green Functions for A Class of Second Order Fully Nonlinear Partial Differential Equations

《10000 个科学难题·数学卷》第 167 篇。原文不在本仓库，下面是核查记录。

> **现状**：部分解决（核查日期 2026-12-25，把握 medium）

格林函数描述在一点放一个「点源」时，方程的解在整个区域里长什么样。对拉普拉斯方程这是经典内容；原文问的是一族非线性方程（由二阶导数矩阵特征值的对称多项式构成的 Hessian 方程）的同类问题：在指定的一点有指定奇性、边界上取给定值的解是否存在、是否唯一、有多光滑。成书后，复的情形在边界取零值时的格林函数做出来了（2022–2023 年，存在且唯一），并有了一定的光滑性。实的情形存在和唯一在成书前已有，成书后只在常数边界值下推进了光滑性。原文还要的一般边界值、更高的光滑性，以及用分析方法重证 Lempert 定理，没有查到结果，所以是部分解决。

| 子问题 | 状态 | 进展 |
|---|---|---|
| 问题 1：Lempert 定理的分析证明，并把条件减弱到拟凸区域、有限光滑边界值 | 未解决 | 成书前已有相当一部分答案：零边界值时，B. Guan（1998 年）和 Błocki（2000 年）在强拟凸区域上证明解属于 C^{1,1}，Guan 用的正是偏微分方程的先验估计；Bedford 和 Demailly 1988 年的反例说明强拟凸时一般连 C² 都达不到，所以 C^{1,1} 已是最好。成书后这一条没有闭合：2026 年 Gao、Ma、Yu、Zhang 的预印本用新的先验估计重新证明了 C^{1,1}，但没有查到用分析方法得出 Lempert 在严格凸区域上的光滑或解析解，也没有查到一般边界值 φ 在减弱条件下的完整定理。 |
| 问题 2：复 Hessian 算子 H_m（1<m<n）的类似定理 | 部分解决 | 边界值为常数的情形（即 m-次调和格林函数）已证。El Aini 和 Zeriahi（2022 年贴出，2023 年发表于 Ann. Polon. Math.）在 m-超凸区域上证明格林函数满足以狄拉克测度为右端的 Hessian 方程，并且是边界值为 0 的唯一解；Gao、Ma、Zhang（2023 年预印本，已被 S. Li 的论文当作结果引用）在光滑的 (k−1)-拟凸区域上证明存在唯一的 C^{1,α} 解；2026 年 9 月的预印本把它提高到 C^{1,1}。没有查到的：一般边界值 φ，以及凸区域上像 Lempert 定理那样的光滑或解析解。 |
| 问题 3：实 Hessian 算子的类似问题 | 未解决 | 存在和唯一性成书前已有：原文自己的文献 [4]（Trudinger–Wang，1999 年）在一致 (k−1)-凸区域、连续边界值 φ 之下解出右端为测度的 Dirichlet 问题，并说明右端是狄拉克测度时的解（格林函数）唯一。成书后新增的是奇点之外的光滑性：Gao、Ma、Zhang 2023 年的预印本在边界值为常数时，按 k>n/2、k=n/2、k<n/2 三种情形证明解属于 C^{1,1}，并给出一、二阶导数在奇点附近的估计；S. Li 2024 年的论文把它当作结果引用。一般边界值下的正则性，以及 Lempert 型的光滑或解析解，没有查到，所以仍记未解决。 |
| 问题 4：奇异解的几何解释 | 开放方向（无明确判据） | 没有完成判据。可以算里程碑的是 Gao、Ma、Zhang 2023 年用实 k-Hessian 的格林函数沿等值面的近似单调公式，得到星形 (k−1)-凸超曲面的加权几何不等式（n/2≤k<n）。 |

**目前进展到哪一步**：（1）复情形（1<m<n）：边界值为零的格林函数存在且唯一（El Aini–Zeriahi，2022–2023 年）；光滑 (k−1)-拟凸区域上有唯一的 C^{1,α} 解（Gao–Ma–Zhang，2023 年预印本），2026 年 9 月提高到 C^{1,1}（Gao–Ma–Yu–Zhang，预印本）。（2）实情形：存在和唯一成书前已有（Trudinger–Wang，1999 年）；成书后在边界值为常数时证明解在奇点之外属于 C^{1,1}（Gao–Ma–Zhang，2023 年预印本），并得到超曲面的加权几何不等式。（3）m=n 的 Monge–Ampère 情形：主要结果都在成书前；强拟凸区域上 C^{1,1} 是最好的。还缺：一般边界值 φ、严格凸区域上 Lempert 型的更高光滑性、Lempert 定理本身的分析证明、奇异解的几何解释。

**来源**

- [El Aini, Zeriahi: Weighted Green functions for complex Hessian operators (Ann. Polon. Math. 2023; arXiv:2206.05527v2)](https://arxiv.org/pdf/2206.05527)（2023）：复 Hessian 算子：零边界值、狄拉克右端的格林函数存在且唯一（定理 A 第 4 条，原句前半为 is the unique m-subharmonic function in）。
  > with boundary values 0, satisfying the complex Hessian equation
- [Gao, Ma, Zhang: The Dirichlet problem of homogeneous complex k-Hessian equation in a (k−1)-pseudoconvex domain with isolated singularity (arXiv:2304.08407)](https://arxiv.org/pdf/2304.08407)（2023）：定理 1.1：1≤k<n、光滑 (k−1)-拟凸区域上解存在唯一（接着写明属于 C^{1,α}）。
  > Then there exists a unique k-subharmonic solution u of (1.3) in
- [S. Li: The pluricomplex Green function of the Monge–Ampère equation for (n−1)-plurisubharmonic functions and form type k-Hessian equations (arXiv:2401.16718；期刊版见 J. Geom. Anal. 2024，doi:10.1007/s12220-024-01702-w)](https://arxiv.org/pdf/2401.16718)（2024）：作者以外的论文把 Gao–Ma–Zhang 的复情形 C^{1,α} 结果当既成结果引用（原句主语为 Gao-Ma-Zhang [18] proved）。
  > regularity of u on strongly pseudoconvex domains.
- [S. Li（同上）](https://arxiv.org/pdf/2401.16718)（2024）：作者以外的论文说：实 k-Hessian 方程在去心区域上的 Dirichlet 问题已由 Gao–Ma–Zhang 解决。
  > main was solved by Gao-Ma-Zhang [19]
- [Gao, Ma, Zhang: The Dirichlet problem of the homogeneous k-Hessian equation in a punctured domain (arXiv:2303.07976)](https://arxiv.org/pdf/2303.07976)（2023）：实情形定理 1.2（k<n/2）：存在唯一的 k-凸解，接着写明属于 C^{1,1}；k=n/2 与 k>n/2 见定理 1.4、1.1。
  > in Rn . There exists a unique k-convex solution
- [Gao, Ma, Yu, Zhang: C^{1,1} regularity global estimates for homogeneous complex Hessian equations on punctured domains (arXiv:2609.14692)](https://arxiv.org/pdf/2609.14692)（2026）：2026 年的文献回顾：此前已得到存在、唯一和 C^{1,α}；该文进一步证明 C^{1,1}。
  > The authors in [4] proved the existence and uniqueness of a C 1,α solution to (1).
- [B. Guan: The Dirichlet problem for complex Monge–Ampère equations and applications（综述，2009 年）](https://math.osu.edu/~guan.19/Papers/guan2009-tpde.pdf)（2009）：成书时的基线：强拟凸区域上 Bedford–Demailly 的反例说明多重复格林函数一般不属于 C²。
  > in general does not belong to C 2
- [B. Guan（同上，定理 6.1）](https://math.osu.edu/~guan.19/Papers/guan2009-tpde.pdf)（2009）：成书时的基线：m=n、零边界值、强拟凸区域的存在唯一与 C^{1,1} 正则性（归于 1998、2000 年的论文）。
  > exists a unique solution of (6.1) in
- [Trudinger, Wang: Hessian measures II (Ann. of Math. 150 (1999) 579–604)](https://arxiv.org/pdf/math/9909199)（1999）：成书时的基线：实 k-Hessian 方程、连续边界值，右端为狄拉克测度 δ_y 时的格林函数 G_y（原句主语）由问题 (6.1) 解出且唯一。
  > obtained by solving (6.1), is unique

备注：整篇的部分解决只靠问题 2 一条撑着。它算原文自己提出的未决问题：原文把 1<m<n 的复 Hessian 情形列为问题 2，题名就叫「格林函数」；边界值为零的 m-次调和格林函数在文献里有自己的名字，它的存在和唯一是成书后（El Aini–Zeriahi，已在评审期刊发表）才成为定理的，没有查到成书前的证明。没有记 solved，因为原文的 (5) 带一般边界值 φ，且 Lempert 定理要的是解析解。
更严的读法：若认为边界值为零只是特例（类比 068「只对某一类对象成立不单列」），问题 2 应记 unsolved，整篇随之变成 unsolved；这里没有这样判，因为受限的是边界数据，方程、m 的取值和区域的一般性都保留，而且零边界值正是格林函数的定义。
问题 1 属于「成书前已有答案」一类的一部分：强拟凸、零边界值的存在唯一与最佳正则性 1998–2000 年已有，原文没有提到；若按今天有没有公认答案判，减弱条件的那一半（零边界值）是「有答案」，而分析证明那一半仍没有查到，整条仍不闭合。问题 3 起先记成部分解决，补查基线后改为 unsolved：原文文献 [4] 第 6 节已有连续边界值下格林函数的存在和唯一。成书后的 C^{1,1} 结果只有预印本，被 S. Li 的期刊论文（读到的是 arXiv 版）引用，且只对常数边界值；若把它算作部分解决，整篇档位不变。问题 2 的基线：Błocki 2005 年（原文文献 [2]）建立弱解理论，只见于后人引述，没有读原文。
式 (5) 原书写奇点处误差为 o(1)，文献通行写法是 O(1)，这里按 O(1) 判。问题 4 没有完成判据，记 open_direction。

---

本记录由 AI 起草，未经领域专家逐条核对，结论以所引的原始文献为准。

记录文件：[`data/status/math/167.json`](../data/status/math/167.json)。发现错误或有新进展，请提 issue 或直接改记录文件发 PR，见 [CONTRIBUTING.md](../CONTRIBUTING.md)。
