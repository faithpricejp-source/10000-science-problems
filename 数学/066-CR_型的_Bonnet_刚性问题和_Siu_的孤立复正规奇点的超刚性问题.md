# CR 型的 Bonnet 刚性问题和 Siu 的孤立复正规奇点的超刚性问题

CR Type Bonnet Rigidity Problem and The Supper Rigidity Problem of Siu's Isolate Sigularity Point

《10000 个科学难题·数学卷》第 66 篇。原文不在本仓库，下面是核查记录。

> **现状**：未解决（核查日期 2026-12-25，把握 low）

原文问两件事。第一，球面里放着两块内在结构相同的子流形（CR 等价），能不能用球的一个自同构把一块搬到另一块上；维数差（余维数）较小时已证明可以，原文问余维数任意时是否还行。第二，两个孤立奇点周围的「链接」只要光滑同胚，在负曲率条件下奇点是否就相同（Siu 的问题）。第一问照字面在成书前就有否定答案：惠特尼映射给出的反例写在原文作者自己 2004 年的论文里；真正悬着的是子流形本身不是球面时，刚性究竟在哪个余维数开始失效，成书后只弄清了最小情形的一部分（2014 年）。第二问没有查到任何直接讨论它的论文。

| 子问题 | 状态 | 进展 |
|---|---|---|
| 问题 1：任意余维数的 CR 型 Bonnet 刚性 | 未解决 | 成书前已有答案（照字面读）：否。Ebenfelt、黄孝军、Zaitsev 2004 年论文的例 1.1 就是反例：惠特尼映射把 C^{m+1} 的单位球面送进 C^{2m+1} 的单位球面，像（除去少数点）与线性嵌入的像 CR 等价，却不能用球的自同构互相搬动；这时余维数等于子流形的 CR 维数 m。所以「任意 k 都刚性」不成立。成书后仍没弄清的是 M 不是球面的情形。2004 年定理的条件是余维数小于 M 的 CR 维数的一半；Ebenfelt 与 Minor（2014 年发表于 Transactions of the AMS）研究恰好等于一半的最小情形，即 5 维 M 放进 7 维球面，证明至多有两种不等价的嵌入，并找出一类仍保持刚性的 M，但没能举出真有两种嵌入的非球面例子。Son 2019 年给「半等距浸入」证了一个类似的刚性定理，并用惠特尼映射说明他自己那个定理的余维数限制不能放宽。 |
| 问题 2（Siu）：孤立正规奇点的超刚性 | 未解决 | 没有查到证明、反例或专门讨论它的论文。相关的是 Fu、Hein、Jiang 2021 年的预印本：复环面上任何负线丛的零截面附近，都有完备的复双曲（常负全纯截面曲率）度量。论文没有讨论 Siu 的问题；它与本题可能的关系见 notes 里标明的推断。 |

**目前进展到哪一步**：（1）子流形是球面片时，刚性失效的界线早已清楚：余维数小于 CR 维数时只有线性嵌入，等于时多出惠特尼映射。（2）子流形不是球面时，已证的刚性范围是余维数小于 CR 维数的一半；临界情形只有 5 维进 7 维球面做过（至多两种嵌入），是否真有两种仍缺例子。（3）Siu 的奇点问题：没有查到直接进展。成书后对「双曲尖点」型奇点上的完备负曲率度量有了更细的描述，但没有论文拿它来回答这个问题。

**来源**

