# 哈密顿 (Hamilton) 系统平衡点附近的不变环面

Invariant Tori in The Neighborhood of An Elliptic Equilibrium of Hamiltonian Systems

《10000 个科学难题·数学卷》第 146 篇。原文不在本仓库，下面是核查记录。

> **现状**：未解决（核查日期 2026-12-25，把握 medium）

一个没有摩擦的力学系统在平衡点附近小幅振动时，近似地是几个互不相关的振子叠加，轨道绕在一层层「环面」上。加上高次的非线性修正以后，这些环面还剩多少？原文关心的是不给修正项附加任何条件时的答案，核心是 Herman 1998 年的猜测：只要各振动频率之间「足够无理」（Diophantine 条件）、系统解析，平衡点附近总有占据正体积的不变环面。到 2026 年 12 月 25 日三维以上仍没有得到确认的证明。曾长期挂在网上的 Garay 等人的证明，作者一周前刚刚撤回，并写明猜测仍然开放；Yuan 12 月 24 日贴出一份新的证明，还没有人核对。

| 子问题 | 状态 | 进展 |
|---|---|---|
| Herman 猜测（n ≥ 3） | 未解决 | 在 Birkhoff 标准形满足 Rüssmann 条件时成立；退化时只有复环面。Garay–van Straten 的证明 2026 年 12 月 18 日撤回。Yuan 12 月 24 日的预印本声称完整证明，未经核对，按规程不记有声称。 |
| Liapunov 中心定理的多频推广（l 维环面，2 ≤ l ≤ n） | 未解决 | l = n 时就是 Herman 猜测这一类问题，仍开放。l < n 时没有查到不加非退化条件的一般定理；已知结果仍是对通有扰动成立，或要求标准形满足横截性条件。 |

**目前进展到哪一步**：（1）成书后确认的进展：Eliasson–Fayad–Krikorian 2013 年证明 Diophantine 椭圆平衡点总被「复」解析环面聚集；若 Birkhoff 标准形满足 Rüssmann 横截性条件，实环面占正测度；退化时只得到一族复环面，不保证实环面，更不保证正测度。（2）解析性不可少：Fayad–Saprykina 构造了三个及以上自由度的光滑（非解析）系统，其椭圆平衡点附近没有正测度的不变环面，印证原文「不然猜测可能不对」。（3）声称与撤回：Garay 2011、2012 年，Garay–van Straten 2019 年先后贴出证明，2026 年 12 月 18 日撤回 2019 年稿，说明「非退化性」一步的证明不对、猜测仍开放。（4）姊妹问题的反例声称：Si 2026 年 12 月 13 日的预印本构造十二个自由度的解析系统，一个 Diophantine 环面附近的不变环面总测度为零；它否定的是「已给环面」的版本，作者写明平衡点的版本几何不同，没有回答。（5）最新的证明声称：Yuan（复旦大学）2026 年 12 月 24 日贴出预印本，声称一切维数的解析辛映射不动点成立，并在推论 1.3 推到自治哈密顿系统，正好覆盖原文的陈述，也讨论了 Garay 等人的漏洞和 Si 的反例。稿件贴出才一天，只有文字证明，没有查到别人核对。（6）还缺：专家核对 Yuan 的证明或期刊评审；若站得住，本条应改为「有解决声称」直至「已解决」。

**来源**

