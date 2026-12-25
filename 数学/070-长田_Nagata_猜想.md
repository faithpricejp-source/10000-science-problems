# 长田 (Nagata) 猜想

Nagata's Conjecture

《10000 个科学难题·数学卷》第 70 篇。原文不在本仓库，下面是核查记录。

> **现状**：未解决（核查日期 2026-12-25，把握 medium）

原文问：平面上随意取 n 个点（n 大于 9），要让一条曲线在每个点都至少绕过 m 次，曲线的次数 d 至少要多大。经典的长田猜想说 d 必须大于 m√n，成书时只在 n 是完全平方数时证明。2026 年 9 月 OpenAI 的内部模型写出了完整证明并附 Lean 形式化；12 月 Eckl 逐步核对并重写了证明，也核对了形式化的命题，认为可以把它当作定理；别的几位代数几何学者也写了讲解和推广。这些都还是预印本，所以经典猜想记「有解决声称」。原文还写了一个更强的推广 d² ≥ m₁²+…+mₙ²：照字面它有初等反例，补上必要条件后就是「(−1) 曲线猜想」，仍然开放，也不在上述证明之内，所以整篇按规则记未解决。

| 子问题 | 状态 | 进展 |
|---|---|---|
| 经典长田猜想 | 有解决声称，待确认 | OpenAI 的稿件（日期 2026-09-23，10 月 6 日公开）证明了更一般的不等重数形式：n ≥ 10 个非常一般的点、重数 mᵢ 任意时，d√n > Σmᵢ；取各 mᵢ 相等就是原文的经典猜想。方法是把平面退化到一条光滑三次曲线的法锥，再把问题化成格点上的插值。形式化证明已公开。Eckl 12 月 1 日的预印本给出自足的完整证明（指出并改正原稿一条引理证明里的一处错误），检查 Lean 命题确实对应长田猜想、代码能编译且只依赖标准公理，结论是可以宣布它是定理。Tevelev（10 月 21 日）写了详细讲解，Ito（12 月 8 日）推广到任意特征。都还没有同行评审发表。 |
| 推广的长田猜想（平方和形式） | 未解决 | 照字面的命题在成书前就有初等反例：过两个点的直线，d² = 1 < 1+1；即使要求 n > 9 且曲线过全部十个点，9 重直线（过 P₁、P₂）加一条过十点的四次曲线也给出 d = 13、重数 (10,10,1,…,1)，平方和 208 > 169。补上条件后就是文献里的「(−1) 曲线猜想」（弱 SHGH 猜想）：非常一般点的爆破上，自交数为负的不可约曲线只有 (−1) 曲线。它蕴含长田猜想，2026 年 10 月底的论文写明它在十个点以上仍然开放，没有查到证明声称。OpenAI 证明的是线性形式 d√n > Σmᵢ，比平方和形式弱，不能推出它。 |

**目前进展到哪一步**：（1）经典猜想：2026 年 9 月有了完整证明（OpenAI），同时附机器检查过的形式化；专门研究这一问题的 Eckl 重写核对后认为成立，Tevelev、Bruce、Ito 各自写了讲解或推广，Ito 的版本覆盖任意特征。还缺同行评审发表；维基百科条目到核查时仍写除完全平方数外都未解决。一旦证明在评审刊物发表，或被评审论文、领域综述当作定理引用，经典猜想应改记已解决。（2）同一批稿件还声称：任意维极化簇上取足够多的非常一般点，多点 Seshadri 常数达到最大可能值（Nagata–Biran–Szemberg 猜想的定性形式），Ito 给出了显式的点数下界。（3）平方和形式的推广，正确的表述是 (−1) 曲线猜想，属于 Segre–Harbourne–Gimigliano–Hirschowitz 猜想的弱形式，仍然开放。

**来源**

