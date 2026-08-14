# 学习规划（3 个月冲刺版 · AI+金融应用 / 数据科学家方向）

> 适用：期货跨期对冲数据分析师，主用 MATLAB，目标 3 个月内转岗。
> 主攻方向：① AI+金融应用（LLM/RAG/Agent 自动化研究/报表）；② 数据科学家 / ML 工程师（通用 AI+数据分析）。
> 两条线共用一套地基（Python + SQL + ML + LLM），故先打共用地基，再各做一个旗帜项目。

## 一、方向定位与策略
你选的两条路线高度重叠：AI+金融应用是把金融研究/报表/数据处理用 LLM 自动化；数据科学家/ML 是通用建模与特征工程。它们共用 Python + SQL + ML + LLM 地基，所以 3 个月里**先打共用地基，再各做一个旗帜项目**。

**核心策略（3 个月很紧）**：以产出带学习——每个阶段都逼自己交付一个能写进简历、能演示的东西，而不是刷完课再找工作。MATLAB 必须第一时间翻译成 Python 作品，否则简历第一轮就被筛掉。

## 二、周计划表

### 第 1 个月：地基（Python + SQL + ML/LLM 入门）
- **W1 Python 数据栈**：pandas / numpy / polars 替代 MATLAB 矩阵运算；**把你一段真实行情清洗 MATLAB 脚本翻译为 Python 并传 GitHub**；Git / GitHub / venv / Jupyter 入门。
- **W2 SQL + 统计 + 可视化**：SELECT / JOIN / 窗口函数，DuckDB 零配置起步；统计复习 scipy / statsmodels；可视化 matplotlib / plotly。
- **W3 ML 基础**：scikit-learn 走通 回归 / 分类 / 交叉验证 / 特征工程；吴恩达 ML 或李宏毅 ML 速过。
- **W4 LLM 入门**：调通 OpenAI / 通义 / 智谱 API；提示工程；function calling；embedding 直觉；做「用中文问数据→返回图表」小 demo。

### 第 2 个月：AI+金融纵深 + 旗帜项目
- **W5–W6 RAG 管线**：LangChain / LlamaIndex + 向量库（Chroma / FAISS）；做「期货规则/研报问答」RAG；Agent 基础（工具调用 / ReAct）。
- **W7–W8 旗帜项目① AI 盘后报告生成器**：读持仓/行情数据 → LLM 生成带图表的盘后总结（直接自动化你现在的活，面试极具说服力）；同时启动项目② 跨期套利回测（Python，可加 ML 预测价差）。

### 第 3 个月：作品集收尾 + 求职
- **W9–W10** 收尾两个项目，写 README；用 Streamlit / Gradio 把报告生成器做成可演示 Web demo（面试加分）；补第③个项目 RAG 期货知识库问答。
- **W11 简历重写**：把 MATLAB/报表经验翻译成「Python / AI / 量化」语言；准备面试：LeetCode 简单-中等、概率统计、ML 概念、金融常识。
- **W12 投递**：猎头（量化/金融科技圈活跃）、内推、GitHub / 牛客 / 脉脉；约 mock interview。

## 三、必做作品集（3 个，按优先级）
1. **AI 盘后报告生成器（旗帜）**——覆盖 AI+金融应用，自动化你当前的盘后分析。
2. **跨期套利回测 + ML 信号**——覆盖 domain + 数据科学家，展示期货知识与 Python/ML。
3. **期货知识库 RAG 问答**——覆盖 RAG 深度，展示 LLM 工程能力。

## 四、这两个方向的面试会考什么
- **AI+金融应用岗**（券商/基金/金融科技/量化私募的 AI 应用岗）：LLM 原理（RAG / Agent / 微调边界）、Python、金融与数据常识、Prompt 与工程落地。
- **数据科学家 / ML 岗**（金融或互联网）：机器学习理论、特征工程、Python、SQL、A/B 与评估、可能算法题。
- **共用必考**：Python 编码 + SQL + 统计概率 + 项目复盘（能讲清每个项目的动机 / 数据 / 方法 / 结果）。

## 五、资源（聚焦版）
- 书/课：吴恩达 ML、李宏毅 ML/DL；《Hands-On ML with Scikit-Learn & TensorFlow》；López de Prado《Advances in Financial Machine Learning》（选读）。
- LLM：OpenAI / 通义 / 智谱 官方 cookbook；LangChain / LlamaIndex 文档；Hugging Face 课程。
- 平台：Kaggle（练 ML）、GitHub（作品集）、Hugging Face Spaces（部署 demo）。
- 证书：本期不强制；时间富余可看 Azure / Google 的 AI 基础认证。

## 六、风险与提醒
- 3 个月转 AI/DS 偏激进，最大风险是「样样都碰、样样不精」。务必以 3 个项目为锚，宁可少而精。
- 若投递反馈偏弱，可先以「量化开发 / 数据分析（Python）」岗保底，AI 项目作为加分项。
- MATLAB 经验不要删，要「翻译展示」，证明你能把旧能力迁移到新栈。
