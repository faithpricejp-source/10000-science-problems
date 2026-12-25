# 格拉腾迪克 (Grothendieck) 标准猜想

The Standard Conjecture of Grothendieck

《10000 个科学难题·数学卷》第 74 篇。原文不在本仓库，下面是核查记录。

> **现状**：未解决（核查日期 2026-12-25，把握 high）

代数簇是多项式方程组的解集，它里面的子簇会留下「代数闭链类」。格罗滕迪克的标准猜想说，这些类也满足两条在整个上同调里成立的规律：一条说某个乘法运算在它们之间是一一对应，另一条说某个二次型是正定的。这是他设想的「动机」理论的基石。两条对一般代数簇都没有证明，也没有反例。成书后的进展都是特殊的簇：第一条对几类超凯勒流形已证；第二条对正特征的四维阿贝尔簇已证，2026 年底 Milne 的预印本又说对所有阿贝尔簇成立，但要依赖 OpenAI 当年公布的结果。

| 子问题 | 状态 | 进展 |
|---|---|---|
| Lefschetz 标准猜想 | 未解决 | 一般情形未证。成书后证明的特殊情形：K3 曲面上点的 Hilbert 概型的形变（Charles–Markman，2010 年预印本，2013 年发表）；维数为 4 的倍数的广义 Kummer 型超凯勒簇（Foster，2025 年预印本）；OG10 型超凯勒流形（Hartlieb–Shah，2026 年 8 月预印本）。阿贝尔簇的情形成书前已知。2026 年 12 月的论文仍把它当作假设使用。 |
| Hodge 标准猜想 | 未解决 | 正特征的一般情形未证。Ancona（2018 年首贴）证明四维阿贝尔簇的情形，自称是猜想提出以来第一个无条件的结果；Agugliaro 2025 年预印本推到三维阿贝尔簇的幂。Milne 2026 年 12 月 19 日的预印本写明对所有阿贝尔簇成立，理由是他 2002 年的归约加上 OpenAI 2026 年 10 月公布的 CM 阿贝尔簇 Hodge 猜想证明；这条推论尚未评审发表。阿贝尔簇只是一类特殊的簇，即使确认，一般情形仍开放。 |

**目前进展到哪一步**：（1）Lefschetz 型：已知阿贝尔簇、若干类超凯勒簇（曲线、曲面也已知，这一点凭记忆写，没有找来源），一般代数簇即使在复数域上也未证。（2）Hodge 型：特征 0 与曲面早已知道；正特征高维只有四维阿贝尔簇（Ancona）、三维阿贝尔簇的幂（Agugliaro，预印本）等。（3）最新声称：Milne 2026 年 12 月 19 日的预印本称 Hodge 型对所有阿贝尔簇成立，其前提「CM 阿贝尔簇的 Hodge 猜想」来自 OpenAI 2026 年 10 月的稿件；该稿有 Lean 形式化，但 OpenAI 说明标准猜想这条推论不在形式化范围内。还缺评审和独立核对。（4）2026 年 12 月 Vincent Liu 的预印本称对正特征的光滑三次四维簇等证明了标准猜想，未见评审，作者也写明不证明一般情形。（5）对任意代数簇的证明或反例，没有查到可信的声称。

**来源**

