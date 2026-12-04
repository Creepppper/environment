# 算力的碳足迹与绿色计算｜课程讨论资料

**汇报题目**　《计算机是环境问题的“解药”还是“病因”？——算力的碳足迹与绿色计算》

对应《全球化时代的环境问题》第二章第一节「全球气候变化」。10–15 分钟可以沿着四个问题讲：数据中心用了多少电？同样的任务能不能少用电？什么时候用电排放更低？每次更省，为什么总用电还可能增加？

## 做 PPT 先用这些

| 汇报内容 | 可直接使用的材料 | 数字口径 |
| --- | --- | --- |
| 数据中心用电规模 | [全球用电量柱状图](图片/全球数据中心用电量.png) · [可编辑数据 CSV](数据/全球数据中心用电量.csv) | IEA 2026 年报告表 A.1。2023–2025 年是历史估算，2030 年的 945 TWh 是基准情景预测。2025 年估计为 485 TWh，同比约增长 17%。 |
| 模型怎么选 | [Luccioni 等的推理论文](原文/luccioni-power-hungry-processing.pdf)，§4.2.1 与图 3 | 论文在相同任务与数据集上比较专用模型和通用模型。可用来说明选模型时，任务质量和能耗都值得比较。论文数字适用于所测硬件、模型和任务。 |
| 任务什么时候跑 | [转码时间轴](图片/转码调度课堂示意图.png) · [可操作的 Excel 模拟](数据/课堂调度模拟.xlsx) | 课堂假设。耗电量固定，改变运行时段，与用电相关的估算排放随碳强度变化。 |
| 四川实际案例 | [两河口实景照](图片/四川雅砻江两河口项目.jpg) · [四川与全国数据 CSV](数据/四川与全国数据.csv) | 2025 年 12 月 19 日投运。项目利用水电站既有施工隧洞建设了 6 个算力舱，项目方公布 PUE 低于 1.2。照片和项目数据见下方来源。 |
| 讨论题 | “单次请求耗电减半，请求量变为三倍，总耗电会怎样？” | 课堂假设。总耗电为原来的 1.5 倍。说明单次效率和总用电量都要看。 |

