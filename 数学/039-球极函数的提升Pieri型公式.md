# 球极函数的提升Pieri型公式

Pieri-type Raising Operator Formula for Zonal Symmetric Functions

《10000 个科学难题·数学卷》第 39 篇。原文不在本仓库，下面是核查记录。

> **现状**：部分解决（核查日期 2026-12-25，把握 medium）

原文问：把 Jack 函数（球极函数是它的特例）和 Macdonald 多项式 P_λ(q,t) 按「单行函数的乘积」展开（原文式 (1)）时，多行分拆的系数怎样显式写出。两行时系数由 ₄Φ₃ 型超几何级数给出，原文猜测多行时也是超几何型的，并把这类公式叫提升算子公式（又称 Macdonald 多项式的顶点算子实现）。整篇记部分解决：展开系数的公式已有，顶点算子实现只到特殊参数。与原文猜测对应的公式已经成立：Shiraishi 2005 年提出一个多变量超几何型的提升算子公式，两行时回到 Jing–Józefiak 的公式；Noumi–Shiraishi 2012 年给出证明；2025 年 Forum Math. Sigma 上 Blasiak 等人的论文把它作为已证结果引用，并另给出一个新的提升算子公式。背景上要说明：Lassalle–Schlosser 2006 年（成书前）已用反演 Pieri 公式得到任意分拆的展开式，原文没有提到。

| 子问题 | 状态 | 进展 |
|---|---|---|
| 提升算子公式（式 (1) 的展开系数） | 已解决 | Macdonald 多项式对任意行数的分拆、一般参数 (q,t) 的多变量超几何型提升算子公式（Shiraishi 2005 年的猜想）已被证明；两行时它就是 Jing–Józefiak 的两行公式。作者：Masatoshi Noumi、Jun'ichi Shiraishi（公式由 Shiraishi 2005 年提出）（2012）。Shiraishi 的公式是一个多变量超几何型级数：对 n 行的分拆，求和指标是严格上三角的 n 阶非负整数矩阵 θ，系数记作 c_n(θ; s \| q,t)，是 s=(s_1,…,s_n) 的有理函数。Noumi–Shiraishi 研究 Ruijsenaars–Macdonald q-差分算子的双谱问题，沿用这组系数构造形式级数 p_n(x; s \| q,t) = Σ_θ c_n(θ; s \| q,t) ∏_{i<j} (x_j/x_i)^{θ_ij}，证明 x^λ p_n 满足这些差分算子的本征方程（文中定理 1.3）。证明有两个：一个借助 Macdonald 多项式的 tableau 公式；另一个用 Jackson 积分和 q-差分算子的递推，不依赖 Macdonald 理论。文中还说明，取 s = t^δ q^λ、λ 为任意分拆（t 一般）时，这个级数就是 P_λ(x \| q,t)。Blasiak–Haiman–Morse–Pun–Seelinger 2025 年的论文把这项工作称为 Shiraishi 提升算子公式的证明。该文自己的公式走的是另一条路：从 Haglund–Haiman–Loehr 把修正 Macdonald 多项式写成 LLT 多项式之和的公式出发，结合他们关于 ∇ 作用于 LLT 多项式的公式，得到 H̃_μ 的提升算子公式，再换算成整形式 J_μ 的（定理 6.1.1，对任意分拆成立）。年份 2012 是 Noumi–Shiraishi 预印本的年份。 |
| Macdonald 多项式 P_λ(q,t) 的顶点算子实现 | 部分解决 | 只到特殊情形。顶点算子这条路上的结果目前只到特殊参数。Cai–Jing 2010 年实现了矩形分拆的 Jack 函数；2014 年发表的论文用矩形滤过把它迭代到任意形状，文中称解决了「用顶点算子实现任意形状的 Jack 函数」这一长期问题，其中矩形块的公式是对正整数 α 写的。Cai 2014 年发表的论文对 Macdonald 函数做了同样的两步，但只处理 t=q^β（β 为正整数）的情形，并说明矩形情形的乘积公式推不到一般形状。另外，Blasiak 等人评价 Lassalle–Schlosser 和 Shiraishi 的公式与他们的新公式差别很大、也复杂得多。 |

