# 量子杨-米尔斯 (Yang-Mills) 千禧问题

Quantum Yang-Mills Millenium Prize Problem

《10000 个科学难题·数学卷》第 174 篇。原文不在本仓库，下面是核查记录。

> **现状**：未解决（核查日期 2026-12-25，把握 medium）

杨-米尔斯理论是描述原子核里强作用力的方程。千禧问题要求两件事：一，在四维时空里把它的量子版本按严格的数学公理造出来；二，证明这个理论里最轻的粒子质量大于某个正数（「质量间隙」），这样才能解释核力为什么只在很短的距离起作用。2026 年 10 月 OpenAI 公布了一份 AI 生成、通过机器检查的证明，声称做到了第一件；格罗斯领衔的五人专家组 11 月评估后认可，但还没有期刊评审。第二件没有证明，同一专家组说这个构造对质量间隙既无正面也无反面证据；原文提到的「夸克禁闭」的数学理解也仍是开放难题。所以整个问题仍未解决。

| 子问题 | 状态 | 进展 |
|---|---|---|
| 四维量子杨-米尔斯场的存在性 | 有解决声称，待确认 | OpenAI 的模型给出构造，2026 年 10 月 26 日公布，Lean 代码 11 月公开：对每个紧单规范群，取四维 Wilson 格点规范理论的标度极限，得到满足 Wightman 公理的理论。Gross、Douglas、Jaffe、Klebanov、Nekrasov 的专家组重新编译并检查，没有发现自定义公理或未填的缺口；他们认为 OpenAI 原先拿出的形式命题偏弱，自拟了更强的检验，也通过了。Sussman 与 Alpöge（借助 Claude）11 月 9 日另贴出约 1400 页的构造，11 月 20 日附 Lean 版本。还缺：期刊评审；与微扰论完全一致的核对；无穷体积极限只沿子列收敛，不知是否唯一。 |
| 质量间隙 | 未解决 | 没有被专家接受的证明。专家组说 OpenAI 的构造对质量间隙不提供正面或反面证据。格点模型上，三维及以上只在强耦合区证明了质量间隙，任意耦合仍开放；2026 年 12 月有预印本给出有条件的连续理论质量间隙定理，条件尚未验证。 |
| 夸克禁闭的数学理解 | 未解决 | 没有证明。专家组 2026 年 10 月的声明写明，禁闭与质量间隙仍是很重要的开放难题。 |

**目前进展到哪一步**：（1）存在性：成书时四维没有任何满足公理的非平凡量子场论构造；2024 年 Chatterjee 仍称四维非阿贝尔理论的构造是核心开放问题，他得到的是带 Higgs 场的 SU(2) 格点理论的高斯极限。2026 年 10–11 月出现两份 AI 生成的构造（OpenAI；Sussman 与 Alpöge 借助 Claude），都附 Lean 形式化。已有的确认：专家组在干净环境重新编译 OpenAI 的 Lean 代码、审计公理依赖、用独立写出的公理表述作了部分复查，认可它是存在性的证明。还缺：同行评审发表或评审文献把它当定理引用；专家组自己说还没有完全理解这份证明；11 月 25 日放出的其余材料标明未经评估。补齐前一项，存在性一条应改成「已解决」，整篇随之变成「部分解决」。（2）质量间隙：没有被接受的证明。Nye 2025 年刊出的论文自称解决，但关键步骤只有断言，见 notes。格点上三维及以上只在强耦合区成立；2026 年 11 月的预印本对各向异性模型放宽到部分耦合可任意大；12 月另有有条件的连续极限结果。（3）唯一性：无穷体积极限是否唯一、是否与所选格点序列无关，都未证明。

**来源**

