# 奥特 (Vaught) 猜想与拓扑奥特猜想

Vaught's Conjecture and The Topological Vaught Conjecture

《10000 个科学难题·数学卷》第 1 篇。原文不在本仓库，下面是核查记录。

> **现状**：有解决声称，待确认（核查日期 2026-12-25，把握 medium）

原文有两个猜想：一阶完备理论的可数模型个数只能是可数或与实数一样多（Vaught 猜想）；Polish 群连续作用下轨道要么可数个、要么有「完备集那么多」（拓扑 Vaught 猜想，L_{ω1ω} 版是它的 S∞ 特例）。2026 年 10–12 月出现了否定两者的结果，但目前都只是预印本。Ackerman、Freer、Knight 在 2026-10-10 的 arXiv 预印本里构造了一个 L_{ω1ω} 语句，恰有 ℵ1 个可数模型且没有互不同构模型的完备集，并称证明已在 Lean 中形式化验证；这也是拓扑 Vaught 猜想在 S∞ 情形的反例。12 月 14 日 Hexagon 预印本站上又有两篇针对一阶逻辑的预印本：一篇用「转移定理」把无穷逻辑的反例搬到一阶逻辑，另一篇直接构造了一个图的一阶理论，两篇都附 Lean 形式化。这些结果都还没有经过同行评审或正式发表：转移定理那篇的第 2 版自称 working draft，图论构造那篇说人工撰写的版本后补；所以记为「有解决声称，待确认」而不是「已解决」。还要注意被否定的是「完备集」形式：原文写的「可数或与实数一样多」这一基数形式在连续统假设成立时自动为真，反例只说明它在 ℵ1 小于连续统时不成立。

| 子问题 | 状态 | 进展 |
|---|---|---|
| Vaught 猜想（一阶逻辑） | 有解决声称，待确认 | 2026-12-14 有两篇预印本各自声称否证了完备集形式。(1) Conant、Freitag、Harrison-Trainor、Terry（第 2 版稿面署名加入 Baldwin）证明「转移定理」：无穷逻辑中的任何反例都能转成一阶反例，再套用 Ackerman–Freer–Knight 10 月的 L_{ω1ω} 反例；这条路线依赖后者成立。第 1 版自述为 ChatGPT 生成的论证，第 2 版（稿面日期 12 月 18 日）由作者重写、部分引理证明由 AI 填补，仍自称 working draft。(2) Ackerman、Freer、Knight 给出不经转移的直接构造：一个小的、可判定的、完备的图的一阶理论，恰有 ℵ1 个可数模型、无完备集；文中说大部分文字由 GPT 在作者指导下写成，人工稿后补。两篇都附 Lean 形式化。都未经同行评审；一个声明追踪站在 12 月 17 日记录：团队之外还没有逻辑学家公开表态，也没有外部专家核对过形式化命题。成书前已知的正面结果（ω-稳定理论等）不受影响：猜想对这些理论类仍然成立。 |
| 拓扑 Vaught 猜想（含 L_{ω1ω} 版） | 有解决声称，待确认 | Ackerman、Freer、Knight 2026-10-10 的 arXiv 预印本构造了一个 L_{ω1ω} 语句，恰有 ℵ1 个可数模型且无完备集，沿用 Robin Knight 2002 年以来的框架（Knight 当年宣布的一阶反例未获普遍接受），摘要称证明已在 Lean 中形式化验证。L_{ω1ω} 版是拓扑猜想的 S∞ 情形，所以这同时否定一般的拓扑 Vaught 猜想；Shani 2026 年 12 月的笔记直接这样写。该结果已被后续预印本当作结论引用和使用（Gonzalez–Harrison-Trainor–Montalbán 以它为前提推出无穷逻辑版对布尔代数不成立；上面的一阶转移论文也以它为前提）。但成文稿自己说许多细节从略、完整稿另出，并且文稿并非每一行都经过形式化验证；尚未同行评审。对特定的群，猜想仍然成立：预印本引言列举了幂零 Polish 群、交换 Polish 群等已知情形。 |

**声称的解法**：无穷逻辑一侧：沿用 Robin Knight 2002 年以来的框架，构造一个 L_{ω1ω} 语句，恰有 ℵ1 个可数模型且没有完备集，作者称证明已在 Lean 中形式化。一阶一侧有两条路线：一条是「转移定理」，把无穷逻辑里的任何反例转成一阶反例，再套用上面的反例；另一条不经转移，直接构造一个小的、可判定的、完备的图的一阶理论。两条路线都附 Lean 形式化，文字稿大部分由 AI 生成或填补。

