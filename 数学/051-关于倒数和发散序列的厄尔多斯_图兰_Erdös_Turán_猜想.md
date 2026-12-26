# 关于倒数和发散序列的厄尔多斯-图兰 (Erdös-Turán) 猜想

Erdös-Turán Conjecture on Sequence with The Sum of Reciprocals Divergent

《10000 个科学难题·数学卷》第 51 篇。原文不在本仓库，下面是核查记录。

> **现状**：有解决声称，待确认（核查日期 2026-12-25，把握 medium）

原文的猜想是：倒数和发散的正整数序列必含任意长的等差数列。长度为 3 的情形成书后已经证明（Bloom–Sisask 2020，Kelley–Meka 2023 给出强得多的界）。一般情形在 2026 年 10 月有了证明声称：OpenAI 公布了内部模型生成的约 200 页稿件，并附 Lean 形式化证明；形式化的命题就是原猜想，社区独立运行检查程序也通过了。但稿件没有经同行评审，也没有人读懂并写出可供人核对的证明，维护问题库的学者把它标为「开放（已有 Lean 证明）」，所以记「有解决声称」，还不算已解决。

| 子问题 | 状态 | 进展 |
|---|---|---|
| 完整猜想：倒数和发散的集合含任意长等差数列 | 有解决声称，待确认 | 有带机器检查的完整证明声称，未经同行评审。声称：OpenAI 稿件《Quasipolynomial Bounds for Arithmetic Progressions》（署 2026 年 9 月 23 日，10 月 6 日随仓库公开）证明，对每个固定的 k ≥ 3，{1,…,N} 中不含 k 项等差数列的子集至多有 C·N·exp(−c(log N)^ε) 个元素，由此推出猜想。已有的确认：仓库的 Lean 形式化陈述并证明了猜想本身；一个独立社区 2026 年 10 月 25–26 日用 Lean 的 comparator 重新检查，结果为通过，只用三条标准公理；问题库维护者、3 项情形的证明者之一 Thomas Bloom 称它是「原猜想的形式化证明」，并在论坛里说它「告诉我们命题为真」；Google DeepMind 的 formal-conjectures 库已把该题标为已解决。还缺什么：同行评审发表；人读懂并写成的证明。Terence Tao 名下仓库里的问题数据库写明「尚无人类读者消化，非形式状态仍为开放」。 |
| Erdős 的更强猜测：r_k(n) 小于 n 除以 log n 的任意次幂 | 有解决声称，待确认 | 与完整猜想出自同一份声称，占的是门槛 (b)。稿件的定理 1.1 给出 r_k(N) ≤ C·N·exp(−c(log N)^ε)。仓库的 Lean 代码里陈述的是弱一些的上界 C·N·exp(−c(log log N)^(1+η))，它仍比 N 除以 log N 的任何固定次幂小，所以也推出这条猜测；这个定量定理与倒数和命题在同一条 Lean 定理（manuscript_main_theorems）里一并证明，倒数和命题取的是它的第二个分量。还缺什么：交给独立检查的命题只有倒数和那一条，仓库说明写明定量上界不在其中；定量定理随同一条定理经过 Lean 内核，是我读代码后的推断，没有人单独为它出具检查结果。同行评审发表也还没有。问题库 erdosproblems.com 第 3 题的正文称更强的猜测「现在对所有 k ≥ 3 已知」，同时声明收录不代表认可证明正确。k = 3 的情形已由 Kelley 与 Meka 2023 年正式发表的结果证明（见下一条）。 |
| 长度为 3 的情形（原文未点名） | 已解决 | Bloom 与 Sisask 2020 年证明 r₃(N) ≪ N/(log N)^(1+c)，首次越过「对数障碍」，因而推出 3 项情形。Kelley 与 Meka 2023 年用全新的方法得到 r₃(N) ≤ N·2^(−Ω((log N)^β))，发表在理论计算机会议 FOCS 2023；这同时证明了原文提到的 Erdős 更强猜测 r_k(n) = O(n/(log n)^A) 的 k = 3 情形。Bloom 与 Sisask 随后写出数学家熟悉语言的版本（Essential Number Theory 2023），并把指数改进到 1/9。 |

