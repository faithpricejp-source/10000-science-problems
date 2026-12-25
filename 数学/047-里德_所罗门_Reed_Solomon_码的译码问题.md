# 里德--所罗门 (Reed-Solomon) 码的译码问题

The Decoding Problem for Reed-Solomon Codes

《10000 个科学难题·数学卷》第 47 篇。原文不在本仓库，下面是核查记录。

> **现状**：未解决（核查日期 2026-12-25，把握 medium）

原文问的是标准 Reed–Solomon 码 RS_q[q,k]（求值点取遍整个有限域）的三件事，整体仍未解决。（1）极大似然译码有没有多项式时间算法、是不是 NP-困难：没有定论，已有的 NP-困难性结果都要靠归约自己构造求值点集合，管不到标准码。（2）Guruswami–Sudan 界（约翰逊半径）能否改进：2026 年 9 月 Brakensiek 等五人的预印本声称在素域上对任意求值点集合给出了逼近列表译码容量的确定性多项式时间算法（低码率时求值点可以是整个域），随后有几个组的预印本复述、讲解和推广，但都还没有经过同行评审，记为「有解决声称」；二元扩域上另有预印本给出相反方向的超多项式列表下界。（3）纠错距离的计算复杂度：对标准码仍然没有复杂度结果。

| 子问题 | 状态 | 进展 |
|---|---|---|
| 问题 1：标准 Reed–Solomon 码极大似然译码的复杂度（有无多项式时间算法，是否 NP-困难） | 未解决 | NP-困难性一线有推进，但都不是标准码。Gandikota、Ghazi、Grigorescu（2016 年预印本，2018 年刊于 SIAM Journal on Computing）把 NP-困难的译码半径从覆盖半径下方 1 推到下方 c·log N/log log N；原文撰稿人万大庆与张俊 2026 年 9 月的预印本声称推到下方 n^α（0<α<1/2）。两者的求值点集合都是归约构造出来的、只占所在域的一小部分。万、张自己写明：这些结果没有给出标准本原码（求值集合为 F_Q 的非零元）和全长码（求值集合为整个 F_Q）的 NP-困难性，「在全长求值集合上保住 NP-困难性」仍是留下的挑战。多项式时间算法方面，见下一条的声称：它在素域上把可译的半径推到接近 n−k 的常数比例，但不处理精确的最近码字问题，也不处理与覆盖半径只差 o(n) 的半径。 |
| Guruswami–Sudan 界 q−√(qk) 能否改进（超过约翰逊半径的多项式时间译码） | 有解决声称，待确认 | 声称：能，在素域上。Brakensiek、Chen、Putterman、Zhang、Zheng 2026 年 9 月的预印本给出素域上 Reed–Solomon 码的确定性多项式时间列表译码算法，对任意互异求值点成立，半径远超约翰逊半径并逼近列表译码容量 1−R；低码率定理允许域的大小等于码长，即求值点正好是整个 F_q（标准码），推广到任意常数码率的推论要求 q≥Cn。方法仍是 Sudan 和 Guruswami–Sudan 的「插值加求根」，但插值多项式把未知消息多项式的若干阶 Hasse 导数也当作形式变量。作者说明证明借助了 AI（GPT-5.6 Sol），全部陈述和证明由作者独立核对并负责。已有的确认：Harsha、Kumar、Saptharishi 2026 年 10 月写了统一讲解稿，Alrabiah、Goyal、Guruswami 提供了推广到所有码率的归约（Brakensiek 等人文中致谢），并在自己的预印本里把它当作已有算法来对比，万大庆与张俊的预印本也把它当作已有结果引用。还缺：这些全是 2026 年 9–11 月的预印本，没有一篇经过同行评审。范围限制：结果只对素域（大特征）；Zhu 2026 年 10 月的预印本声称二元扩域 F_{2^h} 上的全长码在距离 1−R−ε_R 处有超多项式多个码字，所以对 q=2^h 的标准码不可能同样做到逼近容量。 |
| 问题 2：纠错距离 d(u, RS_q[q,k]) 的计算复杂度 | 未解决 | 判定「距离是否不超过给定半径」就是有界距离译码的判定形式，上面第一条说的情况同样适用：NP-完全性（含覆盖半径处的 deep hole 判定）只对构造出来的求值集合成立，标准码上没有复杂度结果。极端情形（距离等于覆盖半径 q−k 的字，即 deep hole）有进展：Cheng–Murray 猜想说全长码的 deep hole 只有插值多项式次数恰为 k 的字（特征 2 时有例外），2026 年 10 月有三份互相独立的预印本声称把它完全证明或对足够大的 q 证明，都未经评审；它即使成立，也只是让「是不是 deep hole」可以直接判定，一般的纠错距离怎么算仍无答案。 |

