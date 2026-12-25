# 阿廷 (Artin) 群的 Gröbner-Shirshov 基

Gröbner-Shirshov Bases for The Artin Groups

《10000 个科学难题·数学卷》第 18 篇。原文不在本仓库，下面是核查记录。

> **现状**：未解决（核查日期 2026-12-25，把握 low）

原文列了七个「给出某类群或幺半群的 Gröbner–Shirshov 基（下称 GS 基）」的任务，没有查到哪一个已经按原文的要求完成。问题 (1) 一般 Coxeter 群：Bokut–Shiao 提出的猜想被Chen–Liu（陈裕群与 Cihua Liu）2009 年的预印本用反例否定，此后只是逐个算出了有限不可约型（最后一块 E8 见 2020 年贴出、2026 年修订的预印本），一般情形没有结果。问题 (2)–(5) Artin 群：撰稿人自己 2014 年的综述写明，除了 A 型（普通辫子群）以外 Artin–Tits 群的 GS 基都不知道；之后只查到换了生成元的 B 型结果和一份 2021 年的框架性预印本。问题 (6)、(7)（奇异、虚、welded、逆辫子结构和复反射群的辫子群）没有查到任何给出这些基的论文。没有 2019 年以后明说「仍未解决」的来源，检索又受限流影响，所以把握记为低。

| 子问题 | 状态 | 进展 |
|---|---|---|
| (1) 一般 Coxeter 群的 GS 基 | 未解决 | Bokut–Shiao 的猜想（对任意 Coxeter 群给出了一个候选的基）被 Chen–Liu（陈裕群与 Cihua Liu）2009 年 10 月的预印本用反例否定，他们只对不出现某些包含合成的一类 Coxeter 群给出了基；Özel 等 2010 年的预印本也报告了反例并算了仿射 Weyl 群 Ã_n。有限不可约型现在都有了：A、B、D（Bokut–Shiao 2001）、E6/E7（Lee 2008）、H 型（Lee–Lee 2018–2019）、G2/F4/E8（Pang–Wang 预印本）。猜想被否定不等于给出了一般情形的基，一般 Coxeter 群的显式 GS 基没有查到。 |
| (2) 有限型 Artin 群在 Artin–Burau 生成元下的 GS 基 | 未解决 | 没有查到任何一个型号的结果。Bokut–Chen 2014 年综述：Artin–Tits 群除 A 型（辫子群）外 GS 基未知。 |
| (3) 有限型 Artin 群在 Artin–Garside 生成元下的 GS 基 | 未解决 | A 型是成书前 Bokut 的结果。成书后相邻的结果用的是另一组生成元：Chen–Zhong（陈裕群与 Chanyan Zhong，Algebra Colloquium 2013）在 Adjan–Thurston 生成元下处理了 A 型和 B 型辫子群；Lopatkin 2021 年的预印本指出 Coxeter 群有限时，Artin 幺半群的 Garside 贪心正规形式就是相应的 GS 正规形式（生成元取自 Coxeter 群的元素，针对幺半群）。按原文指定的 Artin–Garside 生成元对各有限型群写出基，没有查到。 |
| (4) 有限型 Artin 群在 Birman–Ko–Lee 生成元下的 GS 基 | 未解决 | A 型是成书前 Bokut 的结果；其他型号没有查到。 |
| (5) 推广到任意 Artin 群 | 未解决 | 有限型尚且只有 A 型，任意 Artin 群没有查到结果。 |
| (6) 奇异辫子幺半群 SB_n 的 GS 基 | 未能判定（证据不足） | 没有查到给出这两组基的论文，也没有查到谈这个问题现状的来源。 |
| (7) VB_n、WB_n、IB_n 和 B(W) 在标准生成元下的 GS 基 | 未解决 | 四类都没有查到按原文要求给出的基。名字相近但不是这些对象的有三篇 2020 年的论文：Cevik–Albargi（Filomat）题目写「复反射群 G12 的辫子群」，但所用表示含 s²=t²=u²=1，实际是有限反射群 G12 本身；Cevik 等（AIMS Mathematics）算的是对称逆幺半群 I_n，不是逆辫子幺半群 IB_n；Karpuz–Özalan（Quaestiones Mathematicae）做的是纯虚辫子群，全文没读到。B(W) 包含全部有限型 Artin 群，而 2014 年综述说 A 型以外未知。 |

