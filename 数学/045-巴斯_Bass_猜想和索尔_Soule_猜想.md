# 巴斯 (Bass) 猜想和索尔 (Soule) 猜想

Bass Conjecture and Soule Conjecture

《10000 个科学难题·数学卷》第 45 篇。原文不在本仓库，下面是核查记录。

> **现状**：未解决（核查日期 2026-12-25，把握 high）

原文讲四个互相牵连的猜想：算术概型的 K 群有限生成（Bass 猜想）、由它推出的 Beilinson–Soulé 消没猜想、有理数域上椭圆曲线 K₂ 的秩（Beilinson–Bloch），以及 zeta 函数在整点的零点阶等于 K 群的交错维数和（Soulé 猜想）。到 2026 年底四个都没有解决。2026 年 3 月的论文写明 Bass 猜想除维数不超过 1 的情形外仍然开放；2026 年 5 月的论文写明，连椭圆曲线整 K₂ 的秩是不是 1、是不是有限维都还不知道。Soulé 猜想只有局部推进，其中椭圆曲线对应的 BSD 秩部分 2026 年 12 月有了一份未经同行评审的证明声称，但那远不是整个猜想。

| 子问题 | 状态 | 进展 |
|---|---|---|
| Bass 猜想（K 群有限生成） | 未解决 | 一般情形仍开放。Gupta、Krishna、Rathore 2026 年 3 月的预印本写明：对有限域上的光滑射影簇，Bass 猜想和 Parshin 猜想（高阶 K 群都是挠群）除维数不超过 1 外都未解决。他们自己证明的是：d 维光滑射影簇在 m ≥ d+1 时，Kₘ(X) 是有限群加一个唯一可除群，因此在这个范围里「有限生成」「有限」「挠」三件事等价。Gregory 2023 年的文章算出了几类有限域上曲面（有理曲面、单有理曲面、几何 Picard 数至少 20 的 K3 曲面等）的 K 群，高阶的确实都是有限群，同时说 Parshin 猜想「wide open」。2020 年有人宣布证明 Parshin 猜想，十天后自己撤回。 |
| Beilinson–Soulé 消没猜想 | 未解决 | 仍开放，近年论文都把它当假设用。对数域成立，这是成书前就有的（Borel 的计算）。Soudères 的文章（2015 年预印本，2018 年发表）证明它对亏格 0 带标记点曲线的模空间成立。2025–2026 年的论文仍写「假设该猜想对这个域成立」「存在原动 t 结构会推出它」。没有找到对一般域或一般正则概型的证明或反例。 |
| Beilinson–Bloch 猜想：椭圆曲线 K₂ 的秩 | 未解决 | 一个上界都还没有。Dummigan、Golyshev、de Jeu、Kerr 2026 年 5 月研究一族具体的椭圆曲线时写明：不知道整 K₂ 的秩是不是 1；并在脚注里说，对一般的曲线，连这个空间是不是有限维都不知道。他们的结果是限定某个具体元素被 2 的多高次幂整除，自称只是「预期的有限生成性的一点迹象」。其余进展在构造元素和数值上：Brunault、de Jeu、刘航、Rodriguez Villegas 2024 年在三次、四次域上的椭圆曲线族里造出足够多的整元素，并对其中一部分数值验证 Beilinson 猜想。 |
| Soulé 猜想：zeta 函数在整点的零点阶 | 未解决 | 整个猜想没有证明，也没有看到对整个猜想的证明声称。成书后它被改写并加细：Flach 与 Morin（Doc. Math. 2018）用 Weil-étale 上同调给出零点阶和首项系数的猜想；Beshenov 2021 年的预印本在 n < 0 时把它推广到任意算术概型，指出与 Soulé 猜想相符，并对某些一维基上的胞腔概型证明成立。特例方面有两份 2026 年 12 月 19 日的声称，都来自 OpenAI 公开仓库、未经同行评审：一份称对有理数域上每条椭圆曲线，秩等于 L 函数在 1 处的零点阶（BSD 的秩部分）；另一份称证明了正特征光滑本征簇上除子的 Tate 猜想。它们即便成立，也只触及 n = dim X − 1 附近的情形。 |

