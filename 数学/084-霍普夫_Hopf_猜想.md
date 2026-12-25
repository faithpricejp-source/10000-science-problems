# 霍普夫 (Hopf) 猜想

Hopf's Conjecture

《10000 个科学难题·数学卷》第 84 篇。原文不在本仓库，下面是核查记录。

> **现状**：未解决（核查日期 2026-12-25，把握 high）

原文讲的霍普夫猜想说：一个封闭的偶数维（2n 维）弯曲空间，如果处处不向外鼓（截面曲率非正），那么它的欧拉示性数（一个数「洞」的拓扑整数）的符号就被维数定死：(−1)^n χ ≥ 0；曲率处处为负时严格大于 0。二维、四维成立是早就知道的，六维及以上的一般情形到 2026-12-25 仍未解决，只在附加条件下（例如空间带 Kähler 结构）有证明。2026 年有几篇预印本给出「霍普夫猜想」的反例，那是正曲率的另一个猜想，与本文这一条无关。

**目前进展到哪一步**：（1）黎曼流形的一般情形：没有查到证明或反例的声称；Arapura 2026 年在 Oberwolfach 的报告说，除了一些已知情形，一般仍然开放。Kähler 情形由 Gromov、Eyssideux、Cao–Xavier、Jost–Zuo 证明，都在成书前。（2）推广到非球面（万有覆叠可缩）流形的 Chern–Hopf–Thurston 猜想：Deng 与 Wang 2024 年的预印本对基本群有几乎忠实线性表示的复射影流形给出证明。（3）L² 上同调的途径（Singer 猜想）：Huang 与 Yu 2026 年 7 月的预印本给出一个判据，把 L² 调和形式的消失化为它是否 L¹ 可积；OpenAI 2026 年 9 月的预印本声称证明了四维非球面流形的 Singer 猜想，而四维的霍普夫猜想本来就已知。（4）2026 年 12 月的几份新预印本：Peng 声称造出七维闭非球面 PL 流形，推翻一般的 Singer 猜想，并由此得到 14 维及以上偶数维的反例；定理只说流形是非球面的 PL 流形，没有说它带非正曲率的黎曼度量，也没有给出霍普夫猜想的反例。Choi 声称证明了 Gal 猜想，由此得到旗状 F_2 同调球面的 Charney–Davis 猜想（霍普夫猜想在一类非正曲率分片欧氏空间上的组合版本）。两份都才贴出不到两周。

**来源**

- [Arapura: Euler characteristics of nonpositively curved varieties，载 Oberwolfach Report 15/2026](https://publications.mfo.de/bitstream/handle/mfo/4471/OWR_2026_15.pdf?isAllowed=y&sequence=1)（2026）：上一句正是对 2d 维紧黎曼流形、负（非正）截面曲率下 (−1)^d χ(X) > 0（≥ 0）的陈述；2026 年仍称一般情形开放。
  > Various other cases are known, but it is still open in general.
- [Arapura（同上）](https://publications.mfo.de/bitstream/handle/mfo/4471/OWR_2026_15.pdf?isAllowed=y&sequence=1)（2026）：紧 Kähler 情形已证（成书前的结果，原文已述）。
  > it does hold when X is compact Kähler by work of Gromov [4] and extensions of his results by Eyssideux, Cao-Xavier, and Jost-Zuo.
- [Huang, Yu: L^1-Integrability of L^2-Harmonic Forms and the Hopf Conjecture (arXiv:2607.13917，2026-07)](https://arxiv.org/pdf/2607.13917)（2026）：2026 年仍把包含负曲率与非正曲率两条的 Hopf 猜想当作未决猜想。
  > This conjecture has since become a central problem in global differential geome
- [Huang, Yu（同上，摘要）](https://arxiv.org/abs/2607.13917)（2026）：L² 途径上的判据性进展。
  > We then prove that any $L^{2}$-harmonic form which is also $L^{1}$-integrable must vanish identically.
- [Deng, Wang: Linear Chern-Hopf-Thurston conjecture (arXiv:2405.12012)](https://arxiv.org/abs/2405.12012)（2024）：非球面推广在复射影、线性基本群情形的证明（预印本）。
  > We prove this conjecture when $X$ is a complex projective manifold whose fundamental group admits an almost faithful linear representation over any field.
- [OpenAI: math 仓库稿件目录（第 315 条）](https://raw.githubusercontent.com/openai/math/main/CONTENTS.md)（2026）：公司仓库公布的稿件，声称证明四维 Singer 猜想；不涉及六维以上的霍普夫猜想。
  > **315. The four-dimensional Singer conjecture.**
- [Peng: A seven-dimensional counterexample to the Singer conjecture (hexagon:2612.02336v1，2026-12-15)](https://hexagonmath.org/pdf/2612.02336v1)（2026）：声称推翻一般非球面流形的 Singer 猜想（预印本，刚贴出）；对象是 PL 流形，不是非正曲率黎曼流形。
  > In particular there are counterexamples in
every odd dimension at least seven and every even dimension at least fourteen.
- [Choi: Singer vanishing and Gal's conjecture (arXiv:2612.19833，2026-12-12)](https://arxiv.org/abs/2612.19833)（2026）：声称证明 Gal 猜想（预印本，刚贴出）。
  > we prove Gal's conjecture by showing that every flag $\F_2$-homology sphere has nonnegative $γ$-numbers.
- [Choi（同上，全文）](https://arxiv.org/pdf/2612.19833)（2026）：由 Gal 猜想推出旗状 F_2 同调球面的 Charney–Davis 猜想。
  > It also implies the Charney–Davis conjecture
- [Guo, Fang, Lu: A Metric with Positive Sectional Curvature on S^3×S^3 (arXiv:2609.11980)](https://arxiv.org/abs/2609.11980)（2026）：2026 年的反例针对正曲率一支，不是原文讲的非正曲率一支。
  > our result disproves the positive-curvature case of Hopf's sign conjecture.

备注：原文只有一个未决命题：不等式 (1) 及负曲率时的严格不等式，所以不拆子问题。「如果我们能在截面曲率的条件下证明除了中间的 L² 同调群其余都为零……也就得到了 Hopf 猜想的证明」是条件句，讲的是 Dodziuk–Singer 建议的途径，属于同一问题的一步，不另立。名字相近的问题要分清：正截面曲率蕴含正欧拉示性数的那一支，2026 年 9 月起有多份预印本给出反例（S^3×S^3 等），原文没有提这一支；Singer 猜想和 Chern–Hopf–Thurston 猜想讲的是更广的非球面流形。12 月的 Peng 和 Choi 两份稿件都才贴出不到两周，没有核对证明，只写进进展；Peng 的定理只说流形是 PL、非球面的，没有提非正曲率度量；它是否带这种度量我没有查到，不能断定没有。Arapura 的报告末句用的是 Oberwolfach 报告（非逐篇评审），但出自该方向的学者。维基百科条目写「六维及以上仍开放」，但该条目对正曲率一支还没有写入 2026 年的反例，时效存疑，未作证据。OpenAI 的四维 Singer 稿件来源是公司自己的仓库，不是评审论文，仓库目录只读了摘要；它不改变本条判定。

---

本记录由 AI 起草，未经领域专家逐条核对，结论以所引的原始文献为准。

记录文件：[`data/status/math/084.json`](../data/status/math/084.json)。发现错误或有新进展，请提 issue 或直接改记录文件发 PR，见 [CONTRIBUTING.md](../CONTRIBUTING.md)。