**声称的解法**：密度增量法。设子集不含 k 项等差数列，就反复找到一块更小的「三角多项式胞腔」，使集合在其中的相对密度按固定倍数增大；增大的次数至多是 log(1/密度) 的量级，关键是控制每次缩小时区间长度的总损失只是 log(1/密度) 的多项式。输入的外部结果主要是 Leng–Sah–Sawhney 关于 Gowers 范数的区间逆定理和 Schoen–Sisask 的几乎周期性定理。得到密度上界后，按 2 的幂分段求和，就推出倒数和收敛，与假设矛盾。猜想本身另有 Lean 形式化证明。

- 结果：对任意正整数集合 A，若 A 中元素的倒数和发散，则 A 含任意有限长、公差为正的等差数列（原猜想的完整表述）
- 作者与年份：OpenAI（稿件由未具名的内部模型生成，以 OpenAI 名义发布，附 Lean 形式化证明），2026

**目前进展到哪一步**：（1）成书后被确认的进展：k = 3 的情形解决（Bloom–Sisask 2020；Kelley–Meka 2023）；原文说「Green 与 Tao 宣称」的 r₄(N) ≪ N/(log N)^c 已在 2017 年写成论文；k ≥ 5 时 Leng、Sah、Sawhney 2024 年得到 r_k(N) ≪ N·exp(−(log log N)^c)，这是人工证明的最好上界，仍不够推出猜想；下界方面，2024 年对 Behrend 1946 年的构造有了首次实质改进。（2）2026 年 10 月的声称：达到门槛靠的是完整的形式化证明，不是靠稿件。形式化的命题用标准库的可和性定义，要求公差为正，与原猜想一致；社区检查通过。稿件的主定理比形式化的更强：稿件写 N·exp(−c(log N)^ε)，Lean 里证明的是 N·exp(−c(log log N)^(1+η))，后者也足以推出猜想，但前者没有形式化。（3）还缺什么：同行评审发表，或人写的、别人核对过的证明；数论学者维护的列表明确把状态改为已解决。Bloom 等熟悉这个方向的人在论坛上说，更愿意等一个更简单的证明，而不是去读懂这一份。（4）什么情况下改成「已解决」：证明在评审刊物发表，或在评审论文里被当作已成立的结果引用，或 erdosproblems.com 与它的数据库把第 3 题标为已证明。

**来源**

