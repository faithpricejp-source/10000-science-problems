# 西摩 (Seymour) 的二阶邻域猜想

Seymour's Second Neighborhood Conjecture

《10000 个科学难题·数学卷》第 190 篇。原文不在本仓库，下面是核查记录。

> **现状**：未解决（核查日期 2026-12-25，把握 medium）

把有向图想成单向关注的社交网络，没有两人互相关注。Seymour 的二阶邻域猜想说：总有一个人，「关注的人所关注的人」（不算自己已直接关注的）至少和他直接关注的人一样多。原文还列了相关的 Caccetta–Häggkvist 猜想：n 个点的有向图，如果每个点至少发出 n/k 条弧，就一定有长度不超过 k 的有向圈。成书时两个都没解决。2026 年 10 月 6 日 OpenAI 公布了第一个猜想的证明稿（署期 9 月 23 日），附完整的 Lean 形式化；11 月四位图论学者贴出一份更短的证明。两份都还没有经期刊评审，所以这一条记「有解决声称」。第二个猜想到 2026 年 12 月仍然开放，连 k=3 也没有证出。按规则，还有一条开放，整篇记未解决。

| 子问题 | 状态 | 进展 |
|---|---|---|
| 猜想 1：Seymour 的二阶邻域猜想 | 有解决声称，待确认 | 声称已证明。OpenAI 2026 年 10 月公布证明：取最小反例，推出关于顶点子集的严格不等式，再用两族有序对的极值论证和一条剪枝引理得出矛盾；全文有 Lean 形式化，命题就是原猜想，两家第三方重跑机器检查都通过。Bourneuf、Charbit、Coulomb、Thomassé 2026 年 11 月 24 日的预印本沿用其中的约化（较弱的形式），用另一种论证给出短证明（作者声明证明由 Claude 找到，作者负全责）。没有期刊评审。此前的进展：最小出度不超过 7 的情形；一般情形的近似常数从 0.657 提高到 0.7155。 |
| 猜想 2：Caccetta–Häggkvist 猜想 | 未解决 | 仍然开放，k=3 也没有证出。k=3 时能保证有向三角形的最小出度，从 0.3532n 降到 0.3465n（Hladký、Král、Norin，2009 年 8 月贴出，2017 年发表），2026 年 12 月有未经评审的计算机辅助结果称到 0.33879n，目标是 n/3。若入度和出度都至少为 n/3，由猜想 1 可以推出有向三角形，但这只是减弱的形式。2026 年 12 月有预印本称对一切二部有向图证明了猜想。 |

**目前进展到哪一步**：（1）二阶邻域猜想：声称已有的确认是完整的 Lean 形式化（只用标准公理，MathVet 与 mathcommunity 两家第三方各自重跑通过）和四位图论学者给出的另一份短证明，他们在文中把 OpenAI 的证明当作已成立。还缺期刊评审，或评审论文、领域综述写明已解决；具备之后这一条应改记「已解决」，整篇随之变为「部分解决」。（2）Caccetta–Häggkvist 猜想：2026 年 11 月的论文仍称它是定向图方面最著名的开放问题之一；即使把条件加强到入度、出度都有下界，除 k=3 外也仍开放。k=3 的最小出度界降到 0.3465n（已发表）和 0.33879n（2026 年，未评审）；特殊图类有进展，如独立数小的有向图（2020 年发表）和二部有向图（2026 年 12 月预印本）。

**来源**

