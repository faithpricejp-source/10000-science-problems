# 一些代数的 Gröbner-Shirshov 基

Gröbner–Shirshov Bases for Some Algebras

《10000 个科学难题·数学卷》第 41 篇。原文不在本仓库，下面是核查记录。

> **现状**：部分解决（核查日期 2026-12-25，把握 medium）

原文列了四个「找出某类代数的 Gröbner–Shirshov（GS）基」的问题。问题 4（建立 Rota–Baxter 代数的 GS 基理论，并用它重新证明 dendriform 代数的泛包络 Rota–Baxter 代数的 PBW 定理）已经做成：理论由 Bokut–Chen–Deng 2010 年建立，Chen–Mo 2011 年用它证明了 dialgebra 的嵌入定理，Gubarev 2018 年做了 trialgebra 的情形。其余三个各做成一部分：问题 1 的量子群里 G₂、D_n、E₆、E₇、F₄ 型已有论文给出 GS 基，B_n、E₈ 没有查到单独的显式结果；问题 2 里三维 Sklyanin 代数 F 有了基于 Gröbner 基的初等证明，Q_{n,m} 没有查到；问题 3 里自由 dendriform dialgebra 的 GS 基已找到，trialgebra 的没有查到。

| 子问题 | 状态 | 进展 |
|---|---|---|
| 问题 1：量子群 U_q(g) 的 GS 基（g 为 B_n、D_n、G₂、F₄、E₆、E₇、E₈ 型） | 部分解决 | Obul 等人用 Ringel–Hall 代数的办法逐型做：G₂（Ren–Obul 2011）、D₄（Yunus–Obul 2011）、E₆（Obul–Yunus 2011）、F₄（Qiang–Obul 2013）。Yunus–Gao–Obul 2015 年证明了一个一般结论：量子根向量的斜交换子关系构成 Dynkin 型量子群的极小 GS 基，并对 E₇ 和 D_n 写出显式的基。逐格对照原文的清单：G₂、D_n、E₆、E₇、F₄ 有；B_n 和 E₈ 没有查到单独的显式论文，它们是否已被 2015 年的一般定理覆盖，取决于该文「Dynkin 型」的范围，原文被出版社页面拦住没能读到（同一组作者 2020 年还单独发表了 C₃ 型，说明非单叶型至少显式计算仍在逐型做）。 |
| 问题 2：椭圆代数 F（三维 Sklyanin 代数）与 Q_{n,m}(E,η) 的 GS 基 | 部分解决 | F 的部分：Iyudu–Shkarin（J. Algebra 2017）用 Gröbner 基技术给出三维 Sklyanin 代数是 Koszul 的、Hilbert 级数与三元多项式代数相同的构造性新证明（当时是在 S 的一个单边模里构造 Gröbner 基）；两人 2021 年的预印本找到一个线性代换，代换后能直接定出 S 自身关系理想的约化 Gröbner 基的首项（特征 3 除外）。2024 年哥伦比亚国立大学的一篇硕士论文把三维 Sklyanin 代数按是否 PBW 分成至少八族并计算它们的 GS 基，有的有限，有的看来无限。Q_{n,m}(E,η) 的部分：没有检索到任何 GS 基结果；Bokut–Chen 2014 年的综述写的是椭圆代数的 GS 基未知。 |
| 问题 3：自由 dendriform dialgebra 和 trialgebra 的 GS 基 | 部分解决 | dialgebra：Chen–Wang 2010 年把自由 dendriform 代数看成 L-代数的商，给出 GS 基和正规形，并算出 Hilbert 级数；Madariaga 2013 年用非对称 operad 的框架重新得到并简化；2026 年 Zhang–Gao–Zhang 的预印本又给出构造 Dend operad 的 GS 基的新办法。trialgebra（tridendriform 代数）：Dotsenko 2019 年的论文（Communications in Algebra）在证明 PBW 定理时写明，他给出的那组关系是 operad TriDend 的 Gröbner 基。这是 operad 层面的结果；由它得到自由 dendriform trialgebra 的正规形是标准的一步（Madariaga 对 dialgebra 就是这样做的），但没有查到一篇直接写「自由 dendriform trialgebra 的 GS 基」的论文，所以这一半仍不记已解决。 |
| 问题 4：Rota–Baxter 代数的 GS 基理论，以及泛包络 Rota–Baxter 代数 PBW 定理的另一种证明 | 已解决 | Bokut–Chen–Deng（预印本 2009 年 8 月，Sib. Math. J. 2010）对任意权 λ 的结合 Rota–Baxter 代数建立了合成-钻石引理，也就是 GS 基理论。Chen–Mo（Proc. AMS 2011）用它证明：特征 0 的域上每个 dendriform dialgebra 都能嵌入它的权 0 泛包络 Rota–Baxter 代数。trialgebra（权非零）的情形后来由 Gubarev（J. Algebra 2018）用 Rota–Baxter 代数的 GS 基做成，他构造出了泛包络 Rota–Baxter 代数本身；Dotsenko 2019 年又用 shuffle operad 的重写理论给出不依赖 GS 基的函子性证明。 |

