# 饭高 (Iitaka) 猜想: $C_{n,m}$

Iitaka Conjecture: $C_{n,m}$

《10000 个科学难题·数学卷》第 69 篇。原文不在本仓库，下面是核查记录。

> **现状**：未解决（核查日期 2026-12-25，把握 medium）

小平维数是衡量代数簇「复杂程度」的一个整数。原文的饭高猜想说：把一个大的代数簇看成一族小簇（纤维）沿着底空间排开，大簇的小平维数至少等于底的加上一般纤维的。成书时只在低维和若干特殊情形证明。2026 年 9 月 27 日 OpenAI 公布了由内部模型生成的一般情形证明稿；12 月 17 日 Fu 与 Xiao 在署名预印本里写明该猜想已由 OpenAI 证明，并沿用它的归约、换一套分析方法另证了关键一步。OpenAI 的稿件没有具名的人负责，这个命题也没有 Lean 形式化，确认它的预印本贴出才八天，都没有经同行评审，所以仍记未解决，证明稿写在前沿里。

**目前进展到哪一步**：（1）成书后逐步扩大的特殊情形（人工证明）：底是阿贝尔簇（Cao–Păun 2015 年预印本），推广到底的 Albanese 映射在像上一般有限（Hacon–Popa–Schnell 2016 年给出简化证明）；底是曲面（Cao）；总维数 7 时除少数例外成立（Chang 2023 年预印本）。到 2026 年 5 月，这个方向的论文仍称它是双有理几何里剩下的公开问题之一。（2）2026 年 9 月 27 日 OpenAI 公布一般情形的证明稿；同批另有带边界的「轨形」版本的稿件。（3）已有的确认：Fu 与 Xiao 12 月 17 日的预印本写明 OpenAI 证明了该猜想，沿用其第 6、7 节的归约，并独立证明了关键的 Hodge 线丛定理，作者声明为全文负责。（4）旁证：同一批稿件还声称证明了丰富性（abundance）猜想，Hu、Ji、Liu 12 月 15 日的预印本给出了复数域上好极小模型定理的简短证明；而一般纤维有好极小模型时饭高猜想成立是早知道的，所以这是另一条可能的路线，但同样未经评审。（5）还缺什么：同行评审发表；饭高猜想本身的形式化（该族附的 Lean 只覆盖另一篇稿件里的一个分支）；Fu–Xiao 之外的核对。别的作者仍很谨慎：Liu、Ma、Marinescu、Qin 12 月 7 日的论文只把同批对数版本的结果当作假设使用。（6）什么情况下改记有解决声称：Fu–Xiao 的预印本经过几周没有被指出问题，或有具名的人声明核对过 OpenAI 稿件全文，或命题本身有了完整的形式化。什么情况下改记已解决：证明在评审刊物发表，或评审论文、领域综述把它当作已成立的定理引用。

**来源**

