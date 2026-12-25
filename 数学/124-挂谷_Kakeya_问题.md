# 挂谷 (Kakeya) 问题

Kakeya Problem

《10000 个科学难题·数学卷》第 124 篇。原文不在本仓库，下面是核查记录。

> **现状**：部分解决（核查日期 2026-12-25，把握 high）

在 n 维空间里，一个集合若在每个方向上都含有一根单位长的线段（像把一根针转遍所有方向），就叫 Kakeya 集。它的体积可以是零，但猜想认为它的分形维数仍必须是满的 n。原文说除平面外都没有解决。成书后王虹与 Zahl 在 2025 年证明了三维情形，综述已把它当作定理。四维以上，OpenAI 2026 年 10 月公布了一份由模型写出、附形式化的证明声称，尚未评审。原文还问相应极大函数的界是否只按对数增长，这个更精细的形式只见于同一份手稿，形式化没有覆盖，仍按未解决计。整篇记部分解决。

| 子问题 | 状态 | 进展 |
|---|---|---|
| Kakeya 集猜想（n ≥ 4） | 有解决声称，待确认 | OpenAI 2026 年 10 月 26 日公布手稿，声称证明一切维数的局部光滑化猜想，推论 9.1 给出每个 Kakeya 集的维数是 n；「维数为 n」这一结论本身写进了 Lean 形式化。Kulkarni 2026 年 11 月的预印本称它完全解决了 Kakeya 猜想。没有评审发表。在此之前四维以上只有下界改进，2026 年 3 月 Guth 的综述仍称 n ≥ 4 开放。 |
| 三维 Kakeya 集猜想（n = 3，原文未单独点名） | 已解决 | 王虹与 Joshua Zahl 证明，2025 年 2 月贴出。先证「黏性」（在各个尺度上近似自相似）的情形（J. Amer. Math. Soc. 39 卷，2026 年，515–585 页），再证明最坏的情形必定是黏性的。Guth 在布尔巴基讨论班的综述和 Hickman 的综述都写明三维已经解决。 |
| Kakeya 极大函数的对数界（n ≥ 3） | 未解决 | 没有查到已确认的解决。Zahl 2026 年的综述说，三维集合猜想的证明方法要用到极大函数猜想上还有几处障碍，连带 δ^{−ε} 损失的三维形式当时也未解决。OpenAI 的同一份手稿写出了对数幂的上界：固定单位长、宽 δ 的管子，推论 9.1 和式 (9.7) 给出幂次 4/p_c = 2(n−1)/n。但它的 Lean 形式化只证了较弱的 δ^{−ε} 损失，手稿没有具名的人核对，对数形式也没有查到别人复述，所以不够「有解决声称」的门槛。 |

**目前进展到哪一步**：（1）三维：王虹–Zahl 2025 年证明，已被综述当作定理；Guth–Wang–Zahl 2026 年 1 月给出简化证明。（2）四维以上的维数猜想：OpenAI 手稿声称全部解决（由局部光滑化推出），维数结论有 Lean 形式化；Xiangyu Wang 2026 年 11 月的说明性预印本重写了核心证明，Kulkarni 把它当作已解决。还缺评审发表、或领域学者的综述写明已解决，以及对形式化命题的独立复核；做到后这一条应改为已解决。（3）极大函数：带 δ^{−ε} 损失的通行形式有形式化的证明声称；原文问的对数幂形式只有手稿。若对数形式得到具名专家核对或形式化，这一条应改为有解决声称，整篇随之改为有解决声称；三条都确认后整篇为已解决。

**来源**