- [维基百科：Standard conjectures on algebraic cycles](https://en.wikipedia.org/wiki/Standard_conjectures_on_algebraic_cycles)（2026）：现状：仍是公开问题。
  > The standard conjectures remain open problems, so that their application gives only conditional proofs of results.
- [维基百科：Standard conjectures on algebraic cycles](https://en.wikipedia.org/wiki/Standard_conjectures_on_algebraic_cycles)（2026）：Hodge 型在正特征的已知范围。
  > In positive characteristic the Hodge standard conjecture is known for surfaces (Grothendieck (1958)) and for abelian varieties of dimension 4 (Ancona (2020)).
- [Milne: On the Hodge, Tate, and standard conjectures for abelian varieties (arXiv:2612.32557)](https://arxiv.org/pdf/2612.32557)（2026）：2026 年 12 月专家对 Hodge、Tate、标准猜想总体进展的说法（原句把阿贝尔簇上的除子除外）。
  > little progress has been made in proving the conjectures
- [Milne: On the Hodge, Tate, and standard conjectures for abelian varieties (arXiv:2612.32557)](https://arxiv.org/pdf/2612.32557)（2026）：最新声称：所有阿贝尔簇的 Hodge 型。
  > The standard conjecture of Hodge type holds for all abelian varieties.
- [OpenAI math 仓库：第 032 族的 Lean 形式化范围说明](https://raw.githubusercontent.com/openai/math/main/lean/docs/032.md)（2026）：Hodge 标准猜想的推论不在形式化范围内。
  > The paper's consequences for the Tate conjecture over finite fields and the Hodge standard conjecture in arbitrary characteristic are outside this selected statement.
- [Ancona: Standard conjectures for abelian fourfolds (arXiv:1806.03216v3)](https://arxiv.org/pdf/1806.03216)（2020）：四维阿贝尔簇的 Hodge 型。
  > In this paper we prove that the standard conjecture of Hodge type holds for abelian fourfolds.
- [Agugliaro: Standard conjecture of Hodge type for powers of abelian varieties (arXiv:2510.21562)](https://arxiv.org/abs/2510.21562)（2025）：三维阿贝尔簇的幂。
  > We prove that the standard conjecture of Hodge type holds for powers of abelian threefolds.
- [Charles, Markman: The Standard Conjectures for holomorphic symplectic varieties deformation equivalent to Hilbert schemes of K3 surfaces (arXiv:1009.0413)](https://arxiv.org/abs/1009.0413)（2010）：成书后的特殊情形：K3^[n] 型。
  > We prove the standard conjectures for complex projective varieties that are deformations of the Hilbert scheme of points on a K3 surface.
- [Foster: The Lefschetz standard conjectures for 4d-dimensional Kummer-type hyper-Kaehler varieties (arXiv:2512.04114)](https://arxiv.org/pdf/2512.04114)（2026）：Lefschetz 型已知的簇很少（读的是 2026 年 10 月第 2 版）。
  > There are few classes of projective varieties for which the LSC is known to hold.
- [Hartlieb, Shah: Equivalences via twisted hyperholomorphic sheaves from transverse Lagrangian fibrations (arXiv:2608.13403)](https://arxiv.org/abs/2608.13403)（2026）：OG10 型的 Lefschetz 型。
  > we prove the Lefschetz standard conjecture and the D-equivalence conjecture for hyperkähler manifolds of OG10-type.
- [Barbieri-Viale: Balanced varieties via the Lefschetz Standard Conjecture (arXiv:2612.31454)](https://arxiv.org/abs/2612.31454)（2026）：2026 年 12 月仍把 Lefschetz 标准猜想当作假设。
  > We show that Grothendieck's Lefschetz Standard Conjecture~$B$, the Generalized Hodge Conjecture in coniveau~$1$, and Voevodsky's Nilpotence Conjecture imply the Balancing Conjecture
- [Vincent Liu: Alien Hodge Motives IV (hexagon:2612.00362)](https://hexagonmath.org/abs/2612.00362)（2026）：该预印本声称证明若干四维簇的情形，明说不含一般情形。
  > We do not prove the standard conjectures for general varieties.

备注：原文没有明说「尚未证明」的句子，posed 用两个猜想各自的陈述。成书后的结果都针对特殊的簇，原文没有点名这些簇；它们离一般情形很远，没有查到文献把它们称为原猜想的「部分解决」，所以两条都记 unsolved，不记 partially_solved。Milne 是相关归约定理的作者，对自己结论的转述不算独立确认；其前提来自 OpenAI 的公开稿件（论文形式，附 Lean），我没有核对证明。Liu 的预印本只读了摘要。检索时还见到自称证明 Hodge 猜想的个人稿件（ResearchGate、philpapers），没有采用。原书二次型写作 L^{r-2i}，按上下文 r 应为维数 n，是原书笔误，statement 里已改正。文献常用的 Lefschetz 标准猜想（Λ 由代数闭链给出）与原文的写法对单个簇未必逐一等价，这一点凭一般知识写出，未另查出处。

---

本记录由 AI 起草，未经领域专家逐条核对，结论以所引的原始文献为准。

记录文件：[`data/status/math/074.json`](../data/status/math/074.json)。发现错误或有新进展，请提 issue 或直接改记录文件发 PR，见 [CONTRIBUTING.md](../CONTRIBUTING.md)。