**目前进展到哪一步**：四个问题里闭合的是问题 4。还开着的部分：问题 1 中 B_n 和 E₈ 型量子群没有查到显式的 GS 基（一般定理是否已覆盖未能核实）；问题 2 中椭圆代数 Q_{n,m}(E,η) 没有任何 GS 基结果，三维 Sklyanin 代数的 Gröbner 基首项要先作线性代换、且特征 3 时方法失效；问题 3 中自由 dendriform trialgebra 的 GS 基没有查到。2024–2026 年在这几处没有检索到新的闭合结果，新出的是 Sklyanin 代数 GS 基的硕士论文（2024）和 Dend operad 的 GS 基新构造法（2026）。

**来源**

- [Yunus, Gao, Obul: Gröbner-Shirshov Basis of Quantum Groups (Algebra Colloquium, 2015；OpenAlex 收录的摘要)](https://doi.org/10.1142/s1005386715000449)（2015）：问题 1：一般定理（Dynkin 型量子群，斜交换子关系构成极小 GS 基）以及 E₇、D_n 型的显式基。
  > In this paper, by using the Ringel-Hall algebra method, we prove that the set of the skew-commutator relations of quantum root vectors forms a minimal Gröbner-Shirshov basis for the quantum groups of Dynkin type. As an application, we give an explicit basis for the types E7 and Dn.
- [Ren, Obul: Gröbner–Shirshov Basis of Quantum Group of Type G2 (Communications in Algebra, 2011；OpenAlex 收录的摘要)](https://doi.org/10.1080/00927872.2010.512878)（2011）：问题 1：G₂ 型。
  > we give a Gröbner–Shirshov basis for quantum group of type G 2.
- [Bokut, Chen: Gröbner–Shirshov bases and their calculation (arXiv:1303.5366v3，2014-11-05；Bull. Math. Sci. 4 (2014))](https://ar5iv.labs.arxiv.org/html/1303.5366)（2014）：问题 1：出题人自己的综述在已有 GS 基的清单里列了 D_n、E₆、G₂ 型量子群（文献 [174] 是 Obul–Yunus 的 E₆，[189] 是 Ren–Obul 的 G₂，[221] 是 Yunus–Obul 的 D₄，[222] 是 Yunus–Gao–Obul）。引文里 DnD_{n} 这类重复是 ar5iv 把公式和 TeX 源码一起转出造成的。
  > for quantum groups of type DnD_{n}, E6E_{6}, and G2G_{2} [174, 189, 221, 222]
- [Bokut, Chen: Gröbner–Shirshov bases and their calculation (arXiv:1303.5366v3，2014-11-05；Bull. Math. Sci. 4 (2014))](https://ar5iv.labs.arxiv.org/html/1303.5366)（2014）：同一篇综述在另一处（按代数类别列的清单）写着量子包络代数的 GS 基除 A_n 外未知，与上一条不一致。
  > GS bases of quantum enveloping algebras are unknown except for the case AnA_{n}, see [55, 86, 195, 220].
- [Qiang, Obul: Skew-commutator relations and Gröbner-Shirshov basis of quantum group of type F4 (Frontiers of Mathematics in China；OpenAlex 记录，只有题录)](https://doi.org/10.1007/s11464-013-0333-7)（2013）：问题 1：F₄ 型（只核到题录，没有读到摘要和正文）。
  > Skew-commutator relations and Gröbner-Shirshov basis of quantum group of type F 4
- [Qiang, Obul: The Skew-commutator Relations and Gröbner-Shirshov Bases of Quantum Group of Type C3 (Acta Mathematicae Applicatae Sinica, English Series, 2020；OpenAlex 记录，只有题录)](https://doi.org/10.1007/s10255-020-0982-8)（2020）：问题 1 的旁证：同一组作者 2020 年还单独发表了 C₃ 型（C_n 不在原文清单里；只核到题录）。
  > The Skew-commutator Relations and Gröbner-Shirshov Bases of Quantum Group of Type C3
- [Bokut, Chen: Gröbner–Shirshov bases and their calculation (arXiv:1303.5366v3，2014-11-05；Bull. Math. Sci. 4 (2014))](https://ar5iv.labs.arxiv.org/html/1303.5366)（2014）：问题 2：2014 年的综述说椭圆代数（包括最早的例子 Sklyanin 代数）的 GS 基未知。
  > The first example of this type was Sklyanin algebra (1982) generated by x1x_{1}, x2x_{2}, and x3x_{3} with the defining relations [x3,x2]=x12[x_{3},x_{2}]=x_{1}^{2}, [x2,x1]=x32[x_{2},x_{1}]=x_{3}^{2}, and [x1,x3]=x22[x_{1},x_{3}]=x_{2}^{2}. See [175]. GS bases are not known.
- [Iyudu, Shkarin: Three dimensional Sklyanin algebras and Groebner bases (arXiv:1601.00564；J. Algebra 470 (2017) 379–419)](https://arxiv.org/abs/1601.00564)（2016）：问题 2 的 F：用 Gröbner 基技术给出三维 Sklyanin 代数 Koszul 性、PBW、Hilbert 级数等性质的构造性新证明。
  > It became commonly accepted, that it is impossible to achieve the same objective by purely algebraic and combinatorial means, like the Groebner basis technique. The main purpose of this paper is to trace combinatorial meaning of the properties of Sklyanin algebras, such as Koszulity, PBW, PHS, Calabi-Yau, and to give a new constructive proof of the above facts due to Artin, Tate and Van den Bergh.
- [Iyudu, Shkarin: Sklyanin algebras and a cubic root of 1 (arXiv:2108.06290，2021-08-13)](https://arxiv.org/abs/2108.06290)（2021）：问题 2 的 F：2021 年找到线性代换，可直接定出 S 自身关系理想的约化 Gröbner 基的首项；此前的证明是在单边模里做的。
  > The authors have previously dispelled this belief. However our previous proof was no less complicated than the one based on algebraic geometry. It used a construcion of a Gröbner basis in a suitable one-sided module over $S$ and had quite a number of cases to consider. In this paper we exhibit a linear substitution after which it becomes possible to determine the leading monomials of a reduced Gröbner basis for the ideal of relations of $S$ itself (without passing to a module).
- [Iyudu, Shkarin: Sklyanin algebras and a cubic root of 1 (arXiv:2108.06290，2021-08-13)](https://arxiv.org/abs/2108.06290)（2021）：限制：基域特征为 3 时方法失效。
  > The only drawback of the new technique is that it fails if the characteristic of the ground field equals 3.
- [Herrera Cano: Gröbner-Shirshov bases for Sklyanin algebras（哥伦比亚国立大学数学硕士论文，2024，导师 Reyes Villamil）](https://repositorio.unal.edu.co/items/3e07a6ae-a27b-4e4a-bb57-64e1dc3ef96e)（2024）：问题 2 的 F：2024 年的硕士论文按是否 PBW 把三维 Sklyanin 代数分族并计算 GS 基，有的有限、有的看来无限。学位论文，未经期刊评审。
  > we classify the three-dimensional Sklyanin algebras that are or not PBW algebras into at least eight families, and we compute their Gröbner-Shirshov bases, obtaining in some cases finite bases and in others, apparently infinite ones.
- [Chen, Wang: Gröbner-Shirshov Bases and Hilbert Series of Free Dendriform Algebras (arXiv:1009.0185；Southeast Asian Bull. Math. 34 (2010) 639–650)](https://arxiv.org/abs/1009.0185)（2010）：问题 3 的 dialgebra：自由 dendriform 代数的 GS 基和正规形。
  > In this paper, we give a Gröbner-Shirshov basis of the free dendriform algebra as a quotient algebra of an $L$-algebra. As applications, we obtain a normal form of the free dendriform algebra.
- [Madariaga: Gröbner-Shirshov bases for the non-symmetric operads of dendriform algebras and quadri-algebras (arXiv:1304.5184)](https://arxiv.org/abs/1304.5184)（2013）：问题 3 的 dialgebra：用 operad 框架重新得到，简化了 Chen–Wang 的工作。
  > Gröbner-Shirshov bases for the free dendriform algebra are also found with this technique, simplifying the work by Chen and Wang in 2010.
- [Zhang, Gao, Zhang: Disuccessors, Gröbner-Shirshov bases and free L-dendriform algebras (arXiv:2608.19572，2026-08-20)](https://arxiv.org/abs/2608.19572)（2026）：问题 3：2026 年仍有构造 Dend operad 的 GS 基的新方法；该文做的是 dendriform 和 L-dendriform，没有涉及 trialgebra 的 GS 基。
  > As a consequence, we introduce new methods for constructing Gröbner-Shirshov bases for the $\dend$ and $\prelie$ operads, and explicitly construct a Gröbner-Shirshov basis for the free L-dendriform algebra.
- [Bokut, Chen, Deng: Gröbner-Shirshov bases for Rota-Baxter algebras (arXiv:0908.2281；Siberian Math. J. 51 (2010) 978–988)](https://arxiv.org/abs/0908.2281)（2009）：问题 4 前半：结合 Rota–Baxter 代数的合成-钻石引理，即 GS 基理论。
  > In this paper, we establish the Composition-Diamond lemma for associative nonunitary Rota-Baxter algebras with weight
- [Chen, Mo: Embedding dendriform dialgebra into its universal enveloping Rota-Baxter algebra (arXiv:1005.2717；Proc. Amer. Math. Soc. 139 (2011) 4207–4216)](https://arxiv.org/abs/1005.2717)（2010）：问题 4 后半（dialgebra）：用 Rota–Baxter 代数的 GS 基证明嵌入定理。
  > In this paper, by using Gröbner-Shirshov bases for Rota-Baxter algebras, we prove that every dendriform dialgebra over a field of characteristic 0 can be embedded into its universal enveloping Rota-Baxter algebra of weight 0.
- [Gubarev: Poincaré–Birkhoff–Witt theorem for pre-Lie and postLie algebras (arXiv:1903.02960，2019-03-06)](https://ar5iv.labs.arxiv.org/html/1903.02960)（2019）：问题 4：2019 年的论文把 Chen–Mo 的结果当作已成立的结果引用（[6] 是 Bokut–Chen–Deng）。
  > In 2010, with the help of Gröbner—Shirshov bases [6], Yu. Chen and Q. Mo proved that every preassociative algebra over a field of characteristic zero injectively embeds into its universal enveloping RB-algebra [11].
- [Gubarev: Poincaré–Birkhoff–Witt theorem for pre-Lie and postLie algebras (arXiv:1903.02960，2019-03-06)](https://ar5iv.labs.arxiv.org/html/1903.02960)（2019）：问题 4：Gubarev 对交换、结合、李三种情形构造了 pre-/post-代数的泛包络 Rota–Baxter 代数；结合情形（[21]，J. Algebra 516 (2018)）就是 dendriform dialgebra 和 trialgebra。
  > Further, author constructed universal enveloping RB-algebra for a given pre- or postalgebra in commutative [20], associative [21], and Lie [22] cases. In the associative case it gave an answer to the question of L. Guo [27, p. 148].
- [Dotsenko: Functorial PBW theorems for post-Lie algebras (arXiv:1903.04435，2019-03-11；Communications in Algebra 2020)](https://ar5iv.labs.arxiv.org/html/1903.04435)（2019）：问题 4 后半（trialgebra）：Gubarev 用 Rota–Baxter 代数里的 GS 基证明了 tridendriform 代数的泛包络 Rota–Baxter 代数的 PBW 型定理。引文里算子名的重复同样来自 ar5iv 的转换。
  > were established by Gubarev who proved, using Gröbner–Shirshov bases in Rota-Baxter algebras, that a PBW type theorem holds for universal enveloping RBAss1\operatorname{\textsl{RBAss}_{1}}-algebras of TriDend\operatorname{\textsl{TriDend}}-algebras [15]
- [Dotsenko: Functorial PBW theorems for post-Lie algebras (arXiv:1903.04435，2019-03-11；Communications in Algebra 2020)](https://ar5iv.labs.arxiv.org/html/1903.04435)（2019）：Dotsenko 写明他的关系构成 operad TriDend 的 Gröbner 基（引文截在公式之前）。
  > Since the bound that we obtained is sharp, this means that our relations form a Gröbner basis of

备注：1) 问题 1 是这篇里最拿不准的。Obul 等人的论文都在出版社页面上，World Scientific 和 Springer 都被拦，只读到 OpenAlex 收录的两段摘要（G₂、2015 年的一般定理）和其余几篇的题录；所以 (a) 2015 年定理里的「Dynkin 型」是否包括 B_n、E₈，(b) 这些 GS 基是整个 U_q(g) 的还是只是正部分 U_q⁺(g) 的，我都没能从原文核实。如果 (a) 的答案是包括，问题 1 可以改记 solved。原文问题 1 的清单里没有 C_n，所以 2020 年的 C₃ 型结果不在原题范围内。2) 问题 2 中 F 的判定：原文要的是 GS 基和初等证明；Iyudu–Shkarin 2017 年发表的是基于 Gröbner 基的构造性证明，2021 年预印本才直接处理 S 自身关系理想的 Gröbner 基（我没有查到它的期刊版）。把这算作「F 的部分基本做成」是我的判断。3) 问题 3 中 trialgebra：tridendriform operad 的重写规则和正规形在 Dotsenko 的文章里出现过，Loday–Ronco 也早就用平面树描述了自由 tridendriform 代数，但我没有找到一篇明确说「给出了自由 dendriform trialgebra 的 GS 基」的论文，所以记为没查到，不是确认没有。4) 问题 4 的时间：Bokut–Chen–Deng 的预印本是 2009 年 8 月，与数学卷出版同年；原文写作时（引的预印本都是 2008 年的）这还是待做的问题，所以按成书后的进展计。第 99–100 页没有回看页面。6) Bokut–Chen 综述读的是 arXiv 第 3 版（2014 年 11 月）。综述里「量子包络代数的 GS 基除 A_n 外未知」与「D_n、E₆、G₂ 型量子群已有 GS 基」两句互相矛盾；我的推断是前一句写得早、没有更新，没有来源说明这一点。7) 为了核对 B_n、E₈ 又读了 Zhang–Yunus 2025 年在 MDPI Mathematics 上的开放获取论文（讲 Clifford–Weyl 代数），其中没有回顾各型量子群 GS 基的现状。 8) 2026-12-25 二审（GPT）整篇同为 partially_solved，子问题有两处不同。问题 3：GPT 指出第 19 条来源的正文里就有 TriDend 的 Gröbner 基，据此判 solved；核对属实，已补进进展和证据，但从 operad 的 Gröbner 基到「自由代数的 GS 基」这一步来源没有直接说，维持 partially_solved。问题 1：GPT 据 2015 年论文摘要里的「Dynkin 型」判 solved；B_n 是否在内仍没有核到原文，维持 partially_solved。

---

本记录由 AI 起草，未经领域专家逐条核对，结论以所引的原始文献为准。

记录文件：[`data/status/math/041.json`](../data/status/math/041.json)。发现错误或有新进展，请提 issue 或直接改记录文件发 PR，见 [CONTRIBUTING.md](../CONTRIBUTING.md)。
