# 3 维流形上 tight 切触结构的分类

Classification of Tight Contact Structures on 3-Manifolds

《10000 个科学难题·数学卷》第 91 篇。原文不在本仓库，下面是核查记录。

> **现状**：部分解决（核查日期 2026-12-25，把握 medium）

切触结构是在三维流形每一点选一张平面、并让这些平面处处扭转的几何结构，分两类：含「过度扭转圆盘」的很灵活，早已分类；不含的（tight，紧的）刚硬，分类困难。原文的主题是把所有三维流形上的紧切触结构分清楚，这是一个仍在推进的研究方向，一般情形远没有完成。原文另外问了一个具体问题：同一个过度扭转切触结构里，任意两个过度扭转圆盘能不能在保持切触结构的变形下互相搬动？答案是不一定：Vogel 2018 年发表的论文在三维球面上证明了有两个这样的圆盘搬不过去。整篇因此记「部分解决」。

| 子问题 | 状态 | 进展 |
|---|---|---|
| 一般三维流形上紧切触结构的同痕分类 | 开放方向（无明确判据） | 成书后新完成的类别：小 Seifert 纤维 L-空间（Matkovič，2018 年发表）；第一个大体上由双曲流形组成的无穷族，即八字结的手术（Conway–Min，2020 年发表）；一些有四个例外纤维的 Seifert 流形（Shah）；2026 年 10 月的预印本声称对环面结的所有手术给出完整分类。小 Seifert 纤维空间的全部分类，Etnyre 2025 年的综述仍写成计划要完成的工作。 |
| 过度扭转切触结构的切触自同胚群 | 开放方向（无明确判据） | 三维球面上的连通分支群已算出（Vogel 2018：Hopf 不变量为 −1 的那一个是 Z₂⊕Z₂，其余是 Z₂；结果原先归于 Chekanov，此前没有发表证明）。Fernández 2024 年的预印本对「强过度扭转」这一子类给出完整的同伦原理；一般情形他仍称公开。 |
| 过度扭转圆盘的唯一性 | 已解决 | 否定解决。Vogel（2016 年 12 月预印本，2018 年发表于 Geom. Funct. Anal.）证明：三维球面上 Hopf 不变量为 −1 的过度扭转切触结构 ξ₋₁ 中，有两个过度扭转圆盘，它们的边界不能勒让德同痕，所以圆盘也不切触同痕。做法是考察补空间为紧的（non-loose）勒让德平凡纽结：先证明这样的纽结与它反向后的纽结不同痕，再作稳定化得到两个过度扭转圆盘的边界。这恰好回答了原文文献 [2]（Etnyre–Ng 问题表）的第 32 题。反过来，Fernández 2024 年的预印本证明，在「强过度扭转」的流形里任意两个过度扭转圆盘都切触同痕。 |

**目前进展到哪一步**：具体问题（圆盘唯一性）已有否定答案，后续研究在找哪些流形上唯一性仍成立。紧切触结构的分类：成书时已完成三维球面、透镜空间、环面丛、圆周丛和部分 Seifert 流形；成书后推进到小 Seifert 纤维 L-空间和第一批双曲流形族，环面结手术的完整分类 2026 年 10 月才以预印本形式出现。一般双曲流形的分类、乃至哪些双曲流形上存在紧切触结构，仍未弄清。切触自同胚群：三维球面的连通分支群已知，强过度扭转子类有预印本，一般情形开放。

**来源**

