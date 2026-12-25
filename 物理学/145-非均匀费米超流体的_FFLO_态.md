# 非均匀费米超流体的 FFLO 态

Inhomogeneous Fermionic Superfluidity——FFLO State

《10000 个科学难题·物理学卷》第 145 篇。原文不在本仓库，下面是核查记录。

> **现状**：部分解决（核查日期 2026-12-25，把握 medium）

原文问的是一种「库珀对带有限动量、超导序参量在空间周期起伏」的超流态（FFLO 态）到底找到了没有，分两处：超导体里有没有直接证据，超冷费米原子里能不能实现并观测到。超导体这边，成书后有多个小组用核磁共振在有机超导体、Sr2RuO4、KFe2As2 等材料里报告了微观证据，有的作者直接说证实了 FFLO 态；其中有机超导体的证据由两个小组在两种材料上得到，已被别的作者当作观测报告引用；但它算不算「直接证据」说法不一，Sr2RuO4 上的结果同行仍说需要热力学相界和扫描隧道显微镜成像来确认，所以这一处记做成了一部分，整篇记部分解决。超冷原子这边，到 2025–2026 年仍没有观测到。

| 子问题 | 状态 | 进展 |
|---|---|---|
| 超导体中 FFLO 态存在的直接证据 | 部分解决 | 做成的一步：有机超导体里有了微观证据。2014 年 Mayaffre 等、2016 年 Koutroulakis 等两个小组在两种有机超导体上用核磁共振看到序参量空间调制的特征，2017 年的短综述称证据稳固，2022 年冷原子理论家把这些称为对 FFLO 态的观测报告。没闭合的：这些算不算原文要的「直接证据」，第三方说法不一，2025 年仍有理论论文把它们归为间接证据、说直接观测没有做到；序参量的空间起伏没有被直接成像。其他材料：2022 年 Kinjo 等在 Sr2RuO4 中看到「双角」核磁共振谱，论文称是明确证据，但 2024 年的综述说还需要热力学相界和扫描隧道显微镜成像，2025 年的磁致伸缩测量与核磁共振给出的相界对不上；2025 年 Liu 等在 KFe2As2 中报告同类核磁共振证据。 |
| 超冷费米原子气体（含光晶格）中实现并观测到 FFLO 态 | 未解决 | 仍没有观测到。三维和二维势阱中的实验看到的是平衡超流核与自旋不平衡正常液体的相分离；一维自旋不平衡气体已经做出，但没有找到 FFLO 配对的信号。2025 年麻省理工等的量子气体显微镜实验与蒙特卡罗计算在中高温度的短程关联上符合得很好，低温下的 FFLO 关联只来自计算，配对关联函数目前实验上还难以直接测。2026 年的论文仍把 FFLO 态列为受最低可达熵限制、难以看到的相。 |

**目前进展到哪一步**：（1）超导体：成书后的主要进展是核磁共振微观证据，涉及有机超导体（2014、2016 年）、CeCu2Si2（2018 年，作者只说「提示」）、Sr2RuO4（2022 年）和 KFe2As2（2025 年）；FeSe 在 2021 年有热力学加扫描隧道显微镜的结果，表面处序参量在进入高场相时消失，作者说与「推定的」FFLO 态相符。已有的确认：2017 年 Wosnitza 的短综述认为有机超导体中证据稳固，但他自己是相关实验的参与者。还缺的：热力学测量与核磁共振给出一致的相界，以及对序参量空间起伏的直接成像；这两样由不同小组做到，并有实验作者以外的综述当既成事实使用时，可改为「已解决」。（2）另有一种由磁场轨道效应而非塞曼效应引起的「轨道 FFLO 态」，2022 年起在层状伊辛超导体 NbSe2 等材料中有报告，与原文所说的不是同一种机制。（3）超冷原子：只看到相分离，没有 FFLO 信号；2022 年的理论认为光晶格造成的费米面各向异性能让它稳定下来，2025 年的工作给出了数值「相图」和探测建议，瓶颈是温度（熵）还不够低。

**来源**

