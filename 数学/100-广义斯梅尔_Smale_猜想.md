# 广义斯梅尔 (Smale) 猜想

Generalized Smale Conjecture

《10000 个科学难题·数学卷》第 100 篇。原文不在本仓库，下面是核查记录。

> **现状**：已解决（核查日期 2026-12-25，把握 medium）

一个空间自身的光滑变换（微分同胚）多得数不清，保持距离的变换（等距）却很少。原文问的广义 Smale 猜想说：对带有标准几何的闭三维空间，前者的整体「形状」和后者一样，也就是可以把所有光滑变换连续地收缩到等距变换（有的几何要换成仿射变换，或只看与恒同相连的那一块）。成书时只剩一批不含「压不扁」曲面的 Seifert 纤维空间没有解决。成书后这些情形逐一证完：H²×R 与 SL(2,R) 几何由 McCullough 与 Soma（2013 年发表），球面几何由 Hong 等人与 Bamler、Kleiner（2012–2023 年），最后的幂零几何由 Bamler 与 Kleiner（2023 年发表）。2024 和 2026 年的综述都把它当作定理。

| 子问题 | 状态 | 进展 |
|---|---|---|
| 球面几何（S³ 模型）剩下的情形 | 已解决 | 含单侧不可压缩 Klein 瓶的情形和除 RP³ 外的透镜空间，由 Ivanov、McCullough–Rubinstein 与 Hong–Kalliongis–McCullough–Rubinstein 证明，2012 年成书（Springer 讲义 2055 卷；透镜空间部分的预印本早在 2004 年）。四面体、八面体、二十面体型由 Bamler–Kleiner 用奇异 Ricci 流证明（J. Amer. Math. Soc. 2023），RP³ 由他们 2019 年的预印本首先证明，并给出对全部球面空间形式的统一证明；Ketover 与 Liokumovich 又用极小曲面独立证明了 RP³ 和全部透镜空间（Inventiones 2025）。 |
| H²×R 与 SL(2,R) 几何的非足够大情形 | 已解决 | McCullough 与 Soma 证明，2010 年 5 月贴出，2013 年发表于 J. Differential Geometry 93 卷。当底轨形是带三个锥点的球面（正是非足够大的情形）时，他们还证明整个等距群到 Diff(M) 的含入是同伦等价，比原文要求的更强。 |
| 幂零几何（Nil）的非足够大情形 | 已解决 | 这是最后一个没解决的情形。Bamler 与 Kleiner 证明：对非足够大的幂零流形，等距群到 Diff(M) 的含入是同伦等价；2021 年贴出，2023 年发表于 Crelle 杂志。 |

**解决方法**：H²×R 与 SL(2,R)：沿用 Gabai 处理双曲流形的思路，对流形上任意一个黎曼度量，用最小面积曲面给一条特殊纤维配一个典范的实心环面，再利用全体度量的空间可缩，把任意一族微分同胚逐步变成等距。球面、幂零几何：用穿过奇点的 Ricci 流把任意一族度量连续地变成标准度量，证明标准度量的空间可缩，等价于等距群的含入是同伦等价。RP³ 与透镜空间另有极小曲面与 min-max 理论的证明。

- 结果：肯定解决。成书时剩下的非足够大 Seifert 流形（球面、H²×R、SL(2,R)、幂零四种几何）全部证完，与 Hatcher、Ivanov、Gabai 的旧结果合起来覆盖原文的三条。
- 作者与年份：Darryl McCullough 与 Teruhiko Soma；Sungbok Hong、John Kalliongis、McCullough 与 J. Hyam Rubinstein；Richard Bamler 与 Bruce Kleiner；Daniel Ketover 与 Yevgeny Liokumovich（RP³ 与透镜空间的另证），2023

**目前进展到哪一步**：原文的猜想已闭合。原文还希望用 Ricci 流给出统一证明：Bamler 与 Kleiner 的方法已统一处理球面空间形式、双曲流形、S²×S¹ 和非足够大的幂零流形，他们预计稍加改动能覆盖非足够大的 H²×R、SL(2,R) 和可解几何，但没有写出，所有几何的统一处理还受制于 Ricci 流的长时间行为没有完全弄清。

**来源**

