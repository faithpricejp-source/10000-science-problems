# 酉表示中的狄拉克 (Dirac) 算子

Dirac Operators in Unitary Representations

《10000 个科学难题·数学卷》第 116 篇。原文不在本仓库，下面是核查记录。

> **现状**：未解决（核查日期 2026-12-25，把握 medium）

Dirac 算子原是描述电子的微分算子，数学家用它构造和检验李群（连续对称群）的酉表示，也就是保持长度的那类表示。它有一个「辛」版本，把普通的内积几何换成力学里相空间的几何。原文问三件事：辛版本能不能像普通版本那样纯用代数定义？能不能用它构造酉表示？它和余伴随轨道（李群天然自带的相空间）有没有联系？第一问近年有人给出了代数定义，对齐性空间的一般情形见 2026 年 9 月的预印本；第二问目前只得到检验酉性的不等式和很小的例子，还不能用来系统构造表示；第三问只有零散结果。

| 子问题 | 状态 | 进展 |
|---|---|---|
| 辛 Dirac 算子的代数化定义 | 有解决声称，待确认 | 声称的结果：能。作者：Ciubotaru、Liu、Mehdi、Prudhon（2026 年 9 月预印本，具名作者的完整稿件）。方法：取 D = Σ x_k⊗x^k ∈ U(g_C)⊗W(s_C)，s=g/h，证明它与基的选取无关且 h 不变，条件是 g=h⊕s 且 [h,s]⊂s。已有的确认：没有查到。还缺：评审发表、别人的沿用，以及 h 没有不变补空间的情形。2022 年发表的较早工作针对 Z/2 分次情形，用的是 p⊕p* 上的 Weyl 代数，不是一般的辛齐性空间。 |
| 用辛 Dirac 算子构造实半单李群的酉表示 | 未解决 | 已有的是判别酉性的不等式和 SL(2,R) 的小例子，没有查到一般的构造定理。 |
| 辛 Dirac 算子与余伴随轨道的联系 | 开放方向（无明确判据） | 只有特殊空间上的研究（紧群旗流形、埃尔米特对称空间），没有查到一般理论。 |

**目前进展到哪一步**：（1）代数定义：Ciubotaru、De Martino、Meyer 2020 年在 Z/2 分次二次李代数和分次 Hecke 代数上定义了一对代数的辛 Dirac 算子（2022 年刊于 Transformation Groups）；Ciubotaru、Liu、Mehdi、Prudhon 2026 年 9 月的预印本对带不变辛结构（并有 h 不变补空间）的 G/H 直接给出代数定义，并证明什么时候有 Parthasarathy 型公式、什么时候连加三次项也补不出来。后一篇还没有评审发表，也没有查到别人沿用；发表并被采用后，这一问可改记已解决。（2）酉表示：两篇都导出酉表示必须满足的不等式；对 SU(1,n) 的某些表示，新不等式在特定的 K 型上强于经典的 Parthasarathy 不等式。构造方面只看到 SL(2,R) 的例子：辛调和旋量给出离散序列的最低 K 型。作者自己说这只是系统研究的基础。（3）余伴随轨道：Korman 2013 年研究了紧群旗流形 G/T（余伴随轨道的一类）上的辛 Dolbeault 算子，表示论进入了谱的计算；没有查到对一般轨道、尤其是与轨道方法结合的理论。

**来源**

