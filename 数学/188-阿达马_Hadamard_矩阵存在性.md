# 阿达马 (Hadamard) 矩阵存在性

Existence of Hadamard Matrices

《10000 个科学难题·数学卷》第 188 篇。原文不在本仓库，下面是核查记录。

> **现状**：未解决（核查日期 2026-12-25，把握 medium）

阿达马矩阵是一张只填 +1 和 −1 的方阵，任意两行逐项相乘再相加都得零；它用在纠错编码和试验设计里。除了 1 阶和 2 阶，阶数必须是 4 的倍数。阿达马猜想说，反过来每个 4 的倍数都有这样的方阵。这个猜想至今没有证明。原文说当时最小的未定阶数是 668；2026 年 8 月有人公布了 668 阶以及 2000 以内其余 11 个未定阶数的矩阵，几位专家验算无误，现在最小的未定阶数是 3452。原文的第二个猜想说，每一行都由上一行循环移位得到的阿达马矩阵，阶数不会超过 4。OpenAI 2026 年 10 月公布了一份证明，计算机检查通过，但还没有见到期刊评审或专家核对全文，记为「有人声称解决」。

| 子问题 | 状态 | 进展 |
|---|---|---|
| Hadamard 猜想 | 未解决 | 仍然开放。原文写的最小未定阶数 668 已经做出来：2026 年 8 月 12 日 Alpöge、Voinov、Reynolds-Haertle 公布 668、716、892 等 12 个阶数的矩阵，至此 2000 以下没有未定阶数；Egan 等四人的综述验算了这些矩阵。截至 2026 年 12 月 13 日，一万以内还有 61 个未定阶数，最小的是 3452。 |
| 循环 Hadamard 矩阵猜想 | 有解决声称，待确认 | OpenAI 的预印本（稿件日期 2026 年 9 月 23 日，10 月 6 日公布）声称证明：n 阶实循环 Hadamard 矩阵只在 n=1 或 4 时存在。主定理有 Lean 形式化，陈述就是原猜想，第三方 mathvet 10 月 7–8 日重建并检查通过。没有具名作者，没有期刊评审，也没有查到专家核对全文后的确认。此前的进展是排除阶数：Borwein 和 Mossinghoff 2013 年把 4×10^26 以内未排除的阶数从 1393 个减到 1371 个。Morris 2023 年自称证明的预印本已在 2026 年 10 月撤回。 |

**目前进展到哪一步**：（1）阿达马猜想：没有证明；2000 以下的阶数 2026 年 8 月全部补齐，包括原文点到的 668；一万以内剩 61 个，最小 3452（Egan、Kotsireas、London、Ó Catháin 的综述，2026 年 12 月 13 日版）。（2）相关猜想：Verma 2026 年 12 月的预印本证明，对每个奇数 v 都有某个 t 使 2^t·v 阶的反称型（skew）阿达马矩阵存在，并附形式化；这不等于原猜想，原猜想要 t=2 就行。（3）循环阿达马矩阵：声称已证，有完整形式化和第三方重跑；还缺评审发表，或领域专家核对后写明已解决。若循环猜想的证明得到确认，这一条改 solved，整篇改 partially_solved。

**来源**