- [Bamler, Kleiner: Diffeomorphism groups of prime 3-manifolds (J. reine angew. Math. 2023; arXiv:2108.03302v2)](https://arxiv.org/abs/2108.03302)（2023）：一手来源：幂零几何的最后情形，整个问题随之完成。
  > Combining this with earlier work by many authors, this completes the determination the homotopy type of $\text{Diff}(X)$ for any compact, orientable, prime 3-manifold $X$.
- [McCullough, Soma: The Smale conjecture for Seifert fibered spaces with hyperbolic base orbifold (J. Differential Geom. 93 (2013), 327–353; arXiv:1005.5061)](https://arxiv.org/abs/1005.5061)（2010）：H²×R 与 SL(2,R) 几何的情形；当时只剩幂零几何。
  > Our main result is that the connected component of the identity map in the diffeomorphism group Diff(M) is either contractible or homotopy equivalent to the circle, according as the center of the fundamental group of M is trivial or infinite cyclic.
- [Bamler, Kleiner: Ricci flow and contractibility of spaces of metrics (arXiv:1909.08710)](https://arxiv.org/abs/1909.08710)（2019）：全部球面空间形式（含 RP³）的统一证明。
  > Second, we show that the diffeomorphism group of every 3-dimensional spherical space form deformation retracts to its isometry group. This proves the Generalized Smale Conjecture.
- [Ketover, Liokumovich: The Smale conjecture and min-max theory (Inventiones 2025; arXiv:2310.05756v3)](https://arxiv.org/pdf/2310.05756)（2025）：RP³ 的独立另证，并把 Bamler–Kleiner 的证明当作既成事实。
  > We give a new proof of the Smale conjecture for RP3 and all lens spaces using minimal surfaces and min-max theory. For RP3 , the conjecture was first proved in 2019 by Bamler-Kleiner using Ricci flow.
- [Boyd, Bregman, Steinebrunner: Moduli spaces of 3-manifolds with boundary are finite (arXiv:2404.12748)](https://arxiv.org/pdf/2404.12748)（2024）：作者以外的人逐条列出各几何由谁证明，写明最后一例已完成。
  > The non-Haken cases of H2 × R- and PSL g 2 (R)-geometry were proven by McCullough and Soma [MS13]. Recently, Bamler–Kleiner [BK23a] proved the last remaining non-spherical case, namely closed manifolds admitting Nil-geometry and whose base- orbifold is homeomorphic to S 2 .
- [Boyd, Bregman, Steinebrunner（同上）](https://arxiv.org/pdf/2404.12748)（2024）：球面几何剩余情形的归属。
  > Bamler–Kleiner [BK23b, BK19] used Ricci flow techniques to prove the remaining cases (tetrahedral, octahedral, icosahedral, and RP3 ) and gave a unified proof for all spherical 3-manifolds.
- [Bader, Boyd 等: A survey on mapping class groups of 3-manifolds (arXiv:2609.00233)](https://arxiv.org/pdf/2609.00233)（2026）：2026 年综述确认球面几何的情形已肯定解决。
  > This has recently been proven affirmatively, combining earlier work of Ivanov [Iva79, Iva82] with [HKMR12] and the final cases appearing in the work of Bamler–Kleiner [BK19, BK23].
- [Bader, Boyd 等（同上）](https://arxiv.org/pdf/2609.00233)（2026）：综述把恒同分支的版本列为定理，适用于所有几何流形。
  > Theorem 1.15 (Weak generalised Smale conjecture). If M is geometric, then Isom0 (M ) ,→ Diff 0 (M ) is a homotopy equivalence.
- [Bamler, Kleiner（同上，正文）](https://arxiv.org/pdf/2108.03302)（2023）：用 Ricci 流统一处理的现状。
  > We believe that our methods can be even carried further to cover all geometrizable cases; this would be more technical, however, due to the fact that the asymptotic behavior of the Ricci flow is not fully understood in this case

备注：原文说到未解决的只有一句（「没解决的情况就出现在非足够大具有 Seifert 纤维化的 3 流形的一个子集中了」），三条子问题按几何拆开，都抄这一句。「要是用 Ricci 流方法能对这个猜想给出一个统一的证明就好了」是愿望，没有说成未决问题，不单列，进展写在 frontier。最容易被反对的四点：（1）原文第 (2) 条要的是仿射映射群 Aff(M)，Bamler–Kleiner 证的是等距群 Isom(M)。核查者自己的推断，未经人核对：非足够大的幂零流形上单位体积的幂零度量在等距意义下唯一（他们的引理 2.4），其论证同样说明仿射自同胚与等距只差不影响同伦型的部分，所以两种说法一致。在读到的几篇论文里没有找到直接谈 Aff(M) 与 Isom(M) 在这一情形下关系的话，所以 confidence 记 medium；按来源自己的说法，最后一例已经完成，不影响档位。（2）这些论文多限定可定向流形，原文没有写。核查者自己的推断，未经人核对：不可定向且不被 S²×S¹ 覆盖的闭几何流形第一 Betti 数为正，属于足够大的情形，已在 Hatcher、Ivanov 的旧结果之内。（3）文献里常说「强形式的广义 Smale 猜想不成立」，反例是 S²×S¹ 和 3-环面；原文排除了前者，对平坦几何用仿射群代替等距群，不受影响。（4）RP³ 的首个证明（arXiv:1909.08710）没有查到期刊发表信息，靠 Ketover–Liokumovich 的独立证明和多篇后续论文的引用补足。成书时的基线：透镜空间（除 RP³）的预印本 2004 年就有（arXiv:math/0411016，2004 年 10 月），那部分不算成书后的进展；RP³、三种多面体型、H²×R 与 SL(2,R) 的非足够大情形、幂零几何都在 2010 年 5 月之后才证出，没有查到更早的完整证明。几份论文只读了引言和证明概要，没有逐步核对证明。Ketover–Liokumovich 的期刊信息来自 Crossref 题录，Springer 页面返回 503，没能打开，引文取自 arXiv 第 3 版。

---

本记录由 AI 起草，未经领域专家逐条核对，结论以所引的原始文献为准。

记录文件：[`data/status/math/100.json`](../data/status/math/100.json)。发现错误或有新进展，请提 issue 或直接改记录文件发 PR，见 [CONTRIBUTING.md](../CONTRIBUTING.md)。
