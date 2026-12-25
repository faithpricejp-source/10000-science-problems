# 中山 (Nakayama) 猜想和广义中山 (Nakayama) 猜想

Nakayama Conjecture and Generalized Nakayama Conjecture

《10000 个科学难题·数学卷》第 25 篇。原文不在本仓库，下面是核查记录。

> **现状**：有解决声称，待确认（核查日期 2026-12-25，把握 medium）

Nakayama 猜想说：Artin 代数 Λ 的极小内射分解每一项都是投射模，则 Λ 自内射；广义 Nakayama 猜想说：每个不可分解内射模都是这个分解某一项的直和项。到 2026 年 8 月文献仍把两者列为未解决。2026 年 9 月 23 日署期、10 月初公开的两份 OpenAI 手稿声称两者都不成立：在域 F₂(q, H₁, H₂) 上造出一个有限维对称代数和一个没有正次数自扩张的非投射模（Tachikawa 第二猜想的反例），由它的自同态代数得到 Nakayama 猜想、广义 Nakayama 猜想和强 Nakayama 猜想的反例；另一份手稿给出 Auslander–Reiten 猜想的反例。之后 Tang、Enomoto 借助 AI 把反例推广到更多的域（Enomoto 的稿子称对每个域都有）。这些都还没有经过同行评审，同行在 arXiv 论文里的说法是「proposes」「claiming」，所以记为「有否定的声称，待确认」。

| 子问题 | 状态 | 进展 |
|---|---|---|
| Nakayama 猜想 | 有解决声称，待确认 | 有否定的声称。OpenAI 的手稿（署期 2026-09-23）取有限维对称代数 B 和非投射、无正次数自扩张的 B-模 N，令 Γ 为 B ⊕ N 的自同态代数（取反代数）；按 Müller 的判别法 Γ 的极小内射分解每一项都投射，而 Γ 不是自内射的。Enomoto 2026-12-18 的稿子声称由一个整系数代数出发，对每个域都得到 Nakayama 猜想的反例。均未经同行评审。 |
| 广义 Nakayama 猜想 | 有解决声称，待确认 | 有否定的声称。同一个 Γ 有一个不投射的不可分解内射模 J，而分解的每一项都投射，所以 J 不出现在任何一项里（OpenAI 手稿）。另一条路：Auslander 与 Reiten 1975 年已证明广义 Nakayama 猜想对全体 Artin 代数成立等价于 Auslander–Reiten 猜想对全体 Artin 代数成立，而 OpenAI 的另一份手稿声称给出了后者的反例。Enomoto 2026-12-18 的稿子声称对每个域（含有限域）都否定了广义 Nakayama 猜想。均未经同行评审。 |

**声称的解法**：先否定 Tachikawa 第二猜想：在 k = F₂(q, H₁, H₂) 上构造有限维对称代数 A 和有限维非投射模 M，使 Ext^i_A(M, M) 对所有 i > 0 为零。再用 Müller 的经典判别法：对生成-余生成子 G = A ⊕ M，自扩张群在 1 ≤ i ≤ n 消失等价于 End(G) 的支配维数至少 n + 2，于是 End(G) 的支配维数无穷而它不自内射，这就是 Nakayama 猜想的反例；它的一个不投射的不可分解内射模不出现在分解里，给出广义 Nakayama 猜想的反例。

- 结果：否定：两个猜想对域上的有限维代数都不成立。OpenAI 手稿给出域 K ⊇ F₂(q, H₁, H₂) 上的有限维代数 Γ_K，其极小内射分解每一项都投射但左自内射维数无穷，且有单模 S 使 Ext^i(S, Γ_K) 对所有 i ≥ 0 为零。
- 作者与年份：OpenAI（机构署名的两份手稿，署期 2026-09-23）；后续推广：Qiyue Tang（Hexagon 2610.00143）、Haruhisa Enomoto（Hexagon 2612.03817），2026

**目前进展到哪一步**：已有的确认和沿用：（1）同行在 arXiv 论文里提到了这些手稿，但措辞保留：Xia（2026 年 10 月）写「proposes a counterexample」，并声明自己的结果不依赖它是否成立；Zhang–Zhou（2026 年 12 月的第 4 版）写「claiming to provide a counterexample」。（2）沿用：Tang 把构造推广到含无限乘法阶元素的域（读到的是第 5 版；平台标注没有任何部分经人核对理解，作者自己写明待独立验证；页面附注说第 3 版做过一轮 AI 审稿，没有报出确认的数学错误，这不是人工核对）；Enomoto 的稿子（主要由 AI 生成，平台标注部分经人核对理解）称对每个域都有反例。（3）Google DeepMind 的 formal-conjectures 清单已把 Artin 代数版的 Auslander–Reiten 猜想写作「false」，依据就是 OpenAI 的手稿。还缺：同行评审或领域专家对证明的公开确认；我没有查到针对 Nakayama 型结论的一手形式化说明。若手稿正式发表，或有同行评审的论文、专家综述把反例当作已成立的结果，应改记「已解决（否定）」。反例之前的状态：成书后是对越来越多的代数类验证这两个猜想（2026 年 8 月的论文列了一长串文献），没有一般性的证明；Enomoto 与 Marczinzik 2026 年 9 月的预印本证明 Auslander–Reiten 猜想、广义 Nakayama 猜想、Nakayama 猜想和两个 Tachikawa 猜想在「对全体 Artin 代数成立」的意义上互相等价。原文说有限维数猜想能推出这两个猜想；据 Xia 的转述，OpenAI 另有手稿提出小有限维数无穷的有限维代数，即有限维数猜想本身也有反例声称。

