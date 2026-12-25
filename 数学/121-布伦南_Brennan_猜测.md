# 布伦南 (Brennan) 猜测

The Brennan Conjecture

《10000 个科学难题·数学卷》第 121 篇。原文不在本仓库，下面是核查记录。

> **现状**：有解决声称，待确认（核查日期 2026-12-25，把握 high）

把平面上一个没有洞的区域保持角度地变到单位圆盘里，这种变换叫共形映射。区域边界可以非常曲折，变换在边界附近的伸缩率会忽大忽小。原文问的 Brennan 猜测说：不管区域多坏，伸缩率（导数的绝对值）的 p 次方在区域上的积分，对 4/3 与 4 之间的每个 p 都有限。原文记载成书时只证到 p 小于 3.422。2026 年 10 月 OpenAI 公布了一份由模型写出的完整证明，附有形式化；同月四位研究这一问题多年的专家核查后，用短得多的论证证出了更强的结论。到核查日这些都还是预印本，没有查到期刊发表或评审论文的引用，所以记「有解决声称」。

**声称的解法**：对共形映射 f 和平面上的点 ξ，考虑圆盘上的函数「(1−|z|²) 的 k 次方除以 |f(z)−ξ|」。它的对数是上调和的，极大值点与鞍点的个数之差可以数出来；这里只用到 f 整体上是一对一的，所以至多有一个极点。把这个计数对高度和 ξ 积分，得到带符号面积的不等式，再推出导数积分平均的增长上界，在 t = −2 处正好是猜测要的值。OpenAI 的原稿另外还用了概率构造和转移算子，四位专家认为这些步骤正确但多余。

- 结果：声称猜测成立：对平面上边界多于两点的单连通区域到单位圆盘的任何共形映射，导数的 p 次方对一切 4/3 < p < 4 可积；等价地，单叶函数的通用积分平均谱满足 B(−2) = 1。Binder 等人还证明有界单叶函数的谱 B_b(t) ≤ t²/4（−2 ≤ t ≤ 2），在 −2 与 2 之间除 t = 0 外严格小于。
- 作者与年份：OpenAI（手稿只署机构名，由未具名的内部模型写出）；Ilia Binder、Oleg Ivrii、István Prause、Stanislav Smirnov（独立核查并给出更短的证明），2026

**目前进展到哪一步**：（1）成书时的真实纪录比原文写的稍好：Hedenmalm–Shimorin（2005 年发表）把 B(−2) 的上界从 Bertilsson 的 1.547 压到 1.218，Sola 压到 1.206，猜测要的是 1。（2）特殊情形：2024 年 Aleman–Kouroupis 证明了能嵌入连续半群的单叶函数满足猜测。（3）完整证明：OpenAI 手稿（落款 2026 年 9 月 24 日，10 月公开）附 Lean 命题，其中直接写出了 4/3 < s < 4 的可积性；Binder–Ivrii–Prause–Smirnov 的预印本（10 月 16 日，第 2 版 12 月 4 日）称原论证的推导正确而有多余，并给出短证明；Kumar 2026 年 12 月的预印本把后者的定理当作已成立的结果使用；MathWorld 已把它列入已解决问题，维基百科条目仍写「未经核实」。（4）还缺：期刊评审发表，或评审论文、领域学者的综述把它当作既成定理。出现其中一项就应改为「已解决」。

**来源**

