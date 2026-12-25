# 3-Calabi-Yau 代数的分类

Classifications of 3-Calabi-Yau Algebras

《10000 个科学难题·数学卷》第 17 篇。原文不在本仓库，下面是核查记录。

> **现状**：部分解决（核查日期 2026-12-25，把握 medium）

原文的总问题是 3-Calabi-Yau（3-CY）代数的完全分类，其中点名了 Ginzburg 的猜想：同调光滑、有限表出、凝聚的 3-CY 代数都能由一个势 Φ 给出（即同构于 𝒰(A,Φ)）。这个猜想的两头后来都有了结论，但原样的表述没有闭合。一头：Van den Bergh 证明完备（complete）的 3-CY 代数都由带势的箭图给出（2010 年贴出，2015 年发表），Keller–Liu 称之为在完备情形证实了 Ginzburg 猜想。另一头：Davison 2012 年证明，维数大于 1 的紧双曲流形的基本群的群代数是 CY 代数，却不能由超势给出；后来的文献据此说 Ginzburg 关于「自然出现的」3-CY 代数的猜想被否定。但 Davison 自己写明，这些群代数是否满足猜想里的凝聚性条件没有解决，所以带全部假设的原猜想他只说「看来不成立」。完全分类仍是开放方向，已完成的是若干分次情形的分类。

| 子问题 | 状态 | 进展 |
|---|---|---|
| 3-CY 代数的完全分类（总问题） | 开放方向（无明确判据） | 没有完全分类。成书以来的里程碑：（1）完备情形归结为势：Van den Bergh（Selecta Math. 2015）证明完备的 d-CY 代数都来自超势，3 维时就是带势的箭图；（2）分次情形里有了几份完整清单：Mori–Smith 分类了 3 个生成元、3 个二次关系的 3-CY 代数对应的全部超势，Mori–Ueyama 分类了 3 维诺特三次 CY 代数对应的全部超势，Itaba–Matsuno（2021 年发表）据此称 3 维 AS-正则的 CY 代数已有完整的超势清单；（3）Davison 的例子说明，不加完备性之类的条件时，「按势分类」这条路走不通全部 3-CY 代数。 |
| Ginzburg 猜想（3-CY 代数都由势给出） | 部分解决 | 三种情形有结论：分次情形成立（Bocklandt，成书前已知）；完备情形成立（Van den Bergh，2015 年发表）；去掉凝聚性条件则不成立（Davison，Adv. Math. 2012）：维数大于 1 的紧双曲流形 M 的群代数 k[π₁(M)] 是 CY 代数，但不是超势代数。带全部假设的原猜想没有查到证明或否定：Davison 写明他的例子提示原猜想不成立，但没有证明这些群代数是凝聚的（friendly），并说这看来是关于群代数的又一个难题。Keller–Liu 的论文把现状概括为「Ginzburg 的猜想被 Davison 否定，Van den Bergh 在完备情形证实了它」。 |

**目前进展到哪一步**：Ginzburg 猜想：完备情形已证（Van den Bergh），不带凝聚性条件的一般情形已有反例（Davison 的双曲流形群代数），带「同调光滑、有限表出、凝聚」全部假设的原表述仍缺一步，即判定这些反例是否凝聚，或另找满足全部假设的反例或证明。完全分类：只在分次的小情形有完整清单（3 个生成元的二次情形、诺特的三次情形），一般的 3-CY 代数没有分类；2024–2026 年没有搜到改变这一状况的结果。

**来源**

