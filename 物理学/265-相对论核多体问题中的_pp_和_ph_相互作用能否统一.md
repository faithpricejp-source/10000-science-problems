# 相对论核多体问题中的 pp 和 ph 相互作用能否统一

Can One Unify the pp and ph Interaction in the Relativistic Nuclear Many-Body Problem

《10000 个科学难题·物理学卷》第 265 篇。原文不在本仓库，下面是核查记录。

> **现状**：未解决（核查日期 2026-12-25，把握 medium）

原文问：在相对论平均场理论里，算原子核平均场（粒子—空穴道，ph 道）用的那套介子交换相互作用，能不能原样拿来算核子配对（粒子—粒子道，pp 道），得到一套统一、自洽的相互作用。作者当时估计「未来几年之内」有答案，但没有等到。原文作者之一孙保元 2018 年真的在中子物质里试过：直接照搬会把对能隙算得明显偏大，必须再乘一个约 0.5 的衰减因子，他在文中写明「统一描述仍然是一个开放性的物理问题」。包含交换（Fock）项的相对论 Hartree-Fock-Bogoliubov 方程成书后已能常规求解，但到 2022、2025 年的计算里，配对道用的仍是另外引入的 Gogny 力，没有做到两道同源。

**目前进展到哪一步**：（1）方程这一步做到了：同时含 Hartree、Fock 和 Bogoliubov 三道的相对论理论（RHFB），球形核版本 2008 年底贴出、2010 年发表，2011 年和 2022 年又有了轴对称形变核版本。但这些计算在配对道里都换用非相对论的 Gogny 力。2022 年的形变核论文从拉氏量推出了介子交换形式的配对能，实际计算时仍把它替换成 Gogny D1S，理由是「为了合理描述对效应，人们常用唯象对力」。（2）真正用同一套相互作用的尝试：2018 年孙保元等在纯中子物质中让两道共用单玻色子交换力，要乘上约 0.54 的衰减因子，对能隙最大值才与 Bonn-B 势的结果接近；而且只算了无限大核物质，没有 Fock 项，也没有有限核。（3）2025 年孙保元参与的 ²⁰Ne 结团计算，配对道仍用 Gogny D1S。没有查到哪一套参数能不加额外因子同时给出好的平均场和好的对能隙。

**来源**

- [孙保元、郭安良、钱庄：基于相对论平均场有效对力的中子物质 BCS-BEC 渡越（原子核物理评论 35(4), 505–510，2018 年 12 月）](https://inspirehep.net/files/fd42e119075c9f460cfaf35a5bd02aa0)（2018）：原文作者之一 2018 年明说：在相对论平均场中实现对场和平均场的统一描述仍是开放问题（原句前半「因此，在相对论平均场中实现对场和」在 PDF 双栏抽取时被隔开，所以只截后半句）。
  > 平均场的统一描述仍然是一个开放性的物理问题。
- [孙保元、郭安良、钱庄：基于相对论平均场有效对力的中子物质 BCS-BEC 渡越（原子核物理评论 35(4), 505–510，2018 年 12 月）](https://inspirehep.net/files/fd42e119075c9f460cfaf35a5bd02aa0)（2018）：直接用平均场的有效相互作用当对力，会给出明显偏大的对能隙，要引入衰减因子（下一行接「一个衰减因子以使对能隙接近 Bonn 势或 Gogny 对力给出的经验值」，被双栏隔开）。
  > 偏大的对能隙取值，因此需要在 RMF 有效对力中引入
- [Geng, Long: Relativistic Hartree-Fock-Bogoliubov model for axially deformed nuclei (arXiv:2202.00482)](https://ar5iv.labs.arxiv.org/html/2202.00482)（2022）：2022 年的形变核 RHFB 模型：推出了介子交换形式的配对能，实算仍改用唯象的 Gogny D1S。
  > In order to get reasonable description of the pairing effects, people often utilize the phenomenological pairing force, such as the zero-range delta force [102], finite-range Gogny force [78, 102], and separable pairing force [103], etc. In this work, we choose the finite-range Gogny force D1S [104] as the pairing force.
- [Chen, Sun: Impact of pion tensor force on alpha clustering in 20Ne (arXiv:2506.16947; Phys. Lett. B 869, 139830)](https://ar5iv.labs.arxiv.org/html/2506.16947)（2025）：2025 年孙保元参与的 RHFB 计算，配对道仍用 Gogny 力，两道没有统一。
  > In the pairing channel, we utilize the finite-range Gogny force D1S [65] as the pairing force, which naturally converges with the configuration space.
- [Long, Ring, Van Giai, Meng: Relativistic Hartree-Fock-Bogoliubov theory with Density Dependent Meson-Nucleon Couplings (Phys. Rev. C 81, 024308)](https://arxiv.org/abs/0812.1103)（2010）：成书前后（2008 年 12 月预印、2010 年发表）原文作者孟杰参与的 RHFB 理论：含 Fock 项，但配对道用 Gogny D1S。
  > Using the finite-range Gogny force D1S as an effective interaction in the pairing channel, systematic RHFB calculations are performed for Sn isotopes and N=82 isotones.
- [Ebran, Khan, Pena Arteaga, Vretenar: Relativistic Hartree-Fock-Bogoliubov model for deformed nuclei (Phys. Rev. C 83, 064323)](https://arxiv.org/abs/1010.4720)（2011）：另一个小组的形变核 RHFB 模型：两道用的也是不同的相互作用。
  > The model is based on an effective Lagrangian with density-dependent meson-nucleon couplings in the particle-hole channel, and the pairing part of the Gogny force is used in the pairing channel.

备注：判法：全文只有一个问题，题名就是问句，原文给了可判定的完成标准（同一套有效相互作用同时用于 pp 道和 ph 道，并给出合理的对能隙），所以记 question，不拆子问题。没有记 partially_solved：RHFB 方程能解是手段，2008 年 12 月已贴出预印本（arXiv:0812.1103，原文作者孟杰参与），与成书（2009 年 5 月）差不多同时；2018 年在中子物质里共用相互作用要靠外加衰减因子，等于承认原样照搬不行。有人也许会说「原样照搬行不通」本身就是答案（否），但原文自己已经写了照搬得到的对能隙大约 3 倍，它要的是重新拟合出一套统一的相互作用，这一点没有做到，也没有人证明做不到。明说「开放」的来源是 2018 年的；2019 年以后的来源只能从「仍在另用 Gogny 力」间接看出没有统一，这是我的推断，所以置信度记 medium。Li 等 2015 年（arXiv:1506.04507）说 RHFB「统一描述」ph 和 pp 道，指的是同一套方程框架，对力仍另取有限程或零程力，不是原文要的「同一相互作用」。孙保元 2018 年那篇的固定网址 https://doi.org/10.11804/NuclPhysRev.35.04.505 抓不到内容（返回空页），引文取自 INSPIRE 存的全文 PDF。2026 年的两篇 RHFB 论文（Peng、Geng、Long，Phys. Rev. C 114, 024318；Huang 等，Chinese Physics C 录用稿）只读到摘要页，摘要没有讲对力取法，没有当证据用。

---

本记录由 AI 起草，未经领域专家逐条核对，结论以所引的原始文献为准。

记录文件：[`data/status/physics/265.json`](../data/status/physics/265.json)。发现错误或有新进展，请提 issue 或直接改记录文件发 PR，见 [CONTRIBUTING.md](../CONTRIBUTING.md)。