- [Wang, Zahl: Volume estimates for unions of convex sets, and the Kakeya set conjecture in three dimensions (arXiv:2502.17655)](https://arxiv.org/abs/2502.17655)（2025）：一手来源：三维情形。
  > As a consequence, we prove that every Kakeya set in $\mathbb{R}^3$ has Minkowski and Hausdorff dimension 3.
- [Wang, Zahl: Sticky Kakeya sets and the sticky Kakeya conjecture（J. Amer. Math. Soc. 39 (2026), 515–585）](https://arxiv.org/abs/2210.09581)（2022）：三维证明的第一部分，已评审发表。
  > There is a special class of Kakeya sets, called sticky Kakeya sets.
- [Guth: The Kakeya conjecture in R³ [after Hong Wang and Joshua Zahl]（Séminaire Bourbaki 1251，2026 年 3 月）](https://www.bourbaki.fr/TEXTES/Exp1251-Guth.pdf)（2026）：领域学者的综述：三维已解决。
  > Wang and Zahl (2025) proved the Kakeya conjecture in dimension 3.
- [Guth（同上）](https://www.bourbaki.fr/TEXTES/Exp1251-Guth.pdf)（2026）：2026 年 3 月时四维以上仍开放。
  > In dimension n ≥ 4, the conjecture is currently open.
- [Hickman: The Kakeya Conjecture: where does it come from and why is it important? (arXiv:2512.09842)](https://arxiv.org/abs/2512.09842)（2025）：另一位领域学者的综述：三维已解决。
  > In $\R^3$ it is much more difficult and was only recently resolved in a monumental and groundbreaking work of Hong Wang and Joshua Zahl.
- [Guth, Wang, Zahl: A streamlined proof of the Kakeya set conjecture in R³ (arXiv:2601.14411)](https://arxiv.org/abs/2601.14411)（2026）：三维的简化证明。
  > We present a streamlined and simplified proof of the Kakeya set conjecture in $\mathbb{R}^3$.
- [OpenAI: Local smoothing for the Euclidean wave equation（2026-10-25 手稿，推论 9.1）](https://raw.githubusercontent.com/openai/math/main/preprints/Local-smoothing-for-the-Euclidean-wave-equation-October-25-2026/paper.pdf)（2026）：一切维数的声称。
  > Every subset of Rn containing a unit line segment in each direction has Hausdorff dimension n.
- [OpenAI（同上，9.4 节）](https://raw.githubusercontent.com/openai/math/main/preprints/Local-smoothing-for-the-Euclidean-wave-equation-October-25-2026/paper.pdf)（2026）：手稿对「包含 x 的管子」这种极大函数给出对数幂上界（紧接着的式 9.7）。
  > For the Nikodym maximal function Nδ f (x), take the supremum of the same tube averages over all unit segments through x.
- [OpenAI math 仓库：第 079 组结果的 Lean 形式化范围说明](https://raw.githubusercontent.com/openai/math/main/lean/docs/079.md)（2026）：形式化覆盖维数结论，极大函数只到 δ^{−ε} 损失。
  > The Kakeya maximal operator satisfies an $L^n$ bound with loss $\delta^{-\varepsilon}$ for every $\varepsilon>0$ at tube radii $0<\delta\le 1$. Every subset of $\mathbb R^n$ containing a unit segment in each direction has Hausdorff dimension $n$.
- [Zahl: A Survey of the Kakeya Conjecture, 2000–2025（SIAM 会议文集，2026）](https://epubs.siam.org/doi/10.1137/25M1805965)（2026）：极大函数猜想在三维也没有随集合猜想一起解决。
  > There appear to be several obstructions preventing the arguments in [51, 50, 52] from being adapted to solve the Kakeya maximal function conjecture in
- [OpenAI 公告（2026-10-26）](https://openai.com/index/building-scientific-understanding-with-academic-communities/)（2026）：公司公告里的声称。
  > Our models produced a proof of the local smoothing conjecture in every dimension and therefore also resolve the Kakeya conjecture and Stein’s restriction conjecture in all dimensions.
- [Kulkarni: A Kakeya estimate for sticky sets using a planebrush (arXiv:2611.41538)](https://arxiv.org/abs/2611.41538)（2026）：作者以外的学者把它当作已解决（预印本）。
  > Because local smoothing implies the Kakeya conjecture, that manuscript resolves the Kakeya conjecture in full.
- [Xiangyu Wang: OpenAI's proof of the local smoothing conjecture: A harmonic analytic perspective (arXiv:2611.30274v2)](https://arxiv.org/pdf/2611.30274)（2026）：另一位学者重写核心证明。
  > OpenAI’s proof [21, Sections 2–7 and Appendix A] hinges on Theorem 1.2.
- [维基百科：Kakeya set](https://en.wikipedia.org/wiki/Kakeya_set)（2026）：百科条目仍称四维以上开放。
  > The Kakeya conjecture states that Besicovitch sets in n-dimensional space must have Hausdorff dimension n; it remains open for n>3.

备注：整篇「部分解决」只靠三维情形撑着。它算原文自己提出的未决问题：原文说除 n = 2 外猜测「还没有彻底解决」，三维是其中有自己名字的情形，原文未单独点名；若不接受单列，主猜想仍可凭这一有名字的情形记部分解决，整篇档位不变。三维的主论文没有查到期刊发表，记 solved 走的是「领域学者的综述写明已解决」这条路（Guth 是后来简化证明的合作者，Hickman 不是）。四维以上记 claimed 占门槛 (b)：Lean 说明页写明维数结论在内；手稿署名是机构，不占 (a)；Kulkarni 的引用才贴出三周多，不靠 (c)。命题文件 LocalSmoothing.lean 的定理陈述没有读到（缓存在小于号处截断），依据的是范围说明页；我没有编译，也没有查到第三方重放。极大函数一条取严：带对数的核心估计不在形式化范围内（范围说明页只提到 δ^{−ε} 损失），手稿又没有具名的人核对。另一种读法：Xiangyu Wang 的说明重写了带对数的核心估计，由它到极大函数是经典的对偶论证，若承认为复述，则这条记 claimed，整篇变成有解决声称；但那份说明贴出约一个月，又没有写到极大函数，没有采用。核查者自己的推断，未经人核对：原文的 K_N 对所有尺度 h 取上确界，手稿的式 (9.7) 是固定单位长的管子，两者不完全相同，从后者到前者还要处理尺度，我没有查到出处。原文说 Minkowski 维数的进展「几乎同步」「不再赘述」，没有单列；三维结果和手稿都包括它。开头的投针问题是背景。末句「现有的方法仍然不足以解决 Kakeya 问题」与猜想是同一问题。来源性质：手稿和公告来自 OpenAI 公司；Xiangyu Wang 的说明声明用过 ChatGPT 和 Claude 协助写作（核查者是 Claude）。2025 年还有自称用「量子化方向空间」证明高维的 preprints.org 稿件，只见检索摘录，没有采用。

---

本记录由 AI 起草，未经领域专家逐条核对，结论以所引的原始文献为准。

记录文件：[`data/status/math/124.json`](../data/status/math/124.json)。发现错误或有新进展，请提 issue 或直接改记录文件发 PR，见 [CONTRIBUTING.md](../CONTRIBUTING.md)。