- 结果：否定（完备集形式）：无穷逻辑 L_{ω1ω} 中有恰好 ℵ1 个可数模型、且没有互不同构模型的完备集的语句，因而拓扑 Vaught 猜想在 S∞ 情形不成立；一阶逻辑中也有这样的完备理论。原文写的基数形式只在 ℵ1 小于连续统时才随之不成立。
- 作者与年份：Nathanael Ackerman、Cameron Freer、Robin Knight（无穷逻辑反例，以及一阶的直接构造）；Conant、Freitag、Harrison-Trainor、Terry，第 2 版加入 Baldwin（转移定理），2026

**目前进展到哪一步**：两个猜想都有预印本声称否定，并附 Lean 形式化证明，但还没有同行评审或团队外专家的确认。无穷逻辑一侧：2026-10-10 的反例有 Lean 形式化，作者称完整的形式证明已由 Comparator 核对并登记在 Palomar Registry，但文字稿省略了细节，完整稿未出。一阶一侧：12 月 14 日的两篇预印本（转移定理、图论直接构造）各有 Lean 形式化，文字大部分由 AI 生成或填补，人工可读版本仍在写。尚缺的是：正式发表或同行评审；团队之外的专家确认形式化的命题确实对应完备集形式的 Vaught 猜想。即使反例成立，「哪些理论、哪些 Polish 群满足 Vaught 猜想」仍是活跃问题，2026 年仍有针对特定理论类的肯定性结果在发表。

**来源**