- [Ciubotaru, Liu, Mehdi, Prudhon: Symplectic Dirac operators on homogeneous spaces (arXiv:2609.09111)](https://arxiv.org/abs/2609.09111)（2026）：一手来源：对齐性空间给出定义。
  > We define symplectic Dirac operators on homogeneous spaces and study their representation-theoretic role.
- [Ciubotaru 等（同上，v2，定义 2.1）](https://arxiv.org/pdf/2609.09111)（2026）：定义落在 U(g_C)⊗W(s_C) 里，是纯代数的；前文写明假设 s 带 h 不变的非退化辛形式且 g=h⊕s。
  > The symplectic Dirac operator associated with the data g, h, s and ω is given by
- [Ciubotaru 等（同上）](https://arxiv.org/pdf/2609.09111)（2026）：指 SL(2,R) 的例子里强调和辛旋量空间。
  > recovers the lowest K-types of the discrete series
- [Ciubotaru 等（同上）](https://arxiv.org/pdf/2609.09111)（2026）：作者自己把系统的表示论研究看作以后的事。
  > We hope that the methods developed here provide a foundation for a systematic
- [Ciubotaru, De Martino, Meyer: Symplectic Dirac operators for Lie algebras and graded Hecke algebras (arXiv:2003.11279；Transformation Groups 2022)](https://arxiv.org/abs/2003.11279)（2020）：较早的代数定义，限于分次情形。
  > in an algebraic setting motivated by the analogy with the algebraic orthogonal Dirac operators in representation theory
- [Ciubotaru, De Martino, Meyer（同上，正文）](https://arxiv.org/pdf/2003.11279)（2020）：对酉表示的应用是不等式，不是构造。
  > find certain generalisations of the classical Casimir inequality
- [Korman: Symplectic Dolbeault Operators on Kähler Manifolds (arXiv:1210.0248；Ann. Global Anal. Geom. 44 (2013)；第 2 版)](https://arxiv.org/abs/1210.0248)（2013）：旗流形上的结果。
  > In the case of flag manifolds, we will see that the representation theory of $G$ plays a role
- [Brasch, Habermann, Habermann: Symplectic Dirac Operators on Hermitian Symmetric Spaces (arXiv:0804.3652)](https://arxiv.org/abs/0804.3652)（2008）：成书前的基线：在埃尔米特对称空间上的研究。
  > We describe the shape of the symplectic Dirac operators on Hermitian symmetric spaces.

备注：原文结尾三个问句各立一条子问题，「目前, 这些问题的研究还处于起步阶段」是三问共用的未决说明，所以每条 posed 都从问句抄到这一句。第一问的成书前基线：Kostant 1974 年的辛旋量和 Habermann 1995 年起的辛 Dirac 算子是几何定义，原文已引后者；Brasch 与 Habermann 夫妇 2008 年 4 月的预印本研究埃尔米特对称空间上的几何算子。预印本的文献表里另有 Kostant 2001 年用 Weyl 代数研究黎曼型李超代数的论文，预印本只引它说明同构和某个 Casimir 像何时为常数，没有说它定义了 G/H 上的辛 Dirac 算子；那篇原文没有读到。没有查到成书前就回答了第一问的文献。
前文的 Vogan 猜想原文写明已被证明（2002 年），不列。
第一问的保留：预印本要求 h 在 g 里有不变补空间（约化齐性空间），原文只说「存在不变辛结构」；H 不约化的情形（例如幂零元的余伴随轨道）一般没有这样的补空间，这时定义怎么办没有覆盖（这一句是核查者自己的推断，未经人核对）。因为这个缺口，加上还没有评审发表，只记有解决声称。若从更宽的角度看，2022 年发表的分次情形已说明「能给出代数化的定义」，但那不是原文说的辛齐性空间，不据此升档。作者的 Oxford 履历页在检索结果里也列出这篇为 2026 年的 arXiv 稿。
第二问里「构造」与「检验」分开看：不等式只能排除非酉表示，不算构造。
2026 年 10 月 Zhang 与 Zhu 的预印本（arXiv:2610.25226）讨论带不变辛结构的广义对称对与 Dirac 算子，只读了摘要，没有用来判定。

---

本记录由 AI 起草，未经领域专家逐条核对，结论以所引的原始文献为准。

记录文件：[`data/status/math/116.json`](../data/status/math/116.json)。发现错误或有新进展，请提 issue 或直接改记录文件发 PR，见 [CONTRIBUTING.md](../CONTRIBUTING.md)。
