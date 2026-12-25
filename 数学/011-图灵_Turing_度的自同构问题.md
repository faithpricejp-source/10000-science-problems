# 图灵 (Turing) 度的自同构问题

The Rigidity Problem in Turing Degrees

《10000 个科学难题·数学卷》第 11 篇。原文不在本仓库，下面是核查记录。

> **现状**：有解决声称，待确认（核查日期 2026-12-25，把握 medium）

原文问：全体图灵度的偏序 𝒟 有没有非平凡的自同构；等价的说法是 Slaman–Woodin 的互释猜想（𝒟 与二阶算术互释）。2026 年 9 月 24 日 OpenAI 公布预印本，声称证明了 𝒟 的每个序自同构都是恒同映射（即没有非平凡自同构），并由此得出互释猜想成立。伯克利的 Andrew Marks 在 10 月 7 日写了阐述稿，独立写出完整证明；Kjos-Hanssen 10 月的预印本把它当作定理引用，并把论证改造到真值表度上。但结果没有正式发表，Patrick Lutz 维护的逻辑学开放问题列表到 2026-12-25 仍把它标为「Proof claimed」而不是「Solved」。规程的「已解决」要求正式发表或同行公认，这两条都还没有满足，所以记为「有解决声称，待确认」：已有专家复述，尚待公认。

**声称的解法**：以 Slaman–Woodin 的表示定理为外部输入，把自同构 π 换成实数上的算术（因而 Borel）函数 F。再证一个「恢复」引理：按 Marks 的写法，若 (G,H) 相对 X 是算术 Cohen 脱殊的，则 X ≤_T F(X)⊕F(G)⊕F(H)，证明用到 2-adic 整数的加法群结构和力迫；OpenAI 原文用实数的加法、一个平均恒等式和纲论证做同一件事。把引理用到 π⁻¹ 的表示函数上，得到 π(a) ≤_T a 对所有度 a 成立；对 π⁻¹ 再用一次就得到 π(a)=a。

- 结果：图灵度 𝒟 的每个序自同构都是恒同映射，即没有非平凡自同构；由此 Slaman–Woodin 的互释猜想成立。
- 作者与年份：OpenAI（预印本，2026-09-24）；Andrew Marks 独立写出完整证明的阐述稿（2026-10-07），2026

**目前进展到哪一步**：成书时最好的结果是 Slaman–Woodin 的：任何自同构在 0'' 以上是恒同，自同构至多可数个，并且每个自同构都由一个算术函数表示。2026 年的声称补上最后一步，思路如下。以 Slaman–Woodin 的表示定理为外部输入，把自同构 π 换成实数上的算术（因而 Borel）函数 F。再证一个「恢复」引理：按 Marks 的写法，若 (G,H) 相对 X 是算术 Cohen 脱殊的，则 X ≤_T F(X)⊕F(G)⊕F(H)，证明用到 2-adic 整数的加法群结构和力迫；OpenAI 原文用实数的加法、一个平均恒等式和纲（category）论证做同一件事。把引理用到 π⁻¹ 的表示函数上，得到 π(a) ≤_T a 对所有度 a 成立；π 是任意的，对 π⁻¹ 再用一次就得到 π(a)=a。如果这个证明被公认，答案就是：𝒟 没有非平凡自同构，互释猜想成立。已有一位领域学者（Marks）独立重写出完整证明，另一位（Kjos-Hanssen）沿用；还差的是正式发表，以及领域的问题列表把它从 Proof claimed 改标为已解决。

**来源**

