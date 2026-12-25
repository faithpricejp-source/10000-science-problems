# 模代数 smash 积的半素性

Primeness of Smash Product of Module Algebras

《10000 个科学难题·数学卷》第 38 篇。原文不在本仓库，下面是核查记录。

> **现状**：未解决（核查日期 2026-12-25，把握 high）

原文问：H 是域上有限维半单 Hopf 代数，A 是半素的 H-模代数，smash 积 A#H 是否一定半素？（文献里通常叫 Cohen–Fishman 问题，1986 年提出。）到核查日没有找到证明，也没有找到反例。Lomp 2015 年的专题综述说它「尚未被完全回答」；2023 年《AMS Notices》上 Kashina 介绍 Montgomery 工作的文章仍把它称为 open question。已知的肯定结论都是加条件的情形，而且主要结果都出在成书之前。

**目前进展到哪一步**：已有的肯定结论（特征 0，按 Lomp 综述的结论 4.1）：H 是半可解 Hopf 代数的 twist 时成立（基础是 Montgomery–Schneider 1999，原文已提到）；A 满足多项式恒等式时成立（Linchenko–Montgomery 2007）；A 有 Artin 经典商环时成立，特别是 A 半素 Noether 的情形（Skryabin–Van Oystaeyen 2006）。后两条在成书前已发表，原文没有列。成书之后的相关进展：Etingof–Walton 2013 年证明，在特征 0 的代数闭域上，半单 Hopf 代数在交换整环上的作用都经过某个群代数，所以这一情形归结为群作用。Lomp 的综述提出了几条后续方向（半素模代数是否总有「大」的不变子代数；找一个不是半可解代数的 twist 的半单 Hopf 代数做试验；到弱 Hopf 代数等更一般的作用里找反例），没有检索到这些方向上闭合原问题的结果。一般情形（任意半单 H、任意半素 A）仍然开放。

**来源**

- [Kashina: Susan Montgomery: A Journey in Noncommutative Algebra (Notices of the AMS 70(3), 2023)](https://www.ams.org/journals/notices/202303/rnoti-p368.pdf)（2023）：2023 年的文章仍把「H 半单、R 半素时 R#H 是否半素」称为 open question（文中把提出年份写作 1984；Lomp 综述写 1986，原文写 Montgomery 1992）。
  > The second question addressed in [LMS05] was whether 𝐴 = 𝑅#𝐻 is semiprime provided that 𝐻 is semisimple and 𝑅 is 𝐻 -semiprime. This open question was asked by Cohen and Fischman in 1984, under the stronger hypothesis of 𝑅 being semiprime
- [Lomp: On the semiprime smash product question (arXiv:1401.1049v3；Contemporary Mathematics 634, 2015)](https://ar5iv.labs.arxiv.org/html/1401.1049)（2015）：专题综述：这个问题尚未被完全回答。
  > This paper is a survey on the following question which was raised by M.Cohen and D.Fishman in [14] (see also [13]) and which, to the best of my knowledge, has not yet been completely answered.
- [Lomp: On the semiprime smash product question (arXiv:1401.1049v3；Contemporary Mathematics 634, 2015)](https://ar5iv.labs.arxiv.org/html/1401.1049)（2015）：综述的总结：特征 0 时已知成立的两类情形（H 是半可解 Hopf 代数的 twist；A 满足多项式恒等式或有 Artin 商环）。引文里重复的 HH、AA 是 ar5iv 把公式和它的 TeX 源码一起转出造成的。
  > Corollary 4.1. Cohen-Fishman’s question has a positive solution (over field of characteristic 0) for (1) any semisimple Hopf algebra HH that is a twist of a semisolvable Hopf algebra; (2) any semiprime module algebra AA that either satisfies a polynomial identity or has an Artinian ring of quotients.
- [Lomp: On the semiprime smash product question (arXiv:1401.1049v3；Contemporary Mathematics 634, 2015)](https://ar5iv.labs.arxiv.org/html/1401.1049)（2015）：A 满足多项式恒等式的情形：Linchenko–Montgomery 2007。
  > Theorem 2.12 (Linchenko-Montgomery, 2007). Let HH be any semisimple Hopf algebra and AA a left HH-module algebra that satisfies a polynomial identity. If AA is semiprime, then A​#​HA\#H is also semiprime.
- [Lomp: On the semiprime smash product question (arXiv:1401.1049v3；Contemporary Mathematics 634, 2015)](https://ar5iv.labs.arxiv.org/html/1401.1049)（2015）：A 半素（右）Noether 的情形：Skryabin–Van Oystaeyen 2006。
  > Corollary 2.6 (Skryabin - Van Oystaeyen, 2006). If AA is semiprime right Noetherian and HH semisimple, then A​#​HA\#H is semiprime.
- [Lomp: On the semiprime smash product question (arXiv:1401.1049v3；Contemporary Mathematics 634, 2015)](https://ar5iv.labs.arxiv.org/html/1401.1049)（2015）：成书后的相关进展：Etingof–Walton 2013，半单 Hopf 代数在交换整环上的作用实质上是群代数的作用。
  > A recent result of Etingof and Walton, [18] shows that over an algebraically closed field of characteristic 00 any action of a semisimple Hopf algebra HH on a (commutative) integral domain AA is virtually an action of a group algebra
- [Lomp: On the semiprime smash product question (arXiv:1401.1049v3；Contemporary Mathematics 634, 2015)](https://ar5iv.labs.arxiv.org/html/1401.1049)（2015）：综述提出的后续方向之一：到弱 Hopf 代数等更一般的作用里找可能的反例（同一段还列了：大的不变子代数、非半可解 twist 的例子、推广 Etingof–Walton）。
  > (4) Look at more general actions than Hopf algebra actions like actions of weak Hopf algebras, Hopfish algebras or bialgebroids to find possible counterexamples.

备注：1) 2024–2026 年专门搜了两次（tinyfish 论文库 2024+、网页 2024 年以后），都是 0 条；arXiv 上按日期排也没有 2015 年以后直接针对这个问题的预印本。所以「仍未解决」的最新书面依据是 2023 年那篇，之后是检索不到声称，不是有人明说仍开放。2) 原文说问题由 Montgomery 1992 年提出，文献通行的归属是 Cohen–Fishman 1986（Lomp 综述第 3 版的脚注专门更正过这一点）；问的是同一件事。4) 成书后还有一些针对具体 Hopf 代数作用的素性、半素性判别（如 tinyfish 命中的 Gaddis 2021 年量子线性空间 smash 积），那些 Hopf 代数不是半单的，与原问题不是一回事，没有计入。这一条里「不是半单」是我按题名的推断，没有读原文核对。

---

本记录由 AI 起草，未经领域专家逐条核对，结论以所引的原始文献为准。

记录文件：[`data/status/math/038.json`](../data/status/math/038.json)。发现错误或有新进展，请提 issue 或直接改记录文件发 PR，见 [CONTRIBUTING.md](../CONTRIBUTING.md)。
