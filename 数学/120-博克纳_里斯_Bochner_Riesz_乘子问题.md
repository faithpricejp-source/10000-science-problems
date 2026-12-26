# 博克纳-里斯 (Bochner-Riesz) 乘子问题

Bochner-Riesz Multiplier Problem

《10000 个科学难题·数学卷》第 120 篇。原文不在本仓库，下面是核查记录。

> **现状**：未解决（核查日期 2026-12-25，把握 medium）

把一个多元函数拆成各种频率的波，只保留频率落在一个球内的部分，再在球的边缘做一点平滑，得到的近似叫博克纳–里斯平均。问题是：平滑多少，这个近似才在平均意义上（或在几乎每一点上）回到原来的函数。平面上的平均意义问题 1972 年已解决，三维以上当时未解决。2026 年 10 月 OpenAI 公布一份由模型写出的手稿，声称证明了更强的「局部光滑化猜想」，由它推出一切维数的博克纳–里斯猜想，后者有 Lean 形式化；还没有期刊评审，所以这一条记「有解决声称」。原文同时讲的「几乎每一点收敛」问题，对可积指数小于 2 的函数仍然开放，整篇因此记未解决。

| 子问题 | 状态 | 进展 |
|---|---|---|
| Bochner–Riesz 猜想（n ≥ 3） | 有解决声称，待确认 | 有解决声称。OpenAI 2026 年 10 月 25 日的手稿声称证明一切维数 n ≥ 2 的局部光滑化猜想，其定理 10.1 给出 Bochner–Riesz 平均在整个猜想范围（严格不等式）内有界。仓库说明写明 Lean 形式化包含对半径一致的 Bochner–Riesz 乘子界。此前 9 月 24 日另有一份只处理三维的 OpenAI 手稿。Xiangyu Wang 2026 年 11 月的预印本重写了局部光滑化的证明。没有期刊评审。在此之前的确认进展只是扩大 p 的范围。 |
| 点态收敛（几乎处处收敛），1 < p < 2 的情形 | 未解决 | 仍然开放。平面上 Li 与 Wu 的论文（2024 年贴出，已被 Duke Math. J. 接收，尚无卷期）证明 5/3 ≤ p ≤ 2 时 Tao 的猜想成立；Kim 的论文（Forum Math. Sigma 2025）改进了二、三维的充分条件。2026 年 12 月 24 日 Guo 与 Wang 的预印本称平面上 1 < p ≤ 4/3 也成立，刚贴出两天；即使成立，这两份结果之间平面上 4/3 < p < 5/3 仍缺。Lai 与 Liu 12 月 19 日贴出的稿件声称平面上 1 < p < 2 全段成立，页面标注只有部分内容经人核对，不据此改档。Li 与 Wu 的论文（2026 年 4 月第 3 版）写明 n ≥ 4 没有任何非平凡的肯定结果。OpenAI 手稿的极大估计只覆盖 p ≥ 2。 |

**目前进展到哪一步**：（1）平均意义的猜想：OpenAI 手稿（2026-10-25）声称在一切维数的严格范围内成立。已有的确认：仓库说明称 Lean 形式化覆盖 Bochner–Riesz 乘子界；Wang 的说明性预印本从调和分析角度重写证明，并写明局部光滑化推出 Bochner–Riesz；Kulkarni 2026 年 11 月的预印本直接说该手稿「证明」了局部光滑化猜想；而 Beltran、Roos、Seeger 的稿件只说它「声称」给出机器生成的证明。还缺：期刊评审发表，或评审论文、领域学者的综述把它当作既成定理使用；维基百科条目（2026 年 11 月）写明尚未经过学术评审。做到后这一条应改记已解决。（2）此前的部分进展：Guo、Wang、Zhang 2022 年的论文扩大了高维的 p 范围；Gan、Jing、Wu 2021 年把三维 Stein 平方函数和极大 Bochner–Riesz 估计推进到 p ≥ 3.25。（3）极大算子 p ≥ 2：OpenAI 手稿定理 10.1 声称在整个猜想范围有界，形式化说明没有列出极大算子这一条。（4）点态收敛 p < 2：平面上已知 5/3 ≤ p ≤ 2（Li–Wu，已被 Duke Math. J. 接收），1 < p ≤ 4/3 有 2026 年 12 月 24 日贴出的预印本，中间一段和三维以上仍缺。Lai、Liu 2026 年 12 月 19 日贴出的稿件（hexagon:2612.04362）声称平面上 1 < p < 2 全段的极大估计成立，若属实就补上中间一段、闭合二维情形；页面标注只有部分内容经人核对，贴出才几天，不据此改档。

**来源**

