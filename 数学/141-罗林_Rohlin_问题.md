# 罗林 (Rohlin) 问题

Rohlin's Problem

《10000 个科学难题·数学卷》第 141 篇。原文不在本仓库，下面是核查记录。

> **现状**：有解决声称，待确认（核查日期 2026-12-25，把握 medium）

一个随时间演化、保持概率不变的系统叫「混合」的，意思是相隔很久的两次观测几乎互不相干。罗林 1949 年问：两次观测互不相干，能不能推出相隔都很久的三次、四次、任意多次观测也一起互不相干？成书时只在奇异谱、秩有限等几类系统上知道答案是「能」。2024 年 11 月的专门综述仍说问题开放。2026 年 10 月 6 日 OpenAI 公布了一份署期 9 月 23 日的手稿，声称对单个变换的一般情形给出肯定回答，附有完整的 Lean 形式化证明；两个外部项目重跑了机器检查并通过，伦敦帝国理工学院等处两位作者的预印本已把它当作答案引用。手稿没有经过同行评审，也没有查到遍历论专家的综述写明已解决，所以记为「有解决声称」。

**声称的解法**：反证。取最小的不成立的阶 k，先把反例化成一个零熵、有限字母表的混合过程；对「时间间隔趋于无穷」所得的极限自联结构造饱和的有序阵列扩张，用行、列条件期望算子提取出模为 1 的函数构成的可交换群；再利用只有一个时间方向和零熵，证明这个过程与这些函数在长时间平均下的相关趋于零，与反例保留的正相关矛盾。附 Lean 4 形式化。

- 结果：声称（肯定解决）：任意概率空间上每个可逆的、（2 重）混合的保测变换都是任意有限阶混合的；推论 8.1 推广到不可逆的混合自同态和（在 L¹ 上强连续的）混合流。
- 作者与年份：OpenAI（手稿只署公司名；库的说明称由未具名的内部模型生成），2026

**目前进展到哪一步**：（1）声称已有的确认：Lean 主定理 mixing_all_finite_orders 对任意概率空间、任意可逆保测变换、任意 k≥3 陈述，混合和 k 阶混合是仓库自己写的定义，由 Mathlib 的测度与极限直接展开，与通行定义一致；证明模块末尾就是这条定理。两个外部项目用 comparator 重跑通过：MathVet（2026 年 10 月 8 日和 11 月 1 日，判定命题「full」，只用三条标准公理）和 oai-math-revised（10 月 25—26 日，当时的配置不核对四个定义的内容，OpenAI 10 月 26 日已改掉）。Bassols Cornudella 与 Castro 2026 年 10 月 12 日的预印本写这个问题「最近得到了肯定回答」。（2）还缺：同行评审的发表，或遍历论专家的综述、问题列表写明已解决，或评审刊物上的论文把它当既成定理引用；有了其中之一应改记「已解决」。（3）这次声称之前成书后的进展都是特殊的类：例如 Kanigowski、Kułaga-Przymus、Ulcigrai 2016 年证明高亏格曲面上典型保面积流的混合极小分支是任意阶混合的；到 2024 年 11 月 Ryzhikov 的综述仍称一般问题开放。（4）范围：结论只管单个变换（一个时间方向）；两个以上时间方向的作用，Ledrappier 的反例依旧成立，与此不矛盾。

**来源**