- [Mayaffre et al.: Evidence of Andreev bound states as a hallmark of the FFLO phase in κ-(BEDT-TTF)2Cu(NCS)2 (Nature Physics 10, 928)](https://arxiv.org/abs/1409.0786)（2014）：作者称在有机超导体中得到 FFLO 态存在的微观证据。
  > Here, we report nuclear magnetic resonance (NMR) measurements providing microscopic evidence for the existence of this new superconducting state through the observation of spin-polarized quasiparticles forming so-called Andreev bound states.
- [Kinjo et al.: Superconducting spin smecticity evidencing the Fulde-Ferrell-Larkin-Ovchinnikov state in Sr2RuO4 (Science 376, 2022)](https://pubmed.ncbi.nlm.nih.gov/35446631/)（2022）：作者称在 Sr2RuO4 中看到作为 FFLO 明确证据的自旋密度调制。
  > Detection of such spin smecticity provides unambiguous evidence for the FFLO state, but its observation has been challenging. Here, we report the characteristic "double-horn" nuclear magnetic resonance spectrum in the layered superconductor Sr2RuO4 near its upper critical field, indicating the spatial sinusoidal modulation of spin density that is consistent with superconducting spin smecticity.
- [Liu et al.: Microscopic evidence for Fulde-Ferrel-Larkin-Ovchinnikov state and multiband effects in KFe2As2 (Phys. Rev. B 112, L020505)](https://arxiv.org/abs/2507.00865)（2025）：铁基超导体中的同类核磁共振证据。
  > These results indicate an emergence of superconducting spin smecticity and Andreev bound states from the spatially modulation of the superconducting gap, providing microscopic evidence for the FFLO state.
- [Wosnitza: FFLO States in Layered Organic Superconductors (Annalen der Physik)](https://doi.org/10.1002/andp.201700282)（2017）：短综述认为有机超导体中证据稳固（作者本人参与了相关实验）。
  > give robust evidence for the realization of the FFLO state in organic superconductors
- [Maeno, Yonezawa, Ramires: Still mystery after all these years — Unconventional superconductivity of Sr2RuO4 (J. Phys. Soc. Jpn. 93, 062001)](https://ar5iv.labs.arxiv.org/html/2402.12117)（2024）：综述认为确定性证据还没有到手，需要热力学相界和直接成像。
  > To obtain the definitive evidence of the FFLO state, it is quite important to probe the FFLO phase boundary by other thermodynamic measurements. Imaging of the spatial modulation of the SC order parameter directly with scanning tunneling microscopy is a highly promising method.
- [Kittaka et al.: High-resolution magnetostriction measurements of the Pauli-limited superconductor Sr2RuO4 (J. Phys. Soc. Jpn. 95, 014704)](https://arxiv.org/abs/2511.06938)（2025）：热力学类测量与核磁共振给出的相界不一致。
  > this magnetostriction anomaly qualitatively deviates from the FFLO phase boundary suggested by previous NMR measurements, highlighting the necessity for further experimental and theoretical investigations to elucidate the nature of the FFLO state in this material.
- [Pilé, Burovski: Superconductivity and trimers on attractive-U Hubbard ladders (arXiv:2504.21630)](https://ar5iv.labs.arxiv.org/html/2504.21630)（2025）：2025 年的论文仍称材料中 FFLO 态的直接观测没有做到。
  > Despite these advances, direct observation of the FFLO state remains elusive, primarily due to impurity scattering
- [Kasahara et al.: Quasiparticle Nodal Plane in the FFLO State of FeSe (Phys. Rev. Lett.)](https://arxiv.org/abs/2111.08964)（2021）：FeSe 的扫描隧道显微镜结果，作者用「推定的」FFLO 态。
  > These results provide the first demonstration of a pinned planar node perpendicular to $H$, which is consistent with a putative FFLO state.
- [Feng et al.: In search of exotic pairing in the Hubbard model: many-body computation and quantum gas microscopy (PNAS 123, e2600303123, 2026)](https://ar5iv.labs.arxiv.org/html/2509.02688)（2025）：超冷原子中：三维、二维势阱里是相分离，一维里还没有 FFLO 配对信号。
  > so far precluded the observation of an intervening FFLO phase. Spin-imbalanced Fermi gases in one dimension have been realized [39], but signatures of FFLO pairing have yet to be found.
- [Feng et al.: In search of exotic pairing in the Hubbard model（同上）](https://ar5iv.labs.arxiv.org/html/2509.02688)（2025）：光晶格实验目前还难以直接测 FFLO 的配对关联。
  > Experimentally it is challenging at present to directly measure pairing correlation functions, or the other signatures we have used in the computations above.
- [Kawamura, Ohashi: Feasibility of a FFLO superfluid Fermi atomic gas (Phys. Rev. A 106, 033320)](https://ar5iv.labs.arxiv.org/html/2206.13781)（2022）：理论：光晶格有利于稳定 FFLO 态。
  > we show that the anisotropy of Fermi surface introduced by an optical lattice makes the FFLO state stable against the paring fluctuations.
- [Karpov et al.: Isothermal compression of a Fermi gas to deep quantum degeneracy (arXiv:2607.15616)](https://ar5iv.labs.arxiv.org/html/2607.15616)（2026）：2026 年：最低可达熵仍是看到 FFLO 态的主要限制。
  > the minimally achievable entropy remains the primary limiting factor for observing novel phases, such as the elusive Fulde-Ferrell-Larkin-Ovchinnikov (FFLO) state
- [Wan et al.: Orbital Fulde-Ferrell-Larkin-Ovchinnikov state in an Ising superconductor (Nature 619, 46)](https://arxiv.org/abs/2211.07745)（2022）：轨道 FFLO 与原文所说的塞曼机制 FFLO 是两种机制。
  > The conventional Fulde-Ferrell-Larkin-Ovchinnikov (FFLO) state relies on the Zeeman effect of an external magnetic field to break time-reversal symmetry, forming a state of finite-momentum Cooper pairing.
- [Koutroulakis et al.: Microscopic study of the FFLO state in an all-organic superconductor (Phys. Rev. Lett. 116, 067003)](https://arxiv.org/abs/1511.03758)（2015）：另一种有机超导体中的核磁共振证据。
  > The spin polarization distribution inferred from the NMR absorption spectrum compares favorably to a single-Q modulation of the superconducting order parameter.
- [Kitagawa et al.: Evidence for the presence of the FFLO state in CeCu2Si2 revealed using 63Cu NMR (Phys. Rev. Lett. 121, 157004)](https://arxiv.org/abs/1810.06135)（2018）：重费米子超导体 CeCu2Si2 中的核磁共振证据。
  > suggests the presence of high-density Andreev bound states in the inhomogeneous SC region, a hallmark of the Fulde-Ferrell-Larkin-Ovchinnikov phase.
- [Kawamura, Ohashi: Feasibility of a FFLO superfluid Fermi atomic gas (Phys. Rev. A 106, 033320)](https://ar5iv.labs.arxiv.org/html/2206.13781)（2022）：实验作者以外的冷原子理论家 2022 年把有机超导体 κ-(BEDT-TTF)2Cu(NCS)2 等材料里的结果称为对 FFLO 态的「观测报告」。
  > Recent successive experimental reports in condensed matter physics on the observation of the Fulde-Ferrell-Larkin-Ovchinnikov (FFLO) state
- [Pilé, Burovski: Superconductivity and trimers on attractive-U Hubbard ladders (arXiv:2504.21630)](https://ar5iv.labs.arxiv.org/html/2504.21630)（2025）：另一组理论作者 2025 年仍把铜氧化物、有机超导体、铁基超导体里的结果归为「间接证据」；第三方的说法不一致。
  > There is also a number of approaches aimed at providing indirect evidence

备注：二审后改判（2026-12-25 晚）：超导体一条由有解决声称改部分解决，整篇由未解决改部分解决。GPT、Kimi 两家联网审稿人都把这一条判已解决、整篇部分解决（Gemini 与原记录同判）。它们的理由：有机超导体里的证据来自不同小组、不同材料、不同手段，原文没有要求扫描隧道显微镜成像，Sr2RuO4 的相界争议不该拿来否定有机超导体。回缓存的来源核对：Kawamura 与 Ohashi 2022 年把这些称为对 FFLO 态的观测报告，Pilé 与 Burovski 2025 年仍称间接证据、直接观测没有做到，第三方说法不一，所以采纳整篇部分解决，这一条只记部分解决、不记已解决。做成的具名命题是「有机超导体中 FFLO 态的核磁共振微观证据」。成书前基线：2007 年有机超导体的量热证据、2003–2005 年 CeCoIn5 的结果成书前已有，原文归为间接；核磁共振微观证据是 2014 年以后的。两家另举的 Sugiura 等 2019、Imajo 等 2022、Molatta 等 2024、Cho 等 2025 没有回一手核，没有列进证据；Koutroulakis 2016 与 Molatta 2024 的作者里有 Wosnitza（凭记忆，未核），所以独立的小组按两个算。拿不准的地方：超导体一条也可以读成「有机超导体里已被不同小组用热容和核磁共振重复，应记已解决」。没有这样判，因为原文把 2005 年 CeCoIn5 的核磁共振结果归为间接证据，成书后的主要证据仍是同类测量；找到的唯一说「证据稳固」的综述，作者本人是实验参与者；而 2024 年综述、2025 年测量和理论论文都说确定性证据或直接观测还没有。记「已有声称」还是「未解决」不影响整篇，两种都取「未解决」。2024 年 Sr2RuO4 综述的作者里有 Kinjo 论文的合作者（Maeno、Yonezawa），连他们也说确定性证据还需别的测量。基线：成书时的间接证据主要来自 CeCoIn5，2010 年已有论文说那里的高场相（Q 相）是不是 FFLO 态正在激烈争论。原文「对于实验系统中是否存在FFLO态还存在争议」说的是 2006 年莱斯大学和麻省理工的两个势阱实验，与光晶格那句是同一问题，并进超冷原子一条，没有单列（后来的论文把那些实验归为相分离）。原文「大量的试验工作用来寻找和证实」「对于核物理和高能天体物理有意义」是背景，不列。PNAS 正式版页面被拦，引的是 arXiv 版；Science 原页被拦，引的是 PubMed 摘要。

---

本记录由 AI 起草，未经领域专家逐条核对，结论以所引的原始文献为准。

记录文件：[`data/status/physics/145.json`](../data/status/physics/145.json)。发现错误或有新进展，请提 issue 或直接改记录文件发 PR，见 [CONTRIBUTING.md](../CONTRIBUTING.md)。
