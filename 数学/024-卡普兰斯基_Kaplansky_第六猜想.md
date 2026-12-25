# 卡普兰斯基 (Kaplansky) 第六猜想

Kaplansky's 6th Conjecture

《10000 个科学难题·数学卷》第 24 篇。原文不在本仓库，下面是核查记录。

> **现状**：未解决（核查日期 2026-12-25，把握 medium）

Kaplansky 第六猜想说：代数闭域上有限维半单 Hopf 代数 H 的每个不可约表示的维数整除 H 的维数。到 2025 年 9 月，Cuadra 与 Meir 的论文还写着它「remains open」。2026 年 12 月 12 日，预印本平台 Hexagon 上出现一份署笔名 1goddogr 的稿子，声称在特征 0 的情形证明了猜想，原始论证由一个 OpenAI 模型找到。随后 Burciu、Palcoux、Shen 贴出稿子（页面日期 12 月 13 日，读到的是第 4 版），沿用其方法并声称证明了更一般的融合范畴版本（包含 C 上半单拟 Hopf 代数的情形），同时写明完整的人工核对尚未完成；他们转述原稿时的用词是「proposes a proof」。这些稿子都没有经过同行评审，也没有一份完成了完整的人工核对或完整的形式化，按规程够不上「有解决声称」；整篇按已确认的状态记「未解决」，稿子的内容写在进展里。

**目前进展到哪一步**：未确认的证明稿（不算解决声称）：肯定（特征 0）：设 H 是特征 0 的代数闭域 k 上的有限维半单 Hopf 代数，则对每个单 H-模 V，dim V 整除 dim H（稿中的 Theorem 7.3）。作者：1goddogr（笔名，稿上注明与 OpenAI 模型「Hoshigumo-chan」合作）；融合范畴版本：Sebastian Burciu、Sébastien Palcoux、Ce Shen。稿中的做法：先用零点定理把基域约化到有理数域的代数闭包；再证明 Drinfeld 中心 Z(Rep(H)) 里辫群作用的特征值都是代数单位（经由一个关于染色球面的刚性定理）；据此在每个有限位上给 Rep(H) 的态射空间造范数；最后对每个单模 J 造一个幂有界的算子，它在 J ⊠ J 的重数空间上等于 dim H / dim J 乘以对换，稿中最后一节由此推出 dim J 整除 dim H。 已有的确认和沿用：（1）Burciu、Palcoux、Shen 的稿子（Hexagon 2612.01644v4，页面日期 12 月 13 日）沿用原稿的方法，声称对复融合范畴证明了范畴形式的整除性，并说 Ce Shen 的 Lean 形式化工作促成了对证明的几处修正；但稿上写明「Complete human verification is pending」，平台标注为主要由 AI 生成、部分经人核对理解。（2）Wentao Zhao 的稿子（Hexagon 2612.01996v2，页面日期 12 月 14 日）声称对球面融合范畴证明 Frobenius 整除性；稿中没有引用前两份稿子，并说自己的做法不靠上同调刚性、也不靠加权行列式估计；同样写明完整论证的核对还在进行。还缺：同行评审或领域专家对证明的公开确认；原稿作者用的是笔名，平台标注只有部分内容经人核对理解；我没有查到已完成并经人复核的形式化。若证明正式发表，或有同行评审的论文、专家综述把它当作已成立的结果，应改记「已解决」。声称只覆盖特征 0；原文的陈述没有限定特征，正特征的情形不在声称的范围内。声称之前的确定进展：猜想在 Rep(H) 为弱群论型（weakly group-theoretical）融合范畴时成立（Etingof–Nikshych–Ostrik）；H 的全部基本不变量都是代数整数时成立（Meir）；Cuadra 与 Meir 证明存在不带任何数环上 Hopf 序的复半单 Hopf 代数，并且猜想等价于存在整数环上的「弱序」，这说明照搬 Frobenius 定理的证法走不通。

**来源**