- [Binder, Ivrii, Prause, Smirnov: Brennan's Conjecture and the Universal Integral Means Spectrum (arXiv:2610.23853v2)](https://arxiv.org/pdf/2610.23853)（2026）：四位专家写明猜测已被证明。
  > Two OpenAI preprints released in October 2026 presented a dramatic advance: Brennan’s conjecture was proved, while Kraetzer’s conjecture (1.4) was shown to be false at t = −1.
- [Binder 等（同上，1.2 节末）](https://arxiv.org/pdf/2610.23853)（2026）：专家对 OpenAI 原稿的核查意见。
  > the AI proofs contain a significant number of derivations that, while correct, are redundant and do not seem to contribute to either the strength or clarity of the results.
- [Binder 等（同上，定理 1.1）](https://arxiv.org/pdf/2610.23853)（2026）：独立写出的更短、更强的证明。
  > we realized that many of the arguments were redundant, and arrived at a stronger result with a much shorter and clearer argument:
- [Binder 等（同上，1.1 节）](https://arxiv.org/pdf/2610.23853)（2026）：猜测与谱值 B(−2)=1 的关系。
  > For instance, the upper estimate in Brennan’s conjecture reduces to the statement B(−2) = 1
- [OpenAI: Brennan's conjecture and sharp inverse-square integral means（2026-09-24 手稿）](https://raw.githubusercontent.com/openai/math/main/preprints/Brennans-conjecture-and-sharp-inverse-square-integral-means-September-24-2026/paper.pdf)（2026）：一手来源：最早的完整证明声称。
  > We prove Brennan’s conjecture: if a simply connected plane domain admits a conformal bijection φ onto the unit disk, then |φ′ |s is area-integrable for every 4/3 < s < 4.
- [OpenAI math 仓库：第 072 组结果的 Lean 形式化范围说明](https://raw.githubusercontent.com/openai/math/main/lean/docs/072.md)（2026）：附有 Lean 形式化。
  > The following describes the scope of the Lean formalization related to the following accompanying paper(s):
- [OpenAI math 仓库：Brennan.lean（形式化的命题）](https://raw.githubusercontent.com/openai/math/main/lean/ComparatorChallenges/Brennan.lean)（2026）：形式化的命题就是原文的可积性结论。
  > ∀ s : ℝ, 4 / 3 < s → s < 4 → IntegrableOn (fun z => ‖deriv φ z‖ ^ s) W volume
- [Kumar: Carleson-Square Tests for Shimorin's Formulation of Brennan's Conjecture (arXiv:2612.20435)](https://arxiv.org/pdf/2612.20435)（2026）：作者以外的学者沿用（也是预印本，才贴出 12 天）。
  > OpenAI [12] gave a proof of the area-integrability assertion, and Binder, Ivrii, Prause and Smirnov [2] subsequently gave a shorter argument. We invoke that conclusion after establishing Theorem 1.1
- [MathWorld: Brennan's Conjecture](https://mathworld.wolfram.com/BrennansConjecture.html)（2026）：百科条目已列为已解决。
  > OpenAI (2026) proved the conjecture. Binder et al. (2026) checked the argument and gave a shorter proof.
- [维基百科：Brennan conjecture](https://en.wikipedia.org/wiki/Brennan_conjecture)（2026）：另一百科条目仍写未经核实。
  > However, in September 2026, OpenAI authored a preprint claiming the conjecture as true; this result is unverified.
- [Binder 等（同上，表 1）](https://arxiv.org/pdf/2610.23853)（2026）：表 1 中成书前最好的上界（同表列 Bertilsson 1.547、Hedenmalm–Shimorin 1.218）。
  > 2006          Sola [45]                1.206            Uses the first three terms of the norm expansion.
- [Aleman, Kouroupis: Brennan's conjecture holds for semigroups of holomorphic functions (arXiv:2409.15074)](https://arxiv.org/abs/2409.15074)（2024）：成书后的特殊情形。
  > we give a short proof of Brennan's conjecture in the special case of continuous semigroups of holomorphic functions.

备注：判法：三条门槛都占。(a) Binder 等四位具名专家给出自己写的完整证明，并声明成文没有用 AI；(b) OpenAI 的证明附 Lean 形式化，Brennan.lean 的命题我读过，用 Mathlib 的标准对象直接写出了原文的可积性结论（文件里证明处写 sorry 是比对用的命题文件，设计如此；我没有自己编译，也没有查到这一条的第三方重放）；(c) Kumar 沿用，但才贴出 12 天，不靠它。四位专家的预印本第 1 版到核查日十周，不属于「近几周」。没有记 solved：没有查到期刊发表，也没有评审论文或领域学者的综述把它当定理用；MathWorld 是百科条目，不算领域学者维护的问题列表，它与维基百科的说法还不一致。把握记高，指「有完整声称、尚未正式确认」这一档证据充分。来源性质：OpenAI 一方是公开仓库里的手稿，仓库自称这些稿件是原始研究数据；专家一方是具名论文。文中有的地方说 OpenAI 的稿件 10 月 5 日发布，手稿落款 9 月 24 日。基线：原文说 Bertilsson 的 3.422「是目前最好的结果」，其实 2005–2006 年已有更好的上界（见 Binder 等的表 1），但都没有到 4，不影响判定。

---

本记录由 AI 起草，未经领域专家逐条核对，结论以所引的原始文献为准。

记录文件：[`data/status/math/121.json`](../data/status/math/121.json)。发现错误或有新进展，请提 issue 或直接改记录文件发 PR，见 [CONTRIBUTING.md](../CONTRIBUTING.md)。