- [Yang–Mills group（Gross, Douglas, Jaffe, Klebanov, Nekrasov）: Validation of the OpenAI Yang–Mills construction（2026-11-10 首次评估）](https://alexisdpc.github.io/yang-mills/references/assessment-1-2026-11-10.pdf)（2026）：专家组结论：存在性得证，质量间隙与唯一性没有。
  > In our judgment the submission proves that a relativistic quantum field theory satisfying the Wightman axioms can be constructed as a scaling limit of four-dimensional Wilson lattice gauge theory for any simple compact gauge group. It does not prove that the infinite-volume limit is unique or that there is a mass gap.
- [Yang–Mills group（Gross, Douglas, Jaffe, Klebanov, Nekrasov）: Validation of the OpenAI Yang–Mills construction（2026-11-10 首次评估）](https://alexisdpc.github.io/yang-mills/references/assessment-1-2026-11-10.pdf)（2026）：对质量间隙没有正反证据。
  > The construction provides no evidence for or against a mass gap in the theory.
- [Yang–Mills group（Gross, Douglas, Jaffe, Klebanov, Nekrasov）: Validation of the OpenAI Yang–Mills construction（2026-11-10 首次评估）](https://alexisdpc.github.io/yang-mills/references/assessment-1-2026-11-10.pdf)（2026）：专家组独立重编译后的清点：没有自定义公理，没有未填的缺口。
  > It found no project axiom declarations, no direct references to Lean’s placeholder axiom sorryAx, and no declarations marked unsafe.
- [Yang–Mills group（Gross, Douglas, Jaffe, Klebanov, Nekrasov）: Validation of the OpenAI Yang–Mills construction（2026-11-10 首次评估）](https://alexisdpc.github.io/yang-mills/references/assessment-1-2026-11-10.pdf)（2026）：专家组自述尚未完全理解证明。
  > We do not claim to fully understand the proof yet.
- [Shepherding Committee: 4th Statement（2026-11-25）](https://www.kitp.ucsb.edu/sites/default/files/4th-Statement-About-Quantum-YangMills-Theory_Nov-25.pdf)（2026）：OpenAI 原先的形式命题偏弱，专家组另立更强的检验后通过。
  > was initially a bit too weak to establish that the theory constructed is Yang–Mills theory, and we had to formulate stronger tests of our own, which the submission passed
- [Shepherding Committee: Proof by OpenAI of the Existence of Quantum Yang-Mills theory（第一次声明，2026 年 10 月）](https://kitp.ucsb.edu/sites/default/files/YM_working_group.pdf)（2026）：禁闭与质量间隙仍是开放难题。
  > But confinement and the mass gap remain very important open challenges.
- [nLab: Is the Yang–Mills Millennium Problem solved?（2026-11-30）](https://ncatlab.org/nlab/files/YM-Mass-Gap-Status_2026-11-30.pdf)（2026）：逐条对照千禧问题的要求：整个问题没有解决。
  > No. The mass gap is not claimed.
- [Quanta Magazine: AI Comes for Quantum Field Theory, Partially Solving Yang-Mills Millennium Problem（2026-12-09）](https://quantamagazine.org/ai-comes-for-quantum-field-theory-partially-solving-yang-mills-millennium-problem-20261209)（2026）：第二份构造（Sussman 与 Alpöge，借助 Claude）；同文写明 1400 页、11 月 9 日贴出、11 月 20 日附 Lean 版本。
  > their proof constructs a unique Yang-Mills field over short distances but does not show whether it is unique over long distances
- [Quanta Magazine（同上）](https://quantamagazine.org/ai-comes-for-quantum-field-theory-partially-solving-yang-mills-millennium-problem-20261209)（2026）：两份构造都没有解决完整问题。
  > Neither construction solves the full problem
- [Ohta: Boundary-value clauses, integrability conventions, and the finite-mass condition … (arXiv:2612.40437)](https://arxiv.org/abs/2612.40437)（2026）：作者以外的论文复述「存在性那一半」（预印本，2026 年 12 月 24 日，只贴出一天，不作 claimed 门槛的依据）。
  > In November 2026 a working group of physicists and mathematicians published a machine-checked (Lean 4) specification of the existence half of the Jaffe-Witten Yang-Mills problem, together with a submission that satisfies it.
- [Shen: Anisotropic lattice Yang-Mills: mass gap at semi-strong couplings (arXiv:2611.39042)](https://arxiv.org/abs/2611.39042)（2026）：格点模型的质量间隙在一般耦合下仍开放。
  > The mass gap problem for the lattice Yang--Mills model at any inverse couplings $β$ is so far an open problem. For dimensions three or higher, it was proved only in the strong coupling regime
- [Shabir, Gunara, Faizal: Spectral Convergence and Continuum Gap Persistence in Yang-Mills Theory (arXiv:2612.30552)](https://arxiv.org/abs/2612.30552)（2026）：有条件的质量间隙定理，不是解决。
  > We give a conditional mass-gap theorem for the local gauge-invariant fields of four-dimensional pure Yang-Mills theory.
- [Chatterjee: A scaling limit of SU(2) lattice Yang-Mills-Higgs theory (Prob. Math. Phys. 7, 2026)](https://arxiv.org/abs/2401.10507)（2024）：2024 年时存在性仍是开放问题，佐证成书时没有已知证明。
  > The construction of non-Abelian Euclidean Yang-Mills theories in dimension four, as scaling limits of lattice Yang-Mills theories or otherwise, is a central open question of mathematical physics.
- [Nye: Existence and Mass Gap in Quantum Yang–Mills Theory (International Journal of Topology 2(1), 2, 2025)](https://www.mdpi.com/2813-9542/2/1/2)（2025）：已刊出的声称；决定性的几步只有断言，见 notes，没有据此改档。
  > This result resolves the longstanding Yang–Mills mass gap problem

备注：拆法：原文把问题称作「存在性和质量间隙问题」，又单说质量间隙和夸克禁闭的数学理解尚不清楚，所以分三条。若不拆、按千禧问题整体判，也是 unsolved，结论相同。
存在性为什么记 claimed 不记 solved：没有期刊评审发表，也没有评审论文把它当定理引用；专家组的评估是领域学者写的认可，最接近门槛，但它是初步评估、专家组自述尚未完全理解证明、与微扰论的完全一致还在审查，两种读法取严的一档。若把评估报告算作「领域学者的综述写明已解决」，存在性是 solved，整篇会变成 partially_solved。
形式化核对的范围：我读了提交仓库里 ChallengeSpec.lean 的主命题 YangMills.JointExistence：对每个单的规范群，存在一族 Wilson 格点理论，任取体积序列都有子列和一个理论，满足四组性质（格点关联函数收敛、Wightman 公理与重建、算符乘积展开、应力张量迹的短距离行为非自由）。里面没有质量间隙。底层定义在 PublicTheory.lean，已读：规范群写成酉矩阵群的闭子群，单性写成李代数非交换且没有非平凡理想；Wightman 公理 W0–W3（庞加莱协变、谱条件、真空唯一、稠密公共定义域、局域交换）都用 Mathlib 的对象逐条写出。格点一侧和算符乘积、应力张量的定义在别的文件里，没有读。
走的是门槛 (b)。065 那条排除（关键概念是仓库自己定义的不算）为什么不适用：这些定义虽写在仓库里，但内容是教科书上的公理，没有用自造的谓词代替；专家组也逐项审过定义，另用独立写出的 Osterwalder–Schrader 表述核对。这个独立核对的范围有限，nLab 状态页写明只针对一个纯相的应力张量迹关联函数。
最容易被反对的一点：Jaffe 与 Witten 的问题陈述认为，仅靠紧性取子列得到的「弱存在性」不算数，除非另有论证建立极限的性质；OpenAI 的无穷体积极限正是靠紧性取子列得到的。专家组承认这一点，认为重建定理和局域场定理提供了紧性之外的实质信息。不接受这个回应的读法下，存在性会降为 unsolved，整篇不变。Challenge.lean 是带 sorry 的对照命题（对照工具的正常用法），Construction.lean 里的 constructed 有实际证明项。没有未填缺口、没有自定义公理，依据是专家组的重编译记录，我没有在本机重跑。专家组用了 OpenAI 的 Astra 协助阅读代码，除此之外自称与 OpenAI 没有关系；评估只针对 Lean 代码，没有用文字稿。
利益关系：第二份构造的作者 Alpöge 在 Anthropic 工作，用的是 Claude，核查者也是 Claude；存在性一条的判定不依赖它，它只据 Quanta 的报道写入，原稿没有读。OpenAI 一方的主张以专家组文件为据，不以公司公告为据。
专家组评估报告引自第三方网页上的副本（alexisdpc.github.io），专家组自己仓库里的 PDF（github.com/yang-mills-group/YM 的 docs/assessment-1.pdf）试抓过，只得到页面外壳，没有正文，所以用镜像。维基条目的共用缓存早于 2026 年 10 月的消息，没有用它判现状。检索到多份自称证明了质量间隙的个人稿件（ResearchGate、Preprints.org、Cambridge Open Engage、MDPI 等），除下面一篇外没有逐篇读，也没有列为声称；其中若有具名作者写出完整证明的，按规程可能够 claimed，这一点没有查清。
Nye《Existence and Mass Gap in Quantum Yang–Mills Theory》（International Journal of Topology 2(1), 2，2025 年 2 月，MDPI）已刊出，自称同时解决存在性和质量间隙。翻开看了决定性的几步，都只有断言：定理 10 的一致界只说「用集团展开和反射正性」得到，没有推导；定理 15 说庞加莱对称「必须出现，理论才能正确描述物理」，以此代替证明；引理 2（质量间隙在连续极限下保留）从含 log(1/aΛ) 的不等式直接写「用洛必达法则」得到有限正数。按门槛 (a)「决定性的一步只写断言的不算已经证明」，不记 claimed，质量间隙仍记 unsolved；专家组和 nLab 在 2026 年 11 月也都写质量间隙开放。若只看「已出版而专家仍称开放」，则应记 claimed，整篇仍是 unsolved。arXiv:2612.28122 自称在格点数值基础上「解释」质量间隙，不是证明。
基线：Balaban 1980 年代的重整化群工作只到连续极限的部分估计（据 Quanta 转述），2009 年 5 月前没有存在性或质量间隙的证明。原文第 (1) 式的 F′ 与页面一致（通行写法是 Tr(F∧*F)），是原书印法。

---

本记录由 AI 起草，未经领域专家逐条核对，结论以所引的原始文献为准。

记录文件：[`data/status/math/174.json`](../data/status/math/174.json)。发现错误或有新进展，请提 issue 或直接改记录文件发 PR，见 [CONTRIBUTING.md](../CONTRIBUTING.md)。