**目前进展到哪一步**：（1）Bass 猜想：维数不超过 1 以外仍开放（2026 年 3 月的论文明说）；新结果是有限域上 d 维光滑射影簇在 m ≥ d+1 时 Kₘ 的结构定理，把「有限生成」化为「没有唯一可除部分」。（2）Beilinson–Soulé 消没：数域成立，亏格 0 模空间成立，一般情形仍作假设使用。（3）椭圆曲线的 K₂：能造出元素、能数值验证与 L 函数值的关系，但秩没有任何上界，2026 年仍不知道是否有限维。（4）Soulé 猜想：被 Weil-étale 上同调的零点阶与特殊值猜想吸收，对一维概型和一些胞腔概型成立。（5）未评审的声称只涉及特例：OpenAI 2026 年 12 月的 BSD 秩猜想稿件和正特征除子 Tate 猜想稿件。若前者被确认，Soulé 猜想在有理数域上椭圆曲线对应的那一种情形会前进一步；整个猜想、Bass 猜想和 K₂ 的秩都不会因此解决。

**来源**

- [Gupta, Krishna, Rathore: Motivic Cohomology and K-groups of varieties over higher local fields（arXiv:2603.21000）](https://arxiv.org/pdf/2603.21000)（2026）：2026 年：Bass 猜想与 Parshin 猜想（有限域上光滑射影簇）除维数 ≤ 1 外仍开放。
  > In general, both conjectures remain open, except in the case where dim(X) ≤ 1.
- [Gupta, Krishna, Rathore: Motivic Cohomology and K-groups of varieties over higher local fields（arXiv:2603.21000）](https://arxiv.org/pdf/2603.21000)（2026）：新进展：高次数时 Bass 猜想与 Parshin 猜想等价。
  > In the case where X is a smooth projective variety over a finite field, we get follow- ing corollary, which shows the equivalence of Bass and Parshin’s Conjectures in higher degrees.
- [Gregory: Motivic cohomology and algebraic K-theory of some surfaces over finite fields（arXiv:2302.09867，2023 年 8 月版）](https://arxiv.org/pdf/2302.09867)（2023）：与 Bass 猜想相伴的 Parshin 猜想仍然远未解决，只有部分结果。
  > Parshin’s conjecture remains wide open, but there are some partial results.
- [Gregory: Motivic cohomology and algebraic K-theory of some surfaces over finite fields（arXiv:2302.09867，2023 年 8 月版）](https://arxiv.org/pdf/2302.09867)（2023）：几类曲面的高阶 K 群已算出，都是有限群，与 Bass 猜想一致。
  > Taken together, the Bass and Parshin conjectures predict that the higher K-groups of a smooth projective variety over Spec Fq should be finite. Of course, all of the higher K-groups (and motivic cohomology groups away from the (2n, n) Chow diagonal) appearing in our calculations for various classes of surface are indeed finite.
- [Yousefzadehfard: Proof of the Parshin's Conjecture（arXiv:2011.05544v2，已撤回）](https://arxiv.org/abs/2011.05544)（2020）：2020 年对 Parshin 猜想的证明声称已由作者撤回。
  > This paper has been withdrawn by Aydin Yousefzadehfard
- [Binda, Morrow: PCMI Graduate Summer School – Aspects of motivic cohomology（讲义，无日期；文献表最晚 2019 年）](https://www.ias.edu/sites/default/files/Morrow%20lectures%201%2B2.pdf)（2019）：原动上同调的预期性质里，只有 Beilinson–Soulé 消没仍然未知。
  > The above conjecture is true (except for Beilinson–Soulé vanishing, which remains unknown).
- [Kupers, Sierra: The stable rank conjecture of Rognes is false（arXiv:2612.31285）](https://arxiv.org/pdf/2612.31285)（2026）：2026 年 12 月的论文仍把 Beilinson–Soulé 消没当作对域的假设，数域情形已知。
  > This vanishes for a number field F by the work of Borel [Bor74], or more generally for a field for which the Beilinson-Soulé vanishing conjecture is true.
- [Soudères: A Motivic Grothendieck-Teichmüller Group（arXiv:1502.05640；Algebr. Geom. Topol. 18 (2018) 635–685）](https://arxiv.org/abs/1502.05640)（2015）：成书后证明的一类特例：亏格 0 带标记点曲线的模空间。
  > This paper proves the Beilinson-Soul{é} vanishing conjecture for motives attached to the moduli spaces of curves of genus 0 with n marked points.
- [Dummigan, Golyshev, de Jeu, Kerr: The 2-part of the Bloch-Kato conjecture, and indivisibility results, for K₂ of some elliptic curves（arXiv:2605.11100）](https://arxiv.org/pdf/2605.11100)（2026）：2026 年：曲线整 K₂（张量有理数）是否有限维仍不知道，所以椭圆曲线 K₂ 的秩公式和对应的 Bass 有限生成性都没有证明。
  > it is not known if this vector space is even finite dimensional.
- [Dummigan, Golyshev, de Jeu, Kerr: The 2-part of the Bloch-Kato conjecture, and indivisibility results, for K₂ of some elliptic curves（arXiv:2605.11100）](https://arxiv.org/pdf/2605.11100)（2026）：有限生成性仍是「预期」，新结果只限定一个具体元素的 2 幂可除性。
  > provides a hint towards the expected finite generation of K2T (Eu ) and K2T (Eu )int modulo torsion, by bounding the 2-power divisibility
- [Brunault, de Jeu, Liu, Rodriguez Villegas: K₂ of families of elliptic curves over non-Abelian cubic and quartic fields（arXiv:2401.04510）](https://arxiv.org/abs/2401.04510)（2024）：K₂ 方面的进展在构造整元素。
  > We give two constructions of infinite families of elliptic curves over cubic or quartic fields with three, respectively four, `integral' elements in the kernel of the tame symbol on the curves
- [Beshenov: Weil-étale cohomology and zeta-values of arithmetic schemes at negative integers（arXiv:2102.12114）](https://arxiv.org/pdf/2102.12114)（2021）：Soulé 猜想（与原文同一公式）在 2021 年仍以猜想出现，并被改写成 Weil-étale 上同调的零点阶猜想。
  > Conjecture VO(X, n) is related to a conjecture of Soulé [45, Conjecture 2.2], which originally reads in terms of K ′ -theory
- [Beshenov: Weil-étale cohomology and zeta-values of arithmetic schemes at negative integers（arXiv:2102.12114）](https://arxiv.org/abs/2102.12114)（2021）：零点阶与特殊值猜想在 n < 0 时对某些一维基上的胞腔概型成立。
  > We prove that the conjecture is compatible with closed-open decompositions of schemes and with affine bundles, and consequently, that it holds for cellular schemes over certain one-dimensional bases.
- [OpenAI math 仓库稿件目录：family 386（BSD 秩猜想、Tate–Shafarevich 群、正特征除子 Tate 猜想，2026-12-19）](https://raw.githubusercontent.com/openai/math/main/CONTENTS.md)（2026）：未经同行评审的声称，涉及 Soulé 猜想在有限域上 n = dim X − 1 的情形。
  > In positive characteristic, we prove the Tate conjecture for divisors.
- [OpenAI math 仓库稿件目录：family 386（2026-12-19）](https://raw.githubusercontent.com/openai/math/main/CONTENTS.md)（2026）：未经同行评审的声称：有理数域上椭圆曲线的 BSD 秩部分，是 Soulé 猜想能推出的结论之一。
  > For every elliptic curve over ℚ, the rank of the group of rational points equals the order of vanishing of its L-function at 1.

备注：四个猜想在原文里都以「有如下猜想」的形式提出，没有「至今未解决」一类的话，posed 抄的就是提出猜想的那句。推断有三处：（1）「椭圆曲线整 K₂ 是否有限维都不知道」说明秩公式没有证明，也说明 Bass 猜想对椭圆曲线的整模型没有证明；（2）Soulé 猜想仍开放这一点，没有找到 2022 年以后逐字说明的来源，依据是 2021 年的论文把它的改写形式当猜想处理，以及它按原文所说能推出 BSD，而 BSD 至今没有经同行评审的证明；（3）除子 Tate 猜想与 Soulé 猜想 n = dim X − 1 情形的联系是我按两者的陈述推出来的，来源没有这样说。BSD 秩猜想的声称详见 math-059，这里只当里程碑。别把「Bass 迹猜想」（群环上的猜想，openai/math 仓库 family 207 声称证明）和本篇的 Bass 有限生成猜想混为一谈。讲义没有日期，年份按文献表里最晚的一条（2019）写。第三方问题追踪站 mathdb.com 有这条猜想的页面，被拦截没读到，没有引用。

---

本记录由 AI 起草，未经领域专家逐条核对，结论以所引的原始文献为准。

记录文件：[`data/status/math/045.json`](../data/status/math/045.json)。发现错误或有新进展，请提 issue 或直接改记录文件发 PR，见 [CONTRIBUTING.md](../CONTRIBUTING.md)。
