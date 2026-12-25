# 萨克斯 (Sacks) 关于波斯特 (Post) 问题的度不变解问题和马丁 (Martin) 猜想

Sacks' Problem on Degree Invariant Solution of Post Problem and Martin's Conjecture

《10000 个科学难题·数学卷》第 9 篇。原文不在本仓库，下面是核查记录。

> **现状**：部分解决（核查日期 2026-12-25，把握 high）

两个问题都没有闭合，但马丁猜想有了书成之后的重要特例。Sacks 问题（波斯特问题有没有度不变的递归可枚举解）仍未解决，2025 年发表的综述还写着「这个问题尚未解决」。马丁猜想方面，Lutz–Siskind 在 Journal of the AMS（2024 年在线、2025 年刊出）对所有保序函数证明了猜想的第一部分；但 2026 年 12 月的预印本写明，第一部分即使对 Borel 函数也仍然开放，猜想整体未决。

| 子问题 | 状态 | 进展 |
|---|---|---|
| Sacks 问题（波斯特问题的度不变解） | 未解决 | 书中已列的部分结果是 Lachlan 1975（要求归约一致时无解）和 Downey–Shore 1997（不存在度不变的半跃迁算子）。Walsh 2025 年发表在 Bulletin of Symbolic Logic 的综述把它列为 Question 6.3，并写明「这个问题尚未解决」。2025–2026 专项检索没有找到声称解决它的论文或预印本，也没有找到书成之后针对它本身的新部分结果。 |
| 马丁猜想 | 部分解决 | 书成时只有加上一致性条件的情形被解决。此后：Lutz–Siskind 对所有保序函数证明了第一部分（对应原文的（1）），并证明它对更大的一类「保测度」函数也成立；Lutz 2024 年对超算术度上的 regressive 函数证明了猜想的一个版本；Kihara–Montalbán 2018 年把一致情形细化到多一度与 Wadge 度的对应。第二部分方面，来源提到的仍是 Slaman–Steel 对保序 Borel 函数的旧结果。Liu 2026 年 12 月的预印本写明：第一部分即使对 Borel 函数也仍然开放。 |

**目前进展到哪一步**：马丁猜想：书成之后最重要的结果是 Lutz–Siskind（J. Amer. Math. Soc. 38 (2025)），对所有保序函数证明了猜想第一部分，方法是引入「保测度函数」这一更大的类并证明第一部分对它成立，同时把第一部分等价地转述为图灵度上超滤的 Rudin–Keisler 序的结构问题。其余进展是特例和变体：超算术度上的 regressive 函数（Lutz 2024）、多一度上的一致情形（Kihara–Montalbán 2018）。2026 年 12 月有两份预印本：Steifer 证明图灵等价不是万有的可数 Borel 等价关系；Liu 证明第一部分的「勒贝格几乎处处」版本对 Borel 函数成立。但对一般的度不变函数，第一部分连 Borel 情形都没有证出，第二部分也没有闭合。Sacks 问题没有新的部分结果，仍然开放。

**来源**