四川和全国可用 **0.1564** 与 **0.5306 kg CO₂/kWh** 作背景对比。两者是生态环境部和国家统计局发布的 **2023 年年度电力平均二氧化碳排放因子**。若用同样的 10 kWh 演示按年均因子核算，结果分别为约 1.56 和 5.31 kg CO₂。调度示例使用独立的分时假设。 [官方公告](https://www.mee.gov.cn/xxgk2018/xxgk/xxgk01/202512/t20251231_1139517.html) · [本地原表，表 1 与表 3](原文/mee-electricity-co2-factors-2023.pdf)

## 论文、报告与案例网址

| 来源 | 用在哪一页 | 本地文件或定位 |
| --- | --- | --- |
| [IEA《Key Questions on Energy and AI》（2026）](https://www.iea.org/reports/key-questions-on-energy-and-ai/executive-summary) | 交代数据中心耗电规模和增速 | [报告 PDF](原文/iea-key-questions-energy-ai-2026.pdf) · [表 A.1，PDF 第 108 页](https://www.iea.org/files/3179f7f8-01f6-4dd6-bffa-c9f7b73f1dc9/KeyQuestionsonEnergyandAI.pdf#page=108) · [官方数据下载页](https://www.iea.org/data-and-statistics/data-product/key-questions-on-energy-and-ai) |
| [生态环境部、国家统计局 2023 年电力二氧化碳排放因子](https://www.mee.gov.cn/xxgk2018/xxgk/xxgk01/202512/t20251231_1139517.html) | 四川与全国用电碳强度背景 | [原表 PDF](原文/mee-electricity-co2-factors-2023.pdf)，全国见 PDF 第 1 页，四川见第 2 页 |
| [Luccioni、Jernite、Strubell · Power Hungry Processing（ACM FAccT 2024）](https://arxiv.org/abs/2311.16863) | 解释 AI 推理能耗，以及为什么任务和模型都值得区分 | [论文 PDF](原文/luccioni-power-hungry-processing.pdf)，优先读 §4.2.1 |
| [Radovanović 等 · Carbon-Aware Computing for Datacenters](https://arxiv.org/abs/2106.11750) | 说明 Google 如何依据电力碳强度预测调整可延后的批处理任务 | [论文 PDF](原文/radovanovic-carbon-aware-computing.pdf)，优先读摘要和图 1 |
| [Schwartz 等 · Green AI](https://arxiv.org/abs/1907.10597) | 支撑讨论课的切入点：模型评估也需要考虑效率 | [论文预印本 PDF](原文/schwartz-green-ai.pdf) |
| [Chen、Zaharia、Zou · FrugalGPT](https://arxiv.org/abs/2305.05176) | 延伸阅读，展示如何给不同请求选不同模型。可引用其模型选择思路，论文中的成本比例用于说明 API 费用 | [论文预印本 PDF](原文/chen-frugalgpt.pdf) · [期刊版 PDF](https://openreview.net/pdf/3bc37598b9fc1a12afe49c84e43e6beb9d8e2c6a.pdf) |
| [国投电力 · 两河口算电融合示范项目投运](https://www.sdicpower.com/gtdln/xwzx/gsdt/webinfo/2025/12/1767908642142248.htm) | 四川主案例。把本地清洁电力和隧洞制冷分别讲清楚 | [国家能源局转载的《人民日报》实地报道](https://www.nea.gov.cn/20260403/739c8c9e28454845a0a6a7f5118d1a5a/c.html) |
| [成都高新区 · 智算中心参与电网削峰报道](https://sc.people.com.cn/n2/2026/0806/c345167-41660365.html) | 近校补充案例。2026 年 8 月 4 日，储能与智算中心合计削峰 5,000 kW | [运营方地址](https://cicc.cdzs.cn/about/company)。5,000 kW 衡量的是功率下降 |
| [国家发展改革委 · “东数西算”答记者问](https://www.ndrc.gov.cn/xxgk/jd/jd/202202/t20220217_1315795.html) | 涉及全国布局时引用。成渝是国家算力枢纽节点之一 | 官方政策解释 |

汇报中若讲 PUE，可以解释为「机房每给 IT 设备用 1 度电，整个机房一共用了几度电」。它衡量设备之外的制冷、供电等设施用能开销。讲用电排放时还需要看电来自哪里。 [美国能源部的数据中心能效指南，§8.1](https://www.energy.gov/sites/default/files/2024-07/best-practice-guide-data-center-design.pdf#page=38)

## 中文论文

| 讨论问题 | 论文与阅读位置 |
| --- | --- |
| 有储能时，为什么还要考虑调整任务时间？ | 王歌、刘源《高比例风光电力下算力中心柔性任务的储能等效表征与协同优化》，《电力建设》2026 年第 11 期。第 3 页图 1 是风光供电、储能和算力任务的协同结构，第 7 页表 2 给出充放电效率等算例参数，第 8 页讨论延迟补偿与可调时间窗口对储能替代价值的影响。结果来自规划与运行算例。 [本地 PDF](原文/王歌等_算力柔性任务与储能协同优化.pdf) · [期刊原文](https://www.cepc.com.cn/CN/10.12204/j.issn.1000-7229.2026.11.015) |
| 哪些任务适合择时？ | 孙浩博等《算电协同背景下算力业务低碳调度研究综述》，《综合智慧能源》2026 年第 10 期。第 6 页 §3.1 介绍时间迁移，第 7 页 §3.4 与表 3 讨论算力和电力设施协同。 [本地 PDF](原文/孙浩博等_算力业务低碳调度综述.pdf) · [期刊原文](https://epjournal.csee.org.cn/zh/article/doi/10.3969/j.issn.2097-0706.2026.10.002/) |
| 一天内的碳强度怎么变？ | 芦新波等《分时分区电碳因子计算及其在产品碳足迹核算中的应用研究》，《中国工程科学》2025 年第 5 期。图 8–11 是依据江苏典型日发输电数据计算的逐小时电碳因子。 [本地 PDF](原文/芦新波等_分时分区电碳因子.pdf) · [期刊原文](https://www.engineering.org.cn/sscae/CN/1177188236516242258) |
| 此时多用一度电，会带来多少新增排放？ | 何武等《考虑边际碳排放因子的配电网日前日内优化调度策略》，《电力建设》2026 年第 5 期。第 3 页定义边际碳排放因子，第 8–9 页讨论新增负荷可能由哪些电源承担。 [本地 PDF](原文/何武等_考虑边际碳排放因子的配电网调度.pdf) · [期刊原文](https://www.cepc.com.cn/CN/10.12204/j.issn.1000-7229.2026.05.009) |

以上页码均从本地 PDF 首页计数。

## 图片署名

| 文件 | 建议放在哪 | 图注与来源 |
| --- | --- | --- |
| [数据中心机房照片](图片/数据中心机房_BalticServers.jpg) | 封面或解释数据中心时作通用配图 | “BalticServers 服务器机房。照片：BalticServers.com／Wikimedia Commons，CC BY-SA 3.0。” [原始文件页](https://commons.wikimedia.org/wiki/File:BalticServers_data_center.jpg) · [许可](https://creativecommons.org/licenses/by-sa/3.0/) |
| [两河口项目照片](图片/四川雅砻江两河口项目.jpg) | 四川案例页 | “雅砻江两河口算电融合示范项目。图由雅砻江公司提供，来源：四川在线，2026 年 5 月 2 日。”随资料保存供备课参考。公开发布时请核对转载授权。 [原始报道](https://sichuan.scol.com.cn/ggxw/202605/83248654.html) |
| [全球数据中心用电量](图片/全球数据中心用电量.png) | 环境问题页 | 本组汇报用重绘图。数据来自 IEA 2026 年报告表 A.1，图内已标注数据口径。 |
| [转码调度示意图](图片/转码调度课堂示意图.png) | 计算机解决方案页 | 课堂假设，图内已标注用电量、各时段碳强度和最晚完成时间。 |

## 模拟怎么做

这次课堂讨论用 **一张时间轴加一个可编辑的表格** 就够了。打开 [课堂调度模拟.xlsx](数据/课堂调度模拟.xlsx)，蓝色格子是输入。任务上午 10 点到达，连续运行一小时。表格先挑出能在截止前完成的时段，再比较这些时段的估算排放。

1. 默认最迟 16:00 完成。立即运行是 5 kg CO₂e，14:00 开跑是 2 kg CO₂e。
2. 把截止时间改为 14，14:00 开跑会来不及。表格会选 13:00，估算排放变为 3 kg CO₂e。
3. 想讲清局限时，把各小时碳强度改成同一个值。各可行时段排放会一样，表格会选择最早的时段。

若课程后续希望做实测，可以用插座功率计测本机电量，或者用 CodeCarbon 记录其支持的硬件能耗并估算排放。两河口项目、成都市电网与校内平台的逐时实测数据均未用于这个课堂案例。 [CodeCarbon 能耗估算说明](https://github.com/mlco2/codecarbon/blob/master/docs/explanation/power-estimation.md)