- [Ackerman, Freer, Knight: A counterexample to Vaught's Conjecture for L_{ω1,ω}（arXiv:2610.15217v1，2026-10-10，预印本）](https://arxiv.org/pdf/2610.15217)（2026）：一手来源：声称否证 L_{ω1ω} Vaught 猜想（完备集形式），并称已在 Lean 中形式化验证。
  > We construct a sentence of Lω1 ,ω having exactly ℵ1 many countable models up to isomorphism, but no perfect set of non-isomorphic models. This disproves Vaught’s conjecture for infinitary logic. The construction follows a framework devised by Robin Knight, and the proof has been formally verified in Lean.
- [Ackerman, Freer, Knight（同上，引言）](https://arxiv.org/pdf/2610.15217)（2026）：L_{ω1ω} 版是拓扑 Vaught 猜想的 S∞ 情形，所以 L_{ω1ω} 反例也是拓扑猜想的反例。
  > This implies that Vaught’s conjecture for Lω1 ,ω can be seen as the S∞ case of what is known as the topological Vaught conjecture.
- [Ackerman, Freer, Knight（同上，作者自己的保留）](https://arxiv.org/pdf/2610.15217)（2026）：「尚未确认」一侧：文字稿不完整，完整稿另出。
  > Many details are elided, especially near the end of the argument; we plan to describe the argument more fully in a forthcoming manuscript.
- [Shani: Virtual equivalence classes, Vaught's conjecture, and Borel reducibility（arXiv:2612.37955，2026-12-22，预印本）](https://arxiv.org/pdf/2612.37955)（2026）：第三方预印本把 AFK 的反例当作结论引用，并明说拓扑 Vaught 猜想随之被否定。这是引用，不等于独立核验。
  > Remark 1.9. The Vaught’s conjecture was recently refuted [AFK26] (and therefore the topological Vaught’s conjecture is also refuted).
- [Gonzalez, Harrison-Trainor, Montalbán: Boolean algebras are faithfully Borel complete（arXiv:2612.00354，2026-11-30，预印本）](https://arxiv.org/pdf/2612.00354)（2026）：后续预印本以 AFK 反例为前提推出推论；措辞是 announced。该文与一阶转移论文有共同作者（Harrison-Trainor）。
  > As it turns out, not long before this work was completed, Ackerman, Freer, and Knight [AFK26] announced a counterexample to Vaught’s conjecture. Corollary 1.2. Infinitary Vaught’s conjecture is false for Boolean algebras.
- [Conant, Freitag, Harrison-Trainor, Terry: Vaught's conjecture is false（Hexagon 2612.01919v1，2026-12-14，预印本页面；页面的 Contributed by 一栏另列 Baldwin）](https://hexagonmath.org/2612.01919v1)（2026）：一手来源：声称经转移定理否证一阶 Vaught 猜想；结论以 AFK 的无穷逻辑反例为前提。
  > Together with Ackerman, Freer, and Knight's counterexample to Vaught's conjecture in infinitary logic, this resolves Vaught's conjecture in the negative in first-order logic.
- [Baldwin, Conant, Freitag, Harrison-Trainor, Terry: Vaught's conjecture is false（Hexagon 2612.01919v2 全文，稿面日期 2026-12-18）](https://hexagonmath.org/pdf/2612.01919v2)（2026）：「尚未确认」一侧：作者自称仍是工作稿。
  > This is version 2 of a working draft; see details below.
- [Ackerman, Freer, Knight: A short counterexample to the first-order Vaught conjecture（Hexagon 2612.02175v1，预印本）](https://hexagonmath.org/pdf/2612.02175v1)（2026）：一手来源：第二条路线，不经转移而直接构造一阶反例。
  > We give a short direct construction of a small decidable complete first-order theory of graphs with exactly ℵ1 many countable models up to isomorphism and no nonempty perfect set of pairwise nonisomorphic countable models.
- [Ackerman, Freer, Knight（同上，Methodology 一节）](https://hexagonmath.org/pdf/2612.02175v1)（2026）：「尚未确认」一侧：文字稿主要由 AI 写成，人工稿未出。
  > GPT Astra 6.3 wrote most of this text under our direction. A human-written version will follow.
- [ReasonCore: Vaught's conjecture falls in first-order logic, two Lean-checked preprints claim（2026-12-15，科技新闻站，非专业期刊）](https://reasoncore.dev/post/vaughts-conjecture-falls-in-first-order-logic-two-lean-checked-preprints-claim)（2026）：被否定的是完备集形式；基数形式只在 ℵ1 小于连续统时才不成立。同一页面还写明两项结果都未经同行评审。
  > It refutes the perfect-set formulation outright, and the proof makes no assumption about the continuum. The cardinal countable-or-continuum version fails only if ℵ₁ is smaller than the continuum.
- [Adem B10 声明追踪页：Four logicians say ChatGPT disproved Vaught's conjecture（最后更新 2026-12-17，声明追踪站，非专业期刊）](https://ademb10.com/claims/vaught-first-order)（2026）：截至 2026-12-17，一阶转移论文没有团队外专家的公开结论；该站自己重建了 Lean 工程并通过，但形式化命题用的是作者自己的文件。
  > no logician outside the team has said in public that the paper holds or has a gap, and no outside logician has checked the formal statement
- [Open Problems in Mathematical Logic（Patrick Lutz 维护），Problem #1 Vaught's Conjecture，2026-12-25 读取](https://openlogicproblems.com/problems/1)（2026）：领域学者维护的问题列表把 Vaught 猜想标为 Proof claimed（有证明声称），没有标为已解决；Claimed Proofs 一节记录了无穷逻辑反例及其后的一阶转移。
  > Ackerman, Freer and Knight have announced a counterexample to Vaught's Conjecture for

备注：判定口径：三篇核心文献都给出了完整的否证，但都未发表、未获团队外确认，按规程记 claimed（有解决声称，待确认）。这里的三篇核心文献都是预印本（arXiv 一篇、Hexagon 两篇），最早的才两个半月，一阶的两篇才 11 天。它们都附 Lean 形式化证明，这比普通预印本强得多，按规程，形式化验证本身不算确认（形式化的命题是否就是原问题，仍要专家审读），所以两个子问题都记 claimed，不记 solved。建议几个月后复查：一旦正式发表，或有团队外专家确认形式化命题无误，应改为 solved（否证）。以下是我的推断，来源没有直接说：两个猜想很可能确实已被否定，因为无穷逻辑的反例有形式化证明并已被后续工作使用，一阶一侧又有一条不经转移定理的直接构造；但图论那篇的摘要自述建立在无穷逻辑反例的简化和转移论证的想法之上，所以两条一阶路线并不完全独立。第二次 tinyfish 的结果里，postcutoff.com（AI 撰写的新闻聚合站）的列表摘要旁有 Confirmed 字样；我读了它的事件页，上面写的是 Checked by computer, not yet refereed 和 no outside expert had commented by 14 Dec，没有具名的外部专家确认，列表页本身没有读。日期以一手页面为准：arXiv 预印本 2026-10-10，Hexagon 两篇 2026-12-14，转移论文第 2 版稿面日期 12 月 18 日；维基条目写的 10 月 11 日和追踪站写的 12 月 13 日没有采用。署名：转移论文第 1 版是四位作者（图论那篇引作 [CFHT26]，ReasonCore 称 four-author paper，追踪站称 Four logicians），第 2 版稿面署名加入 Baldwin，与维基条目的说法一致；Hexagon 页面的 Contributed by 一栏在两个版本的页面上都列了五人，我推断那是页面级字段。 跨家族二审（Gemini，2026-12-25，可联网）：同意本条状态。它指出漏引了 Lutz 列表的第 1 题，已补：我直接读了该页，状态栏是 Proof claimed!!!（Gemini 说是 Open，与页面不符，以页面为准），与本条的判定一致。它还指出证据里 arXiv:2612.00354 的作者 Harrison-Trainor 同时是一阶转移论文的作者，所以那篇对无穷逻辑反例的引用不算团队外的独立引用。

---

本记录由 AI 起草，未经领域专家逐条核对，结论以所引的原始文献为准。

记录文件：[`data/status/math/001.json`](../data/status/math/001.json)。发现错误或有新进展，请提 issue 或直接改记录文件发 PR，见 [CONTRIBUTING.md](../CONTRIBUTING.md)。
