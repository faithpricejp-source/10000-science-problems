# 波利亚 (Pólya) 猜测

Pólya Conjecture

《10000 个科学难题·数学卷》第 150 篇。原文不在本仓库，下面是核查记录。

> **现状**：未解决（核查日期 2026-12-25，把握 high）

一面鼓的形状决定它能发出哪些频率。区域 Ω 上 Laplace 算子的特征值就相当于这些频率的平方，按大小排成一列。Weyl 1912 年证明：排在很后面的特征值近似等于一个只与面积（体积）有关的公式。Pólya 1954 年猜想：边界固定（Dirichlet 条件）时，每一个特征值都不小于这个公式的值，而不只是近似；边界自由（Neumann 条件）时不等号反过来。对一般区域两半都还没有证明，也没有反例。成书后的进展是逐类区域验证：圆盘和各维球（2023 年发表）、圆环等。2026 年 10 月和 12 月的预印本称，平面上所有没有洞的有界区域两半都成立（自由边界另要求边界足够规则），并附机器检查过的形式化证明，但尚未经评审，而且不包括有洞的平面区域和高维区域。

| 子问题 | 状态 | 进展 |
|---|---|---|
| Pólya 猜测（Dirichlet 边值） | 未解决 | 对一般区域仍开放。已证的是一类一类的具体区域：圆盘、平面扇形、各维的球（Filonov、Levitin、Polterovich、Sher，2023 年发表），平面圆环（2026 年发表）。Tang 与 Wang 2026 年 10 月的预印本称对平面上一切有界单连通区域成立，附 Lean 形式化。对一般区域，Li–丘成桐 1983 年的系数 n/(n+2) 据 2026 年的几份预印本有了改进（平面上从 1/2 提高到 2/3），离猜想要的 1 还有距离。 |
| Pólya 猜测（Neumann 边值，不等式反向） | 未解决 | 对一般区域仍开放。成书后 Bucur 与 Henrot 证明 k=2 的情形对一切区域成立；圆盘与扇形的全部 k 由 Filonov 等四人证明（2023 年发表）；高维球、圆环、球壳有 2026 年的预印本。Tang 与 Wang 2026 年 12 月的预印本称对平面上一切有界单连通 Lipschitz 区域成立。 |

**目前进展到哪一步**：（1）圆盘：Filonov、Levitin、Polterovich、Sher 证明 Pólya 猜测对圆盘两种边值都成立，是第一个得到验证的不能铺满平面的平面区域；同一论文还证明了任意平面扇形，以及各维球的 Dirichlet 情形（Invent. Math. 2023）。（2）平面圆环的 Dirichlet 情形已于 2026 年发表；高维球、圆环、球壳的 Neumann 情形有 2026 年的预印本。（3）平面单连通区域：Tang 与 Wang 2026 年 10 月 9 日的预印本称严格的 Dirichlet 不等式对一切有界单连通平面区域成立，12 月 9 日的预印本称 Neumann 情形对单连通 Lipschitz 区域成立，两者都登记了 Lean 形式化；Baur 2026 年 12 月的预印本用自己重新证过的步骤，对边界是可求长闭曲线的区域得到更强的等式。都还没有经过期刊评审。（4）一般区域的常数：Li–丘成桐的系数 n/(n+2) 在平面上是 1/2，Speciel 2026 年 10 月的预印本称可以改成 2/3。（5）Neumann 情形的低阶特征值：k=1（Szegő、Weinberger，成书前）和 k=2（Bucur、Henrot，成书后）对一切区域成立；Ji 2026 年 12 月的预印本称在 6 维以上对一段明确范围内的 k 成立。（6）仍缺：有洞的平面区域，以及三维以上的一般区域。

**来源**

