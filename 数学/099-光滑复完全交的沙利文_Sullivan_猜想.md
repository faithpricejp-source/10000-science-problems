# 光滑复完全交的沙利文 (Sullivan) 猜想

Sullivan Conjecture for Complex Complete Intersections

《10000 个科学难题·数学卷》第 99 篇。原文不在本仓库，下面是核查记录。

> **现状**：部分解决（核查日期 2026-12-25，把握 high）

几个齐次多项式的公共零点集，如果维数刚好少掉方程的个数、又没有尖点，就叫光滑复完全交。它的形状只由各方程的次数决定，但不同的次数组合可能给出同一个形状。原文问的 Sullivan 猜想是：复维数至少为 3 时，两个这样的空间光滑等同（微分同胚），是不是当且仅当三样东西相同，即全次数、Euler 数、Pontrjagin 类（描述切空间扭曲程度的不变量）。成书后 Crowley 与 Nagy 完整证明了复四维的光滑情形，2025 年正式发表。一般维数在 2026 年 12 月 16 日才有一份预印本声称全部证明，贴出九天，还没有别人确认，所以仍按未解决计，整篇记部分解决。

| 子问题 | 状态 | 进展 |
|---|---|---|
| Sullivan 猜想（复维数 n ≥ 3，光滑分类） | 未解决 | n = 3 成书前已知，n = 4 见下一条。n ≥ 5：Shen 2026 年 12 月 1 日的预印本证明 n = 5、6，n = 7、8、9 且全次数为奇数，以及 n = 7 且全次数为偶数的自旋情形；Hu 2026 年 12 月 16 日的预印本声称对所有 n ≥ 3 证明。两份都只有几周，没有评审发表，也没有别人核对或形式化，按规程不记「有解决声称」。 |
| n = 4 的光滑情形 | 已解决 | Crowley 与 Nagy 证明，2020 年 3 月贴出，2025 年发表于 Geometry & Topology 29 卷 269–311 页。办法是用 Hambleton–Madsen 的 d 次正规映射理论，排除 Fang–Klaus 结果里剩下的那个怪球面。之后的论文都把它当作既成定理引用。 |
| 拓扑范畴的 Sullivan 猜测（一般维数） | 未解决 | n = 4 成书前已知。Fang 与 Wang证明了 n = 5、6、7（Mathematische Zeitschrift，2009 年 8 月上线，与成书差不多同时）。更高维只在全次数的素因子满足条件时知道；若 Hu 的光滑版证明成立，这一条随之成立。 |

**目前进展到哪一步**：（1）复四维：完全解决（Crowley–Nagy，2025 年发表）。（2）同胚分类：复 5、6、7 维由 Fang–Wang 完成。（3）自旋的复 4k+1 维：Baraglia 2020 年证明 α 不变量只取决于全次数和 Pontrjagin 类，与猜想相符。（4）2026 年 12 月有两份未经评审的预印本：Shen（12 月 1 日，第 2 版 12 月 4 日）处理 5、6 维和 7 到 9 维的一部分，7 维非自旋偶次情形还差一个怪 14-球面；Hu（12 月 16 日，49 页）声称对一切 n ≥ 3 证明，方法是逐个素数比较两组次数，用有限 Thom 谱上的 Adams 滤过去掉 Traving 定理里的整除条件。Hu 的稿件还缺独立核对和发表；一旦经评审发表并被别人引用，整篇应改记已解决。

**来源**

