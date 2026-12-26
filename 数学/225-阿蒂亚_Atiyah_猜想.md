# 阿蒂亚 (Atiyah) 猜想

Atiyah Conjecture

《10000 个科学难题·数学卷》第 225 篇。原文不在本仓库，下面是核查记录。

> **现状**：有解决声称，待确认（核查日期 2026-12-26，把握 medium）

在空间里放 n 个互不相同的点，从每个点看其余各点的方向，用这些方向当根写出一个多项式，一共得到 n 个多项式。Atiyah 2001 年猜想：不管点怎么放，这 n 个多项式总是线性无关的。成书时只证明了点数不超过四和一些特殊摆法。2026 年 9 至 10 月，波恩大学的 Eickhoff 给出反例：点数足够多时，存在让这些多项式线性相关的摆法，所以猜想不成立，更强的第二、第三猜想也随之不成立。12 月 Tarłowski 给出 26 个点和 5 个点的具体反例，并附通过机器检查的形式化证明。这些结果还没有经期刊评审，这里记为「有解决声称（否定）」。

| 子问题 | 状态 | 进展 |
|---|---|---|
| Atiyah 猜想（线性无关，也叫第一猜想） | 有解决声称，待确认 | 否定的声称。Eickhoff（Zenodo 2026-09-08，arXiv 2026-10-21，11 月 20 日第 2 版）证明：由两圈同轴的正 m 边形顶点和轴上的点组成的构形里，点数足够多时必有一个让多项式线性相关，平面构形也有反例。Tarłowski（2026 年 12 月）用 Lean 证明了形式化的否定命题，并给出 26 个非共面点的零行列式。n≤4 时猜想成立（Atiyah，Eastwood–Norbury 2001，成书前）。 |
| Atiyah–Sutcliffe 第二猜想 | 有解决声称，待确认 | 否定的声称。D(x)=0 的构形同时推翻第二猜想，所以上面两份反例都适用；Tarłowski 的形式化单列了这条否定定理。 |
| Atiyah–Sutcliffe 第三猜想 | 有解决声称，待确认 | 否定的声称。Eickhoff 指出反例推翻两个更强的猜想；5 个共面点就已让第三猜想失败，据登记页说明，最先由 Tan–Zhang（2026 年 10 月）宣布，Tarłowski 给出形式化证明。n=4 时第三猜想成立（Bou Khuzam–Johnson 2014，计算机辅助）。 |

**声称的解法**：Eickhoff 取两圈同轴的循环轨道加轴上点，让构形沿一条参数路径变化。利用旋转对称把系数矩阵分成实的小块，路径起点处块行列式为正；终点处用消元化成 2×2 行列式，再用对数凹性和指数增长估计证明点数足够多时它为负。由介值定理，中间某处行列式为零，而那里各点仍互不相同。Tarłowski 用具体整数坐标、连续变形和区间算术，在 Lean 里验证 26 点（第一、二猜想）和 5 点（第三猜想）的反例。

- 结果：否定解决（声称）：Atiyah 的线性无关猜想对一般的 n 不成立，Atiyah–Sutcliffe 第二、第三猜想也不成立
- 作者与年份：Jan Eickhoff（第一份反例）；Tomasz Tarłowski（小点数反例与 Lean 形式化）；第三猜想的五点反例据登记页最先由 H. Tan 与 Y. Zhang 宣布，2026

**目前进展到哪一步**：已有的确认：长期研究此题的 Malkoun 在 MathOverflow 上写道反例「看起来可靠」，但说明没有细读全部细节；MathWorld 已把三个猜想列入「已被推翻」；Tarłowski 的形式化用公认的定义写出三个猜想并证明其否定，由 Palomar 登记处重新检查，通过 Lean 内核和另一个独立内核。登记页还提到另一份独立的 Lean 反证（46 点）。还缺：期刊评审发表，以及评审论文或领域学者综述把它当既成定理引用；有了其中之一就应改记已解决（否定）。仍开放的是新问题：反例的最少点数（线性无关已知在 4 点及以下成立，上述登记条目里零行列式的反例最少 26 点）、奇异构形在全体构形里怎样分布。

**来源**