**目前进展到哪一步**：已确认的：有限不可约 Coxeter 群的 GS 基逐型算完（Pang–Wang 的预印本自述补上了最后的 E8）；Bokut–Shiao 关于一般 Coxeter 群的猜想有反例（陈–刘 2009、Özel 等 2010，均为预印本）；辫子群（A 型）在 Artin–Burau、Artin–Garside、Birman–Ko–Lee、Adjan–Thurston 四组生成元下的基都有，B 型辫子群在 Adjan–Thurston 生成元下也有。没有查到的：一般（无限）Coxeter 群的基；A 型以外的 Artin 群在原文指定的三组生成元下的基；任意 Artin 群；奇异、虚、welded、逆辫子结构；复反射群的辫子群。撰稿人 Bokut、陈裕群 2014 年的综述明说 Artin–Tits 群除辫子群外 GS 基未知，之后没有查到改变这一点的论文。

**来源**

- [Bokut, Chen: Gröbner–Shirshov bases and their calculation (arXiv:1303.5366；Bulletin of Mathematical Sciences 2014)](https://arxiv.org/pdf/1303.5366)（2014）：撰稿人自己 2014 年的综述：Artin–Tits 群除 A 型（辫子群）外 GS 基未知，对应问题 (2)–(5)。
  > Normal forms are known in the spherical case, see E. Brieskorn, K. Saito [64]. GS bases are not known except for braid groups (the Artin–Tits groups of type An ).
- [Bokut, Chen: Gröbner–Shirshov bases and their calculation (arXiv:1303.5366；Bulletin of Mathematical Sciences 2014)](https://arxiv.org/pdf/1303.5366)（2014）：同一综述：普通辫子群（A 型）在四组生成元下的 GS 基都已找到。
  > GS bases for Brn in the Artin–Burau, Artin–Garside, Birman–Ko–Lee, and Adjan–Thurston generators were found in [23, 24, 25, 89] respectively.
- [Chen, Liu: Gröbner-Shirshov bases for Coxeter groups I (arXiv:0910.0096，预印本)](https://arxiv.org/abs/0910.0096)（2009）：问题 (1) 提到的 Bokut–Shiao 猜想被反例否定；该文只对一类 Coxeter 群给出了基。
  > In this paper, we give an example to show that the conjecture is not true in general.
- [Özel, Kılıçman, Yılmaz: Note on the Calculation of Groebner-Shirshov Bases for Affine Weyl Groups (arXiv:1002.4678，预印本)](https://arxiv.org/abs/1002.4678)（2010）：第二份报告 Bokut–Shiao 假设有反例的预印本，同时算了仿射 Weyl 群 Ã_n 的基。
  > We will give a counter example to a hypothesis which is introduced by Bokut & Shiao
- [Pang, Wang: Gröbner-Shirshov bases for the Coxeter groups of the types G2, F4, E6, E7 and E8 (arXiv:2002.07369，v2 2026-03-15，预印本)](https://arxiv.org/pdf/2002.07369)（2026）：2026 年修订的预印本复述：Bokut 对任意 Coxeter 群提出的一般假设已有反例。
  > In 2009, Yuqun Chen and Cihua Liu [11] gave an counter-example for the general hypothesis by Bokut in [8].
- [Pang, Wang: Gröbner-Shirshov bases for the Coxeter groups of the types G2, F4, E6, E7 and E8 (arXiv:2002.07369，v2 2026-03-15，预印本)](https://arxiv.org/pdf/2002.07369)（2026）：作者自述：有限不可约 Coxeter 群的 GS 基到此全部算出。说的是有限型，不是原文问的一般 Coxeter 群。
  > up to now, Gröbner-Shirshov bases of all irreducible finite Coxeter group are solved.
- [Chen, Zhong: Gröbner-Shirshov bases for braid groups in Adyan-Thurston generators (arXiv:0909.3639；Algebra Colloquium 20(2), 2013)](https://arxiv.org/abs/0909.3639)（2013）：成书后相邻的结果：A 型和 B 型辫子群在 Adjan–Thurston 生成元下的基。生成元不是原文问题 (2)–(4) 指定的三组。
  > In this paper, we give a Gröbner-Shirshov basis of the braid group $B_{n+1}$ in Adyan-Thurston generators. We also deal with the braid group of type $\bf{B}_{n}$.
- [Lopatkin: Garside Theory: a Composition–Diamond Lemma Point of View (arXiv:2109.07595，预印本)](https://arxiv.org/pdf/2109.07595)（2021）：2021 年预印本：Coxeter 群有限时，Artin 幺半群的贪心正规形式与 GS 正规形式一致。是框架性结论，针对幺半群，没有按原文指定的生成元写出各型群的基。
  > by Corollary 3.13, the corresponding Υ-normal form of an Artin monoid is exactly the corresponding Gröbner–Shirshov normal form.
- [Cevik, Albargi: A Solution of the Word Problem for Braid Groups via the Complex Reflection Group G12 (Filomat 34:2, 2020)](https://www.pmf.ni.ac.rs/filomat-content/2020/34-2/34-2-18-10134.pdf)（2020）：排除一个名字相近的结果：这篇论文所用的表示含 s²=t²=u²=1，算的是有限复反射群 G12 本身的基，不是问题 (7) 问的辫子群 B(W)。
  > Since we have the relations s2 = u2 = t2 = 1 for the generators s, u, t, it can be easily seen that the monoid presentation is the same with the group presentation of G12 given in (1).
- [Cevik, Karpuz, Alsulami, Çetinalp: A Gröbner-Shirshov basis over a special type of braid monoids (AIMS Mathematics, 2020)](https://doi.org/10.3934/math.2020278)（2020）：排除另一个名字相近的结果：对象是对称逆幺半群 I_n，不是问题 (7) 的逆辫子幺半群 IB_n。引的是 OpenAlex 收录的摘要。
  > present a Gröbner-Shirshov basis for a special type of braid monoids, namely the symmetric inverse monoid In

备注：1) 把握记低的原因：2019 年以后的来源没有一条明说这些问题「仍未解决」；问题 (2)–(5) 的判断靠的是 2014 年综述的一句话加上之后检索无命中，问题 (6) 完全没有来源所以记未能判定；针对 (6)、(7) 的 OpenAlex 检索多次被限流，检索面不完整。2) 判定口径：问题 (1) 写的是「给出基」，Bokut–Shiao 猜想是当时的候选答案。猜想被否定没有给出基，所以 (1) 仍记未解决，没有把「猜想被否定」单列成一个已解决的子问题；如果主会话认为该猜想应单列，它的状态是「有否证声称」（两份预印本，没有查到正式发表）。3) 陈–刘和 Özel 等两份预印本是否正式发表没有查到；Bokut–Chen 2014 年综述谈 Coxeter 群时没有引陈–刘一文。4) 2014 年综述说 Artin–Tits 群 A 型以外未知，而陈–钟 2013 年的论文摘要说也处理了 B 型辫子群，两者字面上不一致；推断（非来源原话）：综述那句话可能指原文指定的几组生成元，或是沿用了旧稿。5) 推断（非来源原话）：任意 Artin 群的字问题本身是公认的开放问题，一个可计算的 GS 基会给出字问题的解法，所以问题 (5) 不太可能已被悄悄解决；这一点没有另找来源核实。6) 2020 年的专著 Bokut–Chen–Kalorkoti–Kolesnikov–Lopatkin《Gröbner–Shirshov Bases》（World Scientific）可能有更新的表述，出版社页面被拦（Cloudflare），没读到。7) Karpuz–Özalan（Word problem for special braid groups，Quaestiones Mathematicae，Crossref 记 2019 年）只见到搜索摘要里说做的是纯虚辫子群 PV_n 的基；Crossref 题录没有摘要，机构库页和期刊页都被拦，全文没读到，没有列为证据。如果它给出的其实是 VB_n 在标准生成元下的基，问题 (7) 就有一个点名对象有了结果，本条应重看；这一点我没能排除。9) Pang–Wang 一条的年份 2026 取自缓存 PDF 页眉的 v2 日期（2026-03-15）；初版贴出于 2020 年 2 月，引文是否见于初版没有核对。

---

本记录由 AI 起草，未经领域专家逐条核对，结论以所引的原始文献为准。

记录文件：[`data/status/math/018.json`](../data/status/math/018.json)。发现错误或有新进展，请提 issue 或直接改记录文件发 PR，见 [CONTRIBUTING.md](../CONTRIBUTING.md)。
