# 朗兰兹 (Langlands) 纲领

Langlands Program

《10000 个科学难题·数学卷》第 54 篇。原文不在本仓库，下面是核查记录。

> **现状**：部分解决（核查日期 2026-12-25，把握 medium）

朗兰兹纲领是一组把数论里的 Galois 表示和分析里的自守表示对应起来的猜想。原文自己说「还不知道」的有五处：一般群的局部对应、互反律、非可解扩域的基变换、Selberg 特征值猜想、更多 L 函数的次凸性界。成书后其中三处各有一块成了定理：全实域上全奇的二十面体型二维表示的互反律，有理数域上的全纯模形式到任意全实域的基变换，GL(3) 的 L 函数在 t 方面的次凸性界。纲领的主体（一般的函子性和互反律）仍然开放，Selberg 特征值猜想的最好下界二十多年没有变。

| 子问题 | 状态 | 进展 |
|---|---|---|
| 一般可简约群的局部 Langlands 对应 | 部分解决 | 一般情形没有闭合；文献里单独成名的情形成了定理（例外群 G2 的局部 Langlands 对应，见下），所以记部分解决。拟分裂的辛群、正交群和酉群由 Arthur、Mok 的内窥分类给出，2024 年 Atobe 等人的预印本补上了其中缺的几篇论文，到 2026 年 7 月的版本仍写明还有一个前提：「扭的带权基本引理」完整验证。例外群 G2（特征 0 的非阿基米德局部域）由 Gan 与 Savin 2022 年证明。Fargues 与 Scholze 2021 年用几何方法给出一般的参数框架。2026 年 12 月 Mishra 的预印本声称，对任意连通可简约群，只要剩余特征 p 相对于群足够大，对应就成立；它未经评审，也不含小的 p。 |
| Artin 猜想：Artin L 函数的全纯性 | 有解决声称，待确认 | 有带机器检查的完整证明声称，未经同行评审。声称的内容：Alpöge、匿名合作者与 Claude 2026 年 12 月用 Lean 证明了每个非平凡不可约 Artin L 函数都是整函数。已有的确认：MIT 的 Sutherland 独立重建了这批 Lean 证明并通过检查，公布的 41 条命题全部得证，Artin 全纯性是其中一条；Liu 随后在 Hexagon 平台贴出照着 Lean 证明写的书面证明，平台标注为人机混写、作者只理解了一部分。占的是门槛 (b)。还缺什么：同行评审发表；数论学者读懂并确认书面证明；Lean 里陈述的命题与 Artin 猜想一致，没有查到领域学者的书面确认。原文是经由函子性来谈这条猜想的（自守性推出全纯性）；这份证明直接证全纯性，反过来只在有理数域上的二维表示推出自守性（Booker 2003 年的定理），一般维数推不出。利益关系：证明有 Claude 参与，这份核查也是 Claude 做的；Gemini 盲审独立把这一条判为有解决声称。 |
| 互反律（强 Artin 猜想）：二十面体型二维表示与更高维情形 | 部分解决 | 「全奇」的二维情形成了定理：有理数域上由 Serre 模性猜想的证明（Khare 与 Wintenberger，2008 年前后）推出；任意全实域上由 Sasaki 证明（2019 年刊于 Inventiones），论文写明二十面体型就此全部解决。「偶」的二十面体型和更高维的一般情形仍没有正式发表的证明。2026 年 12 月有新的声称：Alpöge、匿名合作者与 Claude 用 Lean 证明了每个非平凡不可约 Artin L 函数都是整函数（即 Artin 全纯性猜想）；配合 Booker 2003 年的定理，有理数域上全部二维表示（含偶二十面体型）都会是自守的。这一步还没有正式发表，对一般维数也推不出自守性。 |
| 非可解扩域的基变换 | 部分解决 | 底域是有理数域、表示来自全纯模形式的情形解决了：Dieulefait 2012 年（Annals）在奇数级别和对域的局部条件下证明，2015 年又有一篇续作，后来的论文把「到任意全实域的基变换」归功于这两篇；Clozel、Newton、Thorne 给出新证明，并推广到全部对称幂，扩域可以是任意全实域。2026 年 12 月的论文仍写：非可解扩域的基变换问题到目前只在底域为有理数域时解决。Maass 形式、一般底域、GL(n) 以外的群都没有一般结果。 |
| Selberg 特征值猜想（GL(2) 广义 Ramanujan 猜想的无穷远处部分） | 未解决 | 没有变化：2025 年的论文仍引 Kim 与 Sarnak 2003 年的 7/64 为最好的无条件界，即 975/4096≈0.238。全纯模形式的全部对称幂函子性已在 2019–2021 年证明，但特征值猜想需要的是 Maass 形式的情形，那里还没有。 |
| 其他 L 函数的次凸性界 | 部分解决 | GL(3) 的「t 方面次凸性问题」解决了：李晓青先做成自对偶情形（2008 年 2 月投稿，2011 年刊于 Annals），Munshi 2013 年的预印本去掉自对偶条件，2015 年刊于 J. Amer. Math. Soc.。Nelson 2021 年的预印本把 t 方面推广到所有 n 的 GL(n) 标准 L 函数，没有查到它正式发表。没有做成的是一致的情形：解析前导子的各个参数大小悬殊时（文献称「前导子下降」），以及级别方面的一般结果。2026 年 5 月 Nelson 在 Oberwolfach 报告与 Jana 合作的一般定理，仍以一条未证的等分布猜想为前提。 |