- [Ebenfelt, Huang, Zaitsev: Rigidity of CR-immersions into spheres (Comm. Anal. Geom. 12 (2004); arXiv:math/0206152)](https://arxiv.org/pdf/math/0206152)（2002）：成书前的基线：一般余维数下答案是否定的，反例是惠特尼映射（原文作者自己的论文）。
  > The answer is in general “no” as can be seen by the following well known example. Example 1.1. Consider the so-called Whitney embedding
- [Ebenfelt, Huang, Zaitsev: Rigidity of CR-immersions into spheres (arXiv:math/0206152)](https://arxiv.org/abs/math/0206152)（2002）：已证的刚性定理；条件是余维数 d<n/2，这里 n 是 M 的 CR 维数。
  > $d < n/2$, then $f$ is {\em rigid} in the sense that any other immersion of $(M,p)$ into $\mathbb S$ is of the form
- [Huang, Ji: On some rigidity problems in Cauchy-Riemann analysis（综述，2007 年刊于 AMS/IP Studies in Advanced Mathematics）](https://www.math.uh.edu/~shanyuji/2005ecnuNEW.pdf)（2007）：原文这段话的出处：成书前的综述里作者说举不出临界余维数的反例。
  > However, we were not able to provide a counter-example for k = (n − 1)/2.
- [Ebenfelt, Minor: On CR embeddings of strictly pseudoconvex hypersurfaces into spheres in low dimensions (Trans. Amer. Math. Soc. 2014)](https://arxiv.org/pdf/1208.0947)（2012）：成书后的进展：临界情形的最小例子，至多两种嵌入。
  > In this paper, we consider the limit case N − n = n/2 in the simplest situation where n = 2, i.e. we consider local CR embeddings f : M 5 → S7 . We show that there are at most two different local embeddings, up to composition with an automorphism of S7 .
- [Ebenfelt, Minor（arXiv 全文）](https://arxiv.org/pdf/1208.0947)（2012）：非球面情形在临界余维数上仍没有反例。
  > the authors do not have any examples in the setting of Theorem 2 where there are two inequivalent mappings.
- [Ebenfelt, Minor（arXiv 全文）](https://arxiv.org/pdf/1208.0947)（2012）：余维数足够高时，一般的 M 也不刚性，所以「任意 k」的答案是否。
  > by using inequivalent mappings between spheres, it is easy to construct inequivalent mappings for general M when the codimension is sufficiently high.
- [Son: Semi-isometric CR immersions of CR manifolds into Kähler manifolds and applications (Ann. Sc. Norm. Super. Pisa 2021)](https://arxiv.org/pdf/1901.07451)（2019）：近年文献对一个相关的刚性定理（作者自己的定理）用惠特尼映射说明余维数限制最优。
  > In fact, an well-known example in the case of maps into a sphere for the case N = 2n + 1 also serves as a counterexample for our more general situation.
- [Fu, Hein, Jiang: Asymptotics of Kähler-Einstein metrics on complex hyperbolic cusps (arXiv:2108.13390)](https://arxiv.org/abs/2108.13390)（2021）：与问题 2 有关：复环面上的负线丛零截面附近有完备的复双曲度量；论文没有讨论 Siu 的问题。
  > In fact, $ω_h$ is complex hyperbolic, i.e., the holomorphic sectional curvature of $ω_h$ is constant, and $ω_h$ has the usual doubly-warped cusp structure
- [Mok: Projective algebraicity of minimal compactifications of complex-hyperbolic space forms of finite volume（香港大学 IMR 预印本 2009-4）](https://hkumath.hku.hk/~imr/IMRPreprintSeries/2009/IMR2009-4.pdf)（2009）：这类零截面可以收缩成孤立正规奇点；文中引 Siu–Yau 1982 年的工作。
  > Each of these Abelian varieties has negative nor- mal bundle and can be blown down to an isolated normal singularity

备注：问题 1 属于「成书前已有答案」：若按今天有没有公认答案判，这一条是 solved（否定，惠特尼映射），整篇会变成部分解决；按现行规则记 unsolved。原文 k<(n−1)/2 里的 n 有两种读法（换算是核查者自己做的）。2004 年论文的条件是 d<n/2，那里 n 是 M 的 CR 维数。甲：若原文的 n−1 指 M 的 CR 维数，条件与 2004 年定理一致，k=(n−1)/2 是临界余维数，那里确实没有反例，Ebenfelt–Minor 研究的就是它；惠特尼映射发生在余维数等于 CR 维数处，否定的是「任意 k」，不在临界处。乙：若照原文 ∂Bⁿ 的字面把 n 当外围空间维数，条件换算成 d 小于 CR 维数，比定理证明的范围大，而惠特尼映射恰好落在 k=(n−1)/2 处，与「找不到反例」矛盾。甲更合理。两种读法下「任意 k」的答案都是否，真正没解决的是非球面 M 在临界余维数附近的情形。
问题 2 的推断（核查者自己推的，没有文献来源，没有经人核对）：照字面，这一问似乎有简单反例。取两个不同构的主极化阿贝尔曲面，各取负的主极化线丛，把零截面收缩成点，得到两个 3 维孤立正规奇点 V₁、V₂。作为光滑圆丛，两个链接微分同胚；按 Fu–Hein–Jiang（或更早的复双曲尖点理论），V₂∖{0} 在奇点附近有完备的复双曲度量，满足 Siu 的强负曲率条件；而奇点的芽决定例外除子，两个阿贝尔曲面不同构，所以 V₁、V₂ 不双全纯等价。如果 Siu 的原意还有别的条件，这个例子就不适用；我没有找到 Siu 提出此问题的原始出处。建议请懂这一行的人看一眼。因为没有来源，状态仍记 unsolved；若例子成立，它用的材料成书前都有，也属于「成书前已有答案」。整篇 confidence 记 low 就是因为这两点，加上问题 2 查不到任何专门文献。
2004 年论文的期刊页（projecteuclid.org）抓不到正文，引的是 arXiv 版。原文说「由文献 [3] 的一个结果……需要更多的信息」是背景，不单列。

---

本记录由 AI 起草，未经领域专家逐条核对，结论以所引的原始文献为准。

记录文件：[`data/status/math/066.json`](../data/status/math/066.json)。发现错误或有新进展，请提 issue 或直接改记录文件发 PR，见 [CONTRIBUTING.md](../CONTRIBUTING.md)。
