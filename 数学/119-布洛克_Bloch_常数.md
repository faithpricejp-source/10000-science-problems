# 布洛克 (Bloch) 常数

Bloch Constant

《10000 个科学难题·数学卷》第 119 篇。原文不在本仓库，下面是核查记录。

> **现状**：有解决声称，待确认（核查日期 2026-12-25，把握 medium）

把单位圆盘用一个在中心处放大率为 1 的解析函数映出去，像里总能找到一个不重叠的完整圆盘；对所有这样的函数都保证得到的最大半径，就叫布洛克常数。它的准确值至今不知道，1937 年 Ahlfors 和 Grunsky 猜它等于一个用伽马函数写出的数 0.4718617…。2026 年 10 月，西安交通大学的 Teng Zhang 贴出预印本，证明布洛克常数严格小于这个数，也就是猜想不成立；他同时公布了通过 Lean 机器检查的完整形式化。这个结果还没有期刊评审，也没有查到专家确认，所以记为「声称已解决」。

**声称的解法**：从一个由等边三角形铺成的亏格 2 平移曲面出发，它的展开映射给出一个 Ahlfors–Grunsky 函数；把曲面上一条水平柱面稍作剪切变形，解相应的 Beltrami 方程得到一族新的规范化全纯函数，证明变形方向选对时，像中单叶圆盘的最大半径严格变小。

- 结果：声称否定解决：布洛克常数 B 严格小于 Ahlfors–Grunsky 值 A_AG = Γ(1/3)Γ(11/12)/(√(1+√3) Γ(1/4)) = 0.47186165…，并给出 B < A_AG − 1.3×10⁻⁹。B 的准确值仍不知道。
- 作者与年份：Teng Zhang（西安交通大学），2026

**目前进展到哪一步**：（1）声称的否证：Zhang 的预印本 2026 年 10 月 12 日贴出（第 1 版），具名作者声明原稿的论证由本人独立推导、核对并写成，ChatGPT 用于英文润色和部分思路讨论，Lean 形式化由 OpenAI 的 Codex 生成。Lean 仓库说明写明定理 1.1、推论 1.2、定理 1.3 都通过内核检查，没有额外假设，只用标准公理；最后的验收记录是 11 月 2 日。命题按通行定义写出布洛克半径和布洛克常数。（2）还缺什么：没有期刊评审；没有查到领域专家核对过论文或形式化命题的公开说明；Damek Davis、Paata Ivanisvili 与陶哲轩维护的优化常数表把这一条收进去，但加了星号，星号的意思是「可得的核验程度目前很低」，表里不带星号的上界仍是 Ahlfors–Grunsky 值。（3）后续：同一张表列出沿这条路线把上界降到 0.4718564447 的工作，也带星号。（4）下界：成书时最好的是 √3/4 加万分之几；Wikström 2026 年 8 月的预印本用区间算术严格验证到 √3/4+0.0153≈0.4483；常数表不带星号的下界是 0.4528；2026 年 12 月 23 日有一份 AI 生成、作者声明未核对数学论证的稿件称下界可到 0.471。（5）什么情况下改成已解决：论文经评审发表并被别人当作定理引用，或领域学者的综述、问题表写明猜想已被否定而不再加核验保留。

**来源**

