# 非半单 Brauer 代数的表示理论

The Representation Theory for Non-semisimple Brauer Algebras

《10000 个科学难题·数学卷》第 29 篇。原文不在本仓库，下面是核查记录。

> **现状**：部分解决（核查日期 2026-12-25，把握 high）

原文点名的问题（不可约表示在胞腔表示中的重数、不可约表示的维数、模分歧法则）在复数域上已经解决，在正特征域上没有。复数域：Martin 确定了 Brauer 代数的分解矩阵（2009 年 8 月预印本，Trans. AMS 正式发表），Cox–De Visscher 把分解数与 Kazhdan–Lusztig 多项式联系起来并给出逆矩阵，由此单模维数有了闭式；De Visscher–Martin 描述了全部单模限制到 B_{n-1}(δ) 的模结构。正特征：只算出了特征 p 大于 n 时的分解数；一般情形因为包含对称群的模表示论（其单模维数至今未知）而仍然开放。

| 子问题 | 状态 | 进展 |
|---|---|---|
| 不可约表示在胞腔表示中的重数（分解数） | 部分解决 | 复数域上已完全确定：Martin 给出分解矩阵（Trans. Amer. Math. Soc.，Crossref 记 2014 年），Cox–De Visscher（J. Algebra 2011）用 cap/curl 图上的多项式重新得到并联系到 Kazhdan–Lusztig 理论，Ehrig–Stroppel（2015 预印本）进一步证明 δ 为非零整数时 Brauer 代数 Morita 等价于 Koszul 代数，分次分解数是 D 型抛物 Kazhdan–Lusztig 多项式。正特征域上，Shalile 算出了 p 大于 n 时的分解数；p 不大于 n 的一般情形未解决。 |
| 不可约表示的维数公式（半单商） | 部分解决 | 复数域上，分解矩阵及其逆都已知，De Visscher–Martin 指出这给出单模维数的闭式（但逆矩阵的系数实际计算并不容易）；他们还对一类「δ-permissible」单模给出了显式基。正特征域上没有维数公式：Brauer 代数包含对称群代数，而对称群模表示的单模维数本身仍未知。 |
| 模分歧法则 | 部分解决 | 复数域上已解决：De Visscher–Martin 用 cap 图完整描述了每个单模从 B_n(δ) 限制到 B_{n-1}(δ) 的模结构（2012 年预印本，Trans. Amer. Math. Soc. 正式发表）。正特征域上没有查到相应的结果。 |

**目前进展到哪一步**：复数域（特征零）上这三个问题都有了答案：分解矩阵（Martin；Cox–De Visscher）、由逆矩阵给出的单模维数闭式、单模限制的模结构（De Visscher–Martin），并且有了 Koszul 分次结构（Ehrig–Stroppel）。之后的工作转向推广：原文作者芮和兵与合作者 2025 年在一定条件下把分解数的计算推广到复数域上的分圆 Brauer 代数，用 B、C、D 型抛物 Kazhdan–Lusztig 多项式表出。正特征域是没有闭合的部分：分解数只在特征大于 n 时算出（Shalile）；2026 年的一篇博士论文仍写道，Brauer 代数的不可分解投射模与 Ext 箭图的确定是开放问题，对称群模表示论的困难原样带到了 Brauer 代数上。

**来源**

