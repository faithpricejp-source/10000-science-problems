# Dry Ten Martini 问题

The Dry Ten Martini Problem

《10000 个科学难题·数学卷》第 136 篇。原文不在本仓库，下面是核查记录。

> **现状**：部分解决（核查日期 2026-12-25，把握 medium）

一个电子在晶格和磁场里运动，允许的能量是一段一段的，中间夹着禁区（谱隙）。对最有名的模型「几乎 Mathieu 算子」，理论给每个可能的谱隙都编了号；问的是：编了号的谱隙是不是个个都真的存在？这就是「干的十杯马提尼」问题。除了一个临界的耦合强度以外，Avila、尤建功（本文撰稿人）和周麒 2023 年证明了答案是肯定的，已被别人的评审论文当作定论引用。剩下的临界情形，Borgnia 与 Faust 2026 年 10 月贴出证明，作者称已做计算机形式化验证，同行已在引用，但还没有正式发表，记「声称已解决」。原文最后又问，把模型里的余弦换成「一般的」函数时结论是否还成立：对只要求连续的函数，成书前后已有肯定答案；对解析函数还没有完整的定论。

| 子问题 | 状态 | 进展 |
|---|---|---|
| Dry Ten Martini 问题的非临界情形（λ≠0、±1；原文未点名） | 已解决 | 肯定的解决。Avila、You、Zhou（arXiv:2306.16254，2023 年）证明 λ≠±1 时所有可能的谱隙都打开，不限制无理频率。论文本身没有查到正式发表，但 Figueras 与 Puig 在评审期刊论文（Commun. Nonlinear Sci. Numer. Simul. 152 (2026) 109407）里写明这一情形已对所有无理频率证明。 |
| Dry Ten Martini 问题的临界情形（λ=±1） | 有解决声称，待确认 | 声称肯定的解决。Borgnia 与 Faust（arXiv:2112.06869v3，2026 年 10 月）证明每个带标号谱隙的最大对数高度随耦合 λ 不减，于是小耦合时已知打开的谱隙一直保持到所有 λ>0，包括 λ=1；作者称附有 Lean 形式化。成书后、此前的部分结果只有个别频率上若干谱隙的计算机辅助证明（Figueras、Puig）。未经评审发表。 |
| 对通有的 v，谱集是否为康托尔集 | 未解决 | 按连续函数空间理解，成书前已有肯定答案（Avila–Bochi–Damanik，2007 年预印、2009 年发表），不算成书后的进展。按解析函数理解，已有的定理分段成立：典型位势、丢番图频率、李雅普诺夫指数为零时成立（Avila，2010 年预印本）；指数为正、几乎每个丢番图频率时成立（Goldstein–Schlag，2011 年）。没有查到把各段合起来、对通有解析位势和一切无理频率下结论的论文：2026 年的预印本得到「I 型」位势这个开集和李雅普诺夫指数为正的全部能量，I 型位势是否稠密还是猜想。 |
| 对通有的 v，谱隙是否都打开 | 未解决 | 按连续函数空间理解，与成书同时已有肯定答案（Avila–Bochi–Damanik，2009 年 3 月预印、2012 年发表），按成书时的基线处理。按解析函数理解仍未解决：成书前后已有对小的通有解析位势、丢番图频率的结果（Puig；Avila–Jitomirskaya 2010 年发表）；2026 年的几篇预印本证明 I 型算子在超临界、次临界能量处的谱隙都打开；同时有人宣布了超临界、非 I 型的反例，说明不能指望对所有解析位势成立。 |

**目前进展到哪一步**：（1）非临界情形（耦合参数 λ≠0、±1）：Avila、尤建功、周麒 2023 年对一切无理频率证明所有谱隙都打开；成书前只知道丢番图频率等部分情形。（2）临界情形（λ=±1）：Borgnia 与 Faust（arXiv:2112.06869 第三版，2026 年 10 月 14 日）用谱隙高度随耦合单调不减的办法证明所有非零耦合都成立，作者称附有 Lean 形式化；同一编号 2021 年的第一版论证不成立，作者已自己说明。同行的反应：Ge、Jitomirskaya、尤建功 2026 年 11 月的论文把临界情形指向 Borgnia–Faust 和 Avila–You–Zhou 的新稿（后者尚在准备中）；另有 Liu、Lv、Qu、Wang 2026 年 12 月 23 日的预印本称给出又一个证明。还缺：同行评审发表，或评审论文、综述把它当既成结果使用；达到即可改成 solved。（3）一般位势：连续函数的通有情形由 Avila–Bochi–Damanik 解决（康托尔谱 2007 年预印、2009 年发表；所有谱隙打开 2009 年 3 月预印、2012 年发表）。解析函数的情形，早先的结果都要限制频率或能量：Goldstein–Schlag（2011 年发表）得到李雅普诺夫指数为正时、几乎每个丢番图频率的康托尔谱；Avila 2010 年的预印本得到典型位势、丢番图频率、指数为零时的康托尔谱。对一切无理频率的结果是最近才有的：Ge–Jitomirskaya–You 2026 年的两篇预印本称，「I 型」解析位势（一个开集）对一切无理频率都有康托尔谱，任何非常数解析位势在李雅普诺夫指数为正的那部分谱上也是康托尔集；他们猜想 I 型位势在解析函数里稠密，这还没有证明。Li–Xu–Zhou、Ge、Li 2026 年的预印本称 I 型算子在超临界和次临界能量处的谱隙都打开。另有人宣布了反例：有的解析位势谱里含有区间，有的超临界位势并非所有谱隙都打开，所以结论只能指望对「通有」的位势成立。

