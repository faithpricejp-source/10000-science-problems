# 杨-巴克斯特 (Yang-Baxter) 方程

Yang-Baxter Equations

《10000 个科学难题·数学卷》第 179 篇。原文不在本仓库，下面是核查记录。

> **现状**：开放方向（无明确判据）（核查日期 2026-12-25，把握 medium）

杨-巴克斯特方程是一组矩阵方程，它的每个解（R 矩阵）都对应一个可以精确求解的物理模型，所以人们想把解全部找出来并分类。原文说，最小的情形（自旋 1/2，4×4 矩阵）里的八顶角型等解已经分好类，但高自旋、高亏格的解，解的标准型和应用，以及带动力学变量的方程，“仍有很多的问题需要研究”。这是一个研究方向，没有说做到哪一步算完，按方向记。成书后最大的进展是 4×4 情形的分类做完了；下一档（9×9 矩阵，自旋 1）及更高维仍没有完整分类。

**目前进展到哪一步**：（1）低维分类做完：原文列出的只有八顶角型和三角形的解。de Leeuw 等人用“升压算子”办法系统地找解，Corcoran 与 de Leeuw 2023 年完成全部正则 4×4 解的分类，新增 4 个非差型模型；de Leeuw 与 Posch 2024 年补上非正则解，称 4×4 情形的分类完成（2026 年发表于 SciPost Physics）。（2）高自旋：局部空间三维及以上只有加了对称性假设的部分分类，例如 2020 年对带 su(2)⊕su(2) 对称的 16×16 解的分类，其中包括一维 Hubbard 模型。2023 年的论文说，把分类做到三维及以上是自然的下一步，主要障碍是未知函数太多。（3）高亏格：手征 Potts 模型的参数落在亏格大于 1 的曲线上，是成书前就有的例子；2026 年有预印本从它的星-三角关系造出一种依赖三个谱参数的新型方程，把几类已知 R 矩阵联系起来。没有查到高亏格解的分类。（4）酉解：Galindo 与 Rowell 2026 年 8 月提出酉解分类的猜想，尚未证明。（5）带动力学变量的方程：Etingof 与 Varchenko 1997 年已有系统理论（成书前），成书后仍在用新办法重新推导，如 2026 年 12 月从四维陈-西蒙斯理论得到椭圆动力学 r 矩阵的预印本。

**来源**

- [de Leeuw, Posch: All 4 x 4 solutions of the quantum Yang-Baxter equation (arXiv:2411.18685v6；SciPost Phys. 21, 060 (2026))](https://arxiv.org/abs/2411.18685)（2026）：4×4 情形的分类完成。
  > Regular solutions were recently classified and in this paper we find the remaining non-regular solutions.
- [de Leeuw, Posch（同上，正文结论）](https://arxiv.org/pdf/2411.18685)（2026）：更高维仍待研究。
  > extending our results to higher dimensions is another possible avenue of research.
- [Corcoran, de Leeuw: All regular 4×4 solutions of the Yang-Baxter equation (arXiv:2306.10423v3)](https://arxiv.org/abs/2306.10423)（2024）：正则 4×4 解的完整分类。
  > Apart from previously known models, we find four new models of non-difference form.
- [Corcoran, de Leeuw（同上，正文结论）](https://arxiv.org/pdf/2306.10423)（2024）：局部空间三维（自旋 1）及以上还没有完整分类，以及障碍所在。
  > A natural next step would be to attempt to complete the classification of solutions for n = 3 and
higher. The main technical obstruction for our current approach is the sheer number of free functions in a
general Hamiltonian density
- [de Leeuw, Paletta, Pribytok, Retore, Ryan: Yang-Baxter and the Boost: splitting the difference (arXiv:2010.11231v2；SciPost Phys. 11, 069)](https://arxiv.org/abs/2010.11231)（2020）：加对称性假设的高维部分分类。
  > symmetry, which include the one-dimensional Hubbard model and the
- [Zhang: The Yang-Baxter Equation for the Chiral Potts Model and Integrable Parafermions (arXiv:2606.11146v2)](https://arxiv.org/abs/2606.11146)（2026）：高亏格例子（手征 Potts 模型）上的新进展；同一摘要说明其权依赖亏格大于 1 的曲线。
  > is constructed from the star-triangle relation for the chiral Potts model.
- [Galindo, Rowell: Unitary Yang–Baxter Operators: Towards a Classification (arXiv:2608.16865v2)](https://arxiv.org/abs/2608.16865)（2026）：酉解的分类目前只是猜想。
  > We propose a conjectural classification of unitary solutions of the Yang--Baxter equation.
- [Etingof, Varchenko: Solutions of the quantum dynamical Yang-Baxter equation and dynamical quantum groups (q-alg/9708015)](https://arxiv.org/abs/q-alg/9708015)（1997）：基线：带动力学变量的方程成书前的理论。
  > The most interesting solution of the QDYB equation is the elliptic solution, discovered by Felder.
- [Yanagida: Elliptic dynamical r-matrices and Maillet brackets from four-dimensional Chern–Simons theory (arXiv:2612.41173)](https://arxiv.org/abs/2612.41173)（2026）：动力学 r 矩阵近期仍在研究。
  > We recover this $r$-matrix from a contraction of the Dolbeault complex of an adjoint bundle over an elliptic curve onto its cohomology.

备注：不立子问题的理由：原文说没做完的只有末段一句“完整地给出杨-巴克斯特方程高自旋和高亏格的解、解的分类……仍有很多的问题需要研究”，没有限定哪个自旋、哪类解、什么等价关系，定不出哪一天算做完。
最容易被反对的是 4×4 分类：原文说代数构造的解“不能判断某一维数的 YBE 的矩阵解是否完整”，这话说的是已有方法的缺点，末段列为待做的是高自旋和高亏格，不是自旋 1/2；所以 4×4 分类做完写成里程碑，不立成已解决的子问题。若单列，它应为 solved 或 claimed，整篇会变成 partially_solved。
基线：常数 4×4 解由 Hietarinta 1992 年分类（de Leeuw–Posch 的文献 [8]），是他们的出发点；差型正则解的分类是 2019 年（同文文献 [13]）。
各预印本的定理没有逐条核对。“没有查到高亏格解的分类”和“更高维没有完整分类”是检索所见加论文结论的说法，不是清点全部文献。集合论型解（辫子、左歪支撑）的大量工作与原文问的带谱参数矩阵解不是一回事，没有写进进展。

---

本记录由 AI 起草，未经领域专家逐条核对，结论以所引的原始文献为准。

记录文件：[`data/status/math/179.json`](../data/status/math/179.json)。发现错误或有新进展，请提 issue 或直接改记录文件发 PR，见 [CONTRIBUTING.md](../CONTRIBUTING.md)。
