# 不可压缩纳维耶-斯托克斯 (Navier-Stokes) 方程

Incompressible Navier-Stokes Equations

《10000 个科学难题·数学卷》第 153 篇。原文不在本仓库，下面是核查记录。

> **现状**：未解决（核查日期 2026-12-25，把握 medium）

纳维-斯托克斯方程描述水、空气这类有黏性的流体怎样流动。原文的主要问题是：开始时光滑的三维流动会一直光滑下去，还是可能在有限时间内速度冲到无穷大（“爆破”）？这是克莱研究所的千禧年难题之一。2026 年 9 月 OpenAI 公布稿件和机器检查过的证明，说加上一个光滑的外力就能造出爆破，这正是克莱官方表述里允许的一种答案；复旦大学的 Lei 与 Ren随后写出了另一份自成一体的证明。但论文还没有经过同行评审，克莱研究所也还没有认定，所以这一条记“有解决声称”。不加外力的情形另有 2026 年 11 月的声称，关键的计算数据没有公开，仍算未解决。原文还问黏性趋于零时流动在边界附近怎样变化，这也没有解决，所以整篇记未解决。

| 子问题 | 状态 | 进展 |
|---|---|---|
| 整体光滑还是有限时间爆破（克莱千禧年问题的官方表述，爆破一方允许光滑外力） | 有解决声称，待确认 | OpenAI 2026 年 9 月 8 日公布 166 页稿件和 Lean 形式化，声称对每个正黏性都有光滑、紧支的外力，使从静止出发的流动在有限时间内速度无界而动能有界，即 (C) 和 (D) 成立。形式化的主定理照用了 Formal Conjectures 事先写好的 (C)、(D) 陈述。Lei 与 Ren 2026 年 9 至 11 月的三篇预印本先作讲解，再给出自成一体的简化证明。稿件和这些预印本都还没有评审发表，克莱研究所把状态标为 Active（处理中）。 |
| 光滑紧支初值、不加外力时，Leray-Hopf 弱解的唯一性和正则性（即光滑解是否整体存在） | 未解决 | Alpöge 与 Buckmaster 2026 年 11 月 20 日公布稿件，声称不加外力也会爆破。证明归结为一份数值“证书”满足若干不等式，这一步靠区间算术计算，不在 Lean 形式化之内，证书到 12 月 25 日看到的仓库页面上仍没有公开，所以不记“有解决声称”。唯一性方面已有两类反例，都不满足“初值光滑、外力为零或光滑”：Albritton、Brué、Colombo 用奇异的外力（2022 年发表）；Hou、Wang、Yang 不用外力，但初值在一点奇异（2025 年预印本，计算机辅助）。 |
| 黏性趋于零时有边界的流动是否趋于理想流体，边界层如何刻画 | 未解决 | 流体黏附在壁面（无滑移）的一般情形没有解决。已知结果都要附加条件：初值在边界附近解析时极限成立（三维，Fei Wang 2019）。Grenier 与 Nguyen 2017 年的预印本证明，对只有有限阶光滑性的解，Prandtl 的边界层展开在最大模意义下可以不成立。 |
| 方程的解在何种程度上精确描述实际流体 | 开放方向（无明确判据） | 没有限定哪种流体、哪种精度，没有完成判据，按方向记。没有专门检索。 |