**目前进展到哪一步**：顶点算子这条路上的结果目前只到特殊参数。Cai–Jing 2010 年实现了矩形分拆的 Jack 函数；2014 年发表的论文用矩形滤过把它迭代到任意形状，文中称解决了「用顶点算子实现任意形状的 Jack 函数」这一长期问题，其中矩形块的公式是对正整数 α 写的。Cai 2014 年发表的论文对 Macdonald 函数做了同样的两步，但只处理 t=q^β（β 为正整数）的情形，并说明矩形情形的乘积公式推不到一般形状。另外，Blasiak 等人评价 Lassalle–Schlosser 和 Shiraishi 的公式与他们的新公式差别很大、也复杂得多。

**来源**

- [Blasiak, Haiman, Morse, Pun, Seelinger: A raising operator formula for Macdonald polynomials (Forum of Mathematics, Sigma, 2025)](https://www.cambridge.org/core/journals/forum-of-mathematics-sigma/article/raising-operator-formula-for-macdonald-polynomials/55EA8BBC411F28719611D8D5207BD4DA)（2025）：2025 年同行评审论文：Shiraishi 猜想的 Q_μ（与 P_μ、J_μ 只差标量因子）的提升算子公式已由 Noumi–Shiraishi 证明；这些公式与该文的新公式很不一样，也更复杂。
  > Shiraishi [Reference Shiraishi37] conjectured a similar raising operator formula for $Q_\mu (X;q,t)$ , later proven by Noumi and Shiraishi in their work [Reference Noumi and Shiraishi32] on the bispectral problem of the Macdonald-Ruijnesaars q-difference operators. However, these formulas are quite different and more intricate than ours.
- [Shiraishi: A Conjecture about Raising Operators for Macdonald Polynomials (arXiv:math/0503727v2；Lett. Math. Phys. 73 (2005) 71–81)](https://arxiv.org/abs/math/0503727)（2005）：猜想的内容：Macdonald 多项式提升算子的多变量超几何型公式，两行时与 Jing–Józefiak 的公式一致，三行时与 Lassalle–Schlosser 的一致。对应原文「多行分拆的系数也是超几何型」的猜测。
  > A multivariable hypergeometric-type formula for raising operators of the Macdonald polynomials is conjectured. It is proved that this agrees with Jing and Jozefiak's expression for the two-row Macdonald polynomials, and also with Lassalle and Schlosser's formula for partitions with length three.
- [Noumi, Shiraishi: A direct approach to the bispectral problem for the Ruijsenaars-Macdonald q-difference operators (arXiv:1206.5364，2012)](https://ar5iv.labs.arxiv.org/html/1206.5364)（2012）：Noumi–Shiraishi 沿用文献 [10]（即 Shiraishi 的猜想一文）的记号：求和指标是严格上三角的非负整数矩阵。
  > We recall some notations in [10]. For each n=1,2,…n=1,2,\ldots, we denote by MnM_{n} the set of all strictly upper triangular n×nn\times n matrices with nonnegative integer coefficients
- [Noumi, Shiraishi: A direct approach to the bispectral problem for the Ruijsenaars-Macdonald q-difference operators (arXiv:1206.5364，2012)](https://ar5iv.labs.arxiv.org/html/1206.5364)（2012）：取 s = t^δ q^λ 时，显式级数 x^λ p_n 就是 Macdonald 多项式 P_λ(x|q,t)，对任意分拆 λ 成立（上文假设 t 一般）。引文里重复的片段是 ar5iv 把公式和 TeX 源码一起转出造成的。
  > This shows that xλ​pn​(x;tδ​qλ)=Pλ​(x|q,t)x^{\lambda}\,p_{n}(x;t^{\delta}q^{\lambda})=P_{\lambda}(x|q,t) for any partition
- [Noumi, Shiraishi: A direct approach to the bispectral problem for the Ruijsenaars-Macdonald q-difference operators (arXiv:1206.5364，2012)](https://ar5iv.labs.arxiv.org/html/1206.5364)（2012）：本征方程（定理 1.3）有两个证明：一个用 Macdonald 多项式理论，另一个用 q-差分算子的递推，不依赖 Macdonald 理论。
  > In Section 3, this will be proved by using the property of cn​(θ;s|q,t)c_{n}(\theta;s|q,t) and the theory of Macdonald polynomials. We note that an alternative proof which does not rely on the Macdonald theory will be presented in Sections 4 and 5 based on a recursive use of certain qq-difference operators.
- [Blasiak, Haiman, Morse, Pun, Seelinger: A raising operator formula for Macdonald polynomials (Forum of Mathematics, Sigma, 2025)](https://www.cambridge.org/core/journals/forum-of-mathematics-sigma/article/raising-operator-formula-for-macdonald-polynomials/55EA8BBC411F28719611D8D5207BD4DA)（2025）：该文另给出整形式 Macdonald 多项式 J_μ 的新提升算子公式。
  > we also derive a new raising operator formula for the integral form Macdonald polynomials $J_\mu (X;q,t)$
- [Blasiak, Haiman, Morse, Pun, Seelinger: A raising operator formula for Macdonald polynomials (Forum of Mathematics, Sigma, 2025)](https://www.cambridge.org/core/journals/forum-of-mathematics-sigma/article/raising-operator-formula-for-macdonald-polynomials/55EA8BBC411F28719611D8D5207BD4DA)（2025）：新公式（定理 6.1.1）对任意分拆 μ 成立。
  > Theorem 6.1.1. For any partition $\mu $ of l and any rearrangement $\beta $ of $\mu ^*$ , the integral form Macdonald polynomial $J_{\mu }(X;q,t)$ is given by
- [Blasiak, Haiman, Morse, Pun, Seelinger: A raising operator formula for Macdonald polynomials (Forum of Mathematics, Sigma, 2025)](https://www.cambridge.org/core/journals/forum-of-mathematics-sigma/article/raising-operator-formula-for-macdonald-polynomials/55EA8BBC411F28719611D8D5207BD4DA)（2025）：背景（成书前）：Lassalle–Schlosser 反演 Pieri 公式得到的 Q_μ 的公式可以读成提升算子公式。
  > Other raising operator formulas for Macdonald polynomials have previously appeared in the literature. Lassalle-Schlosser [Reference Lassalle and Schlosser28] inverted the Pieri formula for Macdonald polynomials $Q_\mu (X;q,t)$ (which differ from $J_\mu (X;q,t)$ by a scalar factor) to obtain a formula for $Q_\mu (X;q,t)$ that can be interpreted as a raising operator formula.
- [Lassalle, Schlosser: Inversion of the Pieri formula for Macdonald polynomials (arXiv:math/0402127；Adv. Math. 202 (2006) 289–325)](https://arxiv.org/abs/math/0402127)（2004）：背景（成书前）：Macdonald 多项式按「修正完全」对称函数的显式展开，特殊化后对 Jack 也成立。
  > We give the explicit analytic development of Macdonald polynomials in terms of "modified complete" and elementary symmetric functions. These expansions are obtained by inverting the Pieri formula. Specialization yields similar developments for monomial, Jack and Hall-Littlewood symmetric functions.
- [Cai, Jing: Jack vertex operators and realization of Jack functions (arXiv:1108.2007v2；J. Algebraic Combin. 39 (2014) 53–74)](https://ar5iv.labs.arxiv.org/html/1108.2007)（2011）：原文撰稿人景乃桓与蔡吴兴：用顶点算子实现任意形状的 Jack 函数这一长期问题已解决。
  > In this paper we first settle a long-standing problem of realizing Jack functions of all shapes using vertex operators.
- [Cai, Jing: Jack vertex operators and realization of Jack functions (arXiv:1108.2007v2；J. Algebraic Combin. 39 (2014) 53–74)](https://ar5iv.labs.arxiv.org/html/1108.2007)（2011）：做法是矩形滤过加 Fock 空间里的迭代；作者说明这种实现与 Schur、Hall–Littlewood 的顶点算子实现不同。
  > The key idea behind our approach is to realize the general Jack function by a filtration of rectangular shapes and then introduce a procedure to encode the filtration in the Fock space. We would like to remark that this new vertex operator realization of classical symmetric functions is different from earlier realizations of Schur and Hall-Littlewood polynomials [J1, J2].
- [Cai, Jing: Jack vertex operators and realization of Jack functions (arXiv:1108.2007v2；J. Algebraic Combin. 39 (2014) 53–74)](https://ar5iv.labs.arxiv.org/html/1108.2007)（2011）：矩形 Jack 函数的展开公式（推论 3.4）是对正整数 α 陈述的。
  > Corollary 3.4. For positive integers k,s,αk,s,\alpha, we have
- [Cai, Jing: On vertex operator realizations of Jack functions (arXiv:1002.1350；J. Algebraic Combin. 32 (2010) 579–595)](https://arxiv.org/abs/1002.1350)（2010）：2010 年：矩形分拆（及带标记的矩形分拆）的 Jack 函数的顶点算子实现。
  > As an application we realize Jack symmetric functions of rectangular shapes as well as marked rectangular shapes.
- [Cai: Macdonald symmetric functions of rectangular shapes (arXiv:1308.3821；J. Combin. Theory Ser. A, 2014, doi:10.1016/j.jcta.2014.08.005)](https://ar5iv.labs.arxiv.org/html/1308.3821)（2013）：Cai：先实现矩形分拆的 Macdonald 函数，再由矩形构造一般形状（定理 6.9）。
  > Roughly speaking, we use two steps to construct Macdonald functions. In the first step, we realize Macdonald functions of rectangular shapes, and in the second step, we use these rectangular Macdonald functions to construct those of general shapes (Theorem 6.9).
- [Cai: Macdonald symmetric functions of rectangular shapes (arXiv:1308.3821；J. Combin. Theory Ser. A, 2014, doi:10.1016/j.jcta.2014.08.005)](https://ar5iv.labs.arxiv.org/html/1308.3821)（2013）：参数限制：该文只处理 t = q^β、β 为正整数的情形。
  > Moreover, we only study the case that t=qβt=q^{\beta}, where β\beta is an arbitrary positive integer.
- [Cai: Macdonald symmetric functions of rectangular shapes (arXiv:1308.3821；J. Combin. Theory Ser. A, 2014, doi:10.1016/j.jcta.2014.08.005)](https://ar5iv.labs.arxiv.org/html/1308.3821)（2013）：矩形情形的乘积公式推不到一般形状；该文把 Macdonald 函数的提升算子公式归于 Lassalle–Schlosser，称之为两行公式的推广。
  > We can not generalize formula (1.5) to general shapes. However, we can express a Macdonald function as the coefficient of some monomial of a Laurent polynomial (see Remark 6.10 at the end of the last section). We should also mention that the raising operator formula for Macdonald functions was given by Lassalle and Scholosser [11], as a generalization of the formula for the two-row Macdonald functions [8].

备注：1) 最拿不准的是口径：原文说展开系数的研究「一筹莫展」，但 Lassalle–Schlosser 的反演公式 2006 年已经发表（Cai 2013 年的文章也把 Macdonald 函数的提升算子公式归于他们），也就是问题的一个答案在成书前就有了，原文没有引用。这里没有把它算作解决的依据，solved 立在成书后的那条链上：Shiraishi 的公式（2005 年是猜想）→ Noumi–Shiraishi 的证明（2012）→ 2025 年同行评审论文把它当已证结果引用。2) 这条链中间一环的限度：Noumi–Shiraishi 文中直接写的是 q-差分算子本征函数的显式级数及其与 P_λ 的关系，正文里没有出现「提升算子」的说法；「它证明了 Shiraishi 的提升算子猜想」出自 Blasiak 等 2025 年的论文，从本征函数定理到提升算子形式的推导我没有核对。该文只查到 arXiv 预印本，没有查到期刊版，按规程靠同行在评审刊物里的引用过 solved 的门槛。3) 以下是我的推断，没有来源这样说：原文字面上猜的是「超几何级数的乘积」和 Hall–Littlewood 式的顶点算子乘积；Shiraishi 的公式是多重超几何型级数，Blasiak 等人的公式（按我对定理 6.1.1 的阅读）变量个数取分拆的大小而不是行数，形状都与原文式 (1) 的字面不完全相同。撰稿人是否把它们视为自己问题的答案，没有找到他本人的表态；confidence 因此记 medium。4) 子问题：初稿没有拆，把「顶点算子实现」当作同一问题的别名，整篇记 solved。跨家族盲审（Gemini，2026-12-25）把它当作单独的问题，判 partially_solved（现有结果只到特殊参数：Jack 函数、t=q^β）。采纳，2026-12-25 拆成两个子问题，整篇随之记 partially_solved。5) 2024–2026 年的检索没有发现推翻以上结论的东西；这段时间的新结果是 Blasiak 等的公式（2025 年正式发表）。

---

本记录由 AI 起草，未经领域专家逐条核对，结论以所引的原始文献为准。

记录文件：[`data/status/math/039.json`](../data/status/math/039.json)。发现错误或有新进展，请提 issue 或直接改记录文件发 PR，见 [CONTRIBUTING.md](../CONTRIBUTING.md)。
