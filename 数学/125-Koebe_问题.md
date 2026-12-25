# Koebe 问题

Koebe Problem

《10000 个科学难题·数学卷》第 125 篇。原文不在本仓库，下面是核查记录。

> **现状**：有解决声称，待确认（核查日期 2026-12-25，把握 medium）

在球面上取一块连成一片的区域，它可以有很多个形状任意的“洞”，甚至多到不可数。Koebe 1908 年猜想：总能用一个保持角度的变换，把它变成每个洞都是圆盘或单个点的区域（圆域）。洞的个数有限时 Koebe 自己证了，可数时贺正需与 Schramm 1993 年证了；原文说不可数的情形还没有完全解决。2026 年 9 月 23 日 OpenAI 公布了一份稿件，声称对任意区域证明了这个猜想，并附 Lean 形式化证明，别人重跑机器检查也通过。但稿件只署公司名，没有经同行评审，也没有查到领域专家声明读过并确认全文，所以记“有解决声称”，不是“已解决”。

| 子问题 | 状态 | 进展 |
|---|---|---|
| Koebe 猜想（边界有不可数个分支的情形） | 有解决声称，待确认 | OpenAI 2026 年 9 月 23 日的稿件声称对任意区域证明，附 Lean 形式化证明，机器检查由别人重跑通过；没有评审发表，也没有查到具名专家确认全文。此前文献确认的是若干几何条件下的情形。 |

**声称的解法**：先用有限连通区域逼近并取极限，再控制极限里的每个余集分支：选出可数个分支作标记，证明没有标记的分支都缩成一点，有标记的分支恰好等于有限逼近给出的那个圆盘，排除“多出来”的部分。工具包括把余集分支压成点的商球面、相容的障碍、容许路径上的测度和双曲凸包。稿件之外另有 Lean 4 形式化证明。

- 结果：肯定的解决（声称）：黎曼球面上每个非空连通开集都共形等价于一个圆域，对边界分支的个数和形状没有任何限制。
- 作者与年份：OpenAI（稿件只署公司名，没有具名作者），2026

**目前进展到哪一步**：（1）声称已有的确认：Lean 里的命题只用 Mathlib 的标准对象和几条直白的定义写出，对任意连通开集断言存在圆域和共形等价；独立于 OpenAI 的项目 oai-math-revised 的维护者 2026 年 10 月在一台大学服务器上重跑了比对程序和 Lean 内核，结果通过，只用三条标准公理。圆域问题的专家 Ntalampekos 12 月的论文在“假定 OpenAI 公布的结果”的前提下推出进一步结论，同时写明自己没有独立核对证明；Li 与 Rajala 11 月的论文只说完整解决“最近被宣布”。（2）还缺：具名专家通读并确认证明，或同行评审发表。有评审刊物的论文把它当既成定理引用，或领域学者的综述写明已解决之后，应改记“已解决”。（3）经评审或专家综述确认的进展：Esmayli 与 Rajala 证明了余集分支满足一种“张开”条件的区域（杜克数学杂志 2026 年），Karafyllia 与 Ntalampekos 证明了 Gromov 双曲区域（同刊 2026 年）；2026 年 9 月两人又在预印本里证明了 John 区域。Schramm 1995 年已证明余集分支都“胖”的区域，那是成书前的结果。（4）唯一性：原文已说一般不唯一。圆域什么时候只差一个 Möbius 变换，贺正需与 Schramm 猜想等价于边界共形可去；Rajala 举例否定了其中一个方向，OpenAI 的另一份稿件声称证明了另一个方向。

**来源**