- [Ginzburg: Calabi-Yau algebras（arXiv:math/0612139v3，2007-01-09；原文的文献 [3]）](https://arxiv.org/pdf/math/0612139)（2007）：猜想的原始表述（v3 版写成循环 1-形式 α；原文写成势 Φ）。
  > Conjecture 5.3.4. Let A be a friendly Calabi-Yau R-algebra of dimension 3. Then, there exists a smooth R-algebra F and a cyclic 1-form α ∈ (Ω1R F )cyc such that we have A ∼ = A(F, α)
- [Ginzburg: Calabi-Yau algebras（arXiv:math/0612139v3，2007-01-09；原文的文献 [3]）](https://arxiv.org/pdf/math/0612139)（2007）：friendly 的定义正是原文的三条假设：同调光滑、有限表出、凝聚。
  > friendly if it is homologically smooth, finitely presented, and coherent.
- [Davison: Superpotential algebras and manifolds（arXiv:1010.3564v4，2012-07-13；Adv. Math. 231 (2012) 879–912）](https://arxiv.org/pdf/1010.3564)（2012）：反例：紧双曲流形的群代数是 CY 代数，但不是超势代数。
  > Corollary 6.2.4. Let M be a compact hyperbolic manifold of dimension greater than 1. Then k[π1 (M )] is a Calabi-Yau algebra that is not a GDGA, and in particular not a superpotential algebra.
- [Davison: Superpotential algebras and manifolds（arXiv:1010.3564v4，2012-07-13；Adv. Math. 231 (2012) 879–912）](https://arxiv.org/pdf/1010.3564)（2012）：Davison 本人的限定：对带 friendly 假设的原猜想，他只说看来不成立；这些群代数是否 friendly 没有证明。
  > The present paper suggests that this conjecture is false, with counterexamples coming from fundamental group algebras of acyclic manifolds, but there are some technical issues that one must face here. The principal difficulty is to show that our algebras are friendly - this appears to be yet another difficult problem regarding group algebras.
- [Davison: Superpotential algebras and manifolds（arXiv:1010.3564 摘要）](https://arxiv.org/abs/1010.3564)（2012）：摘要的说法：否定的是 Ginzburg 关于这类基本群代数的猜想。
  > We establish that the fundamental group algebras of a wide class of acyclic manifolds, including all hyperbolic manifolds, do not admit such descriptions, disproving Ginzburg's conjecture regarding them.
- [Van den Bergh: Calabi-Yau algebras and superpotentials（arXiv:1008.0599 摘要；发表于 Selecta Math. (N.S.) 21 (2015) 555–603）](https://arxiv.org/abs/1008.0599)（2010）：完备情形的肯定结果。
  > We prove that complete d-Calabi-Yau algebras in the sense of Ginzburg are derived from superpotentials.
- [Keller, Liu: Relative Calabi–Yau structures and ice quivers with potential（arXiv:2307.16222）](https://arxiv.org/pdf/2307.16222)（2023）：近年文献对现状的概括：一般情形被 Davison 否定，完备情形被 Van den Bergh 证实。
  > Ginzburg conjectured in [30] that each 3-Calabi–Yau algebra ‘arising in nature’ comes from a quiver with potential but this was disproved by Davison [13], who showed that this is not the case for the group algebra of the fundamental group of a compact hyperbolic manifold of dimension greater than one. However, Van den Bergh confirmed Ginzburg’s conjecture for complete 3-Calabi–Yau algebras in [62]: he showed more generally that each complete d-Calabi–Yau dg algebra is weakly equivalent to a deformed dg preprojective algebra.
- [Keller, Liu: Relative Calabi–Yau structures and ice quivers with potential（arXiv:2307.16222）](https://arxiv.org/pdf/2307.16222)（2023）：Van den Bergh 论文的正式出版信息。
  > Calabi-Yau algebras and superpotentials, Selecta Math. (N.S.) 21 (2015), no. 2, 555–603.
- [Mori, Smith: The Classification of 3-Calabi-Yau algebras with 3 generators and 3 quadratic relations（arXiv:1502.07403 摘要）](https://arxiv.org/abs/1502.07403)（2015）：分类方向的里程碑：3 个生成元、3 个二次关系的情形有完整分类。
  > This paper classifies the ${\sf{w}}\in V^{\otimes 3}$ such that $J({\sf{w}})$ is 3-Calabi-Yau.
- [Mori, Ueyama: The classification of 3-dimensional noetherian cubic Calabi-Yau algebras（arXiv:1606.00183 摘要）](https://arxiv.org/abs/1606.00183)（2016）：分类方向的里程碑：诺特三次情形有完整分类。
  > The main result of this paper is to classify all superpotentials whose Jacobian algebras are 3-dimensional noetherian cubic Calabi-Yau algebras.
- [Itaba, Matsuno: Defining relations of 3-dimensional quadratic AS-regular algebras（arXiv:1806.04940 摘要；Math. J. Okayama Univ. 63 (2021)）](https://arxiv.org/abs/1806.04940)（2021）：后续文献的复述：3 维 AS-正则的 CY 代数已有完整超势清单（二次与三次情形）。
  > Recently, a complete list of superpotentials (defining relations) of all $3$-dimensional AS-regular algebras which are Calabi-Yau was given by Mori-Smith (the quadratic case) and Mori-Ueyama (the cubic case)

备注：1) 判定口径：Ginzburg 猜想没有记「已解决」。理由是原文的表述带「同调光滑、有限表出、凝聚」三条假设，而 Davison 论文正文明说他的反例是否满足凝聚性（friendly）没有解决；Keller–Liu 说的「被否定」针对的是 Ginzburg 引言里「自然出现的 3-CY 代数都来自势」那句非正式的话。两种说法并不矛盾，但按「解决的必须是原文问的那个问题」的要求，这里记部分解决。若有来源证明双曲流形群代数满足凝聚性（或给出别的满足全部假设的反例），应改为已解决（否定）。推断，非来源原话：证据 4 那句话在 Davison 文中字面上指的是 Ginzburg 论文里「可以找到 GDGA 描述」的一般维数猜想（Ginzburg 的猜想 3.6.6 一类），不是逐字指猜想 5.3.4；5.3.4 是它在 3 维的具体形式，同样带 friendly 假设，所以我把这句限定也用在原文的猜想上。2) 我没有查到 2012 年以后处理「这些群代数是否 friendly」的文献；这只代表我搜过的范围（两次 tinyfish、arXiv 检索），不是定论。3) 原文写的是势 Φ，Ginzburg 的 v3 版猜想 5.3.4 写的是循环 1-形式 α 并附加条件 (5.1.2)；两者的差别我没有细究，原文可能依据更早的版本。4) Keller–Liu 的论文 tinyfish 结果里显示有 DOI 10.1016/j.aim.2026.111142（Adv. Math.），我没有读到出版页，证据里按 arXiv 版引用，年份记首次贴出的 2023 年。Mori–Smith、Mori–Ueyama 两篇只引了 arXiv 摘要，正式出版信息没有核。5) 2024–2026 年没有搜到新的分类定理或对猜想的新结论；在已缓存的 openai/math 手稿目录（787 项）里按题名筛过，没有与 Calabi-Yau 代数或超势相关的手稿（命中的是 Calabi 流、log Calabi-Yau 对等无关题目）。7) OpenAlex 在这一篇仍返回 429，没有用上。

---

本记录由 AI 起草，未经领域专家逐条核对，结论以所引的原始文献为准。

记录文件：[`data/status/math/017.json`](../data/status/math/017.json)。发现错误或有新进展，请提 issue 或直接改记录文件发 PR，见 [CONTRIBUTING.md](../CONTRIBUTING.md)。