- [Crowley, Nagy: The smooth classification of 4-dimensional complete intersections, Geom. Topol. 29 (2025), 269–311](https://msp.org/gt/2025/29-1/p07.xhtml)（2025）：一手来源，正式发表：四维光滑情形的证明（摘要首句）。
  > on the classification of 4-dimensional complete intersections up to diffeomorphism.
- [Crowley, Nagy（同上，arXiv:2003.09216v2）](https://arxiv.org/pdf/2003.09216)（2025）：四维情形的主定理。
  > The main result of this paper is that the Sullivan Conjecture holds in complex dimension 4.
- [Crowley, Nagy（同上）](https://arxiv.org/pdf/2003.09216)（2025）：5 到 7 维的同胚分类。
  > If 5 ≤ n ≤ 7, then Fang and Wang [F-W] proved that the Sullivan Conjecture holds up to homeomorphism.
- [Fang, Wang: Homeomorphism classification of complex projective complete intersections of dimensions 5, 6 and 7, Math. Z. 266 (2010), 719–746（网页存档）](https://web.archive.org/web/2020/https://link.springer.com/article/10.1007/s00209-009-0597-5)（2010）：拓扑范畴 5、6、7 维的一手来源。
  > are homeomorphic if and only if they have the same total degree, Pontrjagin classes and Euler characteristics, provided n = 5, 6, 7.
- [Shen: The smooth classification of complete intersections in low dimensions (arXiv:2612.04398v2)](https://arxiv.org/pdf/2612.04398)（2026）：作者以外的人把四维结果当作既成定理。
  > Crowley and Nagy subsequently removed this ambiguity and proved the smooth classification [5].
- [Shen（同上，摘要）](https://arxiv.org/abs/2612.04398)（2026）：近几周的预印本：低维的更多情形。
  > We prove the Sullivan conjecture for smooth complete intersections in complex dimensions $5$ and $6$, and in complex dimensions $7$, $8$ and $9$ when the total degree is odd.
- [Hu: The smooth classification of complex complete intersections (arXiv:2612.25857v1，2026-12-16)](https://arxiv.org/abs/2612.25857)（2026）：九天前贴出的完整证明声称。
  > We give a proof of Sullivan's conjecture for smooth complex projective complete intersections. In each complex dimension at least three, the total degree, the Pontryagin coefficients and the Euler characteristic determine the oriented diffeomorphism type.
- [Hu（同上，正文）](https://arxiv.org/pdf/2612.25857)（2026）：另一位作者对四维结果的引用。
  > Crowley and Nagy proved the smooth classification for fourfolds [6, Theorem 1.3].
- [Hu（同上，AI 使用声明）](https://arxiv.org/pdf/2612.25857)（2026）：作者声明写作中用了 AI 工具。
  > OpenAI’s Codex was used to help revise the text and mathematical arguments, check references, and develop and test code for finite computations.
- [Baraglia: The alpha invariant of complete intersections (arXiv:2002.06750)](https://arxiv.org/abs/2002.06750)（2020）：与猜想相符的结果；当时猜想仍开放。
  > Our findings are consistent with a long-standing conjecture, often called the Sullivan Conjecture, which states that two complete intersections with the same dimensions, total degrees, Pontryagin and Euler classes are diffeomorphic.

备注：整篇「部分解决」只靠 n = 4 的光滑情形撑着。它算原文自己提出的未决问题：猜想本身说的是微分同胚，原文列各维已知情况时写明 n = 4 只「在拓扑范畴证明了」，光滑情形就是剩下的部分；文献里也有自己的名字（4-dimensional Sullivan Conjecture）。原文没有单独写「四维光滑情形尚未证明」这样一句，所以 posed 与主猜想共用「微分同胚意义下的分类……尚未解决」那句，原文点名的依据是「当 n = 4 时……从而在拓扑范畴证明了 Sullivan 猜测成立」；若不接受单列，猜想一条仍可凭这一有名字的情形记部分解决，整篇档位不变。成书时的基线：四维此前只有 64 整除全次数时（Kreck–Traving）和差一个同伦 8-球面的结果（Fang–Klaus），见 Crowley–Nagy 摘要。Fang–Wang 的 5 到 7 维同胚分类 2008 年 6 月投稿，2009 年 7 月接受、8 月 20 日上线，2010 年 11 月印出，与成书差不多同时，原文没有提；它不闭合任何一条子问题，只写进进展，不影响档位。期刊页面直连不稳，引文取自网页存档。Hu 和 Shen 的稿件按「近几周的预印本不记 claimed」处理，证明没有逐步核对。两份稿件都声明用过 OpenAI 的工具（Hu 用 Codex 协助修改数学论证，Shen 用 ChatGPT 提示了其中一步并协助查文献、改文字），都是具名作者的论文，不是公司公告。「当且仅当」里由微分同胚推出不变量相等的方向，n ≥ 3 时已知成立（Crowley–Nagy 命题 2.10）。原文引 Traving 的整除条件印作 p^{[(2n+1)/(2p−1)]+1}，Crowley–Nagy 转述为 ν_p(d) ≥ (2n+1)/(2(p−1)) + 1，分母不同；两者都是成书前的结果，不影响判定。

---

本记录由 AI 起草，未经领域专家逐条核对，结论以所引的原始文献为准。

记录文件：[`data/status/math/099.json`](../data/status/math/099.json)。发现错误或有新进展，请提 issue 或直接改记录文件发 PR，见 [CONTRIBUTING.md](../CONTRIBUTING.md)。