**来源**

- [Avila, You, Zhou: Dry Ten Martini Problem in the non-critical case（arXiv:2306.16254）](https://arxiv.org/abs/2306.16254)（2023）：一手来源：非临界情形的定理。
  > We solve the Dry Ten Martini Problem in the non-critical case, i.e., all possible spectral gaps are open for almost Mathieu operators with $λ\ne \pm 1$.
- [Figueras, Puig: Computer validation of open gaps for the almost Mathieu operator with critical coupling（Commun. Nonlinear Sci. Numer. Simul. 152E, 109407，2026 年 1 月）](https://www.sciencedirect.com/science/article/pii/S1007570425008160)（2026）：评审期刊论文、作者以外的人把非临界情形当作既成定理引用；这句话以「In the noncritical case」开头，文献表里 [16] 就是 arXiv:2306.16254。
  > the fact that all gaps predicted by the *Gap Labelling Theorem* [14] are open, a question called the *Dry Ten Martini Problem*, has been proven for Diophantine [15] and for all irrational frequencies [16].
- [同上，arXiv:2410.18536v2](https://arxiv.org/pdf/2410.18536)（2025）：2025 年 10 月时临界情形仍未解决。
  > it is not known which gaps are open, even for Diophantine frequencies.
- [Borgnia, Faust: The Dry Ten Martini Problem at Criticality（arXiv:2112.06869v3，2026 年 10 月 14 日，预印本）](https://arxiv.org/pdf/2112.06869)（2026）：一手来源：声称包括临界情形在内的完整解决。
  > We solve the dry ten martini problem (lean-verified this time) by showing that every labeled almost Mathieu gap is open for λ ̸= 0.
- [同上，引言](https://arxiv.org/pdf/2112.06869)（2026）：此前临界情形的状态。
  > However, the full dry Ten Martini problem for arbitrary irrational frequency at critical coupling remained open.
- [同一论文的作者主页版，作者说明](https://mattfaust.github.io/pdfs/Dry_Ten_Martini.pdf)（2026）：2021 年第一版不成立，作者自己承认。
  > This manuscript revisits the approach in arXiv: 2112.06869v1, whose original argument did not establish the claimed theorem.
- [Ge, Jitomirskaya, You: The Supercritical Ten Martini Problem（arXiv:2611.13068v1，2026 年 11 月，预印本）](https://arxiv.org/pdf/2611.13068)（2026）：本领域学者（含本文撰稿人尤建功）的论文把临界情形指向这两项工作。
  > proved this for the noncritical almost Mathieu operator, for the critical case, see very recent work of Borgnia–Faust [15] and Avila–You–Zhou [12].
- [Liu, Lv, Qu, Wang: Bellissard’s Conjecture and the Dry Ten Martini Problem for the Critical Almost Mathieu Operator（hexagon:2612.06447v1，2026 年 12 月 23 日，预印本）](https://hexagonmath.org/pdf/2612.06447)（2026）：作者以外的人复述临界情形的证明，并称另有自己的证明（只公布几天，不作判档依据）。
  > Borgnia and Faust [14, Theorem 1.5] give a proof for all nonzero couplings by studying the height at a fixed label as the coupling varies.
- [Ge, Jitomirskaya, You（同上），历史一节](https://arxiv.org/pdf/2611.13068)（2026）：主语是 Avila–Bochi–Damanik：连续函数空间里的通有情形，两个问题都已肯定。
  > proved that (dry) Cantor spectrum holds Baire generically for continuous v.
- [Avila, Bochi, Damanik: Opening Gaps in the Spectrum of Strictly Ergodic Schrödinger Operators（arXiv:0903.2281；J. Eur. Math. Soc. 14 (2012) 61–106）](https://arxiv.org/pdf/0903.2281)（2009）：2009 年 3 月的预印本，与成书同时；连续函数的通有情形。
  > As a corollary, we conclude that for generic sampling functions, all gaps are open.
- [Ge, Jitomirskaya, You（同上），定理 1.1](https://arxiv.org/pdf/2611.13068)（2026）：解析位势在李雅普诺夫指数为正的部分的结论（O 是该能量集）。
  > For every nonconstant v ∈ C ω (T, R) and every α ∈ R \ Q, Σv,α ∩ O is a Cantor set.
- [同上](https://arxiv.org/pdf/2611.13068)（2026）：不能对所有解析位势成立。
  > Indeed, Argentieri–Avila [1] have announced examples of small real analytic potentials whose spectra contain intervals.
- [Ge, Jitomirskaya, You: The Robust Ten Martini Problem（arXiv:2609.15812v1，2026 年 9 月，预印本）](https://arxiv.org/pdf/2609.15812)（2026）：所指是「I 型」解析位势的集合：是否稠密仍是猜想，所以解析情形的通有结论没有闭合。
  > is conjectured to be not only open but also dense in every
- [同上，历史一节](https://arxiv.org/pdf/2609.15812)（2026）：此前一般解析位势的康托尔谱结果都限制了频率和能量范围。
  > they were all either for (unspecified) typical v and Diophantine α in the zero Lyapunov exponents regime
- [Li, Xu, Zhou: Monotonicity, global symplectification and the stability of Dry Ten Martini Problem（arXiv:2601.02222，预印本）](https://arxiv.org/abs/2601.02222)（2026）：2026 年关于一般解析位势谱隙全开的进展。
  > Consequently, the ``all gaps open'' property of the supercritical almost Mathieu operator persists under sufficiently small analytic perturbations.

备注：整篇的部分解决只靠非临界情形一条撑着：它是题名问题的绝大部分（除 λ=±1 以外的所有非零耦合），原文说「这个问题目前只有部分结果」，成书时非丢番图频率尚缺；它在文献里有自己的名字（Dry Ten Martini Problem in the non-critical case），原文没有点名，所以在名称里注明。另一种读法是不拆开，把 Dry Ten Martini 问题整条记 claimed（完整解决的声称），那样整篇会是 unsolved；我认为拆开更能反映已确认的部分。
非临界情形记 solved 的依据是规程的第一条路：论文没有查到正式发表，但作者以外的 Figueras、Puig 在评审期刊论文里把它当定理引用，所引的就是 λ≠±1、所有无理频率这个命题。撰稿人尤建功本人是证明者之一。最容易被反对的一点：只有一篇评审论文的一句引用。
临界情形记 claimed 而不记 solved：没有评审发表，也没有评审论文把它当既成结果。形式化：我读了论文附录 A 印出的完整 Lean 命题，算子、可逆性、谱隙标号都是按 Mathlib 的对象写出的通常定义，结论是对一切无理 α、λ≠0、n≠0 存在公共的打开谱隙，就是原问题；作者报告没有自定义公理。形式化仓库是一个压缩包，用规定的工具打不开，所以没有自己查 sorry，也没有运行；这一条不靠门槛 (b)，靠具名作者对全文负责的 (a) 和别人论文引用的 (c)。Liu 等人的稿子（hexagon:2612.06447）核查时只公布两天，有 AI 参与，平台标注的人工理解程度是「some parts」，只作旁证，不作判档依据。Borgnia 与 Faust 声明用 ChatGPT 整理稿件、改进证明并协助形式化。
两个「通有」的问题：原文没有写函数空间，也没有写频率 α 的范围。各段解析结果在文献里没有作为「通有问题的一个情形」单独命名，所以没有据此记 partially_solved。连续函数读法的答案在成书前（康托尔谱）和与成书同时（谱隙全开，2009 年 3 月预印）就有；原文仍把它们当作进一步的问题提出，核查者推断作者心里想的是解析或光滑函数，未经核对。两种读法现行规则都记 unsolved。若按今天有没有公认答案判并取连续函数读法，这两条都是 solved，整篇会变成 claimed；取解析函数读法则不变。
核查者自己的推断，未经人核对：上面各段解析结果，特别是 2026 年 11 月超临界能量的定理，加上次临界能量的通有结论（Li–Xu–Zhou 引言提到）和 Avila 关于临界能量稀少的理论，也许已能拼出通有解析位势的康托尔谱，但没有查到哪篇论文这样明说，所以没有据此改档。
「Ten Martini 问题」（谱集是否为康托尔集）原文说已被解决，是背景，不单列。原文开头列举的「谱集的 Lebesgue 测度、是否有绝对连续谱」等是介绍研究对象的举例，不单列。
尤建功 2026 年 6 月在 J. Math. Phys. 67, 062704 发表的问题集《Some problems in quasiperiodic Schrödinger operators》很可能直接谈到这两个问题，但出版商页面被拦（pubs.aip.org 和 doi.org 都返回 403），没有读到，没有引用。
利益关系：核查者是 Claude。检索中见到 Cavicchioli 2026 年 12 月的预印本（扩展 Harper 模型，arXiv:2612.17491）声明用 Claude Opus 5.5 协助并形式化，它不是判档依据，也没有列入证据。

---

本记录由 AI 起草，未经领域专家逐条核对，结论以所引的原始文献为准。

记录文件：[`data/status/math/136.json`](../data/status/math/136.json)。发现错误或有新进展，请提 issue 或直接改记录文件发 PR，见 [CONTRIBUTING.md](../CONTRIBUTING.md)。
