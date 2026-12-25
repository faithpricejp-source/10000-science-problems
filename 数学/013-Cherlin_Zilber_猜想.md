# Cherlin-Zilber 猜想

Cherlin-Zilber Conjecture

《10000 个科学难题·数学卷》第 13 篇。原文不在本仓库，下面是核查记录。

> **现状**：部分解决（核查日期 2026-12-25，把握 high）

Cherlin–Zilber 猜想（又称代数性猜想）说：有限 Morley 秩的单群都是某个代数封闭域上的代数群。到 2026 年一般情形仍未解决，Katrin Tent 2026 年的综述原话是「still wide open」。成书之后闭合的重要特例是 Morley 秩 3：Olivier Frécon 2017 年在 JAMS 证明秩 3 的单群都同构于 PSL₂(K)（K 为代数封闭域），也就是不存在 Cherlin 意义下的「坏群」。因此记为部分解决：有重要特例被证明，原猜想没有闭合。

**目前进展到哪一步**：已确认的情形：Morley 秩 1（群几乎交换）和秩 2（几乎可解，Cherlin）是经典结果；秩 3 由 Frécon 2017 年解决，Tent 称之为长时间以来的第一个重大突破；「特征 2」（偶型）情形由 Altınel–Borovik–Cherlin 的专著解决（2008 年，成书之前）；带 Tits 秩至少 2 的分裂 BN-对的情形也已知成立。仍然开放：秩 4 及以上的一般情形。Tent 的综述指出，某些非分裂的 sharply 2-transitive 有限 Morley 秩群如果存在就是反例，而有限 Morley 秩下这类群是否都分裂还不知道。旁支进展：Deloro 与 Tindzogho Ntsiri 2023 年证明了李环版本（特征 0 任意秩；特征不为 2、3 时秩不超过 4），并写明群的对应情形都还开放。

**来源**

- [Tent: From the Cherlin-Zilber Conjecture via sharply 2-transitive groups to the Burnside problem (arXiv:2606.18207；SIAM 2026, doi:10.1137/25m1805266)](https://arxiv.org/pdf/2606.18207)（2026）：2026 年的综述：猜想只对 Morley 秩不超过 3 的群得到确认，一般情形仍完全开放。（缓存的 PDF 文字丢了 fi 连字，所以引文从句中截取。）
  > groups of Morley rank at most 3 and the general case is still wide open.
- [Tent: From the Cherlin-Zilber Conjecture via sharply 2-transitive groups to the Burnside problem (arXiv:2606.18207；SIAM 2026, doi:10.1137/25m1805266)](https://arxiv.org/pdf/2606.18207)（2026）：同一综述的定理 2.4：第 1、2 条（秩 1、秩 2）是经典结果，第 3 条（秩 3，Frécon）是近年的突破。
  > Parts 1 and 2 can by now be considered classical, whereas part 3. is relatively recent
- [Open Problems in Mathematical Logic（Patrick Lutz 维护）Problem #14: Cherlin-Zilber Algebraicity Conjecture（状态标签 Open，2026-12-25 读取）](https://www.openlogicproblems.com/problems/14)（2026）：领域学者维护的开放问题列表到核查日仍把它标为 Open，并列出已知的三类情形：秩不超过 3、偶型、带 Tits 秩至少 2 的分裂 BN-对。
  > It is known for infinite simple groups of Morley rank at most three, for groups of 'even type', and for simple groups of finite Morley rank with a split BN-pair of Tits rank at least 2.
- [Frécon: Simple groups of Morley rank 3 are algebraic (Journal of the American Mathematical Society)](https://doi.org/10.1090/jams/892)（2017）：成书后闭合的特例：Morley 秩 3 的单群都是 PSL₂(K)，不存在坏群。
  > There exists no bad group (in the sense of Gregory Cherlin); namely, any simple group of Morley rank 3 is isomorphic to
- [Deloro, Tindzogho Ntsiri: Simple Lie rings of Morley rank 4 (arXiv:2309.12465)](https://arxiv.org/abs/2309.12465)（2023）：2023 年：李环版本在两种情形下得证；群的对应情形仍开放。
  > We prove the Lie ring equivalent of the Cherlin-Zilber conjecture -- in characteristic 0, for any rank and -- in characteristic not 2, 3 for rank less than or equal to 4. Both are open in the group case.

备注：1) 判定口径：样例 003 把成书前已知的个例留在 unsolved。这里记 partially_solved，是因为成书之后（2017 年）闭合了一个被综述称为重大突破的特例；若只看原猜想本身，它仍然完全开放。2) 2024–2026 年没有搜到声称证明或否证整个猜想的论文或预印本；检索到的 2025–2026 年论文都还把它当作猜想引用。3) Altınel–Borovik–Cherlin 结果的年份（2008）取自英文维基 Stable group 条目；Tent 的综述把它列为定理 2.4 第 4 条。4) Tent 的综述写作日期标为 2025-10-13，arXiv 贴出是 2026 年 6 月。5) Frécon 论文的年份按 OpenAlex 记录写 2017，Lutz 列表把它记作 2018；该条证据引的是 OpenAlex 收录的摘要，不是期刊页面全文。

---

本记录由 AI 起草，未经领域专家逐条核对，结论以所引的原始文献为准。

记录文件：[`data/status/math/013.json`](../data/status/math/013.json)。发现错误或有新进展，请提 issue 或直接改记录文件发 PR，见 [CONTRIBUTING.md](../CONTRIBUTING.md)。
