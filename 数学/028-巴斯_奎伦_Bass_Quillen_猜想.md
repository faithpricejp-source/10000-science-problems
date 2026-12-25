# 巴斯-奎伦 (Bass-Quillen) 猜想

Bass-Quillen Conjecture

《10000 个科学难题·数学卷》第 28 篇。原文不在本仓库，下面是核查记录。

> **现状**：未解决（核查日期 2026-12-25，把握 high）

巴斯–奎伦猜想（诺特正则环 R 上，R[x1,…,xn] 的有限生成投射模都由 R-模扩张得到）一般情形仍未解决。2025 年发表的论文明确写着：非分歧情形（更一般地，R 在 Dedekind 环上正则）早已由 Quillen、Lindel、Popescu 证明，但一般情形仍然开放。成书以后的进展集中在把猜想推广到约化群挠子的版本，没有触及剩下的分歧情形。

**目前进展到哪一步**：猜想本身的已知范围没有实质变化：含域的正则环、非分歧的正则局部环（或在 Dedekind 环上正则的环）成立，这些是 1981 年 Lindel 和 1989 年 Popescu 的结果，早于成书；此外的一般情形仍然开放。成书后的进展在推广形式上：把投射模（GL_n 挠子）换成全迷向约化群 G 的挠子。这个推广在等特征情形已经解决；在离散赋值环上 ind-光滑的环上、G 定义在底环上的情形由 Guo–Liu 证明（2025）；Liu 2026 年的预印本宣称对一切在 Dedekind 环上平坦且几何正则的诺特环成立；Stavrova 2025 年的预印本证明了维数不超过 2 的正则环上导群分裂的约化群情形。这些结果都限于非分歧或低维的范围，取 G=GL_n 时回到的是已知情形。

**来源**

- [Guo, Liu: The Bass–Quillen conjecture for torsors over valuation rings (arXiv:2503.10163v2; IMRN 2025)](https://arxiv.org/pdf/2503.10163)（2025）：2025 年的现状：非分歧情形（或在 Dedekind 环上正则）已证，一般情形仍开放。
  > Building on foundational earlier work, the conjecture was resolved affirmatively in the unramified case or, more generally, when A is regular over a Dedekind ring; see [Qui76], [Lin81], and [Pop89]. Nonetheless, the conjecture remains open in the general case.
- [Guo, Liu: The Bass–Quillen conjecture for torsors over valuation rings (arXiv:2503.10163v2; IMRN 2025)](https://arxiv.org/pdf/2503.10163)（2025）：挠子版本的猜想（Conjecture 1.5，取 GL_n 即原猜想）：等特征情形已解决，混合特征情形仍开放。
  > Consequently, the equi-characteristic case of Conjecture 1.5 has been fully settled. However, to the best of our knowledge, the mixed characteristic case remains open.
- [Stavrova: On the generalized Bass–Quillen conjecture in dimension 2 (arXiv:2512.18868v1)](https://arxiv.org/pdf/2512.18868)（2025）：推广形式已知的范围：等特征的正则环；离散赋值环上 ind-光滑的环（群定义在离散赋值环上）。
  > This generalized version of the Bass–Quillen conjecture is known for equicharacteristic (i.e. containing a field) regular rings A of arbitrary dimension and every strictly isotropic reductive group G defined over A [St22, Corollary 5.5] (see also [C3] for a different proof). Also, it is known for all rings A which are ind-smooth over a discrete valuation ring D and for all strictly isotropic reductive groups G defined over D [GuLi, Theorem 1.8].
- [Stavrova: On the generalized Bass–Quillen conjecture in dimension 2 (arXiv:2512.18868v1)](https://arxiv.org/pdf/2512.18868)（2025）：2025 年 12 月的预印本：维数不超过 2 的正则环上，导群分裂的约化群的 Zariski 局部平凡主丛都由底环扩张得到；投射模的维数 2 情形是 Murthy 的旧结果。
  > Let A be a regular ring of dimension ≤ 2. Let G be a reductive group over A such that its derived group is a split, i.e. a Chevalley–Demazure, semisimple group. We prove that every Zariski-locally trivial principal G-bundle over A[x1 , . . . , xn ] is extended from A, for any n ≥ 1. This result generalizes to split reductive groups the dimension 2 case of the Bass–Quillen conjecture on finitely generated projective modules, settled in positive by M. P. Murthy.
- [Liu: The unramified Grothendieck–Serre conjecture (arXiv:2609.20015v2)](https://arxiv.org/pdf/2609.20015)（2026）：2026 年预印本宣称的结果：在 Dedekind 环上平坦且几何正则的诺特环上，挠子版本的巴斯–奎伦猜想成立（仍是非分歧范围）。
  > Theorem 1.16. For a Noetherian ring A that is flat and geometrically regular over a Dedekind ring O, and a reductive A-group scheme G with Gad totally isotropic, every generically trivial G-torsor on AnA , n ě 1, descends to a G-torsor on A.
- [Wikipedia: Bass–Quillen conjecture](https://en.wikipedia.org/wiki/Bass%E2%80%93Quillen_conjecture)（2026）：Lindel 1981 年对域上光滑代数的证明早于成书，不算成书后的进展。
  > More generally, the conjecture was shown by Lindel (1981) in the case that A is a smooth algebra over a field k. Further known cases are reviewed in Lam (2006).

备注：2024–2026 年专门搜过，没有发现声称完整证明原猜想的论文或预印本；查到的新结果都是约化群挠子的推广形式，且限于非分歧或维数不超过 2 的范围。Liu 2026 年的预印本和 Stavrova 2025 年的预印本尚未见正式发表，这里只作为进展线索写进 frontier。原文没有提 Lindel（1981）和 Popescu（1989）的结果，它们早于成书。推断（来源没有直接这样说）：正则局部环要么含域、要么是混合特征非分歧、要么是混合特征分歧，前两类已被上述结果覆盖，所以「一般情形」里剩下未决的应是混合特征分歧的正则局部环，原文列出的低维结果（维数不超过 2；维数 3 且特征不是 2、3）是这一类里已知的部分。arXiv 上另有一篇 2022 年的预印本（Banerjee, arXiv:2210.17337）摘要称在特征 p 的设定下得到「维数 3、2 可逆时猜想成立」，只读了摘要、没有核对它与原文所述 Rao 的结果（特征不是 2、3）是什么关系，没有写进 frontier。

---

本记录由 AI 起草，未经领域专家逐条核对，结论以所引的原始文献为准。

记录文件：[`data/status/math/028.json`](../data/status/math/028.json)。发现错误或有新进展，请提 issue 或直接改记录文件发 PR，见 [CONTRIBUTING.md](../CONTRIBUTING.md)。