- [Egan, Kotsireas, London, Ó Catháin: Recent progress in the construction of Hadamard matrices (arXiv:2610.27175v3，综述)](https://arxiv.org/pdf/2610.27175)（2026）：阿达马猜想仍开放；2026 年 12 月最小的未定阶数。
  > The smallest open order is now 3452 = 4 · 863.
- [Egan 等（同上，引言）](https://arxiv.org/pdf/2610.27175)（2026）：原文说的 668 已不再是未定阶数。
  > A Hadamard matrix is therefore known at every order below 2000 divisible by 4.
- [Egan 等（同上，摘要）](https://arxiv.org/abs/2610.27175)（2026）：公布者以外的专家验算了 12 个阶数的矩阵。
  > In this paper we verify and analyse the claimed matrices.
- [Egan 等（同上，第 5 节）](https://arxiv.org/pdf/2610.27175)（2026）：领域学者的综述对循环猜想只写「声称证明」，没有写已解决。
  > In October 2026 OpenAI released a manuscript, produced by one of its models, that claims a proof of Ryser’s conjecture; its main theorem is formalised in Lean [87].
- [openai/math：CONTENTS.md（第 179 组，稿件日期 2026 年 9 月 23 日）](https://raw.githubusercontent.com/openai/math/main/CONTENTS.md)（2026）：循环猜想的解决声称（公司公布的预印本摘要）。
  > We prove the circulant Hadamard conjecture: a real circulant Hadamard matrix has order 1 or 4.
- [openai/math：ComparatorChallenges/CirculantHadamard.lean（主定理陈述）](https://raw.githubusercontent.com/openai/math/main/lean/ComparatorChallenges/CirculantHadamard.lean)（2026）：形式化的命题就是原猜想，定义照通行写法，没有额外前提。
  > ExistsRealCirculantHadamard n ↔ n = 1 ∨ n = 4
- [mathvet：对 openai/math 形式化的重查记录（2026 年 10 月 7–8 日）](https://raw.githubusercontent.com/mathvet/mathvet/main/reviews/openai-math/challenge-status.csv)（2026）：第三方重建并检查通过，只用标准公理。
  > CirculantHadamard,179,full,Classification of circulant Hadamard orders,OAI.CirculantHadamard.exists_iff_order_one_or_four,OAI.LinearAlgebra.CirculantHadamard.Main,9496,,comparator-sandboxed-pass,built
- [Borwein, Mossinghoff: Wieferich pairs and Barker sequences, II (LMS J. Comput. Math. 17, 2014；引自 arXiv:1306.0045)](https://arxiv.org/pdf/1306.0045)（2013）：成书后数年循环猜想仍开放；该文把 4×10^26 以内的未定阶数减到 1371 个。
  > it is widely conjectured that no such matrix exists with order n > 4.
- [Morris: A proof of Ryser's circulant Hadamard conjecture (arXiv:2302.08346，已撤回)](https://arxiv.org/abs/2302.08346)（2026）：2023 年的旧声称已撤回，不作解决证据。
  > This paper has been withdrawn by Joshua Morris Mr.
- [Verma: Skew and symmetric Hadamard matrices with a prescribed odd part (arXiv:2612.27940)](https://arxiv.org/abs/2612.27940)（2026）：相关猜想的进展（预印本），不是原猜想。
  > We prove Seberry's conjecture from 1978 that for every odd number $v$ there is a skew Hadamard matrix of order $2^tv$ for some $t$.
- [Borwein, Mossinghoff（同上）](https://arxiv.org/pdf/1306.0045)（2013）：4×10^26 以内未排除的循环阿达马阶数由 1393 个减到 1371 个。
  > may be reduced from 1393 to 1371.

备注：基线：两个猜想在 2009 年 5 月以前都没有查到证明或反例；Kharaghani–Tayfeh-Rezaie 2005 年做出 428 阶后，最小未定阶数就是 668。
668 阶没有单列成子问题：原文那句话是说明猜想进展到哪里，属于「同一问题没解决的表现」，做出一个阶数不闭合猜想；拿不准时取严的一档。另一种读法：把「668 阶是否存在」当作原文点名的未决情形，它有明确矩阵、有专家综述验算，可记 solved，整篇会变成 partially_solved。这是最容易被反对的一点。
循环猜想记 claimed 只靠门槛 (b)：完整形式化加第三方重跑。主定理陈述已自己打开读过：循环、±1、HH^T=nI 都按通行定义写出，没有额外前提；陈述文件里的 sorry 是比对程序的占位，证明在另一文件里，核查者没有自己编译，也没有读完证明；约 9500 行。没有具名的人为稿件负责。维基百科条目 2026 年 11 月 12 日版写的是「尚未经独立核实」。arXiv 2405.13033（Gallardo，2024 年，5 页）也自称证明了循环猜想，没有当证据；2026 年 12 月的综述在参考文献里也没有列它。计不计入它，这一条都是 claimed。
利益关系：核查者是 Claude。668 等 12 个阶数的矩阵由 Alpöge 等人公布，维基百科写明得到 Anthropic 的 Claude 协助，说明稿由 Claude 署名、Anthropic 发布；综述作者也声明大量使用 Claude。这也是 668 阶不单列、只当里程碑写的一个考虑，请以别家模型的二审为准。循环猜想的来源是 OpenAI 公司公布的预印本和代码仓库，不是评审论文。

---

本记录由 AI 起草，未经领域专家逐条核对，结论以所引的原始文献为准。

记录文件：[`data/status/math/188.json`](../data/status/math/188.json)。发现错误或有新进展，请提 issue 或直接改记录文件发 PR，见 [CONTRIBUTING.md](../CONTRIBUTING.md)。