- [Etnyre, Ng: Problems in low dimensional contact topology（原文文献 [2]，作者主页稿，2002 年）](https://etnyre.math.gatech.edu/preprints/papers/problems.pdf)（2002）：成书前的基线：原文的唯一性问题在它自己引的问题表里是公开问题。
  > Question 32. Does there exist an overtwisted contact structure with two over- twisted disks which are not contact isotopic?
- [Vogel: Non-loose unknots, overtwisted discs, and the contact mapping class group of S^3 (arXiv:1612.06557；GAFA 28, 2018)](https://arxiv.org/pdf/1612.06557)（2018）：一手证明：过度扭转圆盘不唯一。
  > First, we prove that there is a pair of boundaries of overtwisted discs in (S 3 , ξ−1 ) which are not Legendrian isotopic to each other.
- [Vogel（同上，定理 3.18 后）](https://arxiv.org/pdf/1612.06557)（2018）：作者对定理 3.18 的改述：切触同痕不能把任意过度扭转圆盘的边界搬到另一个。
  > does not act transitively on the set of boundaries of overtwisted discs
- [Vogel（同上，定理 3.18 前）](https://arxiv.org/pdf/1612.06557)（2018）：成书前只有口头归属，没有发表的陈述或证明。
  > In the refereeing process it was pointed out to the author that the claim of the following theorem goes back to Y. Chekanov. Unfortunately, there seems to be no printed reference.
- [Etnyre: Submanifolds in contact geometry（5.3 节）](https://arxiv.org/pdf/2510.05804)（2025）：综述转述 Vogel：Thurston–Bennequin 不变量为 0 的勒让德平凡纽结不由经典不变量决定，过度扭转圆盘的边界正是这一类。
  > He also showed that loose Legendrian unknots in ξ1 are determined by their classical invariants if and only if their Thurston-Bennequin invariant is less than 0.
- [Etnyre: Submanifolds in contact geometry (arXiv:2510.05804；ICM 2026 综述)](https://arxiv.org/pdf/2510.05804)（2025）：领域综述把 Vogel 这篇论文的主要结果（切触映射类群、non-loose 平凡纽结的分类）当作既成定理；这句没有直接提圆盘。
  > In the groundbreaking paper [99], Vogel determined the contact mapping class group of overtwisted contact structures on S 3 , thus allowing him to classify non-loose Legendrian unknots up to isotopy.
- [Fernández: Strongly overtwisted contact 3-manifolds (arXiv:2402.08204)](https://arxiv.org/pdf/2402.08204)（2024）：作者以外的后续工作使用同一篇论文关于切触结构族的结果；这句没有直接提圆盘。
  > implies that rigidity could arise when studying families of overtwisted contact structures.
- [Fernández（同上，摘要）](https://arxiv.org/abs/2402.08204)（2024）：强过度扭转情形的圆盘嵌入空间。
  > As a consequence, the homotopy type of the space of overtwisted disk embeddings into a strongly overtwisted contact 3-manifold is determined.
- [Eliashberg, Fraser: Topologically trivial Legendrian knots (arXiv:0801.2553v2，2008–2009)](https://arxiv.org/html/0801.2553v2)（2009）：成书前后的基线：Chekanov 关于 S^3 上切触自同胚群连通分支的结果只以转告形式出现。
  > Yu Chekanov informed us that he proved that for an overtwisted contact structure
- [Conway, Min: Classification of tight contact structures on surgeries on the figure-eight knot (Geom. Topol. 2020)](https://arxiv.org/abs/1901.06066)（2019）：第一族双曲流形的分类。
  > We present the first such classification on an infinite family of (mostly) hyperbolic 3-manifolds: surgeries on the figure-eight knot.
- [Matkovič: Classification of tight contact structures on small Seifert fibered L-spaces (Algebr. Geom. Topol. 2018)](https://arxiv.org/abs/1601.05059)（2016）：小 Seifert 纤维 L-空间的分类。
  > is a complete classification invariant for tight contact structures on small Seifert fibered 3-manifolds which are L-spaces.
- [Etnyre（同上，5.4 节）](https://arxiv.org/pdf/2510.05804)（2025）：到 2025 年连小 Seifert 纤维空间的完整分类都还是计划。
  > plan to complete the classification of tight contact structures on small Seifert fibered spaces. Such a classification has been a driving goal for around 25 years
- [Shah: Classification of tight contact structures on some Seifert fibered manifolds (arXiv:2303.09490v2)](https://arxiv.org/pdf/2303.09490)（2025）：存在性在许多情形仍是公开问题。
  > Etnyre and Honda established the non-existence of tight contact structures on certain Seifert fibered manifolds [9], though their existence remains an open problem in many cases.
- [Etnyre, Min, Tosun, Varvarezos: Tight surgeries on torus knots (arXiv:2610.14218)](https://arxiv.org/abs/2610.14218)（2026）：2026 年的最新进展（预印本）。
  > We give a complete classification of tight contact structures on manifolds obtained from any surgery along any torus knot, which provides the first such classification on an infinite family of knots.

备注：整篇「部分解决」只靠第三条（圆盘唯一性）撑着：它是原文明写的问句，也是原文文献 [2] 的第 32 题，有自己的完成判据，不是背景。成书前的基线：Eliashberg–Fraser 2008/2009 年只转述 Chekanov 算出了三维球面上切触自同胚群的连通分支，没有证明，也没有提圆盘；Vogel 说圆盘不唯一这一结论也源自 Chekanov，但没有任何印刷出处，是审稿时才得知的。所以按成书后的进展记已解决；若把 Chekanov 未发表的口头结果当作成书前已有的答案，这一条现行规则下应记 unsolved，整篇就变成 unsolved，这是最容易被反对的一点。Vogel 给的是一个具体切触结构上的反例，否定了「任意过度扭转结构中任意两圆盘都同痕」；若把原文读成「对每一个给定的过度扭转结构逐一判定」，则只有三维球面（Vogel）和强过度扭转子类（Fernández，预印本）有答案。前两条记 open_direction：原文只说「还有很多问题需要解决」「需要研究」，没有给出哪天算做完；若把第一条看成对所有三维流形的分类问题，应记 unsolved，整篇仍是部分解决。Colin–Giroux–Honda 证明闭 atoroidal 三维流形上只有有限多个紧切触结构，预印本是 2003 年的，属于成书前。Etnyre 综述的期刊页（epubs.siam.org）抓取被拦，改用 arXiv 版。独立引用的情况：Etnyre 综述说 Thurston–Bennequin 不变量不小于 0 的 loose 平凡纽结不由经典不变量决定；过度扭转圆盘的边界就是这个不变量为 0 的平凡纽结，所以我认为这句包含了圆盘不唯一（核查者自己的推断，未经人核对；综述把那个切触结构记作 ξ1，Vogel 记作 ξ−1）。Fernández 和 Taylor（Algebr. Geom. Topol. 2025）引用 Vogel 时说的是切触结构族的结果，不是圆盘。若要求作者以外的原话必须直接说「圆盘不唯一」，这一条就要降档，整篇变成 unsolved。另外，圆盘唯一性不是题名（紧切触结构分类）本身，而是原文末段另提的问题；若认为它离题、不该单列，整篇只剩两条方向性子问题，变成 open_direction。

---

本记录由 AI 起草，未经领域专家逐条核对，结论以所引的原始文献为准。

记录文件：[`data/status/math/091.json`](../data/status/math/091.json)。发现错误或有新进展，请提 issue 或直接改记录文件发 PR，见 [CONTRIBUTING.md](../CONTRIBUTING.md)。