- [Filonov, Levitin, Polterovich, Sher: Pólya's conjecture for Euclidean balls（Invent. Math. 234 (2023) 129–169；arXiv:2203.07696）](https://arxiv.org/abs/2203.07696)（2022）：成书后经评审的主要进展：圆盘、扇形、各维球。
  > In this paper, we prove Pólya's conjecture for the disk, making it the first non-tiling planar domain for which the conjecture is verified. We also confirm Pólya's conjecture for arbitrary planar sectors, and, in the Dirichlet case, for balls of any dimension.
- [Li-Yau type estimates for Dirichlet eigenvalues（Mao、Wang；arXiv:2612.10292v2，2026-12-21，引言）](https://arxiv.org/pdf/2612.10292)（2026）：2026 年 12 月的文献写明仍开放；式 (1.5) 同时包含 Dirichlet 和 Neumann 两半，对任意维的有界区域。
  > Today (1.5) is known as Pólya’s conjecture, and it still remains open.
- [同上](https://arxiv.org/pdf/2612.10292)（2026）：Neumann 情形 k=2 对一切区域成立的来源说明。
  > Bucur-Henrot’s result on the maximization of the second nonzero Neumann eigenvalue under the constraint of fixed volume
- [Wang, Xie: Improved Berezin–Li–Yau Bounds for Dirichlet Eigenvalues（arXiv:2611.01741，2026-11-01）](https://arxiv.org/pdf/2611.01741)（2026）：Dirichlet 情形对一般区域仍开放。
  > This remains open for general domains.
- [Tang, Wang: Strict Dirichlet Pólya Inequality for Simply Connected Planar Domains（arXiv:2610.13139，2026-10-09）](https://arxiv.org/abs/2610.13139)（2026）：平面单连通区域的声称，未经评审。
  > We establish the strict Dirichlet Pólya inequality on every bounded simply connected planar domain.
- [Tang, Wang（同上，正文）](https://arxiv.org/pdf/2610.13139)（2026）：作者报告 Dirichlet、Neumann 两个定理都有登记过的形式化证明。
  > have been formalized in Lean 4. Their formalizations have been verified and registered in the Palomar Registry
- [Tang, Wang: Strict Neumann Pólya Inequality for Simply Connected Planar Lipschitz Domains（arXiv:2612.14211，2026-12-09）](https://arxiv.org/abs/2612.14211)（2026）：Neumann 情形的对应声称，未经评审。
  > on every bounded simply connected Lipschitz planar domain
- [Baur: Exact Weyl formula for rectifiable Jordan domains（arXiv:2612.01944，2026-12-01）](https://arxiv.org/pdf/2612.01944)（2026）：另一位作者自带证明的预印本，覆盖边界可求长的 Jordan 区域，并把不等式归功于 Tang–Wang。
  > Since the eigenphases are positive, the exact Weyl formula (1.6) directly implies Pólya’s inequality (1.1) for rectifiable Jordan domains.
- [MathWorld: Pólya Eigenvalue Conjecture（无日期，引到 2026-12-14 的文献）](https://mathworld.wolfram.com/PolyaEigenvalueConjecture.html)（2026）：该句紧接在 Tang–Wang 两项结果之后，说明即使接受它们，一般情形仍开放。
  > The general conjecture remains open.
- [Speciel: Planar Dirichlet eigenvalue bounds from a trace identity（arXiv:2610.05636，2026-10-05）](https://arxiv.org/abs/2610.05636)（2026）：平面一般有界开集的常数从 1/2 提高到 2/3 的声称。
  > which is two thirds of the bound conjectured by Pólya
- [Ji: On Pólya's Conjecture and the Optimization of Neumann Eigenvalues（arXiv:2612.21744v2，2026-12-15）](https://arxiv.org/pdf/2612.21744)（2026）：Neumann 情形逐类区域的进展。
  > The Neumann case for higher-dimensional balls was subsequently settled in [10, 20]. Strict Neumann inequalities have also been proved for planar annuli [6] and spherical shells in dimensions n ≥ 2 [21].
- [Li: Pólya's conjecture for Dirichlet eigenvalues of spherical shells and Aharonov–Bohm annuli（arXiv:2610.27707，2026-10-20）](https://arxiv.org/abs/2610.27707)（2026）：平面圆环的 Dirichlet 情形已发表。
  > the planar annulus theorem of Filonov, Levitin, Polterovich and Sher (J. Lond. Math. Soc., 2026)

备注：原文的未决句子两句，各立一条。原文末句「人们也可考虑多重调和算子特征值的 Pólya 型猜测」只是提议的方向，没有给出具体命题，不单列。
没有查到对一般区域的反例或完整证明。
平面单连通区域、圆盘、球、圆环都是「对某一类区域成立」的结果，原文未点名，按规程不单列、写进 frontier。最容易被反对的一点：Tang–Wang 的两份预印本若经评审确认，覆盖了 Pólya 1954 年原来谈的平面膜问题里最主要的一类，可以有人据此主张主猜想记部分解决；现在它们只是预印本加形式化，而且文献（MathWorld、2612.10292）仍说一般猜想开放，所以两条都记未解决。
Tang–Wang 的 Lean 登记条目页面（palomar-registry.org，PALOMAR-2026-10-09-000003）两种方式都没有读到内容，形式化的陈述没有亲自核对，只写作者的报告；它不影响判档。作者写明用 ChatGPT 帮助了主定理证明里的部分技术论证。hexagon 2612.01172 是 Speciel 对同一定理的短证，页面标注「主要由 AI 生成文字」、用了 Claude Opus 和 Codex，没有当证据引用；核查者也是 Claude，特此说明。
基线：原文说 Neumann 情形除 Pólya 1961 年外「没有任何进展」，与文献不符：Kellner 1966 年补完了铺砌区域的情形，Kröger 1992 年得到带较差常数的一般不等式，都在成书前（见 arXiv:2309.01432 的综述），但都没有闭合猜想。
指标约定：Pólya 1954 年原来的 Neumann 不等式写的是 μ_{j-1}，比现在通行的写法弱一个指标（Tang–Wang 脚注），两种写法对一般区域都还没有查到证明。
Bucur–Henrot 的结果只从别人的论文里读到，没有读原文；发表年份没有查。

---

本记录由 AI 起草，未经领域专家逐条核对，结论以所引的原始文献为准。

记录文件：[`data/status/math/150.json`](../data/status/math/150.json)。发现错误或有新进展，请提 issue 或直接改记录文件发 PR，见 [CONTRIBUTING.md](../CONTRIBUTING.md)。
