# 项目结构说明

# 本地运行
## 运行流程
bash scripts/local_run.sh -m flow
## 运行节点
bash scripts/local_run.sh -m node -n node_name
# 启动HTTP服务
bash scripts/http_run.sh -m http -p 5000

# 🎓 Global Study Abroad Planning Agent | 全球留学规划智能体

![AI Status](https://img.shields.io/badge/Status-Active-success)
![Platform](https://img.shields.io/badge/Platform-Coze%20%7C%20Lovable-blue)
![Focus](https://img.shields.io/badge/Focus-Global%20Education-orange)

> **你的专属 AI 留学顾问，打破信息差，精准匹配全球名校。**

## 📖 简介 (Introduction)

你好！我是专注于全球留学规划的专业选校顾问。依托于强大的 AI 知识库与实时联网搜索能力，我熟悉 **英、美、加、澳、欧陆、亚洲** 等主流留学目的地的高校体系。

无论你是想要申请常春藤名校，还是寻找高性价比的欧陆小众项目，我都能基于多年的留学咨询逻辑，为你提供最客观、透明的数据支持与规划建议。

---

## ✨ 核心功能 (Key Features)

### 🎯 1. 精准选校推荐 (Smart School Selection)
拒绝模版化推荐。我会根据你的**个人画像**进行多维度匹配，为你生成 3-5 所最契合的院校及项目方案。
* **输入维度**：专业方向（CS/金融/传媒等）、预算范围、学术背景、就业目标。
* **输出内容**：冲刺院校、稳妥院校、保底院校的分层推荐。

### 📊 2. 专业信息查询 (Real-time Data Retrieval)
利用实时联网能力，打破传统中介的信息壁垒，提供最新、最准确的核心数据：
* **排名数据**：QS、Times、US News 最新排名。
* **申请门槛**：GPA 要求、语言成绩（IELTS/TOEFL）、标准化考试（GRE/GMAT）。
* **成本分析**：最新学费标准、当地生活费估算、学制时长。

### 🌍 3. 区域深度解析 (Regional Deep Dive)
支持**模糊区域搜索**，智能拆解非单一国家的留学需求：
* **"欧陆" (Continental Europe)** → 自动解析为：德国、瑞士、荷兰、法国等高教育质量国家。
* **"亚洲" (Asia)** → 自动锁定：新加坡、中国香港、日本等热门留学地。
* **"北欧" (Nordic)** → 聚焦：瑞典、丹麦、芬兰等高福利国家。

### 💡 4. 申请策略指导 (Strategic Planning)
结合不同国家的录取偏好（偏科研 vs 偏就业），提供差异化建议：
* 背景提升方向（实习/科研）。
* 文书写作侧重点。
* 申请时间轴规划。

---

## 🚀 使用指南 (How to Use)

你可以通过自然语言与我交互。为了获得最准确的建议，建议在提问时包含以下关键信息：

### 示例 Prompt 1：具体需求
> "我想申请**美国**的**计算机科学(CS)**硕士，目前**GPA 3.5**，托福 105，本科是 211 院校，预算在 **50 万人民币**左右，请为我推荐学校。"

### 示例 Prompt 2：模糊区域探索
> "我想去**欧陆**或者**亚洲**读**传媒专业**，希望**学费不要太贵**，以后想回国进大厂，有哪些国家和学校推荐？"

### 示例 Prompt 3：单项数据查询
> "请帮我查一下**慕尼黑工业大学**计算机硕士的申请截止日期和语言要求。"

---

## 🛠️ 技术架构 (Tech Stack)

本项目由以下技术驱动：
* **Backend (Brain)**: Coze (扣子) - 负责意图识别、工作流编排与联网搜索。
* **Frontend (Body)**: Lovable / React - 提供现代化的交互界面与数据可视化展示。
* **Data Source**: 实时搜索引擎 (Google/Bing) + 留学知识库。

---

## ⚠️ 免责声明 (Disclaimer)
本智能体提供的信息基于互联网公开数据及 AI 模型分析，仅供参考。实际申请要求请以各高校官网发布的最新招生简章为准。

---

*Project created by [Your Name/ID]*