- [OpenAI: A proof of Seymour's second-neighborhood conjecture（稿件，署期 2026 年 9 月 23 日）](https://raw.githubusercontent.com/openai/math/main/preprints/A-proof-of-Seymours-second-neighborhood-conjecture-September-23-2026/paper.pdf)（2026）：一手来源：猜想 1 的证明声称，对一切定向图，没有附加条件。
  > We prove that every nonempty finite oriented graph has a vertex with at least as many
- [Bourneuf, Charbit, Coulomb, Thomassé: A short proof of Seymour's Second Neighborhood Conjecture (arXiv:2611.32872)](https://arxiv.org/abs/2611.32872)（2026）：具名作者的另一份短证明，并把 OpenAI 的证明当作已成立。
  > We give a short alternative proof of Seymour's Second Neighborhood Conjecture, recently proved by OpenAI.
- [Bourneuf, Charbit, Coulomb, Thomassé (arXiv:2611.32872，正文)](https://arxiv.org/pdf/2611.32872)（2026）：短证明沿用了 OpenAI 的约化，不是完全独立。
  > In this paper, we give an alternative proof of SNC using a weaker form of OpenAI’s inequality.
- [openai/math 仓库：SeymourSecondNeighborhood.lean（供比对的命题文件）](https://raw.githubusercontent.com/openai/math/main/lean/ComparatorChallenges/SeymourSecondNeighborhood.lean)（2026）：形式化的主定理：任意非空有限集合上的定向关系都有满足要求的顶点，与原猜想一致。命题文件的证明处按设计留空，证明在 SecondNeighborhood/Main.lean。
  > theorem exists_goodVertex (r : V → V → Prop) (hr : IsOriented r) :
    ∃ v, GoodVertex r v := by
- [openai/math 仓库：SecondNeighborhood/Main.lean（证明文件）](https://raw.githubusercontent.com/openai/math/main/lean/OAI/Combinatorics/SecondNeighborhood/Main.lean)（2026）：主定理的证明，没有 sorry，也没有额外前提。
  > exact Extremal.no_strictSubsetGrowth_of_pruning hg hpos (Pruning.pruning g) hgrowth
- [mathcommunity/oai-math-revised：2026 年 10 月 25–26 日比对结果表](https://raw.githubusercontent.com/mathcommunity/oai-math-revised/main/checks/comparator-2026-10-26/results.tsv)（2026）：第三方重跑机器检查，通过。
  > SeymourSecondNeighborhood	accepted
- [MathVet：openai/math 逐项复核表（2026 年 10 月）](https://raw.githubusercontent.com/mathvet/mathvet/main/reviews/openai-math/challenge-status.csv)（2026）：另一家第三方：比对通过，并评为完整陈述了论文的主结论。
  > SeymourSecondNeighborhood,173,full,Seymour's second-neighborhood conjecture
- [Grzesik, Jaworska, Kuc: Minimum outdegree forcing directed cycles (arXiv:2611.22909)](https://arxiv.org/abs/2611.22909)（2026）：猜想 2 在 2026 年 11 月仍开放，并给出正确的陈述（长度至多为 ℓ）。
  > The Caccetta-Häggkvist conjecture, one of the best known open problems on oriented graphs, asserts that every oriented graph on $n$ vertices with minimum outdegree at least $n/\ell$ contains a directed cycle of length at most $\ell$.
- [Grzesik, Jaworska, Kuc (arXiv:2611.22909，正文)](https://arxiv.org/pdf/2611.22909)（2026）：把最小出度换成入度、出度都有下界的减弱形式，除 k=3 外也仍开放。
  > the resulting weaker statement is open as well, except the case ℓ = 3 recently claimed to be solved by OpenAI
- [Hladký, Král, Norin: Counting flags in triangle-free digraphs (arXiv:0908.2791；Combinatorica 2017)](https://arxiv.org/abs/0908.2791)（2009）：猜想 2 在 k=3 时的已发表界（2009 年 8 月贴出，在成书之后）。
  > we prove that every digraph on n vertices with minimum outdegree 0.3465n contains an oriented triangle.
- [Buffett: An Exact Rational and Lean-Checked Flag-Algebra Bound of 0.33879 for Caccetta–Häggkvist（个人网页，2026 年 12 月 1 日）](https://math.mbuffett.com/ch)（2026）：k=3 的最新界，未经评审。
  > Every finite nonempty oriented graph without a directed triangle has minimum outdegree
- [Ai, Gutin, Hao, Liu: Directed girth in bipartite digraphs (arXiv:2612.37087)](https://arxiv.org/abs/2612.37087)（2026）：猜想 2 在二部有向图上的声称（预印本）。
  > Hence the Caccetta--Häggkvist conjecture holds for all bipartite digraphs.

备注：猜想 1 记 claimed：OpenAI 的稿件只署机构名，靠门槛 (b)（完整形式化并通过机器检查）；四位具名作者的短证明单独也够门槛 (a)，但它沿用了 OpenAI 的约化。核查者打开了命题文件和 Main.lean：定向图、一阶与二阶邻域都直接写成有限集合上的关系，与原文定义相同，没有前提假设；被引入的下层模块没有逐个读，没有 sorry 和多余公理靠第三方比对记录，核查者没有自己运行 Lean。没有记 solved：没有期刊论文，也没有查到评审论文或综述把它当定理引用，维基条目仍写未解决。照字面读命题不成立：两个不相交的有向三角形，n=6、k=6，最小出度 1，没有长度至少为 6 的圈（核查者自己的推断，未经人核对）。原文说「猜想 1 可以推导出猜想 2 对于 k=3 时成立」，按 OpenAI 稿件第 6 节和其中引用的 Sullivan 综述，只能推出入度、出度都至少为 n/3 的情形，所以猜想 1 若成立，猜想 2 的 k=3 仍开放；这一情形原文没有点名为未决问题，没有单列。更早的声称：Glover 2024 年 12 月 31 日起的预印本（arXiv:2501.00614，改过十几稿）也称证明了猜想 1，只读了摘要；后来的文献都没有把它当作已证明，这里不靠它。若猜想 1 将来改记 solved，整篇会变成 partially_solved。k=3 的 0.33879 只读了作者网页的说明。基线：成书前有一份声称：Mehendale 2008 年 5 月的预印本（arXiv:0805.3631，第 2 版）自称证明了猜想 2，并附猜想 1 的归纳证明；读了它对猜想 2 的论证（定理 2.1）：只描述了一种给顶点编号的造图过程，就断定任意有向图都有短圈，决定性一步只有断言（核查者自己的推断，未经人核对），猜想 1 的归纳证明没有读；它早于成书，原书仍写两个猜想都没有解决，2026 年的论文也仍称猜想 2 开放，所以不据此记 claimed。此外没有查到 2009 年 5 月之前的完整证明；0.3465n 是 2009 年 8 月贴出的，在成书之后，但只是界的改进。Chen–Shen–Yuster 的 0.657 是 2003 年的结果，在成书之前。利益关系：结果来自 OpenAI，来源是公司仓库的稿件，不是期刊论文；mathcommunity 的比对由 Claude Code 代跑，四位作者声明短证明由 Anthropic 的 Claude Fable 找到，并用 ChatGPT 协助成稿，作者对论证负全责；核查者自己也是 Claude，这条的判定应以别家模型的二审和一手来源为准。

---

本记录由 AI 起草，未经领域专家逐条核对，结论以所引的原始文献为准。

记录文件：[`data/status/math/190.json`](../data/status/math/190.json)。发现错误或有新进展，请提 issue 或直接改记录文件发 PR，见 [CONTRIBUTING.md](../CONTRIBUTING.md)。