- [OpenAI: Rokhlin's multiple-mixing problem for one transformation（手稿，2026-09-23）](https://raw.githubusercontent.com/openai/math/main/preprints/Rokhlins-multiple-mixing-problem-for-one-transformation-September-23-2026/paper.pdf)（2026）：声称的主定理，正是原文的问题。
  > Theorem 1.1. Every invertible mixing probability-preserving transformation is mixing of every finite order.
- [OpenAI（同上，引言）](https://raw.githubusercontent.com/openai/math/main/preprints/Rokhlins-multiple-mixing-problem-for-one-transformation-September-23-2026/paper.pdf)（2026）：作者一方明确称已回答罗林问题。
  > Theorem 1.1 answers Rokhlin’s multiple-mixing problem affirmatively for one transformation.
- [openai/math: ComparatorChallenges/Rokhlin.lean（形式化命题）](https://raw.githubusercontent.com/openai/math/main/lean/ComparatorChallenges/Rokhlin.lean)（2026）：形式化的命题：混合的可逆保测变换对每个 k≥3 是 k 阶混合；定义用 Mathlib 的标准对象写出。
  > ∀ k : ℕ, 3 ≤ k → MixingOfOrder μ T k := by
- [openai/math: OAI/Dynamics/MultipleMixing/Main.lean（证明模块）](https://raw.githubusercontent.com/openai/math/main/lean/OAI/Dynamics/MultipleMixing/Main.lean)（2026）：证明模块里同名定理带有证明；这个文件里没有 sorry 或 axiom。
  > theorem mixing_all_finite_orders (μ : Measure Ω) [IsProbabilityMeasure μ]
- [MathVet: openai/math 逐条检查结果表（2026-10 至 11）](https://raw.githubusercontent.com/mathvet/mathvet/main/reviews/openai-math/challenge-status.csv)（2026）：外部项目重跑检查，并把命题与标题的相符程度判为 full。
  > Rokhlin,145,full,Mixing of every finite order for one mixing transformation,OAI.Rokhlin.mixing_all_finite_orders
- [oai-math-revised: Comparator run on OpenAI's Lean challenges (October 2026)](https://raw.githubusercontent.com/mathcommunity/oai-math-revised/main/docs/LEAN_CHECKS.md)（2026）：另一外部项目重跑的说明，提醒机器检查不等于命题与论文相符。
  > It does not mean that the challenge statement says what the paper claims.
- [Bassols Cornudella, Castro: Finite-order exponential mixing does not imply the central limit theorem (arXiv:2610.17162，2026-10)](https://arxiv.org/pdf/2610.17162)（2026）：作者以外的具名学者在预印本里把它当作罗林问题的答案引用（Theorem 1.1 和 Corollary 8.1）。
  > where it has been shown that every mixing probability-preserving transformation is mixing of all finite orders
- [Ryzhikov: Multiple mixing, 75 years of Rokhlin's problem (arXiv:2411.07234，2024-11)](https://arxiv.org/abs/2411.07234)（2024）：声称之前最近的专门综述，仍称开放。
  > Does mixing imply k-fold mixing? -- this problem remains open.
- [Kanigowski, Kułaga-Przymus, Ulcigrai: Multiple mixing and parabolic divergence in smooth area-preserving flows on higher genus surfaces (arXiv:1606.09189，2016)](https://arxiv.org/abs/1606.09189)（2016）：成书后在特殊类上的进展。
  > prove that the flow restricted to mixing minimal components is mixing of all orders

备注：判档：记 claimed 靠门槛 (b)（完整形式化并通过机器检查，命题用公认定义的对象写出）和 (c)（Bassols Cornudella–Castro 的预印本把它当答案引用，已翻开核对，引的就是这份手稿的 Theorem 1.1 和 Corollary 8.1）。不记 solved：没有评审发表，引用它的也只是预印本，没有查到领域专家的综述写明已解决。门槛 (a) 不满足：手稿只署公司名，没有具名的人声明核对过全文。最容易被反对的一点：公布不到三个月、只有机构署名，若不认形式化验证，应记 unsolved。
我读了形式化的命题全文和主模块末尾，没有运行 Lean，也没有逐个文件查 sorry；只用标准公理、没有 sorry 是依据 MathVet 与 oai-math-revised 的重跑结果。oai-math-revised 那次检查时，配置把 timeMap、IsMixing、layoutTime、MixingOfOrder 四个定义列为不核对内容；现在读到的 Rokhlin.json 里 definition_names 为空，MathVet 11 月 1 日的一次在新版本之后。
IsMixing、MixingOfOrder 等名字是命题文件自己定义的；我逐个读过定义体，是通行定义的直接展开，MathVet 也判命题为「full」。即使不认这一条，门槛 (c) 仍独立成立。
范围：形式化只含可逆变换；原文的保测系统没有要求可逆，不可逆情形由手稿推论 8.1 覆盖，没有形式化。
成书时的基线：没有查到 2009 年 5 月之前的一般解答或反例。原文举的 Host、Kalikow、Ryzhikov 的特殊情形和 Ledrappier、de la Rue 的反例都在成书前，不算进展。原文只有一个未决问题，没有拆子问题。
来源性质：证明出自 OpenAI，资料来自它公开的论文形式稿件和代码库，不是新闻公告。核查者是 Claude（Anthropic），与 OpenAI 有竞争关系；oai-math-revised 的检查由 Claude Code 代为运行。

---

本记录由 AI 起草，未经领域专家逐条核对，结论以所引的原始文献为准。

记录文件：[`data/status/math/141.json`](../data/status/math/141.json)。发现错误或有新进展，请提 issue 或直接改记录文件发 PR，见 [CONTRIBUTING.md](../CONTRIBUTING.md)。