**目前进展到哪一步**：（1）NP-困难性：Guruswami–Vardy（2005，覆盖半径下方 1）之后，Gandikota–Ghazi–Grigorescu 推到下方 c·log N/log log N，万大庆–张俊 2026 年的预印本声称推到下方 n^α；求值集合都由归约构造，标准码（本原码、全长码）的 NP-困难性没有建立。（2）超过约翰逊半径：此前一系列工作证明随机求值点的 Reed–Solomon 码在组合意义上达到列表译码容量，但没有算法；2026 年 9 月 Brakensiek 等人声称给出素域上任意求值点集合、逼近容量的确定性多项式时间算法，10–11 月已有讲解稿和多篇后续预印本，尚无同行评审的发表。正式发表，或有经评审的论文把它当作定理引用之后，第二个子问题应改为「已解决」（范围：素域）；扩域上的标准码则有 Zhu 声称的反向结果。（3）deep hole：全长码的 Cheng–Murray 猜想在 2026 年 10 月有三份预印本声称解决（Chen–Huang 对 q>19683，Fang 声称完全解决，Fan 另有一份），未经评审。（4）没有闭合的：标准码上精确的最近码字问题（MLD）、与覆盖半径只差 o(n) 的半径、以及纠错距离的计算复杂度。

**来源**