- [OpenAI: Nagata's conjecture for plane curves（OpenAI Math Release 预印本，2026-09-23）](https://raw.githubusercontent.com/openai/math/main/preprints/Nagatas-Conjecture-for-Plane-Curves-September-23-2026/main.pdf)（2026）：一手来源：声称证明 r ≥ 10 时的长田猜想，重数可以不等。
  > We prove the strict inequality for every r ≥ 10, allowing unequal multiplicities.
- [Eckl: Nagata's Conjecture: Proof and Formalization by Open AI (arXiv:2612.02169v1)](https://arxiv.org/pdf/2612.02169)（2026）：作者以外的学者逐步核对并重写证明后的结论。
  > it is reasonable to declare that Nagata’s Conjecture is a theorem, and its proof can closely follow the manuscript.
- [Eckl（同上，摘要）](https://arxiv.org/abs/2612.02169)（2026）：形式化的命题就是长田猜想，由第三方核对。
  > we inspect the accompanying Lean formalization also provided by Open AI and verify that the formalized statement actually corresponds to Nagata's Conjecture.
- [Eckl（同上）](https://arxiv.org/pdf/2612.02169)（2026）：形式化证明可独立编译，不依赖额外公理。
  > the extracted code compiles, and we can check that it only depends on the classical axioms, without postulating any trivializing shortcuts.
- [Tevelev: On OpenAI's proof of the Nagata conjecture (arXiv:2610.30050)](https://arxiv.org/abs/2610.30050)（2026）：另一位代数几何学者的完整讲解。
  > These notes are an expanded account of my talk at UMass Amherst on OpenAI's remarkably simple proof of the Nagata conjecture.
- [Ito: Nagata's conjecture and multipoint Seshadri constants via Newton–Okounkov bodies (arXiv:2612.12634v2)](https://arxiv.org/pdf/2612.12634)（2026）：第三方把它当作已成立的结果，并推广到任意特征。
  > proved Nagata’s conjecture in characteristic zero.
- [Ito（同上，摘要）](https://arxiv.org/abs/2612.12634)（2026）：任意特征的推广与显式点数下界。
  > In arbitrary dimension and characteristic, we give an explicit bound $r_0$ such that the $r$-point Seshadri constant attains the volume bound for every $r\geq r_0$. In particular, we deduce Nagata's conjecture in every characteristic.
- [Bruce: A Tropical Viewpoint on the Nagata--Biran--Szemberg Conjecture (arXiv:2610.41931)](https://arxiv.org/abs/2610.41931)（2026）：第三方用热带几何重做并推广。
  > We give a tropical perspective on the recent arguments announced by OpenAI for Nagata's conjecture and the Nagata--Biran--Szemberg conjecture.
- [OpenAI math 仓库目录（第 039 族）](https://raw.githubusercontent.com/openai/math/main/CONTENTS.md)（2026）：同族稿件的推广声称。
  > This resolves positively the qualitative Nagata–Biran conjecture for surfaces.
- [Wikipedia: Nagata's conjecture on curves](https://en.wikipedia.org/wiki/Nagata%27s_conjecture_on_curves)（2026）：成书时的基线；条目到核查时还没有更新。
  > The only case when this is known to hold is when r is a perfect square, which was proved by Nagata. Despite much interest, the other cases remain open.
- [de Fernex: Negative curves on very general blow-ups of P2 (arXiv:math/0512631)](https://arxiv.org/pdf/math/0512631)（2005）：平方和形式补上条件后的正确表述；文中说它包含长田猜想。
  > Suppose that C is an integral curve with negative self-intersection on the blow-up Y of P2 at a set of points in very general position. Then C is a (−1)-curve of Y (that is, a smooth rational curve with self-intersection −1).
- [Jacob: Seshadri functions on surfaces (arXiv:2611.01138)](https://arxiv.org/pdf/2611.01138)（2026）：猜想 2.9 就是 (−1) 曲线猜想（弱 SHGH 猜想）；2026 年 10 月底仍公开，文中写它蕴含长田猜想，并说长田猜想的证明已由 OpenAI 宣布。
  > Conjectures 2.7 and 2.9 remain open for r ≥ 10

备注：二审情况（2026-12-25）：Gemini、Kimi 都把整篇判有解决声称，两家读法不同：Gemini 把推广形式读成文献通行的线性形式 d√n > Σmᵢ（即下面的读法丙）；Kimi 分成两条，线性形式记有解决声称，原文印的平方和形式因有反例记已解决（否定），举的例子是 (d; m) = (10; 3,3,5,5,1,2,2,2,2,4)，d² = 100 < 101（算术我核过，它是不是真有这样一条曲线我没有核）。两家都没有指出事实错误。维持未解决：原文写的就是平方和形式，照字面它在成书前就有初等反例，属「成书前已有答案」一类（已补进拍板清单，拍板若改成按今天有没有答案判，这条记已解决，整篇变成有解决声称）。
拿不准、需要复核的一点是推广形式怎么处理，它决定整篇状态。（甲）按原文字面，平方和形式是假的，反例是初等的、成书前就有；规程对「答案成书前就有」现行记 unsolved，若按今天有没有答案判，这条应记 solved（否定），整篇变成部分解决。（乙）按补上条件后的意思，它就是 (−1) 曲线猜想，仍开放，记 unsolved。（丙）若认为作者想写的是文献里通行的不等重数形式 d√n ≥ Σmᵢ，它已在 OpenAI 稿件之内，这条记 claimed，整篇变成有解决声称。（甲）（乙）两种读法在现行规则下都给出 unsolved，所以取它；不取（丙），因为原文写明的是更强的不等式，由柯西不等式只能从平方和形式推出线性形式，反过来不行。反例由我自己计算（(−1) 曲线的例子还有：六次曲线，重数 (3,3,3,2,1,1,1,1,1,1)，平方和 37 > 36，由 Cremona 变换得到），不是引自来源；「补上条件后等于 (−1) 曲线猜想」也是我的推断，依据是爆破上曲线的自交数等于 d² 减重数平方和。经典猜想记 claimed：门槛 (a)（Eckl 作为具名作者全文重写核对）、(b)（形式化）、(c) 都占；不记 solved，是因为目前的复述和沿用都在预印本和讲解稿里，规程要求评审论文引用或综述写明。OpenAI 稿件是论文形式的公开稿，不是公司公告，由内部模型生成。Eckl 说原稿引理 5.1 的证明有一处错误，形式化里已改正。原文「一般位置」解释成「无三点共线」等条件，正确的条件是「非常一般」。lean/docs/039.md 的缓存页在小于号处被截断，命题改从 Eckl 的核对取。nands.ai、postcutoff.com、aidiscoveryledger.com、novumindex.org 等聚合页只当线索，没有引用。

---

本记录由 AI 起草，未经领域专家逐条核对，结论以所引的原始文献为准。

记录文件：[`data/status/math/070.json`](../data/status/math/070.json)。发现错误或有新进展，请提 issue 或直接改记录文件发 PR，见 [CONTRIBUTING.md](../CONTRIBUTING.md)。