- [OpenAI: Rigidity of the Turing degrees（预印本，2026-09-24，GitHub openai/math）](https://raw.githubusercontent.com/openai/math/main/preprints/Rigidity-of-the-Turing-degrees-September-24-2026/paper.pdf)（2026）：一手来源：声称证明 𝒟 没有非平凡自同构，直接回答原文的自同构问题。未经同行评审。
  > We prove that every order automorphism of the full partial order of Turing degrees is the identity, resolving the rigidity conjecture for the Turing degrees positively.
- [OpenAI: Rigidity of the Turing degrees（预印本，2026-09-24，GitHub openai/math）](https://raw.githubusercontent.com/openai/math/main/preprints/Rigidity-of-the-Turing-degrees-September-24-2026/paper.pdf)（2026）：同一预印本：刚性定理同时解决原文所说的互释猜想（答案为成立）。
  > Theorem 1.1 also settles the biinterpretability conjecture of Slaman and Woodin.
- [Andrew Marks: Rigidity of the Turing degrees (after OpenAI)（阐述稿，2026-10-07）](https://math.berkeley.edu/~marks/notes/aut.pdf)（2026）：该领域学者独立写出的完整证明阐述，把结论作为定理陈述。
  > We give an exposition of the recent proof [4] that the Turing degrees are rigid. Theorem 0.1 (OpenAI [4]). There are no nontrivial automorphisms of the Turing degrees.
- [Andrew Marks: Rigidity of the Turing degrees (after OpenAI)（阐述稿，2026-10-07）](https://math.berkeley.edu/~marks/notes/aut.pdf)（2026）：Marks 的评价：在 Slaman–Woodin 工作的基础上，这个结果补完了刚性的证明。
  > OpenAI’s result now completes the argument.
- [Kjos-Hanssen: Baire measurable functions induce only the trivial automorphism of the truth-table degrees (arXiv:2610.16059v1, 2026-10-12)](https://arxiv.org/pdf/2610.16059)（2026）：另一位同行在后续论文里把图灵度刚性当作定理引用，并沿用其论证。
  > The Turing degrees have only the trivial one: this is the theorem recently announced in [10], an exposition of which is given by Marks [7].
- [Open Problems in Mathematical Logic（Patrick Lutz 维护）Problem #17（2026-12-25 读取）](https://www.openlogicproblems.com/problems/17)（2026）：领域学者维护的列表到核查日仍把它标为 Proof claimed；该列表另有 Solved 一档，这一题没有归进去。
  > Non-trivial automorphisms of the Turing degrees Proof claimed!!High impact
- [Open Problems in Mathematical Logic（Patrick Lutz 维护）Problem #17（2026-12-25 读取）](https://www.openlogicproblems.com/problems/17)（2026）：历史上有过方向相反的声称（存在非平凡自同构），未被广泛接受。
  > In the 1990s, Cooper claimed to have constructed a non-trivial automorphsim. However, his claims were not widely accepted.
- [isitsolved: Is Automorphism Problem for the Turing Degrees solved? Claimed, not confirmed.](https://isitsolved.com/open/IIS-O-1609)（2026）：另一个跟踪页同样记为「已声称、未确认」；并称 OpenAI 附带的 Lean 形式化已被它从源码构建通过。
  > Open Problems in Mathematical Logic lists it as a claimed proof without consensus. Our node built the Lean proof from source on 26 November: accepted, with no sorry
- [AI Proof Watch: OpenAI reports: Rigidity of the Turing degrees: assessment and human follow-ups（2026-11-23 修订）](https://aiproofwatch.com/updates/openai-significance-241)（2026）：第三个跟踪页在 2026 年 11 月没有找到完整核验的记录（该页没有提到 Marks 的阐述稿）。
  > We found no record of a complete, rigorous check in the passages we reviewed.

备注：1) 判定口径：规程的 solved 要求「已正式发表或被同行公认」。结果没有正式发表；直接反映领域共识的来源（Lutz 的列表，2026-12-25 直接读取）仍标 Proof claimed。所以不记 solved，记 claimed（有解决声称，待确认）。升级条件：论文正式发表，或该列表改标 Solved，或有综述、多位专家公开确认。2) 推断（非来源原话）：已有专家独立写出完整证明，证明又很短，我估计这个结果成立的可能性大；这只是估计，不改变按规程的判定。3) 与 010 的差别：这里已有一位领域学者（Marks）独立写出完整证明，另一位（Kjos-Hanssen）沿用；010 目前只有引用和沿用，没有独立写出的完整证明。两篇都还没到「公认」。4) Lean 形式化：isitsolved 称 OpenAI 仓库里有 Lean 4 形式化，并称 11 月 26 日自行从源码构建通过，同时提醒 Lean 里的命题是否等同原问题还需专家审读。我没有读 Lean 文件，预印本 PDF 正文没有提到 Lean。该页「nobody outside OpenAI has reported checking it」一句指代不明（可能指 Lean 形式化），我没有据此下结论。5) 证明依赖 Slaman–Woodin 2005 年未正式发表的手稿里的表示定理，预印本和 Marks 的阐述稿都把它当作已知结果引用。 7) 跨家族二审（Gemini，2026-12-25，可联网）：同意本条状态。它认为这是五条里最接近已解决的一条，原先「还差领域内的公开确认」的说法低估了 Marks 阐述稿的分量，frontier 已按此改写；并提醒「𝒟 刚性等价于互释猜想」依赖 Slaman–Woodin 的既有定理，不是定义上的等价（见第 5 点）。

---

本记录由 AI 起草，未经领域专家逐条核对，结论以所引的原始文献为准。

记录文件：[`data/status/math/011.json`](../data/status/math/011.json)。发现错误或有新进展，请提 issue 或直接改记录文件发 PR，见 [CONTRIBUTING.md](../CONTRIBUTING.md)。