- [OpenAI: Projective Hodge lines and ordinary Iitaka subadditivity（OpenAI Math Release 预印本，2026-09-27）](https://raw.githubusercontent.com/openai/math/main/preprints/Projective-Hodge-lines-and-ordinary-Iitaka-subadditivity-September-27-2026/paper.pdf)（2026）：一手来源：声称在特征 0 代数闭域上完整证明饭高猜想（上一句是定理 1.1 的陈述）。
  > Thus the ordinary Iitaka conjecture has a positive answer in this setting.
- [OpenAI: Projective Hodge lines and ordinary Iitaka subadditivity](https://raw.githubusercontent.com/openai/math/main/preprints/Projective-Hodge-lines-and-ordinary-Iitaka-subadditivity-September-27-2026/paper.pdf)（2026）：此前的进展：总维数不超过 6 已证（Birkar 的预印本是 2008 年 6 月，属成书时基线）。
  > Birkar proved the conjecture in total dimension at most six [6].
- [OpenAI: Projective Hodge lines and ordinary Iitaka subadditivity](https://raw.githubusercontent.com/openai/math/main/preprints/Projective-Hodge-lines-and-ordinary-Iitaka-subadditivity-September-27-2026/paper.pdf)（2026）：稿件提到 Tsuji 与 Maehara 的早期预印本也声称过次可加性，但没有采用。
  > preprint claims are not inputs to our proof.
- [Fu, Xiao: Positivity of Hodge line bundles and an analytic proof of Iitaka subadditivity (arXiv:2612.28601v1)](https://arxiv.org/pdf/2612.28601)（2026）：别的作者在署名论文里复述并沿用 OpenAI 的证明；所引正是这份稿件的定理 1.1。
  > OpenAI proved the conjecture over algebraically closed fields of characteristic zero [Ope26, Theorem 1.1]. We follow the reduction in [Ope26, §§6–7]
- [Fu, Xiao（同上）](https://arxiv.org/pdf/2612.28601)（2026）：关键定理由他们用另一套方法证明。
  > We obtain the base directly by nef reduction, without using o-minimal geometry, and prove adjoint bigness by L2 interpolation and a boundary estimate.
- [Fu, Xiao（同上）](https://arxiv.org/pdf/2612.28601)（2026）：具名作者声明为全文负责（同段说明用过 AI 工具帮助理解原证明和做部分计算）。
  > We take full responsibility for the mathematical content of this paper.
- [OpenAI math 仓库 README](https://raw.githubusercontent.com/openai/math/main/README.md)（2026）：发布方自己说明这些稿件不是定稿论文。
  > In our view, these manuscripts are best understood as a form of raw research data, rather than polished academic papers.
- [OpenAI math 仓库：第 033 族的 Lean 形式化范围说明](https://raw.githubusercontent.com/openai/math/main/lean/docs/033.md)（2026）：该族的 Lean 只覆盖「反向对数小平不等式」一篇的一个分支，不含饭高猜想本身。
  > The linked formalization proves the negative-fiber branch
- [Liu, Ma, Marinescu, Qin: Strong transcendental holomorphic Morse inequality on compact Kähler manifolds (arXiv:2612.11167)](https://arxiv.org/pdf/2612.11167)（2026）：别的作者对同批稿件（对数次可加性与对数丰富性）只作假设使用。
  > We have not formalized their results, and for this reason Theorems 0.1 and 0.2 are stated under this hypothesis.
- [Benammar Ammar: Kodaira dimension of algebraic fiber spaces over threefolds: Part 1 (arXiv:2605.08598)](https://arxiv.org/pdf/2605.08598)（2026）：2026 年 5 月（早于 OpenAI 稿件）仍是公开问题。
  > One of the remaining open problems in birational geometry is the Iitaka Conjec- ture
- [Benammar Ammar（同上）](https://arxiv.org/pdf/2605.08598)（2026）：好极小模型存在可推出饭高猜想；并说明底为曲面的情形由 Cao 证明。
  > if the general fiber has a good minimal model, then the Iitaka Conjecture holds.
- [Cao, Păun: Kodaira dimension of algebraic fiber spaces over abelian varieties (arXiv:1504.01095)](https://arxiv.org/abs/1504.01095)（2015）：成书后的特殊情形：底是阿贝尔簇。
  > In this short article we provide a proof of the Iitaka conjecture for algebraic fiber spaces over abelian varieties.
- [Hacon, Popa, Schnell: Algebraic fiber spaces over abelian varieties: around a recent theorem by Cao and Paun (arXiv:1611.08768)](https://arxiv.org/abs/1611.08768)（2016）：底的 Albanese 映射在像上一般有限时成立。
  > We present a simplified proof for a recent theorem by Junyan Cao and Mihai Paun, confirming a special case of Iitaka's conjecture
- [Chang: Generalized Nonvanishing Conjecture and Iitaka Conjecture (arXiv:2312.04015)](https://arxiv.org/abs/2312.04015)（2023）：总维数 7 的部分结果。
  > holds for $n=7$ if the source space has non-negative Kodaira dimension
- [Hu, Ji, Liu: Log abundance via pluricanonical nonvanishing (arXiv:2612.25116)](https://arxiv.org/abs/2612.25116)（2026）：好极小模型定理的另一份署名预印本证明，构成旁证路线。
  > We give a short proof of the good minimal model theorem over $\mathbb{C}$, combining OpenAI's nonvanishing argument with the Cao-Păun extension theorem for dlt pairs.
- [Birkar: Iitaka conjecture C_{n,m} in dimension six (arXiv:0806.4413)](https://arxiv.org/abs/0806.4413)（2008）：成书时的基线：2008 年 6 月贴出。
  > We prove that the Iitaka conjecture $C_{n,m}$ for algebraic fibre spaces holds up to dimension 6, that is, when $n\le 6$.

备注：二审情况（2026-12-25）：Kimi 审的是降档前的版本，判有解决声称，理由是 Fu–Xiao 的预印本本身就是具名作者负责的完整证明（门槛 a），不只是确认方。维持未解决：那份预印本只贴出 8 天，按「近几周的纯文字预印本不记 claimed」处理。
主会话回收后的改动（2026-12-25，看二审之前）：由有解决声称改为未解决，去掉 `solution` 字段。有解决声称的三条门槛里，(a) 不占（OpenAI 稿件没有具名作者，仓库自称 raw research data），(b) 不占（Lean 只覆盖另一篇稿件的一个分支），(c) 靠的是 Fu–Xiao 的预印本，而它 12 月 17 日才贴出；规程写明近几周的预印本不算，给后面几路子代理的提示词也写明「确认别人结果的预印本只贴出几天的不能当独立确认」。同晚的 149（三维 Ising）、065 问题 1、296（Arnold 扩散解析情形）都是这样处理的。声称的内容原样留在这里——结果：肯定的解决（声称）：特征 0 代数闭域上，光滑连通射影簇之间纤维连通的满射射影态射 f: X→Z，几何一般纤维为 F，则 κ(X) ≥ κ(F)+κ(Z)。 作者：OpenAI（内部模型生成，无具名作者）；Jixiang Fu、Yunyang Xiao（在复数域上沿用其策略另写证明）。方法：先作相对饭高纤维化，把问题归到一般纤维小平维数为 0 的一段和纤维为对数一般型的一段。前一段用典范丛公式把信息装进一条「最高 Hodge 线丛」，证明它在适当双有理模型上来自某个底 S 上的数值有效线丛 L，且 K_S 加上 L 的足够大倍数是大的；后一段用成书后已发表的对数一般型纤维情形（Kovács–Patakfalvi 2017）。OpenAI 用周期映射像的代数性构造 S；Fu 与 Xiao 改用 nef 约化、L² 插值和边界估计，不用 o-极小几何。
下面是子代理原来的备注，其中「所以按 claimed」一句说的是改动前的判定。
判法：记 claimed 走门槛 (c)。OpenAI 稿件本身不占 (a)（没有具名作者，仓库称其为 raw research data）也不占 (b)（目录里第 033 族挂着 Lean 链接，但范围说明写明只形式化了另一篇稿件的负纤维分支）。(c)：Fu 与 Xiao 复述的是这份稿件的定理 1.1，沿用其第 6、7 节的归约，另证其定理 8.1，命题就是原猜想。拿不准的一点：Fu–Xiao 的预印本只贴出 8 天；规程说近几周的预印本自称解决难题的不记 claimed。这里被声称的证明是 9 月 27 日的，近三个月，Fu–Xiao 是确认方，所以按 claimed；若认为确认方也必须满足时间要求，本篇应改记 unsolved，声称留在 frontier。Li–Rao（arXiv:2611.36175）引的是轨形版本，只说 announced；Liu–Ma–Marinescu–Qin 把对数版本当假设，两者都不算 (c)。基线：Birkar 2008 年 6 月已证总维数不超过 6，原文没有提；Maehara 的预印本 2009 年 10 月贴出、声称更广的不等式，Tsuji 的预印本 2010 年 12 月也声称次可加性，这两份没有被这个方向采纳（2026 年 5 月仍称公开），按稿件文献表记录，我没有核对其证明。原文写的是光滑簇之间的「正常态射」，稿件写射影簇之间的射影态射；按 Ueno 书里的惯例这里讲的是完备簇，用双有理模型可化到射影情形，这是我的推断。第（4）条旁证「好极小模型存在推出饭高猜想」取自 Benammar Ammar 的说明；把它与 Hu–Ji–Liu 的结果接起来是我的推断，没有来源直说。两份证明我只读了引言和结构，没有核对。来源是 OpenAI 公开的稿件（论文形式），不是公司公告。只当线索、没有引用的：postcutoff.com（AI 撰写）。

---

本记录由 AI 起草，未经领域专家逐条核对，结论以所引的原始文献为准。

记录文件：[`data/status/math/069.json`](../data/status/math/069.json)。发现错误或有新进展，请提 issue 或直接改记录文件发 PR，见 [CONTRIBUTING.md](../CONTRIBUTING.md)。
