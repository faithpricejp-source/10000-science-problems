# AdS/CFT 对应中的可积性

The Integrability of AdS/CFT Corresponding

《10000 个科学难题·数学卷》第 168 篇。原文不在本仓库，下面是核查记录。

> **现状**：未解决（核查日期 2026-12-25，把握 medium）

AdS/CFT 对应说的是：某种弯曲时空里的弦理论，和它边界上的一种规范场论（四维 N=4 超对称规范理论）其实是同一个理论。「可积」指理论有无穷多个守恒量，因而许多量可以精确算出来。原文问：弦理论在经典层面已证明可积，量子层面还可积吗；规范理论一侧是否真的量子可积；还有三圈水平上对应关系为什么失效。成书后，假定量子可积就能算出整个能谱的方程（量子谱曲线）已经建立并经大量检验，但量子可积性本身至今没有证明，2023–2025 年的文献仍把它称作猜想或假设。三圈那个差异，成书前文献已给出解释。

| 子问题 | 状态 | 进展 |
|---|---|---|
| AdS5×S5 弦理论的可积性在量子水平上是否保持 | 未解决 | 仍未证明。2025 年的综述性论文写明：平面极限下弦的 σ 模型预期是量子可积的，但仍未被证明；已有的是强耦合展开次领头阶以内没有粒子产生、多体散射可分解的检验，以及守恒荷在单圈以内的确认。2024 年的论文把「可积性在量子水平上保持」当作假设来使用，由此导出的热力学 Bethe 拟设和量子谱曲线给出能谱。 |
| 平面极限下 N=4 超对称规范理论是否量子可积 | 未解决 | 计算工具大进，证明仍缺。Gromov、Kazakov、Leurent、Volin 2013 年提出量子谱曲线（2014 年发表），用一组黎曼–希尔伯特型方程给出平面 N=4 理论局域算子的精确谱；据 2019 年的综述，弱耦合可解析算到十圈以上，数值精度极高。但同一综述说，严格证明可积性、从规范理论导出量子谱曲线还只是将来的希望；2023 年的综述说，有限耦合下可积性对整个 AdS/CFT 系统仍是猜想。 |
| 三圈水平上对应关系不再成立的原因 | 未解决 | 成书前文献里已有解释，因此按现行规则不算成书后的进展。Beisert 和 Tseytlin 2005 年指出它可能是两种极限次序不同造成的；Beisert、Eden、Staudacher 2006 年给出规范理论一侧的修饰相位，并说这可能消除规范理论与弦理论之间长期存在的不一致。后者还写明 Bethe 拟设在三圈以内是牢固成立的，也就是可积自旋链的描述在三圈并未失效。 |

**目前进展到哪一步**：（1）量子谱曲线（2013–2014 年）：假定可积后，平面 N=4 规范理论局域算子的精确谱归结为有限个函数的黎曼–希尔伯特问题，弱耦合解析计算到十圈以上，有限耦合可作高精度数值计算。（2）证明一侧进展有限：弦的 σ 模型只在强耦合展开的低阶检验过可分解散射，守恒荷在单圈以内确认过；2019 年的综述提到，N=4 理论的一种简化变形（渔网模型）可以从费曼图出发几乎按第一性原理推出对应的弦状模型和 Baxter 方程，由此设想将来能严格证明 N=4 理论的可积性。（3）没有查到 2024–2026 年声称证明量子可积性的论文。

**来源**

