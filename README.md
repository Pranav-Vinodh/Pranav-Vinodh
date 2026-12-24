<div align="center">

# Hey, I'm Pranav Vinodh 👋

*Teaching vision-language models to see better, shipping faster kernels, and squashing subtle bugs in open source.*

[![Profile Views](https://komarev.com/ghpvc/?username=Pranav-Vinodh&label=Views&color=0EA5E9&style=flat-square)](https://github.com/Pranav-Vinodh)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-pranav--vinodh-0A66C2?style=flat-square&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/pranav-vinodh/)
[![Portfolio](https://img.shields.io/badge/Portfolio-Live%20Site-181717?style=flat-square&logo=vercel&logoColor=white)](https://pranavvinodh.vercel.app/)
[![Kaggle](https://img.shields.io/badge/Kaggle-Dataset-20BEFF?style=flat-square&logo=kaggle&logoColor=white)](https://www.kaggle.com/datasets/pranavvinodh/infographics-dataset)
[![Email](https://img.shields.io/badge/Say%20Hi-prnv2005%40gmail.com-EA4335?style=flat-square&logo=gmail&logoColor=white)](mailto:prnv2005@gmail.com)

</div>

---

I'm a final-year **B.Tech IT** student at **NITK Surathkal** (`8.6 / 10`, May 2027) researching **multimodal VLMs**, **verifiable-reward post-training (GRPO)**, and **3D domain adaptation** — with work at **CMU Xu Lab**, **NTU VIDA Lab**, **NITK HALE Lab**, and **MBZUAI**. Outside of papers and pull requests, I run hackathons as Chairperson of WebClub NITK and enjoy parliamentary debate.

### 🛠️ Open Source (15 Merged PRs)

- **[roboflow/supervision](https://github.com/roboflow/supervision)** — **13 merged PRs**, credited in **`v0.34.1`** and **`v0.34.2`**:
  - *VLM parsing & scaling:* hardened `from_moondream` ([#3367](https://github.com/roboflow/supervision/pull/3367)), `from_kosmos_2` ([#3376](https://github.com/roboflow/supervision/pull/3376)), `from_deepseek_vl_2` ([#3377](https://github.com/roboflow/supervision/pull/3377)), `from_florence_2` / Gemini 3.6–3.7 ([#3389](https://github.com/roboflow/supervision/pull/3389)), and `from_paligemma` ([#3410](https://github.com/roboflow/supervision/pull/3410)) against malformed, non-finite, and overflowing outputs.
  - *Datasets, images & geometry:* CreateML & LabelMe coordinate/mask validation ([#3411](https://github.com/roboflow/supervision/pull/3411), [#3418](https://github.com/roboflow/supervision/pull/3418)), `crop_image` / `scale_boxes` / `scale_image` ([#3412](https://github.com/roboflow/supervision/pull/3412), [#3416](https://github.com/roboflow/supervision/pull/3416), [#3417](https://github.com/roboflow/supervision/pull/3417)), and `Color` / `pad_boxes` / `tint_image` ([#3432](https://github.com/roboflow/supervision/pull/3432), [#3433](https://github.com/roboflow/supervision/pull/3433), [#3434](https://github.com/roboflow/supervision/pull/3434)).
- **[sktime/sktime](https://github.com/sktime/sktime)** — **2 merged PRs** ([#12419](https://github.com/sktime/sktime/pull/12419), [#12471](https://github.com/sktime/sktime/pull/12471)): standardized forecasting & split module docstring examples.

### 📄 Publications & Preprints

1. **Bridging the Synthetic-to-Real Gap with Hierarchical Adaptation for Few-Shot Cryo-ET Subtomogram Classification** — *ACCV 2026 Workshop (TrustFMI, Poster)* · [arXiv:2609.14097](https://arxiv.org/abs/2609.14097)
2. **Answer Correction with Verifiable Rewards: A Gemma-Family Study of Multi-View Driving QA** — *AAAI 2027 Workshop (GSR-VLM, Poster)* · [arXiv:2611.00828](https://arxiv.org/abs/2611.00828)
3. **Fewer Tokens, Same Answers: Verifiable-Reward Compression and Overthinking Mitigation in Multi-View Driving QA** — *AAAI 2027 Workshop (MultiRobust)* · [arXiv:2611.00833](https://arxiv.org/abs/2611.00833) · [Acceptance PDF](https://drive.google.com/file/d/1kX2bb_RMU7fdN_oqOm4RhnsD0HyLDVgL/view?usp=drivesdk)
4. **E-LongRAG: Adaptive Post-Retrieval Filtering for Efficient Long-Context Retrieval-Augmented Generation** — *Preprint (Under review, EACL 2027 SRW)* · [arXiv:2612.39410](https://arxiv.org/abs/2612.39410)

### 🔬 Experience & Projects

| | Highlight |
|---|---|
| **CMU · Xu Lab** *(2024–Present)* | Differentiable 3D STN + Swin3D sim-to-real Cryo-ET adaptation with leak-free splits (**67.45%** Noble 5-shot, **+13.67%** 3-shot). |
| **NTU · VIDA Lab** *(2025–Present)* | Curated an aligned [infographics dataset](https://www.kaggle.com/datasets/pranavvinodh/infographics-dataset) (cited in *InfoAffect*, 2025) & agentic instruction synthesis pipeline. |
| **NITK · HALE Lab** *(2026)* | Multi-view WaymoQA GRPO tuning (Gemma E4B–31B, Ornith) with a custom **Triton fused cross-entropy kernel** (>50% fewer tokens). |
| **MBZUAI** *(2025)* | Semi-supervised 3D Cryo-ET deep clustering (YOPO + constrained vectorized GMM). |
| **IRIS, NITK** *(2024–Present)* | Moderation transformer (>80% less manual review) & LLaMA-7B skill-extraction services for **7,000+ users**. |
| **[EdgeVLM-Studio](https://github.com/Pranav-Vinodh/EdgeVLM-Studio)** | Modular VLM fine-tuning & edge inference — **−62.6%** peak VRAM (`15.8 → 5.9 GB`), **7.0×** faster TTFT. |
| **[E-LongRAG](https://github.com/Pranav-Vinodh/Efficient-LongRAG-E-LongRAG)** | Hybrid FAISS + BM25 + RRF + MiniLM RAG — **−94.9%** prompt tokens (`5,134 → 261`), **19.7×** faster pre-fill. |
| **[OptiQuant-GPU](https://github.com/Pranav-Vinodh/OptiQuant-GPU)** | HMM + HRP + OSQP portfolio engine in PyTorch CUDA — **>300×** speedup (1M paths in **14 ms**). |

**Stack:** `Python` · `C++` · `PyTorch` · `Triton` · `CUDA` · `HuggingFace` · `PEFT` · `OpenCV` · `FAISS` · `SciPy` · `FastAPI` · `Docker`

---

### ✨ GitHub Activity

<p align="center">
  <img src="https://github-readme-stats.vercel.app/api?username=Pranav-Vinodh&show_icons=true&hide_border=true&theme=transparent&title_color=0EA5E9&icon_color=0EA5E9&text_color=8B949E" alt="GitHub Stats" height="150" />
  <img src="https://github-readme-stats.vercel.app/api/top-langs/?username=Pranav-Vinodh&layout=compact&langs_count=6&hide_border=true&theme=transparent&title_color=0EA5E9&text_color=8B949E" alt="Top Languages" height="150" />
</p>

<p align="center">
  <img src="https://streak-stats.demolab.com/?user=Pranav-Vinodh&hide_border=true&background=00000000&ring=0EA5E9&fire=38BDF8&currStreakLabel=0EA5E9&sideLabels=8B949E&dates=8B949E&currStreakNum=0EA5E9&sideNums=8B949E" alt="GitHub Streak" height="150" />
</p>

<p align="center">
  <img src="https://ghchart.rshah.org/0ea5e9/Pranav-Vinodh" alt="Pranav Vinodh's GitHub Contribution Chart" width="90%" />
</p>

<p align="center">
  <sub>Always happy to chat about VLMs, GPU kernels, or open source — drop an email or connect on <a href="https://www.linkedin.com/in/pranav-vinodh/">LinkedIn</a>!</sub>
</p>
