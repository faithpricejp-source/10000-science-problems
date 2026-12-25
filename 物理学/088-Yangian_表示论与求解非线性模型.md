# Yangian 表示论与求解非线性模型

Representations of Yangian and Exact Solution of Nonlinear Models

《10000 个科学难题·物理学卷》第 88 篇。原文不在本仓库，下面是核查记录。

> **现状**：未解决（核查日期 2026-12-25，把握 medium）

原文问：能不能像用 SO(4) 对称性解氢原子那样，只靠 Yangian（李代数的一种无穷维推广）的表示论，把一维 Hubbard 模型和 Haldane–Shastry 模型的能谱解出来。两个模型的情况不同。Haldane–Shastry 模型的能谱与 Yangian 不可约表示的对应，成书前的 1993 年论文就已写出，2026 年的论文又把每个表示内部的正交本征态系统地构造了出来。一维 Hubbard 模型没有查到这样的解法：它的 Yangian 对称性一般只在无限长链上成立（有限链要特别选取跃迁幅度），能谱至今仍用 Bethe Ansatz 求。因此整个问题仍未解决。

**目前进展到哪一步**：（1）Haldane–Shastry 模型：Yangian 对称性在有限长链上就精确成立，哈密顿量来自 Yangian 的量子行列式，每个能量本征空间就是一个 Yangian 不可约表示，用整数序列（motif）标记，能量由 motif 直接写出；这一图像成书前（1993 年）已有。成书后，2010 年起有人把它用于一类 Yangian 不变的同类自旋链，写出闭式能谱和配分函数；2026 年 Jiang、Lamers、Miao 给出每个表示内部全部正交本征态、模长和重叠的公式。推导仍要借助自旋 Calogero–Sutherland 模型，并不是只用表示论。（2）一维 Hubbard 模型：2015 年的工作说明 Uglov–Korepin 的 Yangian 对称性是更大的 su(2|2) 型 Yangian 的极限，并把哈密顿量解释为其中的「秘密对称性」，但没有由此给出能谱；2022 年的论文求能谱仍用 Bethe Ansatz 及其变形。还缺：不经 Bethe Ansatz、只由 Yangian 表示论导出 Hubbard 模型能谱的办法。

**来源**