- [OpenAI: Koebe’s Circle-Domain Conjecture（公司稿件库，2026-09-23）](https://raw.githubusercontent.com/openai/math/main/preprints/Koebes-Circle-Domain-Conjecture-September-23-2026/paper.pdf)（2026）：一手来源：声称完整解决。
  > We prove that every domain in the Riemann sphere is conformally equivalent to a circle
domain, resolving Koebe’s circle-domain conjecture positively.
- [OpenAI（同上，引言，定理 1.1 之后）](https://raw.githubusercontent.com/openai/math/main/preprints/Koebes-Circle-Domain-Conjecture-September-23-2026/paper.pdf)（2026）：覆盖原文说还没有解决的不可数情形。
  > This proves Koebe’s conjecture in its unrestricted form. The difficulty is to control all
complementary components at once. There may be uncountably many of them, with no regularity
or separation.
- [openai/math：Lean 命题文件 KoebeCircleDomains.lean](https://raw.githubusercontent.com/openai/math/main/lean/ComparatorChallenges/KoebeCircleDomains.lean)（2026）：形式化的命题就是原猜想，没有附加假设。
  > theorem koebe_circle_domain :
    ∀ U : Set Sphere, IsOpen U → IsConnected U →
      ∃ (V : Set Sphere) (f : Sphere → Sphere),
        IsCircleDomain V ∧ IsConformalEquivalence f U V
- [openai/math：Lean 命题文件（同上，圆域的定义）](https://raw.githubusercontent.com/openai/math/main/lean/ComparatorChallenges/KoebeCircleDomains.lean)（2026）：圆域的定义与通行定义一致。
  > def IsCircleDomain (U : Set Sphere) : Prop :=
  IsOpen U ∧ IsConnected U ∧
    ∀ p ∈ Uᶜ, (∃ q : Sphere, connectedComponentIn Uᶜ p = {q}) ∨
      IsRoundClosedDisk (connectedComponentIn Uᶜ p)
- [oai-math-revised：KoebeCircleDomains 的比对日志（2026 年 10 月 25—26 日）](https://raw.githubusercontent.com/mathcommunity/oai-math-revised/main/checks/comparator-2026-10-26/logs/KoebeCircleDomains.log)（2026）：OpenAI 以外的人重跑机器检查，结果通过。
  > Lean default kernel accepts the solution
Your solution is okay!
- [oai-math-revised：Lean 检查说明](https://raw.githubusercontent.com/mathcommunity/oai-math-revised/main/docs/LEAN_CHECKS.md)（2026）：机器检查的局限：命题是否对应原问题要由懂行的人判断。
  > It does not mean that the challenge statement says what the paper claims.
- [Ntalampekos: CNED sets and Sobolev removability (arXiv:2612.05424v2)](https://arxiv.org/pdf/2612.05424)（2026）：领域专家在预印本里有条件地使用这一结果，并说明没有核对证明。
  > The author has not independently checked the proofs in these preprints.
- [Li, Rajala: Conformal uniformization of uniformly non-collinear domains (arXiv:2611.41295)](https://arxiv.org/pdf/2611.41295)（2026）：领域专家只说“被宣布”，没有当作既成定理。
  > lution of Koebe’s conjecture was recently announced in [Ope26]
- [Ntalampekos, Younsi: Conformal rigidity: progress and challenges (arXiv:2610.00560，2026-09-30)](https://arxiv.org/pdf/2610.00560)（2026）：声称公布一周后的专家综述仍写未解决（没有提到该稿件）。
  > This deep problem remains open after more than a hundred years
- [Ntalampekos: Uniformization problems in the plane: A survey (arXiv:2603.15098)](https://arxiv.org/abs/2603.15098)（2026）：声称公布之前的专家综述：2026 年 3 月仍未解决。
  > A central problem in the area is Koebe's conjecture, which remains open after almost 120 years
- [Esmayli, Rajala: Conformal Uniformization of Domains Bounded by Quasitripods（Duke Math. J. 175 (2026) 555–605）](https://arxiv.org/abs/2401.08485)（2025）：成书后的进展：余集分支含一致拟三脚架并满足填装条件的区域；Ntalampekos 的综述也把它列为定理。
  > We prove Koebe's conjecture and a version of Schramm's cofat uniformization theorem for domains
- [Karafyllia, Ntalampekos: Uniformization of Gromov hyperbolic domains by circle domains（Duke Math. J. 175 (2026) 2495–2530）](https://arxiv.org/abs/2405.13782)（2024）：成书后的进展：Gromov 双曲区域。
  > also verifies Koebe's conjecture (Kreisnormierungsproblem) for the class of Gromov hyperbolic domains
- [Karafyllia, Ntalampekos: Koebe uniformization, John domains, and transboundary modulus (arXiv:2609.31216)](https://arxiv.org/abs/2609.31216)（2026）：成书后的进展：John 区域（预印本）。
  > We prove Koebe's conjecture for John domains
- [Ntalampekos（同上，第 2.4 节）](https://arxiv.org/pdf/2603.15098)（2026）：唯一性方面 He–Schramm 刚性猜想的一个方向已被否定。
  > Conjecture 2.14 was subsequently disproved by Rajala

备注：记 claimed 靠门槛 (b)：有完整的 Lean 形式化证明并通过机器检查，命题用公认定义写出。我自己打开了命题文件：球面是复平面的单点紧化，共形是连续且在标准坐标下导数不为零，圆域的定义与通行定义一致，对开集只要求连通；命题文件里的 sorry 是比对程序的规定写法（那里只放命题），证明在另一个模块 OAI.Analysis.CircleDomains.Main，日志显示内核接受，导出的公理只有 propext、Quot.sound、Classical.choice。我没有运行 Lean，也没有打开证明模块。稿件我读了引言和证明概述，没有核对证明。
不记 solved 的理由：没有评审期刊论文，没有找到作者以外的人在评审刊物上把它当既成结果引用；Ntalampekos 2026 年 12 月的预印本是有条件地使用，还写明没有核对；9 月 30 日的 Ntalampekos–Younsi 综述仍写未解决。MathWorld 的条目（检索摘录里写 OpenAI 证明了这个猜想）没有打开核对，不当作门槛。最可能的反对意见是：稿件没有具名负责人，应降为 unsolved；规程写明有完整形式化并通过机器检查的不受这一条限制，所以仍记 claimed。
基线：成书前的一般情形没有查到证明或反例；余集分支都“胖”的区域（包括余集是 Cantor 集这类不可数的例子）由 Schramm 1995 年证明，原文没有提到，不算成书后的进展。
唯一性不立子问题：原文自己说不可数时一般不唯一，这是已知事实，不是未决问题。
来源性质：依据是 OpenAI 的论文形式稿件和代码，不是新闻公告。aiproofwatch、uruk.page、vibemathed 等第三方页面只当线索。Ntalampekos 的稿件提到两份 AI 辅助的评估认为形式化命题与结果相符，没有去看，也不知道用的是哪家模型。该稿件自述用 ChatGPT 协助证明和写作。
利益关系：oai-math-revised 的那次机器检查由 AI 代理 Claude Code 搭建和值守（其说明文件写明，日志是比对程序自己的输出）；核查者也是 Claude，特此说明。该说明列出的 9 个有定义核对漏洞的命题不包括本条。
把握记中：声称本身证据充分，但记 claimed 还是 unsolved，取决于门槛 (b) 怎样用在没有具名作者的稿件上。

---

本记录由 AI 起草，未经领域专家逐条核对，结论以所引的原始文献为准。

记录文件：[`data/status/math/125.json`](../data/status/math/125.json)。发现错误或有新进展，请提 issue 或直接改记录文件发 PR，见 [CONTRIBUTING.md](../CONTRIBUTING.md)。
