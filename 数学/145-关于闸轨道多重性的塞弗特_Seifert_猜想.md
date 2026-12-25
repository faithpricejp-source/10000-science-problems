# 关于闸轨道多重性的塞弗特 (Seifert) 猜想

Seifert's Conjecture on The Multiple Existence of Brake Orbits

《10000 个科学难题·数学卷》第 145 篇。原文不在本仓库，下面是核查记录。

> **现状**：有解决声称，待确认（核查日期 2026-12-25，把握 medium）

把一个质点放在形如碗的「势井」里，从静止释放，让它沿一条线滑到另一处恰好又停住，再原路退回，这样来回往复的运动叫闸轨道。Seifert 1948 年证明这样的轨道至少有一条，并猜想：在 n 维势井里、同一能量下至少有 n 条互不相同的。原文说猜想远未解决，连凸区域里有两条都没证明。成书后意大利学者 Giambò、Giannoni 与 Piccione 给出了完整解答：2015 年发表了任意维数至少两条的定理，2020 年贴出至少 n 条的证明。后者近六年没有查到期刊发表；别人的论文有的说「已经证明」，有的只说「已宣布」，所以整篇记「有解决声称」。

| 子问题 | 状态 | 进展 |
|---|---|---|
| Seifert 猜想（至少 n 条闸轨道） | 有解决声称，待确认 | Giambò、Giannoni、Piccione 2020 年贴出完整证明（2022 年第 3 版），条件比原文还弱，只要求二阶可微。没有查到期刊发表。后来的论文有的称已证明，有的只称已宣布。 |
| 欧氏动能、Ω 有界严格凸时至少两条闸轨道 | 有解决声称，待确认 | Giambò–Giannoni–Piccione 2015 年发表在 Calc. Var. PDE 的定理 1.9 对任意维数、任意自然哈密顿量给出至少两条，不要求凸，覆盖这一条。作者以外的评审论文里只查到对 n = 2 的承认，没有查到把 n ≥ 3 的两条结论当既成事实使用的原话，按严记有声称。 |

**声称的解法**：用 Jacobi 度量把闸轨道变成圆盘里两端都与边界垂直的测地线；这时边界是强凹的，经典的缩短曲线办法会失效。作者把边界当障碍物，构造一个伪梯度流区分真正的垂直测地弦和贴着边界走的假临界点，再用相对 Lusternik–Schnirelman 畴数（对称化之后等于 N）数出至少 N 条。

- 结果：声称猜想成立：设能量 E 是势能 V 的正则值，势井 {V ≤ E} 同胚于 N 维圆盘，则自然 Lagrange（Hamilton）系统至少有 N 条几何相异的能量为 E 的闸轨道，不要求解析、凸或对称。已正式发表的较弱结论：同样条件下任意维数至少有两条，其中 N = 2 时就是整个猜想。
- 作者与年份：Roberto Giambò、Fabio Giannoni、Paolo Piccione，2020

**目前进展到哪一步**：（1）完整声称：Giambò–Giannoni–Piccione 的预印本 2020 年 2 月贴出，2022 年 6 月第 3 版，共 35 页，没有查到期刊发表；作者 2023 年的论文仍把它列为 preprint。（2）谁认可：Corona 2021 年的评审论文说猜想「最近已被证明」（他与证明者同在 Camerino 大学，后来合写论文）；Liu 与 Xie 2026 年 10 月的预印本说他们「证明了」；Rademacher 2026 年 2 月的预印本只说无附加条件的结果由三人「宣布」。（3）已发表的部分结果：三人 2015 年发表任意维数至少两条，Kim–Kim–Kwon 的论文承认 n = 2 时猜想成立；Liu 与原文作者张端智 2014 年发表哈密顿量为偶且凸时的完整猜想；三人 2018 年又证了径向势的扰动情形。（4）反复：同三位作者 2012 年曾贴出反例，同年因关键引理有错撤回。（5）推广：接触几何版本仍开放，2026 年 12 月 Gao 与 Li 的预印本在一类凸性条件下证明 n ≥ 3 时至少三条。（6）还缺：2020 年稿件经期刊评审发表，或独立学者在评审论文里把 n 条的结论当定理用，或综述写明已解决；出现一项就应改为「已解决」。

**来源**