**目前进展到哪一步**：（1）带光滑外力的爆破（克莱表述的 C、D）：2026 年 9 月 8 日由 OpenAI 公布。已有的确认：主定理的 Lean 陈述用的是第三方事先写好的 (C)、(D) 定义；Toledo、Hunt 各自的自发表报告称在自己的机器或验证服务上重建通过，只用三条标准公理；Lei 与 Ren给出具名的、自成一体的证明。还缺：同行评审发表、克莱研究所的认定。Bastounis、Circelli、Hansen 2026 年 10 月指出，形式化里若干引理与文字稿不一致，所以它不能担保文字稿的论证正确；他们没有否认形式化的主定理。评审刊物发表并被别人当定理引用，或克莱研究所、领域综述写明已解决之后，这一条应改记“已解决”（爆破一方）。（2）不加外力（A、B 是否成立）：Alpöge 与 Buckmaster 2026 年 11 月声称否定，还缺证书的公开、独立的区间算术复算和评审。Constantin、Ignatova、Vicol 2026 年 9 月的预印本讨论解析外力下的正则性，据维基百科条目，它说明 OpenAI 的做法不能直接搬到不加外力的情形。（3）Tao 2016 年发表的结果：把方程的非线性项换成某种平均之后，有限时间爆破确实发生，说明只靠能量恒等式一类的论证证不出整体光滑。（4）Leray-Hopf 解的不唯一：带奇异外力的情形 2022 年发表；不带外力、初值紧支但有奇点的情形有 2025 年的计算机辅助证明，2026 年 12 月有了 Lean 形式化；初值光滑的情形没有解决。（5）零黏性极限：近年的综述说无滑移边界的分析“远未完成”；解析初值、滑移边界等情形有收敛定理。

**来源**

- [OpenAI: Finite Time Blowup for Navier–Stokes（稿件，166 页，2026 年 9 月 8 日公布）](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf)（2026）：一手来源：摘要，声称的结果（正文定理 1.1 写明外力光滑紧支）。
  > For every positive viscosity, we construct a solution of the three-dimensional incompressible Navier–Stokes equations that starts from rest and develops unbounded velocity in finite time while maintaining uniformly bounded kinetic energy.