- [Wan, Zhang: NP-Hardness of Bounded Distance Decoding for Reed-Solomon Codes (arXiv:2609.29120，预印本；第一作者即原文撰稿人万大庆)](https://arxiv.org/pdf/2609.29120)（2026）：已有的 NP-困难性结果允许求值点作为输入的一部分，构造只用到所在域的一小部分元素。
  > These NP-hardness results allow the evaluation points to be part of the input, and their constructions use only a small subset of the ambient field.
- [Wan, Zhang: NP-Hardness of Bounded Distance Decoding for Reed-Solomon Codes (arXiv:2609.29120，预印本；第一作者即原文撰稿人万大庆)](https://arxiv.org/pdf/2609.29120)（2026）：2026 年：标准本原码与全长 Reed–Solomon 码的 NP-困难性仍未解决（原文撰稿人自己的说法）。
  > Our result therefore strengthens the deterministic NP-hardness line of work without resolving NP-hardness for standard primitive or extended full-length Reed–Solomon codes.
- [Wan, Zhang: NP-Hardness of Bounded Distance Decoding for Reed-Solomon Codes (arXiv:2609.29120，预印本；第一作者即原文撰稿人万大庆)](https://arxiv.org/pdf/2609.29120)（2026）：留下的两个挑战：在全长求值集合上保住 NP-困难性；在常数码率下得到与覆盖半径相差 Ω(n) 的困难性。
  > Two further challenges remain: preserving NP-hardness with a full-length evaluation set, and obtaining a gap d = Ω(n) at constant rate.
- [Wan, Zhang: NP-Hardness of Bounded Distance Decoding for Reed-Solomon Codes (arXiv:2609.29120，预印本；第一作者即原文撰稿人万大庆)](https://arxiv.org/pdf/2609.29120)（2026）：作者以外的学者把 Brakensiek 等人的结果当作已有结果复述：素域上、低常数码率下超过约翰逊半径的确定性多项式时间列表译码算法。
  > Brakensiek, Chen, Putterman, Zhang, and Zheng [Br+26] have now given a deterministic polynomial-time list-decoding algorithm beyond the Johnson radius over prime fields in the low constant-rate regime.
- [Wan, Zhang: NP-Hardness of Bounded Distance Decoding for Reed-Solomon Codes (arXiv:2609.29120，预印本；第一作者即原文撰稿人万大庆)](https://arxiv.org/pdf/2609.29120)（2026）：Brakensiek 等人的结果不处理精确的最近码字译码，也不处理与覆盖半径只差 o(n) 的半径。
  > This result does not address exact nearest-codeword decoding or a gap below the covering radius that vanishes as a fraction of n.
- [Wan, Zhang: NP-Hardness of Bounded Distance Decoding for Reed-Solomon Codes (arXiv:2609.29120，预印本；第一作者即原文撰稿人万大庆)](https://arxiv.org/pdf/2609.29120)（2026）：deep hole 判定的 coNP-完全性来自 Guruswami–Vardy 与 Cheng–Murray 的归约（求值集合是构造的）。
  > The reduction of Guruswami–Vardy and Cheng–Murray therefore gives NP-completeness of non-deep-hole recognition and coNP-completeness of deep-hole recognition for Reed–Solomon codes [GV05, CM07].
- [Brakensiek, Chen, Putterman, Zhang, Zheng: Algorithmic List Decoding of Reed–Solomon Codes up to Capacity (arXiv:2609.08005v1，预印本；ECCC TR26-164)](https://arxiv.org/pdf/2609.08005)（2026）：声称：素域上、任意常数码率、任意互异求值点，Reed–Solomon 码可以在多项式时间内列表译码到远超约翰逊半径，直至容量。
  > In this paper, we resolve this question in the affirmative for any constant rates over prime fields. Specifically, we give a polynomial-time algorithm that list decodes Reed–Solomon codes substantially beyond the Johnson radius (even achieving list decoding capacity!). The result holds for arbitrary sets of distinct evaluation points, with no randomness assumption.
- [Brakensiek, Chen, Putterman, Zhang, Zheng: Algorithmic List Decoding of Reed–Solomon Codes up to Capacity (arXiv:2609.08005v1，预印本；ECCC TR26-164)](https://arxiv.org/pdf/2609.08005)（2026）：小的常数码率下，算法对求值点正好是整个 F_q 的 Reed–Solomon 码（即原文的标准码）成立；引文截在公式之前。
  > In particular, for small constant rates, our algorithm works for Reed–Solomon codes where the evaluation points are precisely
- [Brakensiek, Chen, Putterman, Zhang, Zheng: Algorithmic List Decoding of Reed–Solomon Codes up to Capacity (arXiv:2609.08005v1，预印本；ECCC TR26-164)](https://arxiv.org/pdf/2609.08005)（2026）：此前的状况：随机求值点的码在组合意义上超过约翰逊半径，但没有已知的高效算法达到这个半径。
  > Moreover, even for the RS codes with random evaluation points covered by these results, no efficient algorithm is known to attain their beyond-Johnson decoding radius.
- [Brakensiek, Chen, Putterman, Zhang, Zheng: Algorithmic List Decoding of Reed–Solomon Codes up to Capacity (arXiv:2609.08005v1，预印本；ECCC TR26-164)](https://arxiv.org/pdf/2609.08005)（2026）：作者关于 AI 使用的说明：全部数学陈述和证明由作者独立核对并负责（满足「具名作者断言、经人核对」这一条）。
  > All mathematical statements, proofs, and conclusions were subsequently developed and independently verified by the authors, who take full responsibility for the contents of this paper.
- [Harsha, Kumar, Saptharishi: Reed-Solomon Codes at Capacity: Algorithmic List-Decoding and Proximity Gaps (arXiv:2610.08610，预印本)，摘要](https://arxiv.org/abs/2610.08610)（2026）：另一组学者复述该结果并写了统一讲解稿（大特征域上 Reed–Solomon 码可算法地列表译码到容量）。
  > Recently, Brakensiek, Chen, Putterman, Zhang, and Zheng, in a remarkable breakthrough, showed that Reed-Solomon (RS) codes over fields of large characteristic are algorithmically list-decodable all the way up to capacity. Building on this result, Jeronimo subsequently extended these techniques to solve the proximity-gaps question for RS codes. In this article, we give a unified and transparent exposition of these results.
- [Zhu: Superpolynomial Lists for Reed-Solomon Codes over Binary Extension Fields (arXiv:2610.15815，预印本)，摘要](https://arxiv.org/abs/2610.15815)（2026）：反方向的声称：二元扩域上的全域 Reed–Solomon 码在接近容量的半径上有超多项式多个码字，逼近容量的多项式列表不是对所有域都成立。
  > Thus capacity-approaching polynomial list size for Reed--Solomon codes is not uniform over the underlying field, and the obstruction occurs at every fixed rate.
- [Gandikota, Ghazi, Grigorescu: NP-Hardness of Reed-Solomon Decoding, and the Prouhet-Tarry-Escott Problem (arXiv:1611.03069；SIAM J. Comput. 2018)，摘要](https://arxiv.org/abs/1611.03069)（2016）：成书后 NP-困难性的第一步推进：长度 N、维数 K=O(N) 的 Reed–Solomon 码译 N−K−c·log N/log log N 个以上错误是 NP-困难的。
  > We show the first NP-hardness results for asymptotically smaller decoding radii than the maximum likelihood decoding radius of Guruswami and Vardy. Specifically, for Reed-Solomon codes of length $N$ and dimension $K=O(N)$, we show that it is NP-hard to decode more than $ N-K- c\frac{\log N}{\log\log N}$ errors (with $c>0$ an absolute constant).
- [Wan, Zhang: NP-Hardness of Bounded Distance Decoding for Reed-Solomon Codes (arXiv:2609.29120，预印本；第一作者即原文撰稿人万大庆)，摘要](https://arxiv.org/abs/2609.29120)（2026）：万大庆–张俊声称的新结果：在显式表示的有限扩域上，译码半径比覆盖半径小 ⌊n^α⌋（0<α<1/2）时有界距离译码是 NP-完全的（求值集合由归约构造）。
  > We prove that, for every fixed rational $0<α<1/2$, bounded-distance decoding is NP-complete under deterministic polynomial-time many-one reductions over explicitly represented finite extension fields for the additive gap $d=\lfloor n^α\rfloor$ below the covering radius.
- [Brakensiek, Chen, Putterman, Zhang, Zheng: Algorithmic List Decoding of Reed–Solomon Codes up to Capacity (arXiv:2609.08005v1，预印本；ECCC TR26-164)](https://arxiv.org/pdf/2609.08005)（2026）：方法：插值多项式不只含未知的消息多项式，还把它的若干阶 Hasse 导数当作额外的形式变量。
  > Indeed, rather than constructing an interpolating polynomial involving only the unknown message polynomial 𝑃(𝑋), we introduce several of its Hasse derivatives as additional formal variables.
- [Alrabiah, Goyal, Guruswami: Explicit Reed-Solomon Subspace Designs: Optimal List and Line Decoding (arXiv:2610.36215，预印本)，摘要](https://arxiv.org/abs/2610.36215)（2026）：第三组学者在自己的预印本里把 Brakensiek 等人的算法当作已有结果来对比：它对素域上每一个 Reed–Solomon 码列表译码到容量。
  > Compared to the recent algorithm of Brakensiek, Chen, Putterman, Zhang, and Zheng (2026), which list decodes every Reed-Solomon code over prime fields up to capacity
- [Fan: Deep holes of Reed-Solomon and projective Reed–Solomon codes (arXiv:2610.31460，预印本)，摘要](https://arxiv.org/abs/2610.31460)（2026）：第三份 deep hole 预印本的声称：对所有 q 解决全长码与本原码的情形。
  > We settle the full-length and primitive cases for all $q$
- [Chen, Huang: Deep holes of full-length Reed–Solomon codes (arXiv:2610.29429，预印本)，摘要](https://arxiv.org/abs/2610.29429)（2026）：声称：q>19683 时解决全长码的 Cheng–Murray deep hole 问题，q 为奇数时 deep hole 恰是次数为 k 的字。
  > we settle the Cheng--Murray deep-hole problem for full-length Reed--Solomon codes in every dimension $2\le k\le q-2$, with the characteristic-two cases stated explicitly. For odd $q$, the deep holes are precisely the words of degree $k$.
- [Fang: The Cheng-Murray Conjecture on Deep Holes of Full-Length Reed-Solomon Codes (arXiv:2610.31531，预印本)，摘要](https://arxiv.org/abs/2610.31531)（2026）：声称：此前猜想只对 k≤p−1 和 k≥⌊(q−1)/2⌋ 成立，该文补上剩余范围，完全解决 Cheng–Murray 猜想。
  > Previous results established the conjecture for $k\le p-1$ and for $k\ge\lfloor(q-1)/2\rfloor$, where $p$ is the characteristic of $\mathbb{F}_q$. In this paper, we prove the Cheng--Murray conjecture in the remaining range $3\le k\le\lfloor q/2\rfloor$, thereby resolving it completely.

备注：判法说明。（1）整篇按子问题规则取 unsolved：只有第二个子问题有解决声称，另外两个仍开放。（2）第二个子问题记 claimed 的理由：Brakensiek 等人是具名作者，写明证明经作者独立核对；另有至少两组学者在自己的稿件里复述或沿用。没有记 solved，因为检索到的全部是 2026 年 9–11 月的预印本（arXiv、ECCC、IACR ePrint），没有同行评审的发表，也没有查到经评审的论文引用它。这个声称是「在素域上能改进」，不是对所有 q；原文问的标准码 RS_q[q,k] 在 q 为素数、码率为小常数时被它覆盖（作者原话：求值点可以正好是 F_q），q 为素数幂的情形不在内。把一个有适用范围的声称记成 claimed 而不是 unsolved，是我对规程的套法，交回时会单独指出。（3）原文说「对于任意充分大的纠错距离，人们相信答案是否定的」，这是作者的预期，不是待判的子问题；与覆盖半径只差 o(n) 的半径上，困难性证据（Cheng–Wan 的离散对数归约）仍然有效，新算法没有触及。（4）万大庆–张俊的预印本声明用了 ChatGPT Pro 协助推导和写作、作者对内容负责；我只用它对现状的陈述（什么还没解决），没有把它声称的新 NP-困难性定理当作已确认的结果。检索中看到但没有读原文的：Chatterjee 等人（arXiv:2610.31922）、Kopparty–Sha（arXiv:2610.38022）、IACR ePrint 2026/2056。

---

本记录由 AI 起草，未经领域专家逐条核对，结论以所引的原始文献为准。

记录文件：[`data/status/math/047.json`](../data/status/math/047.json)。发现错误或有新进展，请提 issue 或直接改记录文件发 PR，见 [CONTRIBUTING.md](../CONTRIBUTING.md)。
