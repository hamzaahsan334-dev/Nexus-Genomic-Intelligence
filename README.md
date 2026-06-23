# 🧬 Nexus Genomic Intelligence (NGI)
### Enterprise-Grade Multi-Agent Framework for Scientific Discovery & Genomic Analysis

<div align="center">
  <br>
  <br>
  <a href="https://arxiv.org/abs/2507.21035">
    <img src="https://img.shields.io/badge/arXiv-2507.21035-b31b1b.svg" alt="arXiv">
  </a>
  <a href="https://opensource.org/licenses/MIT">
    <img src="https://img.shields.io/badge/License-MIT-yellow.svg" alt="License: MIT">
  </a>
  <a href="https://github.com/topics/ai4science">
    <img src="https://img.shields.io/badge/AI4Science-blue.svg" alt="AI4Science">
  </a>
  <a href="https://github.com/topics/llm-agent">
    <img src="https://img.shields.io/badge/LLM%20Agent-orange.svg" alt="LLM Agent">
  </a>
</div>

---

## 🚀 Overview

**Nexus Genomic Intelligence (NGI)** is a state-of-the-art multi-agent orchestrator designed to automate complex scientific workflows in computational genomics. Built for scalability and precision, NGI leverages a specialized cohort of LLM-powered agents to perform end-to-end gene expression analysis, from raw data preprocessing to statistical discovery of novel biomarkers.

### Key Capabilities

*   **⚡ Autonomous Orchestration**: A sophisticated communication protocol enabling agents to plan, execute, and debug scientific code in a sandboxed environment.
*   **🔬 Genomic Specialization**: Optimized for transcriptomic datasets from **GEO** and **TCGA**, outperforming generalized agents on the GenoTEX benchmark with an **F1 score of 60.38%**.
*   **🛠️ Production-Ready Architecture**: Modular design featuring a robust execution engine, typed messaging, and automated "Action Unit" generation for fine-grained controllability.
*   **🧠 Heterogeneous LLM Support**: Seamlessly integrate SOTA models (OpenAI, Anthropic, Google, DeepSeek) for different roles within the pipeline.

---

## 🏛️ System Architecture

Our framework follows a **Modular Agentic Workflow** (MAW) design, ensuring a balance between autonomous flexibility and scientific rigour.

| Agent Role | Responsibility |
| :--- | :--- |
| **Principal Investigator (PI)** | High-level goal setting and global strategy. |
| **Data Engineer** | Specialized in GEO/TCGA data retrieval and preprocessing. |
| **Statistician** | Mathematical modeling and regression analysis. |
| **Code Reviewer** | Quality assurance and error detection in generated scripts. |
| **Domain Expert** | Biological validation and literature-corroborated insight generation. |

---

## 🛠️ Installation & Setup

### 1. Requirements
* Python 3.10+
* Conda (recommended)
* API Access (OpenAI, Claude, or Google)

### 2. Environment Setup
```bash
# Clone the repository
git clone https://github.com/your-org/nexus-genomic-intelligence.git
cd nexus-genomic-intelligence

# Install dependencies
pip install -r requirements.txt
```

### 3. Configuration
Rename `env.example` to `.env` and populate your API keys:
```bash
cp env.example .env
```

---

## 📈 Usage

### Run Full Analysis
Execute the main orchestrator with your desired configuration:
```bash
python -m src.main --version prod_v1 --model gpt-5-pro --parallel-mode cohorts --max-workers 4
```

### Specialized Model Assignment
Optimize cost and performance by assigning specific models to different roles:
```bash
python -m src.main \
  --version hybrid_run \
  --model claude-3-5-sonnet \
  --planning-model o3-mini \
  --domain-expert-model gpt-5-pro
```

---

## 🧬 Scientific Validation

NexusGen has been validated against the **GenoTEX benchmark**, identifying biologically meaningful gene-trait associations with high confidence. Our results demonstrate that specialized agentic workflows can significantly accelerate the pace of scientific discovery in biomedicine.

---

## 📚 Citation

If you use this framework in your research, please cite:

```bibtex
@misc{liu2025genomas,
      title={GenoMAS: A Multi-Agent Framework for Scientific Discovery via Code-Driven Gene Expression Analysis}, 
      author={Haoyang Liu and Yijiang Li and Haohan Wang},
      year={2025},
      eprint={2507.21035},
}
```

---

<div align="center">
  Developed with focus on <b>Scientific Integrity</b> and <b>Production Scalability</b>.
</div>
