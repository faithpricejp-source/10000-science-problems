# 非可对称化的卡茨-穆迪 (Kac-Moody) 代数的定义关系问题

Problem on Defining Relations of Non-symmetrizable Kac-Moody Algebras

《10000 个科学难题·数学卷》第 109 篇。原文不在本仓库，下面是核查记录。

> **现状**：未解决（核查日期 2026-12-25，把握 medium）

卡茨-穆迪代数是由一张整数表（广义 Cartan 矩阵）造出来的李代数，一般是无限维的。造法有两种：一种是写下生成元和一组现成的等式（Serre 关系），另一种是再把所有「多余」的部分全部去掉。原文问：对任意的矩阵，这两种造法得到的是不是同一个代数，也就是 Serre 关系是否已经写全。矩阵「可对称化」时，Gabber 和 Kac 早已证明答案为是；不可对称化时，直到 2019 年的文献仍称完全没有解决。2026 年 12 月 13 日，Haibo Chen、Yucai Su（姓名拼音与本篇撰稿人苏育才相同）、Yong Yang 贴出预印本，声称对所有矩阵证明了这个猜想。稿件贴出只有十二天，没有查到别人核对，也没有形式化，所以这里仍记未解决。

| 子问题 | 状态 | 进展 |
|---|---|---|
| 猜想 1：Serre 关系是任意 Kac-Moody 代数的定义关系 | 未解决 | 可对称化的情形是成书前的定理（原文定理 1）。不可对称化的情形，Marquis 2019 年发表的论文仍写「提出几十年后仍完全开放」。2026 年 12 月 13 日，Chen、Su、Yang 的预印本 arXiv:2612.20953 声称对每个有限阶整数广义 Cartan 矩阵证明了猜想。做法是：用一棵着色树把问题比到有限个对称矩阵的模型上，得到正定的 Hermite 型，再证明第二同调在关键次数上为零。作者写明用 ChatGPT 做探索和文字协助，最后的论证由他们自己核对并负责。稿件刚贴出，没有查到独立核对，按规程暂不记「有解决声称」。 |
| 可积最高权表示是否都不可约 | 未解决 | 可对称化时已知成立。一般情形，Heckenberger 与 Kolb 2007 年发表的论文写明「不知道极大可积最高权模是否单」。上述 2026 年 12 月的预印本明说它没有证明极大可积模就是单模，所以不涉及这一条。没有查到其他证明或反例。 |

**目前进展到哪一步**：（1）最新声称：Chen、Su、Yang 的预印本（2026-12-13）声称证明了猜想 1。还缺独立专家核对、期刊评审或形式化验证；若核对通过，猜想 1 应改成有解决声称，正式发表并被别人当作既成结果引用后改成已解决。（2）稿件自己说明，它没有把极大可积最高权模与单模等同起来，原文的第二个猜想不在其内。（3）相关的群论问题：Marquis 指出在复数域上，极大 Kac-Moody 群的「Gabber-Kac 单性」与猜想 1 的李代数命题等价，不可对称化时完全开放；他给出的否定例子是有限域上的群（由此推断不影响复数域上的猜想）。

**来源**

- [Chen, Su, Yang: Generators and defining relations for nonsymmetrizable Kac-Moody algebras (arXiv:2612.20953v1, 2026-12-13)](https://arxiv.org/abs/2612.20953)（2026）：声称证明猜想 1 的预印本（贴出十二天）。
  > We prove that for every integral generalized Cartan matrix of finite size, the Chevalley--Serre algebra coincides with its minimal contragredient quotient.
- [Chen, Su, Yang（同上，正文）](https://arxiv.org/pdf/2612.20953)（2026）：上文主语是「同样的结论对任意不可对称化的广义 Cartan 矩阵是否成立」：就是原文的猜想 1。
  > is the long-standing general defining-relations problem
- [Chen, Su, Yang（同上，正文）](https://arxiv.org/pdf/2612.20953)（2026）：稿件不涉及第二个猜想（可积最高权模的不可约性）。
  > It does not identify the maximal integrable Serre module with that simple quotient.
- [Chen, Su, Yang（同上，致谢）](https://arxiv.org/pdf/2612.20953)（2026）：上一句说明使用了 ChatGPT 做数学探索和编辑协助；作者自己核对并负责。
  > The authors checked the final arguments and are responsible for the contents of the paper.
- [Marquis: Around the Lie correspondence for complete Kac-Moody groups and Gabber-Kac simplicity（Ann. Inst. Fourier 2019；读的是 arXiv 稿）](https://arxiv.org/pdf/1509.01976)（2019）：原句接着说 completely open，指不可对称化时的 Gabber-Kac 定理，即猜想 1。
  > this latter problem remains, decades after it was first considered
- [Heckenberger, Kolb: On the Bernstein-Gelfand-Gelfand resolution for Kac-Moody algebras and quantized enveloping algebras（Transform. Groups 2007；读的是 arXiv 稿）](https://arxiv.org/pdf/math/0605460)（2006）：成书前的基线：极大可积最高权模是否单，一般情形不知道。
  > For arbitrary Kac-Moody Lie algebras it is not known if the module V (µ) is simple.
- [Marquis（同上）](https://arxiv.org/pdf/1509.01976)（2019）：否定例子在有限域上；上文说明复数域上的群论问题与不可对称化李代数的 Gabber-Kac 定理等价。
  > we give the first (negative) contribution to Problem 1 over finite fields

备注：判 unsolved 的依据：规程规定近几周才贴出的纯文字预印本不记 claimed。2612.20953 贴出于 2026-12-13，没有形式化，没有查到别人复述或核对。若不看贴出时间，它满足门槛 (a)（具名作者、写明自己核对过全文），猜想 1 应记 claimed；整篇仍是 unsolved，因为第二个猜想没有闭合。这份稿件值得过几个月再查。
稿件作者 Yucai Su（单位集美大学）与本篇撰稿人苏育才（书中单位中国科学技术大学）姓名拼音相同，研究方向也相同，应是同一人；这是核查者的推断，没有找到写明两者是同一人的来源。若是同一人，将来要记已解决，须靠别的小组的确认。
这份稿件的核对情况：没有形式化验证；没有经期刊评审；没有查到独立专家确认或质疑；具名作者声明自己核对过最后的论证并负责。使用 OpenAI 的 ChatGPT 一事出自论文致谢，不是公司公告。核查者只读了抓取时按关键词摘出的段落（引言、各节的主要论断、致谢），没有核对证明。
基线：成书前没有查到不可对称化情形的证明或反例；Heckenberger-Kolb（2007）与 Marquis（2019）都写明未知。两个猜想的关系：原文说第二个「密切相关」，「或等价地」连接的是第二个猜想的两种说法，所以这里分成两条。第二条没有查到 2019 年以后专门谈它的来源，只有 2026 年稿件里「没有证明这一点」的说明。

---

本记录由 AI 起草，未经领域专家逐条核对，结论以所引的原始文献为准。

记录文件：[`data/status/math/109.json`](../data/status/math/109.json)。发现错误或有新进展，请提 issue 或直接改记录文件发 PR，见 [CONTRIBUTING.md](../CONTRIBUTING.md)。