- [openai/NavierStokesAndEuler: NavierStokes/ComparatorSolution.lean（main 分支）](https://raw.githubusercontent.com/openai/NavierStokesAndEuler/main/NavierStokes/ComparatorSolution.lean)（2026）：形式化主定理的陈述，即克莱表述 (C)；核查者读过所用定义，定义里的注释逐条标明对应 Fefferman 文中的哪个条件。
  > InitialVelocityConditionDecay u₀ ∧ ForceConditionDecay f ∧
    ¬ (∃ v p, NavierStokesExistenceAndSmoothnessRn nu u₀ f v p)
- [openai/NavierStokesAndEuler: formalization.yaml（仓库自述）](https://raw.githubusercontent.com/openai/NavierStokesAndEuler/main/formalization.yaml)（2026）：陈述的来源是第三方题库；同一文件自报 sorry_count 为 0，只用三条标准公理。
  > The Formal Conjectures Navier–Stokes formalization supplies the independent
      Comparator reference statements and definitions for alternatives (C) and (D).
- [Lei, Ren: A Simplified Proof of Finite-time Blowup of Navier-Stokes with Smooth Forcing (arXiv:2611.41379)](https://arxiv.org/abs/2611.41379)（2026）：作者以外的具名专家给出自成一体的证明（预印本）。
  > We give a self-contained, simplified proof of OpenAI's finite-time blowup result for the three-dimensional incompressible Navier-Stokes equations with smooth forcing (OpenAI, 2026).
- [Clay Mathematics Institute: Navier-Stokes Announcement（2026 年 9 月 11 日）](https://claymath.org/news/navier-stokes-announcement)（2026）：克莱研究所的措辞是“看来已经解决”；同文说评定过程有意不赶时间，不是正式认定。
  > the announcement that the Navier-Stokes problem has apparently been settled.
- [Bastounis, Circelli, Hansen: Navier-Stokes lost in translation (arXiv:2610.08144)](https://arxiv.org/pdf/2610.08144)（2026）：批评的是文字稿与形式化的引理不一致；不否认形式化的主定理。
  > The Lean code merely tells us that the theorem is correct, yet the
NL proof with intermediate arguments, lemmas and results may be incorrect or have incorrect arguments.
- [Toledo: An audit of the 2026 Navier–Stokes finite-time blowup claim（自发表草稿 v0.2，未评审）](https://carlostoledo.co/paper/navier-stokes-audit.pdf)（2026）：第三方重建和对照的自述，未经评审，只作旁证。
  > the statement is Clay’s with nothing added or
       dropped, the build passes on the three standard axioms, both kernels accept, and no error or
       counterexample was found.
- [Alpöge, Buckmaster: Finite-time blow-up for the Navier–Stokes equations（GitHub 稿件，2026 年 11 月 20 日版）](https://raw.githubusercontent.com/tristanbuckmaster/navier-stokes/main/paper/finite-time-blow-up-navier-stokes.pdf)（2026）：不加外力的声称：决定性的一步是形式化之外的计算；摘要说证书将很快公开。
  > That the certificate satisfies the conditions is verified by a rigorous computation,
involving interval arithmetic, which is not part of the formalization.
- [tristanbuckmaster/navier-stokes 仓库说明（2026 年 12 月 25 日读到）](https://github.com/tristanbuckmaster/navier-stokes)（2026）：关键数据仍未公开，外人无法复算。
  > The certificate whose hash the paper gives is not in this repository; the
paper says that it will be released.
- [Albritton, Brué, Colombo: Non-uniqueness of Leray solutions of the forced Navier-Stokes equations（Annals of Math. 196 (2022) 415–455）](https://arxiv.org/abs/2112.03116)（2021）：带外力的 Leray 解不唯一；外力是奇异的，见下一条。
  > We exhibit two distinct Leray solutions with zero initial velocity and identical body force.
- [Hou, Wang, Yang: Nonuniqueness of Leray-Hopf solutions to the unforced incompressible 3D Navier-Stokes Equation (arXiv:2509.25116)](https://arxiv.org/pdf/2509.25116)（2025）：说明上一条结果用的外力是奇异的。
  > but added a singular forcing term so that their background solution does not need to solve the Navier–Stokes equation exactly.
- [Hou, Wang, Yang（同上）](https://arxiv.org/pdf/2509.25116)（2025）：他们的不唯一例子用的是奇异初值，不是原文要的光滑初值。
  > In other words, we consider singular initial data
- [George, Yang, Song, Hou, Anandkumar: Formalizing Leray-Hopf Nonuniqueness for the Unforced Navier-Stokes Equations (arXiv:2612.04720)](https://arxiv.org/abs/2612.04720)（2026）：上述不唯一结果的形式化。
  > We formalize their proof in Lean 4, including the construction of an exact self-similar profile and unstable eigenpair, the analytic estimates, and over 117,000 numerical certificate checks
- [Beirão da Veiga, Crispo: A survey on some vanishing viscosity limit results（Adv. Nonlinear Anal. 2023，存档 PDF）](https://scholar.archive.org/work/jynjv7l3r5c3tmtyl3o26fuurq/access/wayback/https://www.degruyter.com/document/doi/10.1515/anona-2022-0309/pdf)（2023）：综述：无滑移边界的边界层与零黏性极限分析远未完成。
  > in the case of Dirichlet conditions, has a long history, it is still far from being complete.
- [Wang: The 3D inviscid limit problem with data analytic near the boundary (arXiv:1910.14449)](https://arxiv.org/abs/1910.14449)（2019）：在初值靠近边界解析的条件下，三维零黏性极限成立（整句见摘要）。
  > for some positive $μ_0$ and has Sobolev regularity in the complement.
- [Grenier, Nguyen: On nonlinear instability of Prandtl's boundary layers (arXiv:1706.01282)](https://arxiv.org/abs/1706.01282)（2017）：Prandtl 展开在有限阶光滑的情形可以不成立（原句前半：his expansion is false）。
  > in the case of solutions with Sobolev regularity, even in cases where the Prandlt's equation is well posed in Sobolev spaces.
- [Wikipedia: Navier–Stokes existence and smoothness（2026 年 12 月 22 日版）](https://en.wikipedia.org/wiki/Navier%E2%80%93Stokes_problem)（2026）：Constantin、Ignatova、Vicol 的预印本（据百科转述，没有读原文）。
  > released a preprint claiming that OpenAI's method does not extend to the Navier–Stokes existence and smoothness problem with a real analytic external force
- [Wikipedia: Navier–Stokes existence and smoothness（2026 年 12 月 22 日版）](https://en.wikipedia.org/wiki/Navier%E2%80%93Stokes_problem)（2026）：Tao 2016 年对平均化方程的爆破结果（据百科转述）。
  > in which he formalizes the idea of a "supercriticality barrier" for the global regularity problem for the true Navier–Stokes equations
- [Hunt: The Proof as the Machine Checked It（自发表，未评审）](https://falsegreen.com/papers/paperB.pdf)（2026）：另一份第三方重新检查的自述，只作旁证。
  > both Navier–Stokes and both Euler target theorems re-check under two indepen-
- [Clay Mathematics Institute: Navier-Stokes Equation（问题页，2026 年 12 月 25 日读到，无日期）](https://www.claymath.org/millennium/navier-stokes-equation/)（2026）：克莱研究所把问题状态标为 Active，不是 Solved。
  > Active

Navier-Stokes Equation
- [Wikipedia: Navier–Stokes existence and smoothness（2026 年 12 月 22 日版）](https://en.wikipedia.org/wiki/Navier%E2%80%93Stokes_problem)（2026）：不加外力的声称尚未得到确认；同条目介绍 Tao 2016 和 Constantin–Ignatova–Vicol 的结果。
  > the correctness of the proof has not been confirmed yet.

备注：判档要点。第一条记 claimed 靠门槛 (b)：完整形式化、公认定义。核查者读了主定理和全部定义：外力、初值、衰减、能量条件都有，否定的是整体光滑解的存在；与克莱原文的对应依据定义里的注释，没有另开 Fefferman 原文对照；没有自己编译，无 sorry、只用三条标准公理是仓库自述，加上两份自发表、未评审的重建报告。稿件只署 OpenAI，没有具名负责人，但数学 093 不记 claimed 的三个条件（无具名、无形式化、确认方只有几天）这里只占第一个；Lei 与 Ren的预印本又满足门槛 (c)。不记 solved：没有评审发表，也没有查到评审刊物把它当定理引用；克莱研究所只说 apparently been settled，状态仍是 Active。
两种读法：原文方程 (1) 带外力 f，又说这就是克莱问题，所以第一条按克莱的官方表述判。若认为原文只对初值提条件、应当外力为零，则对应第二条，仍未解决。为了不把严的读法只写在说明里，两种读法各立一条；整篇无论怎么读都是未解决。
第二条不记 claimed：稿件贴出 5 周，证书未公开，区间算术不在形式化内，仓库说明还写着打过补丁的包没有重新构建，Lean 定理以剖面或证书存在为前提。证书公开并经独立复算后应改记 claimed。
唯一性最可能被提出改档：若认为带奇异外力的不唯一定理（已发表于《数学年刊》，原文未点名）算原文的一个情形，第二条会变成 partially_solved，整篇随之变化。没有这样记，因为原文问的是光滑初值，奇异外力本身就破坏光滑性，而后来的文献仍把不加外力的唯一性称为核心未解决问题。
利益关系：Alpöge 是 Anthropic 员工，稿件用了 AI 模型；核查者是 Claude。OpenAI 的结果来自公司稿件和公告，两方有优先权争议，这里不涉及归属。Lei 与 Ren写明用 AI 协助探索和润色。
不单列：部分正则性（CKN 定理）和自相似解不存在的结果，原文当作已有进展介绍。边界层的刻画与零黏性极限是原文同一句话，合为一条。
来源：Beirão da Veiga–Crispo 综述的出版商页面被拦，用的是存档 PDF。Albritton 等三人的发表信息取自 Hou–Wang–Yang 的文献表；Tao 2016 和 Constantin 等人的结果取自维基百科条目，没有读原文。第三方追踪页（cairn-commons 等）只当线索。本篇 tinyfish 用了 7 次，超出上限 1 次。

---

本记录由 AI 起草，未经领域专家逐条核对，结论以所引的原始文献为准。

记录文件：[`data/status/math/153.json`](../data/status/math/153.json)。发现错误或有新进展，请提 issue 或直接改记录文件发 PR，见 [CONTRIBUTING.md](../CONTRIBUTING.md)。
