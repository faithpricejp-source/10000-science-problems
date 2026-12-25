# 亨特 (Hunt) 假设与 Getoor 猜测

Hunt's Hypothesis and Getoor's Conjecture

《10000 个科学难题·数学卷》第 181 篇。原文不在本仓库，下面是核查记录。

> **现状**：未解决（核查日期 2026-12-25，把握 medium）

一个随机运动的粒子，如果从任何地方出发都不会“马上”碰到某个集合，那它是不是永远也碰不到这个集合？这条性质叫亨特假设 (H)。Getoor 猜测：对平稳独立增量过程（Lévy 过程），除了像匀速平移那样极端不对称的情形，(H) 都成立；但哪些算“极端”，他自己也没说清。成书之后，Ze-Chun Hu、Wei Sun 等人给出了许多新的充分条件和判别法，2019 年他们的综述仍称这是未解决的主要问题。2026 年 12 月Wei Sun贴出预印本，声称连没有漂移、只靠跳跃的过程也会违反 (H)，否定了猜测的一种明确写法；例外究竟该怎样划界，仍没有答案。原文的第二问是给一般马氏过程找更好的充分条件，属研究方向，只有局部进展。

| 子问题 | 状态 | 进展 |
|---|---|---|
| Getoor 猜测：Lévy 过程除极端不对称情形外满足 (H) | 未解决 | 没有闭合。成书后证明的有：高斯部分非退化时 (H) 必成立；若从属过程（只增的 Lévy 过程）满足 (H)，漂移必为零；另有几组充分条件和充要判别法。2026 年 12 月Wei Sun的两篇预印本声称造出没有漂移、跳跃密度光滑的从属过程不满足 (H)，还有正负两向都跳的例子，说明例外比“匀速平移一类”多得多。例外类的完整刻画仍没有。 |
| 一般 Markov 过程：比截面条件更好的充分条件 | 开放方向（无明确判据） | “更好”没有给出完成判据，按方向记。成书后的里程碑：Hansen 与 Netuka 用格林函数的局部三角不等式给出充分条件；Hu、Sun、Wang 证明 (H) 在局部绝对连续的测度变换下保持，并弄清它与随机时间变换的关系；Li 刻画了一维扩散何时满足 (H)、何时可对称化。 |

**目前进展到哪一步**：（1）2019 年综述（2021 年发表）：Getoor 猜测仍然开放，是马氏过程位势理论的主要未解决问题；综述列出高斯部分非退化等已证情形，并问无漂移的纯跳从属过程是否都满足 (H)。2025 年发表的一篇论文仍把它列为未解决。（2）2026 年 12 月 1 日和 3 日，Wei Sun的两篇预印本对这个问题给出否定回答，第二篇还否定了“两个独立且各自满足 (H) 的过程之和仍满足 (H)”。证明用傅里叶能量判别法；部分步骤有 Lean 形式化，但把 Blumenthal–Getoor 的一条正则性定理当外部前提。两篇都只贴出三周左右，未经评审，也没有查到别人的核对。（3）即使反例成立，也只是否定“无漂移的纯跳过程都满足 (H)”这一明确写法；原文要的“界定例外并证明其余都成立”还没有完成。

**来源**