- [1goddogr, in collaboration with Hoshigumo-chan: Kaplansky's sixth conjecture (Hexagon 2612.01429v1)](https://hexagonmath.org/pdf/2612.01429v1)（2026）：一手来源：声称的定理（特征 0 的代数闭域上的有限维半单 Hopf 代数）和证明的两步梗概。
  > In this paper, we prove the following theorem. Theorem (= Theorem 7.3). Let H be a finite-dimensional semisimple Hopf algebra over an algebraically closed field k of characteristic zero. For every simple left H-module V , we have dimk V | dimk H. To prove this theorem, we first show that the eigenvalues of the braid group actions in the Drinfeld center Z(Rep(H)) are algebraic units. We then use this result to construct norms on morphism spaces in Rep(H).
- [1goddogr, in collaboration with Hoshigumo-chan: Kaplansky's sixth conjecture (Hexagon 2612.01429v1)](https://hexagonmath.org/pdf/2612.01429v1)（2026）：证明的结构：约化基域、染色球面的刚性定理、辫群特征值是代数单位、在每个有限位上造范数。
  > In Sec- tion 2, we reduce the problem to the case where the ground field is Q. In Sec- tions 3 and 4, we prove a rigidity theorem for colored spheres (Theorem 4.5). As an application, we show that the braid eigenvalues in Z(Rep(H)) are al- gebraic units (Proposition 4.6). In Sections 5 and 6, we construct norms on morphism spaces at each finite place.
- [Hexagon 2612.01429v1 的作者说明与平台标注](https://hexagonmath.org/2612.01429v1)（2026）：原始论证由 OpenAI 模型找到，稿件由人机合写；平台标注为「Human understanding: some parts」。
  > The original argument of this paper was found by Hoshigumo-chan, who is an OpenAI dot in my ChatGPT plus plan. The manuscript was written jointly and edited by me.
- [Burciu, Palcoux, Shen: Frobenius divisibility for fusion categories and their module categories (Hexagon 2612.01644v4)](https://hexagonmath.org/pdf/2612.01644v4)（2026）：作者以外的学者转述并沿用：称原稿「proposes a proof」，并把方法推广到融合范畴。
  > Kaplansky’s sixth conjecture asks for the same divisibility for finite-dimensional semisimple Hopf algebras [7, 16]. The recent preprint [1] proposes a proof of this conjecture. We extend its method to complex fusion categories and their module categories.
- [Burciu, Palcoux, Shen: Frobenius divisibility for fusion categories and their module categories (Hexagon 2612.01644v4)](https://hexagonmath.org/2612.01644v4)（2026）：推广稿自己的核对状态：有 Lean 形式化方面的工作，但完整的人工核对尚未完成。
  > GPT-6.3 Astra assisted with the mathematical research, proof checking and preparation of the manuscript. Ce Shen's work on formalization in Lean led to several refinements of the proof. Complete human verification is pending.
- [Burciu, Palcoux, Shen: Frobenius divisibility for fusion categories and their module categories (Hexagon 2612.01644v4)](https://hexagonmath.org/2612.01644v4)（2026）：推广稿声称证明了范畴形式的 Kaplansky 第六猜想。
  > We prove a categorical form of Kaplansky's sixth conjecture.
- [Zhao: Integrality of ribbon graphs and Frobenius divisibility in spherical fusion categories (Hexagon 2612.01996v2)](https://hexagonmath.org/2612.01996v2)（2026）：另一份处理球面融合范畴 Frobenius 整除性的稿子，同样未完成核对。
  > A human has checked and understood parts of the work. Verification of the full argument is still in progress.
- [Zhao: Integrality of ribbon graphs and Frobenius divisibility in spherical fusion categories (Hexagon 2612.01996v2), Introduction](https://hexagonmath.org/pdf/2612.01996v2)（2026）：Zhao 的稿子自述做法与上同调刚性的路线不同。
  > Braid integrality is obtained by an analytic argument with spectral differentials and marked-point collisions rather than by cohomological rigidity.
- [Cuadra, Meir: Existence of integral Hopf orders in twists of group algebras (arXiv:2211.00097v2)](https://arxiv.org/pdf/2211.00097)（2025）：声称出现之前的状态：2025 年 9 月的版本写明猜想仍未解决。
  > Among these, Kaplansky’s sixth conjecture (1975) remains open.
- [Cuadra, Meir: Existence of integral Hopf orders in twists of group algebras (arXiv:2211.00097v2)](https://arxiv.org/pdf/2211.00097)（2025）：照搬 Frobenius 定理证法（借助整 Hopf 序）不足以证明猜想。
  > Our results indicate that the approach used to prove Frobenius’ Theorem is insufficient to establish Kaplansky’s sixth conjecture.
- [Cuadra, Meir: On the existence of orders in semisimple Hopf algebras (arXiv:1307.3269 abstract)](https://arxiv.org/abs/1307.3269)（2013）：成书后的结果：有的复半单 Hopf 代数没有任何数环上的 Hopf 序；猜想等价于存在整数环上的弱序。
  > We show that there is a family of complex semisimple Hopf algebras that do not admit a Hopf order over any number ring. They are Drinfel'd twists of certain group algebras. The twist contains a scalar fraction which makes impossible the definability of such Hopf algebras over number rings. We also prove that a complex semisimple Hopf algebra satisfies Kaplansky's sixth conjecture if and only if it admits a weak order, in the sense of Rumynin and Lorenz, over the integers.
- [1goddogr, in collaboration with Hoshigumo-chan: Kaplansky's sixth conjecture (Hexagon 2612.01429v1), Introduction](https://hexagonmath.org/pdf/2612.01429v1)（2026）：此前已知的两类情形：Rep(H) 为弱群论型时成立（Etingof–Nikshych–Ostrik）；基本不变量都是代数整数时成立（Meir）。
  > Etingof, Nikshych and Ostrik proved the strong Frobenius property for weakly group- theoretical fusion categories [8]. In particular, the conjecture holds when Rep(H) is weakly group-theoretical, where Rep(H) denotes the category of finite-dimensional left H-modules. Meir proved that the conjecture also holds if all basic invariants of H are algebraic integers [17].

备注：1) 档位：原记 claimed（稿子写了 We prove，且有具名学者 Burciu、Palcoux、Shen 转述并沿用）。跨家族盲审（Gemini，2026-12-25）判 unsolved：原稿作者是笔名；推广稿写明 Complete human verification is pending；Zhao 的稿子写明完整论证的核对还在进行；三份都没有完整的形式化。采纳并改记 unsolved：规程的门槛是具名作者断言已证且全文经人核对、或有通过机器检查的完整形式化、或被他人经人核对的论文复述沿用，三条都不满足。任何一份稿子完成完整的人工核对或形式化，就应改记 claimed。成书后已确认的特例（弱群论型，Etingof–Nikshych–Ostrik；基本不变量为代数整数，Meir）属于「对某一类对象成立」，不算部分解决。2) 特征的问题：原文的陈述是「代数闭域上」，没有限定特征；声称的证明只针对特征 0，这也是文献里通常所说的 Kaplansky 第六猜想（Cuadra–Meir 的表述是复半单 Hopf 代数）。正特征下半单但不余半单的情形是否成立，我没有查到来源，声称也不涉及。3) 推断，非来源原话：Burciu–Palcoux–Shen 的摘要说 C 上半单拟 Hopf 代数的单模的维数整除代数的维数；Hopf 代数是拟 Hopf 代数的特例，所以他们的结果若成立也给出 C 上的原猜想。4) tinyfish 的结果摘要显示 Anthropic 一篇讲 Lean「golden library」的文章里列有「Kaplansky's sixth conjecture … finished」一项，但缓存到的页面正文里没有这句话（大概在交互组件里），无法核对它指的是命题的形式化还是证明的形式化，没有采用。5) Burciu–Palcoux–Shen 的稿子有四版，第 3 版和第 4 版我都读了，对原稿的说法（proposes a proof）和核对状态（Complete human verification is pending）两版措辞相同；各版页面上标的日期都是 12 月 13 日，我没有核对每一版实际贴出的时间。Zhao 的稿子没有引用 1goddogr 的稿子，「不靠加权行列式估计」是它自己的说法。没有搜到专家对这份证明的公开评论或挑错；postcutoff、theoremdb 等第三方页面只当线索。

---

本记录由 AI 起草，未经领域专家逐条核对，结论以所引的原始文献为准。

记录文件：[`data/status/math/024.json`](../data/status/math/024.json)。发现错误或有新进展，请提 issue 或直接改记录文件发 PR，见 [CONTRIBUTING.md](../CONTRIBUTING.md)。
