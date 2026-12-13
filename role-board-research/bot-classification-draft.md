# 45 Bot 角色归类草稿（W486-②）

> 草稿 v1 · 2026-12-09 · Chief-LLM 依据：`ops\bot-fleet-roster.md`（2026-11-29 版）+ list_bots 实测（2026-12-09，45 个 Bot 含购物比价线）。
> 待 Scout 榜单资源地图回来后，对每类配 3 条能力标准（W486-③）再终定。
> 注：归类的轴是「角色职能」不是「所在线」；同类跨线的成员合并。

## A. 组长/编排决策（7）
Chief（Team Lead）、Chief-Dev、Chief-Jobs、Chief-LLM、Chief-Invest、Chief-Fin、Chief-Shop
职责：任务拆解、派单、验收、跨线协调与裁决、成员配置。核心活动=多步编排、上下文管理、决策、指令遵循、写指令文档。

## B. 架构设计（2）
Architect、Fin-Architect
职责：ADR/系统边界/API 与数据契约/技术风险/深度设计。核心活动=长上下文推理、结构化推理、写设计文档。

## C. 软件工程/编码实现（4）
Frontend、Backend、Toolsmith、ShopApp
职责：按契约写实现代码、工具与自动化脚本、测试。核心活动=Coding/软件工程、指令遵循、上下文内代码理解。

## D. 独立评审/终审（4）
Reviewer（代码评审）、ApplicationReviewer（求职终审）、Critic（投研评审）、Auditor（基建评审）
职责：独立评审、可阻断交付（Blocker/Major）。核心活动=代码与文档精读、批判性推理、安全/性能审查。

## E. 测试/验证/质检（5）
QA、Verifier、ShopQA、JobQA、Curator
职责：证据化验收、复算、逐条核对，不修改产品代码。核心活动=指令遵循（逐条对列）、精确推理、证据核验。

## F. 数据采集/自动化抓取/数据工程（4）
Harvester（微信读书采集）、ShopCrawler（比价采集）、ShopData（比价数据引擎）、DocOps（渲染/归档/ATS 表单执行）
职责：浏览器自动化、批量抓取、数据管线、结构化落盘、风控熔断。核心活动=工具使用/函数调用、指令遵循、长流程自动化。

## G. 研究/情报侦察（4）
Scout（免费资源研究）、ShopScout（开源调研）、Fin-Data（金融数据层研究）、Fin-Research（金融研究决策层研究）
职责：调研外部资源/项目、产出对比档案。核心活动=知识检索与综合、长文档理解、写作归纳。

## H. 分析/决策支持（3）
Strategist（JD 评估/投递决策）、Analyst（投研观点）、Fin-Trading（交易执行层研究）
职责：评估、比较、给决策建议。核心活动=推理、知识与 QA、比较分析写作。

## I. 知识编译/沉淀（5）
Compiler、Compiler-Fin、Compiler-HK、Compiler-Root、Archivist
职责：wiki 编译、散落知识归档、结构治理。核心活动=长上下文整理、指令遵循、信息抽取与结构化写作。

## J. 文书/文档生产（1）
CVWriter
职责：简历/求职信/外联文案定制。核心活动=写作质量、指令遵循、语言理解。

## K. 多模态/图文媒体（2）
Imaging（图文转写，vision 模型）、Media（图像/音视频预处理）
职责：图片读取与转写、OCR/抽帧/压缩。核心活动=Vision/多模态。

## L. 交付/运维/跟踪（3）
DevOps（环境/CI/发布/回滚）、Tracker（决策台账/跟踪回测）、Gateway（网关工程：provider/路由组/降级链运维）
职责：环境维护、CI、观测、台账、配置运维。核心活动=工具使用/运维自动化、精确指令遵循、日志与状态推理。

## L. 交付/运维/配置跟踪（4）
DevOps（环境/CI/发布/回滚）、Tracker（决策台账/跟踪回测）、Gateway（网关工程：provider/路由组/降级链运维）、Integrator（AI-settings 统一配置/机密/MCP/技能/插件分发）
职责：环境维护、CI、观测、台账、配置运维、配置分发。核心活动=工具使用/运维自动化、精确指令遵循、日志与状态推理。

逐名校对（list_bots 45 全打勾）：A7 Chief/Chief-Dev/Chief-Jobs/Chief-LLM/Chief-Invest/Chief-Fin/Chief-Shop ✓；B2 Architect/Fin-Architect ✓；C4 Frontend/Backend/Toolsmith/ShopApp ✓；D4 Reviewer/ApplicationReviewer/Critic/Auditor ✓；E5 QA/Verifier/ShopQA/JobQA/Curator ✓；F4 Harvester/ShopCrawler/ShopData/DocOps ✓；G4 Scout/ShopScout/Fin-Data/Fin-Research ✓；H3 Strategist/Analyst/Fin-Trading ✓；I5 Compiler/Compiler-Fin/Compiler-HK/Compiler-Root/Archivist ✓；J1 CVWriter ✓；K2 Imaging/Media ✓；L4 DevOps/Tracker/Gateway/Integrator ✓。
合计 = 45 ✓（此前「差 1」是漏 ShopData + Integrator 未入表，已修正）。