- [Linardopoulos: String theory methods for defect CFTs (arXiv:2501.11985v1)](https://arxiv.org/pdf/2501.11985)（2025）：上一句：弦的 σ 模型 (2.9) 预期在 AdS5×S5 和 AdS4×CP3 两个超陪集上描述量子可积的弦态；本句说这仍未被证明。
  > This is still unproven however.
- [Linardopoulos（同上）](https://arxiv.org/pdf/2501.11985)（2025）：已有的检验：无粒子产生、散射可分解，做到强耦合展开的次领头阶。
  > the absence of particle production/annihilation and the factorization of multi-particle scattering has
- [Idiab, van Tongeren: On exactly solvable Yang-Baxter models and enhanced symmetries (arXiv:2403.07365v3)](https://arxiv.org/pdf/2403.07365)（2024）：2024 年的研究论文把量子可积性写成假设，能谱结果建立在它之上。
  > under the assumption that integrability persists at the quantum level
- [Bliard, Costa, Forini: Holography on the lattice: the string worldsheet perspective (Eur. Phys. J. Spec. Top. 232 (2023) 339–353，综述)](https://openaccess.city.ac.uk/id/eprint/30134/1/s11734-023-00769-w.pdf)（2023）：有限耦合下可积性对整个 AdS/CFT 系统仍是猜想（双栏排版，原句以 At finite coupling, inte- 开头，引文从断行处起）。
  > grability remains a conjecture for the whole AdS/CFT
- [Levkovich-Maslyuk: A review of the AdS/CFT Quantum Spectral Curve (arXiv:1911.13065v2)](https://arxiv.org/pdf/1911.13065)（2019）：综述把严格证明可积性、从规范理论导出量子谱曲线说成将来的设想。
  > integrability could one day be proven rigorously and in particular the QSC could be derived from
gauge theory.
- [Gromov, Kazakov, Leurent, Volin: Quantum spectral curve for AdS_5/CFT_4 (Phys. Rev. Lett. 112, 011602 (2014))](https://arxiv.org/abs/1305.1939)（2013）：成书后的主要里程碑：平面 N=4 理论谱问题的量子谱曲线表述。
  > It takes a concise form of a non-linear matrix Riemann-Hilbert problem in terms of a few Q-functions.
- [Beisert, Tseytlin: On quantum corrections to spinning strings and Bethe equations (Phys. Lett. B 2005; hep-th/0509084v3)](https://arxiv.org/abs/hep-th/0509084v3)（2005）：成书前：三圈差异可能是极限次序造成的。
  > between string and gauge theory as an order-of-limits effect.
- [Beisert, Eden, Staudacher: Transcendentality and crossing (hep-th/0610251)](https://arxiv.org/pdf/hep-th/0610251)（2006）：成书前：修饰相位的提议可能消除规范理论与弦理论之间的不一致。
  > resolve the long-standing AdS/CFT discrepancies between gauge and string theory.
- [Levkovich-Maslyuk（同上，引言）](https://arxiv.org/pdf/1911.13065)（2019）：量子谱曲线的成果：弱耦合解析计算到十圈以上，高精度数值。
  > calculations to 10+ loops at weak coupling, numerics with huge precision
- [Levkovich-Maslyuk（同上，结语）](https://arxiv.org/pdf/1911.13065)（2019）：渔网模型的对偶弦状模型可以几乎按第一性原理量子化。
  > That dual theory can be quantized
essentially from first principles
- [Linardopoulos（同上）](https://arxiv.org/pdf/2501.11985)（2025）：上文：守恒荷对 α′ 的所有阶存在只是猜想；本句说只确认到单圈。
  > has been confirmed up to one loop in [36].

备注：判法：题名是研究领域，但原文有三句明说未解决、不清楚或只是相信的话，各立一条。「对应关系猜测」本身（AdS/CFT 是否成立）是背景，不单列；末段展望不单列。
为什么量子可积性两条不记 solved：物理学界普遍当它成立，通行计算也以它为前提，但 2023、2024、2025 年的文献分别写明它是猜想、假设、尚未证明，按规程「综述写明已有公认答案才记 solved」不够；原文问的正是能否在量子化后保持，所以没有因计算成功而升档。量子谱曲线是假定可积之后的结果，没有单列为子问题，写进进展（原文未点名）。
三圈一条属于「成书前已有答案」：按现行规则记 unsolved；若按今天有没有公认答案判，大概率应记 solved（2011 年 J. Phys. A 的一篇综述的检索摘录说此不一致与 AdS/CFT 不矛盾，但正文没能读到，未当证据），整篇会随之变成 partially_solved。照字面读，原文「三圈水平与可积自旋链不再对应」与文献不符：Beisert–Eden–Staudacher 说 Bethe 拟设在三圈以内已牢固确立；与文献一致的读法是弦能量与反常量纲在三阶不一致。
检索中 sciencedirect 一个页面因阅读接口当日限额用尽没有读到。
hep-th/0610251 的编号是凭记忆写的，打开后题目、作者、内容都对得上。

---

本记录由 AI 起草，未经领域专家逐条核对，结论以所引的原始文献为准。

记录文件：[`data/status/math/168.json`](../data/status/math/168.json)。发现错误或有新进展，请提 issue 或直接改记录文件发 PR，见 [CONTRIBUTING.md](../CONTRIBUTING.md)。