- [Hu, Sun: Hunt's Hypothesis (H) for Markov Processes: Survey and Beyond (Acta Math. Sin. Engl. Ser. 37, 2021；引自 arXiv:1908.06825)](https://arxiv.org/pdf/1908.06825)（2019）：综述：猜测仍未解决（上一句写的就是 Getoor 猜测；stills 是原文笔误）。
  > This conjecture stills remains open and is a major unsolved problem in
- [Hu, Sun（同上，第 2.2 节）](https://arxiv.org/pdf/1908.06825)（2019）：一般过程的充分条件：Hansen 与 Netuka 的结果。
  > showed that (H) holds if there exists a Green function G > 0 which locally satisfies the triangle inequality
- [Zhang, Hu, Sun: On the measure concentration of infinitely divisible distributions (Acta Math. Sci., 2025；引自 arXiv:2310.03471)](https://arxiv.org/pdf/2310.03471)（2023）：近年仍列为未解决。
  > important related problems remain unsolved, e.g., Getoor’s conjecture that essentially all
- [Sun: Counterexamples to the pure-jump formulation of Getoor's conjecture (arXiv:2612.00628)](https://arxiv.org/abs/2612.00628)（2026）：2026 年 12 月 1 日的预印本：声称否定“纯跳过程都满足 (H)”。
  > We give a negative answer to both questions. Our counterexample is a driftless subordinator with a strictly positive smooth Lévy density
- [Sun（同上，引言）](https://arxiv.org/pdf/2612.00628)（2026）：例外类从来没有界定，所以反例否定的只是猜测的一种写法。
  > He left the class of exceptions unspecified.
- [Sun（同上，AI 使用声明）](https://arxiv.org/pdf/2612.00628)（2026）：形式化以一条已发表的位势论定理为前提，不是完整形式化。
  > Lean assumes explicitly that if the process killed at an independent exponential time of rate one
- [Sun: Hunt's hypothesis for subordinators between two powers and for independent sums (arXiv:2612.04954)](https://arxiv.org/abs/2612.04954)（2026）：第二篇预印本：两个各自满足 (H) 的独立过程，其和可以不满足 (H)。
  > we construct independent subordinators that each satisfy
- [Hu, Sun: Hunt's hypothesis (H) and Getoor's conjecture for Lévy Processes (Stochastic Process. Appl. 122, 2012；引自 arXiv:1101.3038)](https://arxiv.org/abs/1101.3038)（2011）：成书后证明的情形：高斯部分非退化；同一摘要还证明满足 (H) 的从属过程漂移为零。
  > is non-degenerate then $X$ satisfies (H).
- [Hu, Sun, Wang: Two Theorems on Hunt's Hypothesis (H) for Markov Processes (Potential Analysis, 2021；引自 arXiv:1903.00050)](https://arxiv.org/abs/1903.00050)（2019）：一般马氏过程的进展。
  > we investigate the invariance of Hunt's hypothesis (H) for Markov processes under two classes of transformations, which are change of measure and subordination.
- [Li: Hunt's hypothesis and symmetrization for general 1-dimensional diffusions (arXiv:2107.06163)](https://arxiv.org/abs/2107.06163)（2021）：一维扩散：(H) 与对称性的关系。
  > such a process is symmetrizable, if and only if (H) holds and a certain family of asymmetric shunt points is empty

备注：基线：2009 年 5 月以前的重要结果是 Kanda、Forst（截面条件）和 Rao 1988（比截面条件弱的增长条件）等，据 2019 年综述第 2.1.1 节；没有查到成书前的完整解决。第二问的基线：同一综述第 2.2 节说，Glover 与 Rao 对非对称的 Hunt 过程已给出一个充分条件（1988 年的论文）。Rao 1988 对 Lévy 过程已经给出比截面条件更弱的充分条件，原文没有提，它不算成书后的进展。
第一条不记 claimed：Wei Sun的预印本自己写明例外类没有界定，它没有给出划界，也没有自称解决原文第 1 问；而且只贴出三周左右。门槛 (b) 也不够：作者自述 Lean 把 Blumenthal–Getoor 的定理当前提。两篇 PDF 都没有给出形式化仓库的地址，所以没有打开仓库，也没有核对主定理的陈述。另一种读法：第二篇预印本说 Bertoin 把“无漂移的从属过程都满足 (H)”归给 Getoor，若按这个写法，预印本是在声称否定它；待评审发表、被别人当定理引用后，可单列为已否定的一种形式。高斯部分非退化的情形原文未点名，在文献里也没有自己的名字，只写进 frontier，不据此记部分解决。
利益关系：两篇预印本写明与 OpenAI 的 ChatGPT 共同完成，具名作者Wei Sun声明核对并负全责；来源是论文，不是公司公告。核查者是 Claude。
原文里“这个假设是否是一个很强的假设也没有明确的答案”“尚没有一个满意的充分条件”与文末两问是同一件事，不单列。
Hansen 与 Netuka 的结果据综述转述。

---

本记录由 AI 起草，未经领域专家逐条核对，结论以所引的原始文献为准。

记录文件：[`data/status/math/181.json`](../data/status/math/181.json)。发现错误或有新进展，请提 issue 或直接改记录文件发 PR，见 [CONTRIBUTING.md](../CONTRIBUTING.md)。
