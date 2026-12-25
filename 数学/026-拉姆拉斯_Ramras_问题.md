# 拉姆拉斯 (Ramras) 问题

Ramras' Question

《10000 个科学难题·数学卷》第 26 篇。原文不在本仓库，下面是核查记录。

> **现状**：未解决（核查日期 2026-12-25，把握 high）

原文的三个问题都还开着。Ramras 1974 年的原问题（诺特、整体维数有限的 scalar 局部环是否必为整环）在 2026 年 12 月发表的论文里仍被写作「未解决」；连通分次版本（Artin–Schelter 正则代数是否都是整环）被同一篇论文称为「完全开放」；AS 正则代数是否都强诺特、Auslander 正则、Cohen–Macaulay，在 2023 年的综述里仍只是「所有已知例子都成立」的猜想。

| 子问题 | 状态 | 进展 |
|---|---|---|
| Ramras 问题（局部情形） | 未解决 | 成书时已知的肯定情形（整体维数不超过 3、PI 环、FBN 环等）之外没有查到新的一般结果。Reyes–Rogalski 2026 年的论文开篇就把它列为仍未解决的问题。 |
| 连通分次情形（整体维数大于 4） | 未解决 | 已证明的仍只到整体维数不超过 4 的诺特情形。Reyes–Rogalski（2026）对 Koszul 代数给出了一个等价判据：连通分次 Koszul 代数是整环，当且仅当它的 Koszul 对偶满足所谓「Koszul 合冲条件」，于是 Koszul AS 正则代数的情形归结为证明连通分次 Koszul Frobenius 代数满足这个条件，但这一步没有做出来。两位作者自己的判断是猜想「仍完全开放」。 |
| AS 正则代数的强诺特、Auslander 正则、Cohen–Macaulay 性质 | 未解决 | Rogalski 2023 年的综述把「是否诺特」「是否整环」「是否 Auslander 正则、GK-Cohen–Macaulay」「诺特时是否强诺特」都列为问题：每一条在所有检验过的已知例子上都成立，因而被猜想为普遍成立，但没有一般证明。新增的证据是分类结果，例如整体维数 4 的双分次正则代数已全部验证具有这三条性质。 |

**目前进展到哪一步**：三个问题都没有闭合。局部情形没有查到成书之后的新结果。分次情形的进展是证据和归约，而不是证明：（1）Reyes–Rogalski（2026）把「Koszul AS 正则代数是整环」归结为 Koszul 对偶上的一个合冲条件，并指出 2005 年文献里一个声称「Koszul AS 正则代数都是素环」的证明看来有误；（2）分类结果提供了更多例证，例如整体维数 4 的双分次正则代数已全部验证是强诺特、Auslander 正则、GK-Cohen–Macaulay 的，2023 年的综述据此仍把这些性质当作猜想。已证明的范围仍是：整体维数不超过 4 的诺特正则代数是整环。

**来源**

- [Reyes, Rogalski: The domain and prime properties for Koszul rings and algebras (Proc. Edinburgh Math. Soc., First View, 2026-12-21)](https://dx.doi.org/10.1017/S0013091526101758)（2026）：Ramras 的局部问题在 2026 年 12 月仍未解决。
  > For instance, it is still an open question whether every noetherian local ring of finite global dimension is a domain.
- [Reyes, Rogalski: The domain and prime properties for Koszul rings and algebras (Proc. Edinburgh Math. Soc., First View, 2026-12-21)](https://dx.doi.org/10.1017/S0013091526101758)（2026）：分次情形（AS 正则代数是否都是整环）在 2026 年仍开放。
  > We believe that the conjecture that AS regular algebras are domains is still completely open.
- [Reyes, Rogalski: The domain and prime properties for Koszul rings and algebras (Proc. Edinburgh Math. Soc., First View, 2026-12-21)](https://dx.doi.org/10.1017/S0013091526101758)（2026）：2026 年的进展是把 Koszul 情形归结为 Koszul 对偶上的合冲条件，这个条件本身尚未证明。
  > Thus, in order to prove that Koszul AS regular algebras are domains, it would suffice by our results to prove that connected graded Koszul Frobenius algebras satisfy the Koszul syzygy condition. While this is still a challenging problem, we hope that it might be achievable through careful study.
- [Reyes, Rogalski: The domain and prime properties for Koszul rings and algebras (Proc. Edinburgh Math. Soc., First View, 2026-12-21)](https://dx.doi.org/10.1017/S0013091526101758)（2026）：2005 年 Guo 声称 Koszul AS 正则代数都是素环的证明被认为有误，不能算作已有结果。
  > as a consequence that all Koszul Artin–Schelter regular algebras are prime [Reference Guo15, Theorem 4.2]. The proof of [Reference Guo15, Theorem 4.1] does not appear to be correct
- [Rogalski: Artin-Schelter Regular Algebras (survey, arXiv:2307.03174v2)](https://arxiv.org/pdf/2307.03174)（2023）：综述的 Question 3.3 把 AS 正则代数是否诺特、是否整环、是否 Auslander 正则与 GK-Cohen–Macaulay 等列为问题，答案只是猜想为肯定。
  > The answer to each one of these questions is yes for every known example of regular algebra for which the property has been checked, and so the the answer is conjectured to be yes in every case.
- [Rogalski: Artin-Schelter Regular Algebras (survey, arXiv:2307.03174v2)](https://arxiv.org/pdf/2307.03174)（2023）：已证明的范围：整体维数不超过 4 的诺特正则代数是整环（即原文所说的已知情形）。
  > In [3, Section 3], Artin, Tate and Van den Bergh proved that a regular algebra of dimension at most 4 which is noetherian is a domain.
- [Rogalski: Artin-Schelter Regular Algebras (survey, arXiv:2307.03174v2)](https://arxiv.org/pdf/2307.03174)（2023）：强诺特、Auslander 正则、GK-Cohen–Macaulay 三条性质在整体维数 4 的双分次正则代数上已验证，被当作猜想成立的证据而非证明。
  > Using the various classification results, all bigraded regular algebras of dimension 4 are known to be strongly noetherian, Auslander regular, and GK-Cohen Macaulay, for example, giving further evidence that these properties might hold for all regular algebras.
- [Rogalski: Artin-Schelter Regular Algebras (survey, arXiv:2307.03174v2)](https://arxiv.org/pdf/2307.03174)（2023）：「诺特的 AS 正则代数是否强诺特」在综述里仍是问题。
  > Question 5.1. Let A be an AS regular algebra, generated in degree 1 with dimk A1 = m. (1) Assuming A is noetherian, is A strongly noetherian?

备注：2024–2026 年专门搜过，没有找到声称解决任一问题的论文或预印本；最新的直接表述来自 2026 年 12 月 21 日在线发表的 Reyes–Rogalski 论文。原文的 Seree（应为 Serre）、Ext_R（应为 Ext_A）也是原书印刷如此。

---

本记录由 AI 起草，未经领域专家逐条核对，结论以所引的原始文献为准。

记录文件：[`data/status/math/026.json`](../data/status/math/026.json)。发现错误或有新进展，请提 issue 或直接改记录文件发 PR，见 [CONTRIBUTING.md](../CONTRIBUTING.md)。