**目前进展到哪一步**：一般的函子性和互反律没有解决。数论学者 Calegari 在 2026 年 11 月评价 OpenAI 当年 10 月放出的七百多篇稿件时说，它们对纲领里这两个一般问题几乎没有触动。原文提到但没有说成「未知」的几处，进展如下：（1）对称幂：Newton 与 Thorne 2019–2020 年证明全纯 Hecke 本征形式的所有对称幂提升都存在，之后推广到 Hilbert 模形式；Maass 形式没有查到超过四次的结果。（2）几何 Langlands：Gaitsgory、Raskin 等九人 2024 年公布特征 0、非分歧情形的证明，共五篇、一千多页。（3）函数域：V. Lafforgue 对任意可简约群构造了从自守到 Galois 的方向。（4）椭圆曲线之外的模性：Boxer、Calegari、Gee、Pilloni 证明全实域上的阿贝尔曲面潜在模性（2018 年预印本），2025 年又证明有理数域上正比例的阿贝尔曲面是模的。（5）2026 年 12 月 Artin 全纯性的 Lean 证明已由 Sutherland 独立重建、通过全部机器检查，Baiying Liu 写出了书面证明（预印本，平台标注为人机混写、作者只理解一部分）；还缺的是评审发表，以及专家确认形式化的命题就是原猜想（Sutherland 写明他的检查不回答这一点）。这条路绕开自守性直接证明 L 函数是整函数，因此不等于互反律。证明一旦经评审发表，互反律子问题里「有理数域上二维偶二十面体型」就可以改记为已解决。

**来源**