- [Giambò, Giannoni, Piccione: Multiple orthogonal geodesic chords and a proof of Seifert's conjecture on brake orbits (arXiv:2002.09687v3)](https://arxiv.org/pdf/2002.09687)（2022）：一手来源：完整证明的声称。
  > This yields a proof of a celebrated conjecture by Seifert [24] on the number of brake orbits in a potential well of a natural Lagrangian/Hamiltonian sys-
- [Giambò, Giannoni, Piccione: Multiple brake orbits in m-dimensional disks (Calc. Var. PDE 54, 2015；引自 arXiv:1503.05805v1)](https://arxiv.org/pdf/1503.05805)（2015）：定理 1.9：势井同胚于 m 维圆盘、边界上 dV ≠ 0 时至少两条，覆盖原文点名的特殊情形。
  > Then, the Hamiltonian system (1.5) has at least two geometrically distinct brake orbits having energy E.
- [Kim, Kim, Kwon: Equivariant wrapped Floer homology and symmetric periodic Reeb orbits (arXiv:1811.08099v2)](https://arxiv.org/pdf/1811.08099)（2021）：作者以外的学者把 2015 年论文的 n = 2 结论当既成结果列出。
  > The Seifert conjecture holds for the case n = 2.
- [Corona: A multiplicity result for orthogonal geodesic chords in Finsler disks (Discrete Contin. Dyn. Syst. 41, 2021；引自 arXiv:2010.05604)](https://arxiv.org/pdf/2010.05604)（2020）：评审论文的引言称猜想已证明，[13] 就是 2020 年预印本；上一句说的正是 N 维势井至少 N 条的 Seifert 猜想。
  > This conjecture has been recently proved in [13]
- [Liu, Xie: Multiplicity of brake Reeb orbits on real prequantization bundles (arXiv:2610.29917)](https://arxiv.org/pdf/2610.29917)（2026）：独立作者复述：同一句开头是「Giambò, Giannoni, and Piccione [GGP20] proved Seifert's conjecture」。
  > when the potential well is homeomorphic to a ball and the energy is a regular value of the potential.
- [Rademacher: Periodic orbits of reversible Lagrangian systems without self-intersections and Mañé genericity (arXiv:2602.17833)](https://arxiv.org/pdf/2602.17833)（2026）：另一位专家只称「已宣布」，不当作已确认的定理。
  > The result without additional assumption is announced by Giambo, Giannoni and Piccione [8].
- [Corona, Giambò, Giannoni, Piccione: On the relative category in the brake orbits problem (Topol. Methods Nonlinear Anal. 61, 2023，作者存档稿)](https://pubblicazioni.unicam.it/bitstream/11581/472022/2/TMNA.pdf)（2023）：作者自己 2023 年仍把 2020 年的证明列为预印本。
  > preprint 2021, arXiv:2002.09687.
- [Liu, Zhang: Seifert conjecture in the even convex case (Comm. Pure Appl. Math. 67, 2014；引自 arXiv:1303.6752v1)](https://arxiv.org/pdf/1303.6752)（2013）：原文作者张端智参与的部分结果：偶且凸的情形。
  > If H(p, q) defined by (1.9) is even and convex, then Seifert conjecture holds.
- [Giambò, Giannoni, Piccione: Potential wells with a unique brake orbit. Counterexamples to a conjecture by H. Seifert (arXiv:1203.5198v2，已撤回)](https://arxiv.org/abs/1203.5198)（2012）：同三位作者的反例稿已撤回，不构成相反的声称。
  > withdrawal reason: crucial technical result (Lemma 2.2) is incorrect
- [Gao, Li: Multiplicity and Stability of Brake Orbits: A Floer-Theoretic Approach via Localization (arXiv:2612.40456)](https://arxiv.org/pdf/2612.40456)（2026）：最新综述式引言只说他们用了什么方法，没有明说猜想已证。
  > For natural mechanical systems, Giambò, Giannoni and Piccione [GGP15, GGP20] used orthogonal geodesic chords.

备注：主猜想占门槛 (a)：具名作者断言已证明，没有收回。疑点：近六年未见期刊发表，2012 年同三人曾宣布反例又撤回。Corona 2021 年的评审论文称「recently proved」，若把它算作「作者以外的人在评审论文里当既成结果引用」，主猜想可记 solved；没有采用，因为那只是引言里的背景句，Corona 与证明者同校并合作，而独立专家 Rademacher 2026 年仍只说 announced。两种读法取严。第二条的定理已评审发表，最容易被反对的就是没有记 solved：缺的是作者以外对 n ≥ 3 情形的确认；2015 年论文的摘要只写曲面（二维），正文定理 1.6、1.9 才写 m 维，表述不一致，也是取严的理由。两条即使都改判，整篇也只在两条都记 solved 时才变成 solved；只改第二条，整篇仍是 claimed。基线：2009 年 5 月以前只有在很强的能量积分条件（1978 年 Bolotin–Kozlov、1983 年 Gluck–Ziller）或夹条件下的 n 条，没有查到原文两条被提前证出的记录。Liu–Zhang 2013 年预印本的引言写猜想对 n ≥ 2 仍开放，又提到上述后来撤回的反例，时间在 2015 年之前，不影响判定。原文 a_ij≡1/2 照字面是所有 i、j 都取 1/2，矩阵不正定；按上下文（动能加势能）应是 i=j 时取 1/2，页面就是这样印的。没有读到：2015 年论文的 Springer 页（503）、Liu–Long–Zhang 2021 年综述的全文（只读到摘要和文献表，该文收录了 2015 年论文，看不到怎么评价它）。

---

本记录由 AI 起草，未经领域专家逐条核对，结论以所引的原始文献为准。

记录文件：[`data/status/math/145.json`](../data/status/math/145.json)。发现错误或有新进展，请提 issue 或直接改记录文件发 PR，见 [CONTRIBUTING.md](../CONTRIBUTING.md)。