- [Lutz, Siskind: Part 1 of Martin's Conjecture for order-preserving and measure-preserving functions (Journal of the American Mathematical Society, 2024 在线；38 卷 2025 年刊出)](https://doi.org/10.1090/jams/1046)（2024）：书成之后的重要特例：马丁猜想第一部分对所有保序函数成立。第二部分已有的是 Slaman–Steel 对保序 Borel 函数的结果。
  > Slaman and Steel proved the second part of the conjecture for Borel functions which are order-preserving (i.e. which preserve Turing reducibility). We prove the first part of the conjecture for all order-preserving functions.
- [Liu: Lebesgue Measure Version of Martin Conjecture (arXiv:2612.38576, 2026-12-23，预印本)](https://arxiv.org/pdf/2612.38576)（2026）：到 2026 年 12 月，马丁猜想第一部分即使对 Borel 函数也仍然开放，即猜想整体未决。
  > More recently, Patrick Lutz and Benjamin Siskind [4] proved Part I for order-preserving functions and, more generally, established Part I for Martin-measure preserving functions. Despite these advances, Part I of Martin’s conjecture remains open even for Borel functions.
- [Walsh: On the hierarchy of natural theories (arXiv:2106.05794v3, 2025-03；刊于 Bulletin of Symbolic Logic 2025)](https://arxiv.org/pdf/2106.05794)（2025）：Sacks 问题在 2025 年仍未解决；问题的陈述与原文一致。
  > Question 6.3 (Sacks 1966). Is there a degree-invariant solution to Post’s Prob- lem? That is, is there a degree-invariant recursively enumerable operator W such that for every real A, A <T W (A) <T A′ ? This question is still unresolved.
- [Montalbán: Martin's Conjecture: A Classification of the Naturally Occurring Turing Degrees (Notices of the AMS, 2019)](https://doi.org/10.1090/noti1940)（2019）：马丁猜想在 2019 年被称为可计算性理论的主要开放问题之一。
  > Martin’s conjecture is currently one of the main open questions in computability theory and is of great foundational importance.
- [Lutz: Martin's conjecture for regressive functions on the hyperarithmetic degrees (Journal of Mathematical Logic, 2024)](https://doi.org/10.1142/s0219061324500156)（2024）：变体结果：超算术度上的 regressive 函数满足马丁猜想的一个版本。
  > We answer a question of Slaman and Steel by showing that a version of Martin’s conjecture holds for all regressive functions on the hyperarithmetic degrees.
- [Kihara, Montalbán: The uniform Martin's conjecture for many-one degrees (Transactions of the AMS, 2018)](https://doi.org/10.1090/tran/7519)（2018）：一致情形的细化：从图灵等价到多一等价的一致度不变函数与 Wadge 度一一对应。
  > We prove that they are in one-to-one correspondence with the Wadge degrees, which can be viewed as a refinement of the uniform Martin’s conjecture for uniformly invariant functions from Turing equivalence to Turing equivalence.
- [Steifer: On the nonuniversality of Turing equivalence (arXiv:2612.13960, 2026-12-08，预印本)](https://arxiv.org/abs/2612.13960)（2026）：2026 年 12 月的相邻结果（预印本）：图灵等价不是万有的可数 Borel 等价关系。
  > Consequently, Turing equivalence is not a universal countable Borel equivalence relation.

备注：判定说明：整篇记 partially_solved 的依据是马丁猜想第一部分的保序情形（Lutz–Siskind，已在 Journal of the AMS 发表），这是书成之后针对猜想本身的重要特例；Sacks 问题本身记 unsolved。对应关系：原文的（1）、（2）即文献里的 Part 1、Part 2。Liu、Steifer、Yu（arXiv:2610.14548，用另一组假设重证保序情形的第一部分）三篇都是 2026 年 10–12 月的预印本，未经评审，只用来说明现状，没有当作已确认的结果。Marks 的综述稿 Is the Turing jump unique? 也写着 Sacks 问题 remains open to this day、马丁猜想 remains open，但稿子没有日期，没有列入证据。检索摘要里见到「Slaman–Steel 证明了不存在保序的波斯特问题解」（出自 Proc. AMS 2020 一文），原文页面被验证页拦住没读到，所以没有写进进展。本篇核查期间 arXiv API 持续返回 Rate exceeded，lit.py arxiv 没能跑出结果，2024–2026 专项靠 OpenAlex、tinyfish 和直接抓 arXiv 页面完成。

---

本记录由 AI 起草，未经领域专家逐条核对，结论以所引的原始文献为准。

记录文件：[`data/status/math/009.json`](../data/status/math/009.json)。发现错误或有新进展，请提 issue 或直接改记录文件发 PR，见 [CONTRIBUTING.md](../CONTRIBUTING.md)。
