# 扫描隧道显微镜学/谱(STM/S)在量子体系研究中的一个问题

Scanning Tunelling Microscopy/Spectroscopy of Quantum Structures

《10000 个科学难题·物理学卷》第 131 篇。原文不在本仓库，下面是核查记录。

> **现状**：未解决（核查日期 2026-12-25，把握 medium）

原文说，扫描隧道显微镜（STM）能看清单个原子，却说不出这个原子是什么；对成分完全未知的样品，它无法辨别化学成分，将来也许要靠与谱学分析技术结合。成书后这条结合路线有两项突破：针尖增强拉曼在 2013 年做到对单个吸附分子的亚纳米化学成像，同步辐射 X 射线加 STM 在 2023 年认出了单个铁原子和铽原子。但它们都在选定的已知体系上演示，2023 年底的论文仍把原子的化学识别列为 STM 的主要局限。对任意未知样品逐个原子认出元素，还没有做到。

**目前进展到哪一步**：（1）认元素：美国阿贡实验室与俄亥俄大学等组把同步辐射 X 射线照在样品上，用特制针尖收集电流，2023 年在《自然》发表，测到与有机配体相连的单个铁原子、铽原子的吸收边「指纹」并判断其化学态；同组另有预印本报告室温下对镧离子做到单原子极限。要用同步辐射光源，演示的是事先知道含有什么元素的分子。（2）认分子：针尖增强拉曼把激光与 STM 针尖结合，靠分子振动谱辨认，2013 年空间分辨做到亚纳米；2026 年预印本仍说，从拉曼图重建完整分子结构很难，因为振动信号有歧义、要靠专家解读。（3）只用 STM 图像：2023 年的机器学习方法对有机小分子的化学识别只做到「定性」水平，作者并说明未知样品可能要在所有可能的分子和构型里大范围搜索；2026 年有预印本只需前体信息就能分析新的反应体系，但仍要先知道前体。离原文的要求还差的是：不预设成分、对一般表面都能用。

**来源**

- [Kurki, Oinonen, Foster: Automated Structure Discovery for Scanning Tunneling Microscopy (arXiv:2312.08854)](https://ar5iv.labs.arxiv.org/html/2312.08854)（2023）：2023 年仍把原子的化学识别称为 STM 的主要局限。
  > the main limitations of STM are its incapability to see beyond the closest atom to the tip and the insurmountable problem of chemical identification of atoms
- [Kurki, Oinonen, Foster: Automated Structure Discovery for Scanning Tunneling Microscopy (arXiv:2312.08854)](https://ar5iv.labs.arxiv.org/html/2312.08854)（2023）：未知样品的识别仍很困难。
  > the recognition of an unknown sample can require an extensive search through all possible molecules and configurations
- [Kurki, Oinonen, Foster: Automated Structure Discovery for Scanning Tunneling Microscopy (arXiv:2312.08854)](https://ar5iv.labs.arxiv.org/html/2312.08854)（2023）：机器学习读 STM 图，化学识别只到定性水平。
  > achieve good accuracy on structure predictions and chemical identification on a qualitative level
- [Ajayi, Shirato, Rojas, Wieghold, Cheng 等: Characterization of just one atom using synchrotron X-rays (Nature 618, 69)](https://pubmed.ncbi.nlm.nih.gov/37259001/)（2023）：X 射线加 STM 针尖认出单个铁原子和铽原子的元素与化学态。
  > Here we show that X-rays can be used to characterize the elemental and chemical state of just one atom. Using a specialized tip as a detector, X-ray-excited currents generated from an iron and a terbium atom coordinated to organic ligands are detected.
- [Wieghold, Shirato, Rose, Hla 等: X-ray Spectroscopy of a Rare-Earth Molecular System Measured at the Single Atom Limit in Room Temperature (arXiv:2307.08862)](https://arxiv.org/abs/2307.08862)（2023）：同组在室温下对镧离子做到单原子极限。
  > X-ray absorption spectra measured in the tunneling regime further reveal an X-ray excited tunneling current produced at the M4,5 absorption edge of La ion down to the ultimate atomic limit at room temperature.
- [Where does it vibrate? Raman spectromicroscopy on a single molecule (2013 年评述, PubMed 摘要)](https://pubmed.ncbi.nlm.nih.gov/24039095/)（2013）：针尖增强拉曼已能对单个吸附分子做亚纳米分辨的化学成像。
  > Latest developments permit the chemical mapping of individual adsorbed molecules by monitoring molecular vibrations with sub-nanometer resolution.
- [Cui, Zhang, Zhang, Luo, Dong: TERS-ABNet (arXiv:2603.21579)](https://ar5iv.labs.arxiv.org/html/2603.21579)（2026）：2026 年：由拉曼图定出完整分子结构仍困难。
  > reconstructing complete molecular structures from TERS maps remains difficult owing to the ambiguous vibrational signatures and reliance on expert interpretation
- [He, Wang, Bao, Lin, Bi: Physics-Grounded Simulation Enables Zero-Shot Molecular and Reaction Analysis in Scanning Tunneling Microscopy (arXiv:2610.40666)](https://ar5iv.labs.arxiv.org/html/2610.40666)（2026）：2026 年：图像分析新体系仍需要前体信息。
  > We develop a simulation-assisted framework for zero-shot analysis that requires only precursor information for a new target system

备注：判法：原文只有一句自己说没做到的事，即对完全未知的样品 STM 辨不出化学成分，所以不拆子问题。末句「STM 和高分辨谱分析技术结合或许是……可行性方法」是展望，后来做成的单原子 X 射线识别和单分子拉曼成像写成里程碑。没有记部分解决，理由在范围：原文要的是对完全未知的样品都能辨认，两项成果都是在选定、成分已知的体系上的演示，按规程只算进展。单原子 X 射线识别本身已被同行当事实引用（Chemical Society Reviews 2024 年综述，只见检索摘录），这里只查到同一合作组的实验。「演示体系成分事先已知」是我由样品是自己合成的配合物推断的。confidence 记 medium：判定主要靠 2023 年一篇研究论文引言里的话，没有读到 2024 年以后专论 STM 化学识别的综述。没读到的：Chemical Society Reviews 2024 年针尖增强拉曼综述（RSC 403）、Precision Chemistry 2026 年 AI 加 STM-TERS 单分子自动识别论文（ACS 拦截），后者题名与本题直接相关，只见检索摘录，没有当证据。「针尖的制备和性能控制是 STM 技术发展的一个难点」是顺带说的技术难点，不是没做到的具体事，不单列。2013 年单分子拉曼成像的原始论文（Zhang R. 等，Nature 498, 82，PubMed 23739426）PubMed 页被拦，没读到，改引同年评述的摘要。成书时的基线：STM 非弹性隧穿谱（测单分子振动）、原子力显微镜的元素识别、早期针尖增强拉曼，我凭印象知道成书前已有，没有逐一核实年份，不影响判定。

---

本记录由 AI 起草，未经领域专家逐条核对，结论以所引的原始文献为准。

记录文件：[`data/status/physics/131.json`](../data/status/physics/131.json)。发现错误或有新进展，请提 issue 或直接改记录文件发 PR，见 [CONTRIBUTING.md](../CONTRIBUTING.md)。