- [Calegari: Mathematics has changed. Let's act like it（What's new 博客客座文章，2026-11-01）](https://terrytao.wordpress.com/2026/11/01/mathematics-has-changed-lets-act-like-it/comment-page-1/)（2026）：2026 年 11 月，领域学者：一般的函子性和互反律仍未解决。
  > The recent OpenAI dump made barely a dent on the general problems of functoriality and reciprocity in the Langlands program.
- [Sasaki: Integral models of Hilbert modular varieties in the ramified case, deformations of modular Galois representations, and weight one forms（作者主页稿 2017-07-01；正式发表于 Inventiones mathematicae，2019）](https://www.cantabgold.net/users/s.sasaki.03/hmv1-3-14.pdf)（2017）：一手来源：全实域上全奇二维表示的强 Artin 猜想成立，二十面体型全部解决。
  > holds. By work of Artin, Langlands, and Tunnell, the ‘soluble’ cases where the image of projective repres- entation of ρ is dihedral, octahedral, and tetrahedral are known; and the theorem proves the icosahedral case completely.
- [Wikipedia: Artin L-function](https://en.wikipedia.org/wiki/Artin_L-function)（2026）：有理数域上奇的二维情形由 Serre 模性猜想推出。
  > For odd and irreducible, two-dimensional representations follows from the proof of Serre's modularity conjecture, regardless of image subgroup.
- [Wikipedia: Artin L-function](https://en.wikipedia.org/wiki/Artin_L-function)（2026）：一般（含偶）二十面体型仍被列为开放。
  > The general icosahedral case is open and is active area of research.
- [Sutherland: Verification of the Alpöge–Anonymous–Claude Lean proofs](https://math.mit.edu/~drew/alpoge-anon-claude/index.html)（2026）：Artin 全纯性（清单第 4 条 ArtinHolomorphy）的 Lean 证明已独立重建并通过检查。
  > All 41 published statements are proved in these projects, by 59 theorems in 56 proof files
- [Liu: On a complete written proof of Artin's holomorphy conjecture and the extended Riemann hypothesis (hexagon:2612.04370v1)](https://hexagonmath.org/2612.04370v1)（2026）：Artin 全纯性的书面证明（预印本；平台标注「人机混写，作者理解：部分」）。
  > We present a complete written proof of Artin's holomorphy conjecture and the extended Riemann hypothesis for the Dedekind zeta functions of all number fields, following the Lean proof of Alpöge, Anonymous and Claude.
- [Booker: Poles of Artin L-functions and the strong Artin conjecture (Annals of Mathematics 158, 2003)](https://annals.math.princeton.edu/2003/158-3/p11)（2003）：有理数域上二维表示：全纯性推出自守性。
  > In particular, the Artin conjecture for a single representation implies the corresponding strong Artin conjecture.
- [Abhishek Saha 的公开说明（2026-12-15）](https://x.com/ObhishekSaha/status/2132848165074428174)（2026）：数论学者指出上述声称对偶二十面体型的后果，并说明它没有直接证明自守性。
  > In particular, this settles the previously unresolved even icosahedral case in dimension 2
- [Dieulefait: Langlands base change for GL(2) (Annals of Mathematics 176, 2012)](https://annals.math.princeton.edu/2012/176-2/p07)（2012）：一手来源：从有理数域到全实 Galois 扩域的基变换（奇数级别等条件下）。
  > We prove the existence of base change relative to the extension $F/\mathbb{Q}$
- [Mocanu, Pacetti, Villagra Torcomian: On modularity of totally real rank 2 hypergeometric motives and Darmon's program (arXiv:2612.18507)](https://arxiv.org/pdf/2612.18507)（2026）：2026 年 12 月：非可解基变换只在底域为有理数域时解决。
  > To date, the base change problem for non-solvable extensions has been solved only when F = Q
- [Clozel, Newton, Thorne: Non-abelian base change for symmetric power liftings of holomorphic modular forms (arXiv:2312.01774v2)](https://arxiv.org/pdf/2312.01774)（2024）：对任意全实扩域、任意对称幂的基变换。
  > we prove the existence of the base change lifting, with respect to any totally real extension F/Q, of any symmetric power lifting of π.
- [Newton, Thorne: Symmetric power functoriality for holomorphic modular forms, II (arXiv:2009.07180)](https://arxiv.org/abs/2009.07180)（2020）：全纯情形的对称幂函子性。
  > We establish the existence of the symmetric power liftings of all holomorphic Hecke eigenforms.
- [Grimmelt, Merikoski: On the greatest prime factor and uniform equidistribution of quadratic polynomials (arXiv:2505.00493)](https://arxiv.org/pdf/2505.00493)（2025）：2025 年：Selberg 特征值猜想的最好界仍是 7/64。
  > the best unconditional bound for congruence subgroups is θ ≤ 7/64 by Kim and Sarnak
- [Li: Bounds for GL(3)×GL(2) L-functions and GL(3) L-functions (Annals of Mathematics 173, 2011)](https://annals.math.princeton.edu/2011/173-1/p08)（2011）：GL(3) 的第一个次凸性界（自对偶情形）；2008 年 2 月投稿，2011 年发表。
  > we will give the subconvexity bounds for self-dual $\mathrm{GL}(3)$ $L$-functions in the $t$ aspect
- [Munshi: The circle method and bounds for L-functions - III: t-aspect subconvexity for GL(3) L-functions (arXiv:1301.1007)](https://arxiv.org/abs/1301.1007)（2013）：一手来源：一般 GL(3) 的 t 方面次凸性界，成书之后做成。
  > Let $π$ be a Hecke-Maass cusp form for $SL(3,\mathbb Z)$. In this paper we will prove the following subconvex bound
- [Nelson: Bounds for standard L-functions（v3 文献表）](https://arxiv.org/pdf/2109.15230)（2026）：Munshi 的结果已正式发表。
  > convexity for GL(3) L-functions. J. Amer. Math. Soc., 28(4):913–938, 2015.
- [Nelson: Bounds for standard L-functions (arXiv:2109.15230)](https://arxiv.org/abs/2109.15230)（2021）：所有 GL(n) 标准 L 函数的 t 方面次凸性界。
  > We establish a subconvex bound for the standard $L$-function of $π$ in the $t$-aspect.
- [Nelson: Bounds for standard L-functions（v3 正文，2026-06-10）](https://arxiv.org/pdf/2109.15230)（2026）：次凸性还缺的部分。
  > The outstanding open problem is to address the case in which π is not of uniform parameter growth, often known as the conductor dropping case.
- [Oberwolfach Report 22/2026: Group Actions and Harmonic Analysis in Number Theory](https://publications.mfo.de/bitstream/handle/mfo/4478/OWR_2026_22.pdf?isAllowed=y&sequence=1)（2026）：2026 年 5 月：一般次凸性定理仍以未证的猜想为前提。
  > (Jana–N., work in progress). Assume C(2n, n) for all n.
- [Gan, Savin: The Local Langlands Conjecture for G2 (arXiv:2209.07346)](https://arxiv.org/abs/2209.07346)（2022）：G2 的局部 Langlands 对应。
  > We prove the local Langlands conjecture for the exceptional group $G_2(F)$ where $F$ is a non-archimedean local field of characteristic zero.
- [Atobe, Gan, Ichino, Kaletha, Mínguez, Shin: Local Intertwining Relations and Co-tempered A-packets of Classical Groups (arXiv:2410.13504v3)](https://arxiv.org/pdf/2410.13504)（2026）：拟分裂经典群的分类还差哪一步。
  > the main endoscopic classification for quasi-split classical groups will become unconditional as soon as the twisted weighted fundamental lemma is fully verified.
- [Mishra: The local Langlands correspondence for tamely ramified groups (arXiv:2612.18603v1)](https://arxiv.org/pdf/2612.18603)（2026）：2026 年 12 月的声称：剩余特征足够大时对任意可简约群成立。
  > When p is sufficiently large relative to the absolute root datum of G, we construct a local Langlands correspondence in Kaletha’s formulation for rigid inner forms.
- [Wikipedia: Geometric Langlands correspondence](https://en.wikipedia.org/wiki/Geometric_Langlands_correspondence)（2026）：几何 Langlands 的里程碑。
  > A claimed proof of the categorical unramified geometric Langlands conjecture was announced on May 6, 2024 by a team of nine mathematicians including Dennis Gaitsgory and Sam Raskin.
- [Thorne: Potential automorphy of Ĝ-local systems (arXiv:1909.00655)](https://arxiv.org/abs/1909.00655)（2019）：V. Lafforgue 在函数域上的结果。
  > by constructing the `automorphic--to--Galois' direction of the correspondence for an arbitrary reductive group $G$
- [Boxer, Calegari, Gee, Pilloni: Modularity theorems for abelian surfaces (arXiv:2502.20645)](https://arxiv.org/abs/2502.20645)（2025）：椭圆曲线之外的模性。
  > We prove the modularity of a positive proportion of abelian surfaces over $\mathbf{Q}$.

备注：子问题按原文五句「尚未、未知、迄今最好」立。原文说对称幂函子性「如果能够建立」、几何 Langlands「预见」，是条件句和展望，只写进展。「一般可简约群的局部对应」记 unsolved 是取保守一侧：成书后增加的是几类群（经典群、G2），按规程「猜想又对几类对象成立」不算部分解决；如果把「G2 的局部 Langlands 猜想」看作文献里有名字的情形，也可以记 partially_solved，整篇状态不受影响。Artin 全纯性起初没有单列，二审后补上：原文第一节把「Artin 猜想」作为猜想写出，Gemini 盲审把它列为一条并判有解决声称（GPT 没有单列）；它与互反律一条说的自守性不是一回事，所以分开。「一般可简约群的局部对应」起初记 unsolved，两家二审都判部分解决，理由是 G2 的局部 Langlands 对应在文献里是单独成名的命题，已采纳。有理数域上奇二维情形的论文（Khare–Wintenberger）与成书几乎同时，这一条判定主要依据 2019 年发表的全实域结果。Sasaki 论文的刊名和年份来自检索结果（Springer 页面抓取时返回 503），引文取自作者主页的 2017 年稿。Dieulefait 2015 年的论文没有读到，「到任意全实域」归功于他的两篇，依据是 2612.18507 和 Clozel–Newton–Thorne 引言的说法。李晓青的论文投稿早于成书，所以次凸性子问题的「成书后成为定理」落在 Munshi 的一般 GL(3) 结果上。次凸性把「GL(3) 的 t 方面」看作文献里有名字的情形（Nelson 引言专门定义了「GL(n) 的 t 方面次凸性问题」）；这一条和基变换若改记 unsolved，整篇状态也不变，最稳的落点是互反律。Khare–Wintenberger 的年份取自维基百科。参与 Artin 全纯性证明的 Claude 与本条核查者同属 Anthropic 的模型系列。OpenAI 目录里与本篇沾边的稿件（非有理级别的量子几何 Langlands、有限域曲线上的受限几何 Langlands、2 进 Fontaine–Mazur 等）没有逐篇翻读，只看了目录说明。

---

本记录由 AI 起草，未经领域专家逐条核对，结论以所引的原始文献为准。

记录文件：[`data/status/math/054.json`](../data/status/math/054.json)。发现错误或有新进展，请提 issue 或直接改记录文件发 PR，见 [CONTRIBUTING.md](../CONTRIBUTING.md)。