- [OpenAI math 仓库：Lean 形式化范围说明（family 159，Erdős 倒数和猜想）](https://raw.githubusercontent.com/openai/math/main/lean/docs/159.md)（2026）：一手来源：Lean 形式化证明的正是倒数和猜想本身。
  > The formalization proves this statement: for every requested length, such a set contains a progression with positive common difference.
- [OpenAI math 仓库：Lean 形式化范围说明（family 159）](https://raw.githubusercontent.com/openai/math/main/lean/docs/159.md)（2026）：稿件的定量上界不在这份形式化命题之内。
  > The paper's quantitative upper bound for the largest progression-free subset of $\{1,\ldots,N\}$ is outside this statement.
- [OpenAI math 仓库：ErdosReciprocal.lean（供检查用的命题文件）](https://raw.githubusercontent.com/openai/math/main/lean/ComparatorChallenges/ErdosReciprocal.lean)（2026）：形式化命题：倒数不可和的集合对每个 k 都含 k 项等差数列；HasAP 的定义要求公差大于 0。
  > ∀ A : Set ℕ, ¬ Summable (reciprocalTerm A) → ∀ k : ℕ, HasAP A k
- [mathcommunity/oai-math-revised：comparator 检查结果表（2026-10-25 至 26）](https://raw.githubusercontent.com/mathcommunity/oai-math-revised/main/checks/comparator-2026-10-26/results.tsv)（2026）：独立社区重新运行检查，倒数和猜想一项通过。
  > ErdosReciprocal accepted 746c77956e8e936da5df5ae00e815246cd05bcf0
- [mathcommunity/oai-math-revised：LEAN_CHECKS.md（检查方法与局限）](https://raw.githubusercontent.com/mathcommunity/oai-math-revised/main/docs/LEAN_CHECKS.md)（2026）：「通过」的含义：证明了命题文件里写的命题，只用标准公理，内核接受。
  > An accepted run means: the proof module proves the statement written in the challenge file, using only the standard axioms, and the Lean kernel accepts it
- [OpenAI: Quasipolynomial Bounds for Arithmetic Progressions（稿件全文，2026-09-23）](https://raw.githubusercontent.com/openai/math/main/preprints/Quasipolynomial-Bounds-for-Arithmetic-Progressions-September-23-2026/paper.pdf)（2026）：稿件的方法：密度增量，主要外部输入是 Leng–Sah–Sawhney 逆定理与 Schoen–Sisask 几乎周期性定理。
  > The two principal external analytic inputs to the increment proof are the interval inverse theorem of Leng, Sah and Sawhney and the radius-sensitive almost-periodicity theorem of Schoen and Sisask
- [OpenAI math 仓库说明](https://raw.githubusercontent.com/openai/math/main/README.md)（2026）：稿件由内部模型生成，没有具名的人类作者。
  > This repository contains mathematical manuscripts and supporting proof artifacts produced by an unnamed internal OpenAI model.
- [OpenAI math 仓库：Progressions/Model.lean（Lean 里证明的定量界的定义）](https://raw.githubusercontent.com/openai/math/main/lean/OAI/Combinatorics/Progressions/Model.lean)（2026）：Lean 里的定量界弱于稿件主定理，但足以推出猜想。
  > C * N * Real.exp (-c * (Real.log (Real.log N)) ^ (1 + η))
- [teorth/erdosproblems 数据库：第 3 题条目（状态更新于 2026-10-16）](https://raw.githubusercontent.com/teorth/erdosproblems/main/data/problems.yaml)（2026）：问题数据库写明：已有 Lean 证明，但尚无人类读者消化，非形式状态仍为开放。
  > Not yet digested by a human reader, so the informal status remains open.
- [T. F. Bloom: Erdős Problem #3（erdosproblems.com，2026-12-20 编辑）](https://www.erdosproblems.com/3)（2026）：问题库维护者承认形式化证明的就是原猜想；该栏目声明收录不代表认可其正确性。
  > A formalised proof of the original conjecture of Erdős is available here
- [T. F. Bloom: Erdős Problem #3（erdosproblems.com，2026-12-20 编辑）](https://www.erdosproblems.com/3)（2026）：k = 3 的情形已被证明，由领域学者维护的问题列表写明。
  > Even the case $k=3$ is non-trivial, but was proved by Bloom and Sisask [BlSi20]. Much better bounds for $r_3(N)$ were subsequently proved by Kelley and Meka [KeMe23].
- [erdosproblems.com 论坛 blog:10（OpenAI 发布讨论帖，2026 年 10 月）](https://www.erdosproblems.com/forum/thread/blog:10)（2026）：论坛留言（页面显示发言人是 Thomas Bloom，2026-10-12）：认为该证明说明命题为真，但更愿意找更简单的证明。
  > is definitely interesting because it tells us (a) the statement is true and (b) some combination of existing techniques, pushed sufficiently far, is capable of proving it.
- [Bloom, Sisask: Breaking the logarithmic barrier in Roth's theorem on arithmetic progressions（arXiv:2007.03528）](https://arxiv.org/abs/2007.03528)（2020）：3 项情形（Erdős 猜想的第一个非平凡情形）的证明。
  > In particular, this proves the first non-trivial case of a conjecture of Erdős on arithmetic progressions.
- [Kelley, Meka: Strong Bounds for 3-Progressions（arXiv:2302.05537；FOCS 2023）](https://arxiv.org/abs/2302.05537)（2023）：强得多的 3 项界，经评审会议发表。
  > of size at least $2^{-O((\log N)^β)} \cdot N$ contains a non-trivial three-term arithmetic progression.
- [T. F. Bloom: Erdős Problem #140（erdosproblems.com）](https://www.erdosproblems.com/140)（2025）：原文提到的更强猜测 r_k(n) = O(n/(log n)^A) 在 k = 3 时已证明。
  > Proved by Kelley and Meka [KeMe23].
- [Leng, Milićević: Inverse theorem for a Kelley–Meka uniformity norm（arXiv:2612.23392，文献表）](https://arxiv.org/pdf/2612.23392)（2026）：Bloom–Sisask 重写的 Kelley–Meka 界已在 Essential Number Theory 发表。
  > [1] T.F. Bloom and O. Sisask, The Kelley–Meka bounds for sets free of three-term arithmetic progres- sions, Essent. Number Theory 2.1 (2023), 15–44.
- [Leng, Sah, Sawhney: Improved Bounds for Szemerédi's Theorem（arXiv:2402.17995）](https://arxiv.org/abs/2402.17995)（2024）：k ≥ 5 时人工证明的最好上界。
  > We show that for $k\ge 5$, there exists $c_k>0$ such that \[r_k(N)\ll N\exp(-(\log\log N)^{c_k}).\]
- [Green, Tao: New bounds for Szemerédi's theorem, III: A polylogarithmic bound for r₄(N)（arXiv:1705.01703；Mathematika 2017）](https://arxiv.org/abs/1705.01703)（2017）：原文说 Green 与 Tao「宣称」能证明的 r₄ 界已写成论文。
  > In this paper we further improve this to \[ r_4(N) \ll N(\log N)^{-c},\] which appears to be the limit of our methods.
- [Elsholtz, Hunter, Proske, Sauermann: Improving Behrend's construction（arXiv:2406.12290）](https://arxiv.org/abs/2406.12290)（2024）：3 项情形下界自 Behrend 1946 年以来的首次实质改进。
  > this is the first improvement upon a classical construction of Behrend from 1946 beyond lower-order factors
- [OpenAI: lean/OAI/Combinatorics/Progressions/Results/Conclusions.lean](https://raw.githubusercontent.com/openai/math/main/lean/OAI/Combinatorics/Progressions/Results/Conclusions.lean)（2026）：Lean 里定量上界定理与倒数和命题在同一条定理（manuscript_main_theorems）里一并证明。
  > QuantitativeDensityTheorem ∧ ReciprocalProgressionTheorem

备注：判「有解决声称」走的是规程门槛 (b)：完整形式化证明并通过机器检查。门槛 (a) 不满足，稿件没有具名作者，也没有说明经人全文核对。命题文件 ErdosReciprocal.lean 里证明处写 sorry 是设计如此：它只陈述命题，真正的证明在 Results/Conclusions.lean，检查程序比对两者。命题与原猜想一致是我自己读定义后的判断（自然数集合、倒数不可和、公差大于 0、对每个 k），Bloom 的页面也称它是原猜想的形式化证明。为什么不判「已解决」：来源之间有张力。erdosproblems.com 第 3 题正文自 2026-10-16 起写 Erdős 的更强猜测「now known for all k≥3」（它蕴含原猜想），Bloom 在论坛说命题为真；但同一页把证明放在「近期进展」栏并声明收录不代表认可正确性，题目仍按问句陈列，数据库写「open (Lean)」，也没有评审论文引用它。所以可信度记 medium：若二审认为维护者的上述措辞已算「问题列表明确说已解决」，整篇应升为已解决。论坛留言的发言人和日期来自网页的署名行，lit.py 缓存的文本里没有带出署名，核对时需打开原帖。原文提到的 Tao 的充分条件、Erdős 的更强猜测、Green 与 Tao 的宣称是条件句、猜测和预告，没有立子问题，结果写在 frontier。稿件篇幅（约 200 页）据第三方页面和论坛的说法。原书把 Furstenberg 的证明写成 1970 年（文献表是 1977 年），是原书如此。 二审后补列「Erdős 的更强猜测」一条：原文写了它，Gemini 盲审把它单列并判有解决声称；整篇状态不变。

---

本记录由 AI 起草，未经领域专家逐条核对，结论以所引的原始文献为准。

记录文件：[`data/status/math/051.json`](../data/status/math/051.json)。发现错误或有新进展，请提 issue 或直接改记录文件发 PR，见 [CONTRIBUTING.md](../CONTRIBUTING.md)。