- [The open Haldane–Shastry chain: thermodynamics and criticality (arXiv:2206.02651)](https://arxiv.org/html/2206.02651)（2022）：Haldane–Shastry 模型的能级可完全用 Yangian 的有限维表示分类。
  > its energy levels can be fully classified in terms of finite-dimensional representations of the Yangian labeled by a type of skew Young diagrams
- [Jiang, Lamers, Miao: Norms, overlaps and Yangian descendants for the Haldane–Shastry spin chain (arXiv:2606.20168)](https://arxiv.org/pdf/2606.20168)（2026）：Haldane–Shastry 模型的本征空间就是 Yangian 不可约表示。
  > Thanks to this Yangian symmetry, the Hilbert space of the HS chain decomposes into several Yangian multiplets (irreducible representations) that are the eigenspaces of the HS Hamiltonian.
- [Jiang, Lamers, Miao: Norms, overlaps and Yangian descendants for the Haldane–Shastry spin chain (arXiv:2606.20168)](https://arxiv.org/pdf/2606.20168)（2026）：最高权态加 Yangian 对称性原则上定出全部本征态。
  > Together, the explicit yhw states and the Yangian symmetry in principle determine all eigenstates.
- [Jiang, Lamers, Miao: Norms, overlaps and Yangian descendants for the Haldane–Shastry spin chain (arXiv:2606.20168)](https://arxiv.org/pdf/2606.20168)（2026）：限制：精确可解性来自与自旋 Calogero–Sutherland 系统的关系，不是只靠表示论。
  > The exact solvability/quantum integrability of the Haldane–Shastry spin chain comes from its close relation to the trigonometric spin-Calogero–Sutherland (CS) system.
- [Bernard, Gaudin, Haldane, Pasquier: Yang-Baxter equation in spin chains with long range interactions (J. Phys. A 26, 5219)](https://arxiv.org/pdf/hep-th/9301084)（1993）：成书前已由 Yangian 不可约表示的分解得到 Haldane–Shastry 能谱的 motif 刻画。
  > In this way, we recover the characterisation of the spectrum in terms of motif s given in [4].
- [Basu-Mallick, Bondyopadhaya, Hikami: One-Dimensional Vertex Models Associated with a Class of Yangian Invariant Haldane–Shastry Like Spin Chains (SIGMA 6, 091)](https://sigma-journal.com/2010/091/sigma10-091.pdf)（2010）：Yangian 对称性使这类长程自旋链的能谱可写成闭式。
  > One of the most important feature of this type of spin chains is the embedded Yangian quantum group symmetry of their Hamiltonians, which allows one to write down the corresponding energy spectra in closed forms even for finite number of lattice sites.
- [Schuricht: Many-spinon states and representations of Yangians in the SU(n) Haldane–Shastry model](https://arxiv.org/pdf/0711.1531v2)（2007）：Hubbard 模型的 Yangian 对称性限于无限长链，或跃迁幅度经特别选取的有限链。
  > In addition, a Yangian symmetry exists for the one-dimensional Hubbard model on an infinite chain11 as well as for a finite chain with suitable hopping amplitudes12,13 .
- [de Leeuw, Regelskis: An algebraic approach to the Hubbard model (Phys. Lett. A 380, 645)](https://arxiv.org/abs/1509.06205)（2015）：Hubbard 模型 Yangian 对称性的代数来源；摘要没有说由此解出能谱。
  > We demonstrate that Yangian symmetries of the R-matrix specialize to the Yangian symmetry of the Hubbard model found by Korepin and Uglov.
- [Yi, Qiao, Cao, Yang: A novel Bethe ansatz scheme for the one-dimensional Hubbard model (Nucl. Phys. B 977, 115732)](https://www.sciencedirect.com/science/article/pii/S0550321322000839)（2022）：2022 年的论文回顾一维 Hubbard 模型的解法，用的是 Bethe Ansatz。
  > By using the coordinate Bethe ansatz, Lieb and Wu obtain the exact solution of the one-dimensional (1D) Hubbard model with periodic boundary condition
- [Yi, Qiao, Cao, Yang: A novel Bethe ansatz scheme for the one-dimensional Hubbard model (Nucl. Phys. B 977, 115732)](https://www.sciencedirect.com/science/article/pii/S0550321322000839)（2022）：新办法仍在转移矩阵和 Bethe Ansatz 的框架内。
  > The basic idea is that the eigenvalues of the transfer matrix can be expressed by its zero-roots instead of the usual Bethe roots.

备注：判法，也是最拿不准的一处：原文把两个模型放在同一问里。Haldane–Shastry 一半，按 1993 年 Bernard 等的论文和 2026 年论文的概述，可以认为答案是「能」，但成书前就有，原文作者仍称没有解决；按规程「成书前已有的答案不算成书后的进展」，没有把它单列成已解决的子问题来把整篇抬成部分解决，只写进进展。若复审认为应拆成两个子问题并把 Haldane–Shastry 记已解决，整篇会变成部分解决。原文作者说的「独立解出」也可能要求完全不借助 Calogero–Sutherland 或 Dunkl 算子，那样这一半同样没有做到；这是我的推断。Hubbard 一半：没有查到只靠 Yangian 表示论求出能谱的工作，也没有查到来源明说「做不到」或「仍未解决」，未解决是由检索无果和 2022 年文献仍用 Bethe Ansatz 推断的，因此置信度记中等。末段「如何借助 Yangian 表示论独立解出一些非线性模型的谱」是同一个问题的复述，没有单列；氢原子的例子是原文的初步检验。原文第一作者等 2006 年的综述《Yangian and its applications》读了 arXiv 版（quant-ph/0603178）里相关的几段：它写明 Hubbard 模型的 Yangian 生成元取 N→∞，并把 Hubbard 链的完整解归于 Essler、Korepin 和 Schoutens，没有给出用 Yangian 表示论求能谱的办法。Nucl. Phys. B 2022 年那篇引的是 ScienceDirect 文章页（经阅读接口读到）。

---

本记录由 AI 起草，未经领域专家逐条核对，结论以所引的原始文献为准。

记录文件：[`data/status/physics/088.json`](../data/status/physics/088.json)。发现错误或有新进展，请提 issue 或直接改记录文件发 PR，见 [CONTRIBUTING.md](../CONTRIBUTING.md)。