**来源**

- [OpenAI: A counterexample to Tachikawa's second conjecture (manuscript dated 23 September 2026)](https://mathcommunity.github.io/oai-math-revised/papers/A-counterexample-to-Tachikawas-second-conjecture-September-23-2026/paper.pdf)（2026）：一手来源：手稿的推论明说 Nakayama 猜想和广义 Nakayama 猜想对 K 上的有限维代数不成立。
  > Consequently the classical, generalized, and strong Nakayama conjectures, the Auslander–Gorenstein conjecture, and the Wakamatsu tilting conjecture are false for finite-dimensional algebras over K.
- [OpenAI: A counterexample to Tachikawa's second conjecture (manuscript dated 23 September 2026)](https://mathcommunity.github.io/oai-math-revised/papers/A-counterexample-to-Tachikawas-second-conjecture-September-23-2026/paper.pdf)（2026）：Nakayama 猜想的反例：分解的每一项都是投射-内射模，而自内射维数无穷。
  > This proves the first assertion and refutes the classical Nakayama conjecture.
- [OpenAI: A counterexample to Tachikawa's second conjecture (manuscript dated 23 September 2026)](https://mathcommunity.github.io/oai-math-revised/papers/A-counterexample-to-Tachikawas-second-conjecture-September-23-2026/paper.pdf)（2026）：广义 Nakayama 猜想的反例：不投射的不可分解内射模 J 不出现在分解的任何一项里。
  > none contains J as a direct summand, giving the omitted-injective failure of the generalized Nakayama conjecture.
- [OpenAI: A counterexample to Tachikawa's second conjecture (manuscript dated 23 September 2026)](https://mathcommunity.github.io/oai-math-revised/papers/A-counterexample-to-Tachikawas-second-conjecture-September-23-2026/paper.pdf)（2026）：方法：Müller 判别法把自扩张的消失换成自同态代数的支配维数。
  > Mueller’s criterion [20, Lemma 3] says that, for a generator-cogenerator G, vanishing of these groups for 1 ≤ i ≤ n is equivalent to dominant dimension at least n + 2 for its endomorphism algebra.
- [OpenAI: An explicit counterexample to the Auslander–Reiten conjecture (manuscript dated 23 September 2026)](https://alphaxiv.org/abs/2612.openai-an-explicit-counterexample-to-the-auslander-reiten-conjecture.md)（2026）：同批的另一份手稿声称否定了 Auslander–Reiten 猜想（与广义 Nakayama 猜想全局等价）。
  > We disprove the Auslander–Reiten conjecture for Artin algebras.
- [Zhang, Zhou: The Auslander–Reiten Conjecture for Igusa–Todorov Algebras (arXiv:2609.14453v4)](https://arxiv.org/html/2609.14453v4)（2026）：Auslander–Reiten 猜想与广义 Nakayama 猜想对全体 Artin 代数等价。
  > Auslander and Reiten [4] proved that the ARC holds for all Artin algebras if and only if the generalized Nakayama conjecture does.
- [Zhang, Zhou: The Auslander–Reiten Conjecture for Igusa–Todorov Algebras (arXiv:2609.14453v4)](https://arxiv.org/html/2609.14453v4)（2026）：同行的转述：用词是「claiming」，没有当作已成立的结果。
  > On October 6, 2026, OpenAI [21] released a preprint claiming to provide a counterexample to the ARC
- [Xia: Global obstruction property and its applications (arXiv:2610.12583)](https://arxiv.org/html/2610.12583)（2026）：同行的转述：称之为「proposed counterexample」，并声明自己的结果不依赖其正确性。
  > A recent preprint by OpenAI proposes a counterexample to ARC for finite-dimensional algebras [21]. Our results do not depend on the validity of this proposed counterexample.
- [Xia: Global obstruction property and its applications (arXiv:2610.12583)](https://arxiv.org/html/2610.12583)（2026）：背景：有限维数猜想也有反例声称。
  > A recent preprint by OpenAI proposes a finite-dimensional algebra of infinite little finitistic dimension [22].
- [Enomoto: An integral algebra refuting the Auslander–Reiten conjecture over every base ring (Hexagon 2612.03817v1)](https://hexagonmath.org/abs/2612.03817)（2026）：后续稿件声称对每个域（含有限域）否定广义 Nakayama 猜想。
  > we refute the Auslander--Reiten, strong Nakayama, and generalized Nakayama conjectures over every field, including every finite field
- [Enomoto: An integral algebra refuting the Auslander–Reiten conjecture over every base ring (Hexagon 2612.03817v1)](https://hexagonmath.org/abs/2612.03817)（2026）：同一稿件声称对每个域否定 Nakayama 猜想。
  > refuting Nakayama's conjecture and both of Tachikawa's conjectures over every field.
- [Hexagon 2612.03817v1 的平台标注](https://hexagonmath.org/abs/2612.03817)（2026）：该稿主要由 AI 生成，只有部分内容经人核对理解。
  > Text origin: Primarily AI-generated. Some parts of this contribution, but not all, have been checked and understood by a human.
- [Tang: A note on counterexamples to homological conjectures (Hexagon 2610.00143v5)](https://hexagonmath.org/2610.00143v5)（2026）：Tang 的推广稿：在含无限乘法阶元素的域上给出同一串猜想（含 Nakayama、广义 Nakayama 猜想）的反例。
  > Building on the constructions of OpenAI, we extend these constructions to any base field containing an element of infinite multiplicative order. Over each such field, we obtain finite-dimensional algebras giving counterexamples to both Tachikawa conjectures, the Auslander–Reiten conjecture, the Gorenstein-projective conjecture, the Nakayama, generalized Nakayama, and strong Nakayama conjectures
- [Hexagon 2610.00143v5 的平台标注与作者说明](https://hexagonmath.org/2610.00143v5)（2026）：Tang 自己写明该稿由 AI 生成、尚待独立验证；平台标注为「Human understanding: no parts」。
  > Once its correctness has been independently verified, the paper may be cited directly.
- [Hexagon 2610.00143v5 的页面附注（2026-10-15）](https://hexagonmath.org/2610.00143v5)（2026）：Tang 稿的审查是用 AI 工具做的，范围内没有报出确认的数学错误；不是人工核对。
  > Version 3 of this manuscript has completed a full-paper review using Rethlas-OSV with GPT-6-Astra at xhigh reasoning effort, covering all 23 review scopes created by the system. A supplementary audit checked the manuscript’s use and attribution of the two cited OpenAI papers against locally supplied original PDFs and TeX sources. Neither review reported any confirmed mathematical errors within its scope.
- [Google DeepMind formal-conjectures: FormalConjectures.Paper.AuslanderReiten](https://google-deepmind.github.io/formal-conjectures/src/FormalConjectures/Paper/AuslanderReiten)（2026）：第三方维护的形式化猜想清单已把 Artin 代数版的 Auslander–Reiten 猜想写作不成立。
  > The conjecture for Artin algebras is false: an internal OpenAI model gave an explicit counterexample in September 2026 [OAI26]
- [Enomoto, Marczinzik: On the homological conjectures for Artin algebras (arXiv:2609.19172)](https://arxiv.org/abs/2609.19172)（2026）：反例出现前不久的结果：这几个猜想全局等价。
  > We prove that the Auslander--Reiten conjecture, the generalised Nakayama conjecture, the Nakayama conjecture, and each of the two Tachikawa conjectures are globally equivalent for Artin algebras over any fixed commutative artinian ring.
- [Li: Virtually Gorenstein Artin algebras are weakly Gorenstein (arXiv:2608.10049)](https://arxiv.org/html/2608.10049)（2026）：反例之前的状态：2026 年 8 月，Nakayama 猜想、广义 Nakayama 猜想连同相关猜想都只在若干代数类上得到验证，整体未解决。
  > Although numerous known cases have been established where one of these conjectures holds (see, for instance, [3-7, 10-17, 24, 27, 29-33, 35, 36] and the references therein), the full resolution of all these conjectures still remains open.

备注：1) 为什么记「有声称」而不是「已解决」：反例只见于手稿和预印本，公开不到三个月；读到的两篇同行论文都用保留的措辞（proposes、claiming）。为什么够得上「有声称」：署名手稿明确写了 disprove，且有作者以外的人沿用（Tang、Enomoto）和转述（Xia、Zhang–Zhou）。2) OpenAI 的手稿署名是机构，没有个人作者；我没有查到它是否经人逐行核对。closedform、proofmarkets 等第三方追踪站说 Auslander–Reiten 与 Tachikawa 部分有 Lean 形式化、但不含 Nakayama 型推论；这只是线索，我没有读到一手的形式化说明。3) 没有搜到指出这些反例有错的文章；也没有搜到专家明确背书的综述。4) 推断，非来源原话：Enomoto–Marczinzik 的全局等价加上任何一个猜想的反例，就能得出其余几个猜想各自有反例；但本记录没有依赖这一步，因为 OpenAI 的手稿直接写出了两个猜想的反例。5) 强 Nakayama 猜想、关于 k-Gorenstein 的 Auslander–Reiten 猜想、有限维数猜想在原文里是背景，没有单列子问题。对称群块论里也有一个早已证明的「Nakayama 猜想」，与本篇无关。6) DeepMind 的清单不是该领域学者维护的问题列表，我没有把它当作「同行公认」的依据。

---

本记录由 AI 起草，未经领域专家逐条核对，结论以所引的原始文献为准。

记录文件：[`data/status/math/025.json`](../data/status/math/025.json)。发现错误或有新进展，请提 issue 或直接改记录文件发 PR，见 [CONTRIBUTING.md](../CONTRIBUTING.md)。