- [Garay, van Straten: The Herman invariant tori conjecture (arXiv:1909.06053v3，2026-12-18 撤回说明)](https://arxiv.org/abs/1909.06053)（2026）：原来的证明声称者撤回并写明猜测仍开放。
  > Herman's conjecture is open; W. Si's counterexample (arXiv:2612.20770) suggests it may be false.
- [Garay, van Straten（同上，撤回说明）](https://arxiv.org/abs/1909.06053)（2026）：撤回原因：上一句列出正确的部分，这一句说非退化性一步的证明不正确。
  > The proof that meandromorphy implies non-degeneracy is not.
- [Xiaoping Yuan: Invariant Lagrangian tori near a Diophantine elliptic fixed point (arXiv:2612.40898v1)](https://arxiv.org/pdf/2612.40898)（2026）：2026-12-24 的完整证明声称（映射版本）；未经核对。
  > every neighborhood of a Diophantine elliptic fixed point of a real analytic symplectic map contains a positive-measure union of invariant Lagrangian tori.
- [Xiaoping Yuan（同上，推论 1.3）](https://arxiv.org/pdf/2612.40898)（2026）：声称同时覆盖原文的自治哈密顿流版本。
  > the construction yields a positive-measure union of invariant Lagrangian tori of its flow in every neighborhood of 0, with Diophantine translation dynamics.
- [Wen Si: Zero KAM measure near a Diophantine torus (arXiv:2612.20770v2)](https://arxiv.org/abs/2612.20770)（2026）：姊妹问题（已给环面版本）的反例声称。
  > We construct a real analytic Hamiltonian in twelve degrees of freedom with a Diophantine Lagrangian torus near which the union of all local KAM tori has Lebesgue measure zero.
- [Wen Si（同上，1.1 节）](https://arxiv.org/pdf/2612.20770)（2026）：作者写明反例不回答平衡点版本。
  > The elliptic equilibrium and fixed point formulations involve different local geometry.
- [Eliasson, Fayad, Krikorian: KAM-tori near an analytic elliptic fixed point (Regul. Chaotic Dyn. 18, 2013；引自 arXiv:1401.5748)](https://arxiv.org/pdf/1401.5748)（2014）：n = 2 已知，一般情形开放。
  > The conjecture is known to be true in two degrees of freedom d = 2 [R], but remains open in general.
- [Eliasson, Fayad, Krikorian（同上，摘要）](https://arxiv.org/abs/1401.5748)（2014）：成书后的主要部分进展：复解析环面。
  > is always accumulated by invariant complex analytic KAM-tori.
- [Bounemoura, Farré: Positive measure of effective quasi-periodic motion near a Diophantine torus (arXiv:2105.01297)](https://arxiv.org/pdf/2105.01297)（2021）：2021 年同行仍称开放，不承认 Garay 等人的证明。
  > While the conjecture is still open, we will prove the following weaker statement:
- [Fayad, Saprykina: Isolated elliptic fixed points for smooth Hamiltonians (arXiv:1602.02659)](https://arxiv.org/abs/1602.02659)（2016）：只要求光滑时结论不成立，解析性假设必要。
  > smooth Hamiltonians having an elliptic equilibrium with an arbitrary frequency, that is not accumulated by a positive measure set of invariant tori.

备注：Yuan 的预印本具名、自称完整证明、又覆盖原命题，本来占门槛 (a)；但它 2026-12-24 才贴出（核查日前一天），只有文字稿，按「近几周的纯文字预印本不记 claimed」写进进展。在稿件全文里检索，没有见到关于使用 AI 的声明。若不设这条限制，第一条是 claimed，第二条仍开放，整篇还是 unsolved。Garay 与 van Straten 的稿件：2019 年稿已撤回，Garay 单独署名的 arXiv:1206.1245（2012）和 1104.0748（2011）没有标撤回，但他在撤回说明里亲自写明猜测仍开放，所以不按「旧预印本」记 claimed。Garay 与 van Straten 2026 年 5 月的 arXiv:2605.20909 还把那份证明当成立的来引用，早于撤回。Si 的反例针对环面版本，与 Yuan 的定理不直接矛盾；撤回说明说它提示平衡点版本也可能不成立，是作者的猜想。基线：原文说的 n = 2 成立、通有扰动下成立都是成书前的结果；没有查到 2009 年 5 月以前有 n ≥ 3 的证明或反例。Herman 本人的表述是解析辛映射的不动点，原文写成哈密顿流，两种版本都仍开放。第二条是原文列为「问题」的主问题，Herman 猜测是它的特殊情况，所以单列；若不单列，整篇档位不变。Garay 等人 2026 年 12 月 14 日的 arXiv:2612.22089 证明退化时存在同频率的环面，不涉及正测度。

---

本记录由 AI 起草，未经领域专家逐条核对，结论以所引的原始文献为准。

记录文件：[`data/status/math/146.json`](../data/status/math/146.json)。发现错误或有新进展，请提 issue 或直接改记录文件发 PR，见 [CONTRIBUTING.md](../CONTRIBUTING.md)。