- [Eickhoff, Singular Atiyah Configurations（v2，2026-11-20）](https://arxiv.org/abs/2610.33090)（2026）：第一份反例：否定第一猜想
  > In particular, our results disprove Atiyah's conjecture on configurations of points and its hyperbolic analogue.
- [Eickhoff, Singular Atiyah Configurations（v2 全文）](https://arxiv.org/pdf/2610.33090)（2026）：门槛 (a)：具名作者核对过全文并负责；同时披露用过 OpenAI 的 GPT-5.6 和 GPT-6
  > The author reviewed all AI-assisted content and takes full responsibility for
the content of this article.
- [Tarłowski, atiyah-sutcliffe-counterexamples 仓库的 Challenge.lean（登记版本的提交）](https://github.com/tomasztarlowski/atiyah-sutcliffe-counterexamples/blob/6240556d8c00507a36dcc2083ce8a2d22ca21701/Challenge.lean)（2026）：门槛 (b)：形式化直接陈述原猜想；同一文件给出其否定定理
  > /-- Disproof of Euclidean Atiyah Conjecture 1 (polynomial linear independence form). -/

theorem disproof_atiyah_conjecture_1 : ¬ AtiyahConjecture1Prop := by
- [Palomar 登记 PALOMAR-2026-12-04-000071，版本 1（Tarłowski）](https://data.palomar-registry.org/entries/PALOMAR-2026-12-04-000071-v1.json)（2026）：提交者自述：形式化没有占位和额外公理（这是登记条目的摘要，由提交者撰写；登记处自己的检查结论见下一条）
  > zero sorry, zero admit, zero native_decide, standard axioms {propext, Quot.sound, Classical.choice} only
- [Palomar 登记页（同上）](https://palomar-registry.org/entry?id=PALOMAR-2026-12-04-000071&version=1)（2026）：登记处重新检查通过，不只是作者自述
  > The exported proof was checked successfully by Lean's kernel and by the independent kernel nanoda.
- [MathWorld, Atiyah-Sutcliffe Conjectures（无日期，文中引到 2026 年的结果）](https://mathworld.wolfram.com/Atiyah-SutcliffeConjectures.html)（2026）：百科条目把第一、第二猜想记为被推翻
  > The Euclidean examples include coplanar configurations. A singular configuration
 refutes the first two conjectures.
- [Malkoun 在 MathOverflow 上的帖子（2026 年 9 月）](https://mathoverflow.net/questions/515514/soft-question-an-era-in-my-research-terminated-by-ai-which-is-in-a-way-not-s)（2026）：领域学者的初步意见，不是完整核对
  > I did not read all the details very carefully, but it does look solid.
- [Guerra, Salvatore, The Atiyah–Sutcliffe conjecture and E_n-algebras（预印本；Phil. Trans. R. Soc. A 2026）](https://arxiv.org/pdf/2410.24124)（2024）：反例出现之前的状况
  > There is numerical evidence that this conjecture is true but, until today, it has been proved only for n ≤ 4 and for configurations of some special type.

备注：为什么是 claimed 不是 solved：没有查到期刊发表，也没有评审论文或领域学者的综述把否定结果当定理用；MathWorld、MathOverflow 帖子和登记页都不算规程要的那两条路。门槛占 (a) 和 (b)。稿件 arXiv 初版到核查日九周多（Zenodo 初版九月八日），不属于「近几周」；而且另有完整形式化，不受时间规则限制。
读过的范围：Eickhoff 稿件全文翻过，决定性的步骤都写了论证；Challenge.lean 的欧氏三个猜想的定义逐行读过，对象是按公认定义写的（互不相同的点、单位方向、旋量根、多项式系数、线性无关），没有加强条件；Challenge.lean 只写命题，证明处按这种对照格式留 sorry，真正的证明在 Solution.lean（登记处核对两者一致），后者没有打开；没有自己编译 Lean。
核查者自己做的数值检查，未经人核对，不作判档依据：取 m=1、u=d=1/2、v=0、R=100、轴上 60+45 个点（共 107 点），200 位精度下归一化系数行列式在 t=0.95 处约 +2.1×10^27，在 t=0.97 处约 −1.0×10^30，变号，与论文的结论一致。
第三猜想一条：Eickhoff 说反例同时推翻两个更强的猜想；形式化也单列了五点反例。Tan–Zhang 的稿件没有打开，只据登记页转述。
第二、第三猜想的 posed 是同一句，原文只说「更困难的猜想」，内容取自 MathWorld 和形式化文件。
不单列的句子：原文问「是否对每个 n 都存在连续映射 f_n……与 S_n 的作用相容」是 Berry–Robbins 问题，成书前已由 Atiyah 肯定回答（Eickhoff 引言和维基百科条目都这样写，后者记为 2000 年），是猜想的来历，不是原文说的未决问题。
利益关系：Tarłowski 的仓库声明，反例搜索、Lean 证明和稿件准备用了 Gemini、Claude 和 OpenAI Codex；核查者自己也是 Claude，特此说明。门槛 (a) 靠的 Eickhoff 稿件不依赖这份仓库；它是个人署名的预印本，不是 OpenAI 的公告，只声明用过 GPT-5.6 和 GPT-6 作探索和文字辅助，作者对全文负责。
专门查过的一条 solved 路径：Malkoun 的「Finite graphs and configurations of points」（J. Geom. Phys.，Eickhoff 引为 2027 年第 231 卷）是最可能引用反例的评审论文。读到的是 arXiv 第 3 版（2026-09-07，早于反例在 Zenodo 公开一天），全文没有提到 Eickhoff 或反例；期刊定稿没有读到。

---

本记录由 AI 起草，未经领域专家逐条核对，结论以所引的原始文献为准。

记录文件：[`data/status/math/225.json`](../data/status/math/225.json)。发现错误或有新进展，请提 issue 或直接改记录文件发 PR，见 [CONTRIBUTING.md](../CONTRIBUTING.md)。