- [OpenAI: Local smoothing for the Euclidean wave equation（2026-10-25 手稿）](https://raw.githubusercontent.com/openai/math/main/preprints/Local-smoothing-for-the-Euclidean-wave-equation-October-25-2026/paper.pdf)（2026）：一手来源：由局部光滑化推出 Bochner–Riesz 猜想的声称。
  > We deduce the Bochner–Riesz conjecture, maximal estimates for these means
- [OpenAI（同上，第 10 节）](https://raw.githubusercontent.com/openai/math/main/preprints/Local-smoothing-for-the-Euclidean-wave-equation-October-25-2026/paper.pdf)（2026）：p ≥ 2 的几乎处处收敛在严格范围内成书前（1988 年）已解决。
  > almost everywhere convergence at the strict orders below was proved by Carbery, Rubio de Francia and Vega
- [OpenAI math 仓库：第 079 组结果的 Lean 形式化范围说明](https://raw.githubusercontent.com/openai/math/main/lean/docs/079.md)（2026）：形式化覆盖 Bochner–Riesz 乘子界的严格范围（门槛 (b)）。
  > The formalization also gives uniform Bochner–Riesz multiplier bounds, spherical extension estimates, and Stein square-function bounds in their strict ranges.
- [OpenAI: Bochner–Riesz multipliers in three dimensions（2026-09-24 手稿）](https://raw.githubusercontent.com/openai/math/main/preprints/Bochner-Riesz-Multipliers-in-Three-Dimensions-September-24-2026/Bochner-Riesz-Multipliers-in-Three-Dimensions-September-24-2026.pdf)（2026）：较早的三维手稿，另一条论证路线。
  > We prove the three-dimensional Bochner–Riesz conjecture in its strict-order formulation.
- [Xiangyu Wang: OpenAI's proof of the local smoothing conjecture: A harmonic analytic perspective (arXiv:2611.30274v2)](https://arxiv.org/pdf/2611.30274)（2026）：作者以外的学者复述证明；局部光滑化推出 Bochner–Riesz 是已发表的已知蕴含。
  > It implies the Bochner– Riesz conjecture [8, Proposition 39]
- [Kulkarni: A Kakeya estimate for sticky sets using a planebrush (arXiv:2611.41538)](https://arxiv.org/abs/2611.41538)（2026）：另一位学者把手稿当作证明引用（预印本）。
  > A recent manuscript released by OpenAI proves Sogge's local smoothing conjecture in all dimensions.
- [Beltran, Roos, Seeger: A note on endpoint Bochner–Riesz estimates（Seeger 主页稿，无日期，文中提到 2026 年 10 月）](https://people.math.wisc.edu/~aseeger/papers/iwota-note.pdf)（2026）：领域专家的说法是「声称」，没有当作既成定理；[29] 即 OpenAI 的局部光滑化手稿。
  > In October 2026, a manuscript [29] claimed a machine-generated proof of the conjecture in all dimensions
- [Wikipedia: Local smoothing conjecture](https://en.wikipedia.org/wiki/Local_smoothing_conjecture)（2026）：截至 2026 年 11 月尚未评审。
  > the claim has not gone through academic review
- [Li, Wu: On almost everywhere convergence of planar Bochner-Riesz means (arXiv:2407.20887v3, 2026-04-01；2024 年首贴，已被 Duke Math. J. 接收)](https://arxiv.org/pdf/2407.20887)（2026）：平面点态收敛、p < 2 的主要进展；Conjecture 1.2 是 Tao 的极大算子猜想。
  > Theorem 1.3. Conjecture 1.2 is true when n = 2 and 5/3 ≤ p ≤ 2.
- [Li, Wu（同上）](https://arxiv.org/pdf/2407.20887)（2026）：到这一版为止，n ≥ 4、p < 2 时没有非平凡的肯定结果。
  > for higher dimensional cases when n ≥ 4, no affirmative
- [Duke Mathematical Journal: Accepted Papers（无日期，2026-12-26 抓取）](https://projecteuclid.org/journals/dmj/duke-mathematical-journal/acceptedpapers)（2026）：Li–Wu 的论文在该刊已接收、尚未分配卷期的列表上。
  > On almost everywhere convergence of planar Bochner-Riesz means Xiaochun Li , Shukun Wu
- [Guo, Wang: A sharp L^{4/3} estimate for the maximal Bochner–Riesz operator in the plane (arXiv:2612.40130, 2026-12-24)](https://arxiv.org/abs/2612.40130)（2026）：最新预印本，只覆盖平面上 p ≤ 4/3，说明其余部分仍缺。
  > settling a conjecture of Tao for $1<p\le\frac43$
- [Lai, Liu: Sharp bounds for planar maximal Bochner–Riesz means below L_2 (hexagon:2612.04362v1, 2026-12-19)](https://hexagonmath.org/2612.04362v1)（2026）：摘要声称平面上 1 < p < 2 全段的极大估计；平台标注只有部分内容经人核对，只当进展线索。
  > Some parts of this contribution, but not all, have been checked and understood by a human.
- [Kim: Weighted decoupling estimates and the Bochner-Riesz means (arXiv:2406.03741; Forum Math. Sigma 13 (2025) e167)](https://arxiv.org/abs/2406.03741)（2024）：二、三维点态收敛的部分进展（已发表）。
  > we give an improved sufficient condition for almost everywhere convergence of the Bochner-Riesz means of arbitrary $L^p$ functions for $1<p<2$ in dimensions 2 and 3
- [Guo, Wang, Zhang: A dichotomy for Hörmander-type oscillatory integral operators (arXiv:2210.05851)](https://arxiv.org/abs/2210.05851)（2022）：高维范围的部分进展。
  > This gives new progress on the Fourier restriction problem and the Bochner-Riesz problem.
- [Gan, Jing, Wu: New bounds for Stein's square function in R³ (arXiv:2104.14731)](https://arxiv.org/abs/2104.14731)（2021）：三维极大算子 p ≥ 3.25 的部分进展。
  > As an application, it improves the maximal Bochner-Riesz conjecture to the same range of $p$.

备注：第一条为什么记 claimed：手稿只署机构名 OpenAI，不靠门槛 (a)；靠门槛 (b)，仓库说明写明形式化包含 Bochner–Riesz 乘子界。核查者只读了说明页和 Lean 命题文件里的定义（bochnerRiesz 按傅里叶乘子 (1−|ξ|²/R²)_+ 写出），没有编译，也没有查到第三方重放；没有具名的人声明核对过手稿全文；命题文件在缓存里从小于号处被截断，主定理的完整命题没有读到。不记 solved：没有期刊论文，引用者都是预印本。同卷 122 篇用的是同一份手稿，判法一致。
点态收敛为什么单列：原文写「现回到 Bochner-Riesz 平均的点态收敛问题」，并说 a ≤ (n−1)/2 时「目前只知道部分结果」，与题目直接有关，且由它自己的极大算子猜想描述。两种读法：若把 p ≥ 2 与 p < 2 合成一条，p ≥ 2 的几乎处处收敛成书前就有答案，未决的正是 p < 2，结论不变。
若认为本篇只问平均意义的猜想（题名「乘子问题」），整篇会变成 claimed；按规程，原文自己说只知道部分结果的都要有子问题，所以取较严的一档。
极大算子在 p ≥ 2 的 L^p 有界性（原文讲 Carbery、Christ、S. Lee 的那几段）没有单列：它是研究点态收敛的工具，而 p ≥ 2 的点态收敛已由 1988 年的结果解决；OpenAI 手稿对它的声称写进 frontier。
R. Fefferman 熵空间猜想原文自己写明已解决，不列。a = 0 的圆盘猜测成书前已否定，不列。
平面上 4/3 < p < 5/3 仍缺（不计 Lai–Liu 未核对完的稿件），是核查者把 Guo–Wang 的范围（p ≤ 4/3）和 Li–Wu 的范围（5/3 ≤ p ≤ 2）相对照得出的；Guo–Wang 的引言称 Tao 猜想在 5/3 ≤ p ≤ 2 由 Li 与 Wu 证明，他们自己证 1 < p ≤ 4/3。
Tao 的极大算子猜想在 Li–Wu 论文里的表述是 λ > max{0, (2n−1)/(2p) − n/2}，与原文转述的 Tao 1998 年必要条件一致。
原文 a_p 印作 (|1/p−1/2|−1/2)_+；通行写法是 (n|1/p−1/2|−1/2)_+，漏了因子 n，陈述按通行写法写。
来源性质：手稿和形式化来自 OpenAI 公司，不是经评审的论文。两份手稿 2026 年 12 月仍列在仓库目录里，各自的 README 没有撤回说明。Xiangyu Wang 的说明稿声明，准备时在作者指导下用过 ChatGPT 和 Claude 扩写解释、编辑行文；核查者自己也是 Claude，照此说明利益关系。
Fang、He、Li 的《Maximal cone multipliers: sharp L^p estimates in R^3 and beyond》（Math. Ann. 395 (2026)）按检索摘录讲的是锥乘子的极大算子；摘录里另有一句说 n ≥ 4 时把问题「完全解决」于某个范围，没有读到完整摘要（Springer 与 doi.org 都返回 503），不能排除它对高维点态收敛有推论。
原文说 Carbery、Rubio de Francia、Vega 证明的是 a = 0 时的点态收敛，而 OpenAI 手稿引用他们的结果时说的是严格阶（a 大于临界阶）。Guo–Wang 的预印本 12 月 24 日贴出，只当线索。
二审后补记（2026-12-26）：GPT 二审把 Li–Wu 的结果当作有名字的情形，判几乎处处收敛一条为部分解决，整篇因此判部分解决。这里维持未解决：它只覆盖平面上 5/3 ≤ p ≤ 2 这一段指数，二维情形也没有闭合；Gemini 二审同判未解决。对这一判法不利的一点：Li–Wu 自己在引言里称定理 1.3 是对 Tao 猜想的 "a partial resolution"。Li–Wu 已被接收，依据是该刊 Accepted Papers 列表，页面没有日期，也还没有卷期和 DOI。
Lai–Liu 的稿件用 ChatGPT 协助探索和推导，作者声明对数学论证负责，但平台标注只有部分内容经人核对；若日后核实，二维情形就闭合，几乎处处收敛一条要重判。

---

本记录由 AI 起草，未经领域专家逐条核对，结论以所引的原始文献为准。

记录文件：[`data/status/math/120.json`](../data/status/math/120.json)。发现错误或有新进展，请提 issue 或直接改记录文件发 PR，见 [CONTRIBUTING.md](../CONTRIBUTING.md)。