- [Martin: The decomposition matrices of the Brauer algebra over the complex field (Trans. Amer. Math. Soc.)](https://doi.org/10.1090/s0002-9947-2014-06163-1)（2014）：一手来源（同行评审刊物）：复数域上 Brauer 代数的分解矩阵已被确定，此前自 1937 年以来一直未解决。
  > The problem of determining the Cartan decomposition matrix of the Brauer algebra over the complex field has remained open since then. Here we determine this fundamental invariant.
- [Cox, De Visscher: Diagrammatic Kazhdan-Lusztig theory for the (walled) Brauer algebra (arXiv:1009.4064; J. Algebra 2011)](https://arxiv.org/abs/1009.4064)（2010）：第二个独立来源：特征零的分解数由 cap/curl 图上的多项式给出，并确认 Martin 的结果。
  > We determine the decomposition numbers for the Brauer and walled Brauer algebra in characteristic zero in terms of certain polynomials associated to cap and curl diagrams (recovering a result of Martin in the Brauer case).
- [De Visscher, Martin: On Brauer algebra simple modules over the complex field (arXiv:1205.6980v1; Trans. Amer. Math. Soc., doi:10.1090/tran/6716)](https://arxiv.org/pdf/1205.6980)（2012）：复数域上分解矩阵及其逆都已知，由此得到单模维数的闭式（实际计算不易）。
  > Now the decomposition matrix Dλµ = [∆n (µ) : Ln (λ)] has been determined by the second author in [13] and its inverse is given in [2]. This gives a closed form for the dimension of the simple modules (although the coefficients of (Dλµ )−1 are not easy to compute in practice).
- [De Visscher, Martin: On Brauer algebra simple modules over the complex field (arXiv:1205.6980v1; Trans. Amer. Math. Soc., doi:10.1090/tran/6716)](https://arxiv.org/pdf/1205.6980)（2012）：复数域上的分歧法则：每个单模限制到 B_{n-1}(δ) 的模结构有完整描述。
  > In Section 4 we give a complete description of the module structure of the restriction from Bn (δ) to Bn−1 (δ) of every simple module in terms of cap diagrams.
- [Ehrig, Stroppel: Koszul gradings on Brauer algebras (arXiv:1504.03924)](https://arxiv.org/abs/1504.03924)（2015）：复数域、整数参数的 Brauer 代数有分次；δ 非零时是分次拟遗传代数，且 Morita 等价于 Koszul 代数。
  > We show that the Brauer algebra over the complex numbers for an integral parameter delta can be equipped with a grading, in the case of delta being non-zero turning it into a graded quasi-hereditary algebra. In which case it is Morita equivalent to a Koszul algebra.
- [Ehrig, Stroppel: Koszul gradings on Brauer algebras (arXiv:1504.03924)](https://arxiv.org/abs/1504.03924)（2015）：分次分解数由（偶特殊正交李代数的抛物范畴 O 的）抛物 Kazhdan–Lusztig 多项式给出。
  > This cyclotomic VW-algebra arises naturally as an endomorphism algebra of a certain projective module in parabolic category O for an even special orthogonal Lie algebra. In particular, the graded decomposition numbers are given by the associated parabolic Kazhdan-Lusztig polynomials.
- [Kua: Tensor Product in the Representation Theory of Symmetric Groups (PhD thesis, Nanyang Technological University, 2026)](https://dr.ntu.edu.sg/bitstreams/9629bd45-69e0-450c-8e44-9de5a0d74cb5/download)（2026）：正特征的现状（2026）：分解数只在 p 大于 n 时算出；Brauer 代数包含对称群代数，后者模表示论的困难原样带入，不可分解投射模与 Ext 箭图的确定仍开放。
  > Shalile has also extended the work of Martin and that of Cox and De Visscher by computing the decomposition numbers of the Brauer algebra when 𝑝 is larger than 𝑛 in [65]. We remark that a variant of the Brauer algebra, known as the walled Brauer algebra, has also been extensively studied, including its quantised version. Since the Brauer algebra contains the symmetric group algebra, the difficulty of the modular representation theory of 𝐹𝔖𝑛 carries over to that of Br𝑛 (𝛿). The problems of determining projective indecomposables and Ext-quivers remain open
- [Kua: Tensor Product in the Representation Theory of Symmetric Groups (PhD thesis, Nanyang Technological University, 2026)](https://dr.ntu.edu.sg/bitstreams/9629bd45-69e0-450c-8e44-9de5a0d74cb5/download)（2026）：对称群的模表示：单模维数、分解矩阵至今未知，所以包含它的正特征 Brauer 代数不可能已有一般的维数公式。
  > In the modular case, the structures of the projective indecomposable modules are also not known in general. In fact, dimensions of the simple modules are not even known. This means that the decomposition matrices and Ext-quivers are yet to be found.
- [Kua: Tensor Product in the Representation Theory of Symmetric Groups (PhD thesis, Nanyang Technological University, 2026)](https://dr.ntu.edu.sg/bitstreams/9629bd45-69e0-450c-8e44-9de5a0d74cb5/download)（2026）：2026 年的文献把 De Visscher–Martin 对复数域上单模限制的描述当作已有结果引用。
  > A description for the restriction of simple Br𝑛 (𝛿)-modules to Br𝑛−1 (𝛿) over ℂ has been obtained by De Visscher and Martin in [16].
- [Gao, Rui (appendix by Xiao): Decomposition numbers of cyclotomic Brauer algebras over the complex field, I (arXiv:2502.00420v1)](https://arxiv.org/pdf/2502.00420)（2025）：2025 年的推广：一定条件下，复数域上分圆 Brauer 代数的分解数可由 B、C、D 型抛物 Kazhdan–Lusztig 多项式显式算出。
  > Our result demonstrates that the decomposition numbers of such a cyclotomic Brauer algebra can be explicitly computed using the parabolic Kazhdan-Lusztig polynomials of types Bn , Cn , and Dn with suitable parabolic subgroups [32].

备注：数学卷 2009 年 5 月第一版，原文参考文献止于 2008 年；Martin 的预印本提交于 2009 年 8 月，这里按成书之后的结果处理。三个子问题原文没有限定域，所以都记部分解决而不是已解决：复数域上的情形是文献里单独处理并已闭合的特例，正特征域没有。正特征「模分歧法则没有结果」只是没有查到，不是有来源明说它开放。Shalile 那篇（J. Algebra 2015，题为 non-dividing characteristic）没有读原文，「p 大于 n」是 2026 年博士论文的转述。2024–2026 年专门搜过：新结果是向分圆 Brauer 代数的推广（Gao–Rui 2025，Crossref 已有 J. Algebra 的条目）和 p 次 Brauer 代数在特征 p 下的中心幂等元（Kua 2026），没有发现正特征一般情形的分解数或维数公式。

---

本记录由 AI 起草，未经领域专家逐条核对，结论以所引的原始文献为准。

记录文件：[`data/status/math/029.json`](../data/status/math/029.json)。发现错误或有新进展，请提 issue 或直接改记录文件发 PR，见 [CONTRIBUTING.md](../CONTRIBUTING.md)。