- [Teng Zhang: The Bloch constant is strictly smaller than the Ahlfors–Grunsky value (arXiv:2610.16808v1, 2026-10-12)](https://arxiv.org/pdf/2610.16808)（2026）：声称否定原文的 Ahlfors–Grunsky 猜想。
  > We prove that the classical Bloch constant is strictly smaller than the Ahlfors–Grunsky value, disproving the famous Bloch constant conjecture.
- [Teng Zhang（同上）](https://arxiv.org/pdf/2610.16808)（2026）：被否定的命题就是原文写的 B 等于那个伽马函数值；(1.1) 是 Ahlfors–Grunsky 的上界。
  > They conjectured that equality holds in (1.1), which is known as the Bloch constant conjecture.
- [Teng Zhang（同上）](https://arxiv.org/pdf/2610.16808)（2026）：具名作者声明核对过全文（门槛 (a)）；同段披露 ChatGPT 的用途。
  > The mathematical arguments and proofs in the original manuscript were independently developed, checked, and written by the author.
- [Teng Zhang（同上）](https://arxiv.org/pdf/2610.16808)（2026）：形式化由 AI 生成，由 Lean 内核检查。
  > The Lean 4 formalization in [19] was generated using OpenAI’s Codex and checked by the Lean kernel.
- [Bloch-constant 仓库：Paper-to-Lean statement map（无日期，验收记录为 2026-11-02）](https://raw.githubusercontent.com/zhangteng2000/Bloch-constant/main/formalization/STATEMENTS.md)（2026）：形式化按公认定义写出布洛克常数。
  > The Bloch constant is the infimum of these radii over normalized functions.
- [Bloch-constant 仓库（同上）](https://raw.githubusercontent.com/zhangteng2000/Bloch-constant/main/formalization/STATEMENTS.md)（2026）：三条主要定理没有额外公理（门槛 (b)）；这是仓库自己的审计记录。
  > report exactly the standard axiom dependencies `propext`, `Classical.choice`, and `Quot.sound` for all three final declarations
- [Bloch-constant 仓库：Recorded ordinary Lean kernel checks](https://raw.githubusercontent.com/zhangteng2000/Bloch-constant/main/formalization/VERIFICATION.md)（2026）：完整构建的记录，同页写明最后验收日期 2026-11-02。
  > Theorem 1.1, Corollary 1.2, and Theorem 1.3 passed the recorded ordinary Lean compilation and root audits.
- [teorth/optimizationproblems：Bloch’s constant（57a，无日期，文中列到 2026 年的结果）](https://raw.githubusercontent.com/teorth/optimizationproblems/main/constants/57a.md)（2026）：作者以外维护的常数表收录了这一结果，所在行的上界带星号。
  > Corollary 1.2 of Theorem 1.1, disproving the Ahlfors–Grunsky (Bloch constant) conjecture.
- [teorth/optimizationproblems 首页（无日期，文中最晚提到 2026-12-14）](https://github.com/teorth/optimizationproblems)（2026）：星号的含义：核验程度目前很低，所以不能当作「问题列表写明已解决」。
  > Bounds for which the level of available verification is currently at minimal levels will be marked with an asterisk in the table below.
- [Wikström: An improved lower bound for Bloch's constant (arXiv:2608.17660)](https://arxiv.org/abs/2608.17660)（2026）：下界的最新进展：B ≥ √3/4+0.0153。
  > improving the lower bounds by Chen--Gauthier ($\sqrt{3}/4+2\cdot10^{-4}$) and Xiong ($\sqrt{3}/4+3\cdot10^{-4}$)
- [Choi: A computer-assisted proof that Bloch's constant is at least 0.471 (hexagon:2612.06418v1, 2026-12-23)](https://hexagonmath.org/2612.06418v1)（2026）：称下界到 0.471 的 AI 生成稿，作者自述未核对数学论证，只当线索。
  > The result has not been peer reviewed, and it has not been formalized in a proof assistant.

备注：原文只有一句猜想，没有写「尚未证明」；「进一步猜测」就是它自己说的未决之事，因此不拆子问题。Bloch 常数的准确值是另一个更大的问题，原文没有单独写成未知，它在猜想被否定后仍然开放，写进 frontier。
为什么记 claimed 而不记 solved：没有期刊论文，没有评审论文引用，常数表带星号；按规程门槛 (a)(b) 两条都满足，不满足 solved 的两条路。预印本贴出约十周，不属于「近几周」；而且有完整形式化。
核查者没有自己重建 Lean 项目，也没有逐行核对形式化命题，只读了仓库的命题对照表和构建记录，两份都是作者一方提供的。论文 v1 的日期（10 月 12 日）早于仓库记录的定理 1.3 验收日期（11 月 2 日）。
基线：成书前没有查到证明或否证；常数表引用的 2023 年文献仍把它写作猜想（只在常数表里见到转述，没有读那篇文献）。
涉及 AI 与利益关系：否证用到 OpenAI 的 ChatGPT 与 Codex，来源是论文自己的披露，不是公司公告。二审后又在论文全文里查过：致谢只写 ChatGPT（英文润色、探讨部分论证的思路）和 Codex（生成 Lean 形式化），没有出现 Claude 或 Anthropic。与 Claude 有关的只有另一份稿件，即 frontier 里 Choi 的 0.471 下界稿：由 Claude Opus 5.6 生成，作者声明没有核对数学论证；核查者自己也是 Claude，利益关系只针对这一份，它只当线索，不是判档依据。
57a 页抓取时有几处以「<」开头的文字被当成标签吃掉，引文避开了这些地方。
二审后补记（2026-12-26）：Gemini 二审把「求 B 的精确值」单列为未解决的子问题，整篇因此判未解决。这里维持不拆：原文只提出 Ahlfors–Grunsky 一个猜想，没有另说精确值未知；GPT 二审同判，整篇为有解决声称。

---

本记录由 AI 起草，未经领域专家逐条核对，结论以所引的原始文献为准。

记录文件：[`data/status/math/119.json`](../data/status/math/119.json)。发现错误或有新进展，请提 issue 或直接改记录文件发 PR，见 [CONTRIBUTING.md](../CONTRIBUTING.md)。
