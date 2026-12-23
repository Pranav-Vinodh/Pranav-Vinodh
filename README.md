# Pranav Vinodh

[![LinkedIn](https://img.shields.io/badge/LinkedIn-pranav--vinodh-0A66C2?style=flat-square&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/pranav-vinodh/)
[![Portfolio](https://img.shields.io/badge/Portfolio-pranavvinodh.vercel.app-181717?style=flat-square&logo=vercel&logoColor=white)](https://pranavvinodh.vercel.app/)
[![Kaggle](https://img.shields.io/badge/Kaggle-infographics--dataset-20BEFF?style=flat-square&logo=kaggle&logoColor=white)](https://www.kaggle.com/datasets/pranavvinodh/infographics-dataset)
[![Email](https://img.shields.io/badge/Email-prnv2005%40gmail.com-D14836?style=flat-square&logo=gmail&logoColor=white)](mailto:prnv2005@gmail.com)

**AI/ML researcher and open-source contributor** working on multimodal VLMs, verifiable-reward post-training (GRPO), 3D domain adaptation, and reliable Python CV/ML libraries. B.Tech IT @ **NITK Surathkal** (8.6/10, May 2027) · Researcher @ **CMU Xu Lab** & **NTU VIDA Lab** · Accepted at **ACCV 2026** and **AAAI 2027** workshops.

### Open Source

**15 merged PRs** across production CV/ML libraries (25 total authored, 0 rejected):

- **[roboflow/supervision](https://github.com/roboflow/supervision)** — **13 merged**, 3 open · credited in **`v0.34.1`** and **`v0.34.2`** releases:
  - *VLM parsing & scaling:* hardened `from_moondream` ([#3367](https://github.com/roboflow/supervision/pull/3367)), `from_kosmos_2` ([#3376](https://github.com/roboflow/supervision/pull/3376)), `from_deepseek_vl_2` ([#3377](https://github.com/roboflow/supervision/pull/3377)), `from_florence_2` / Gemini 3.6–3.7 ([#3389](https://github.com/roboflow/supervision/pull/3389)), and `from_paligemma` ([#3410](https://github.com/roboflow/supervision/pull/3410)) against malformed, non-finite, and overflowing outputs.
  - *Dataset, image & geometry correctness:* CreateML & LabelMe coordinate/mask fixes ([#3411](https://github.com/roboflow/supervision/pull/3411), [#3418](https://github.com/roboflow/supervision/pull/3418)), `crop_image` / `scale_boxes` / `scale_image` ([#3412](https://github.com/roboflow/supervision/pull/3412), [#3416](https://github.com/roboflow/supervision/pull/3416), [#3417](https://github.com/roboflow/supervision/pull/3417)), `Color` / `pad_boxes` / `tint_image` ([#3432](https://github.com/roboflow/supervision/pull/3432), [#3433](https://github.com/roboflow/supervision/pull/3433), [#3434](https://github.com/roboflow/supervision/pull/3434)).
  - *Open:* `MaskedArray` mask fusion ([#3442](https://github.com/roboflow/supervision/pull/3442)), `MeanAverageRecall` COCO `pycocotools` parity ([#3443](https://github.com/roboflow/supervision/pull/3443)), COCO empty-segmentation area fix ([#3444](https://github.com/roboflow/supervision/pull/3444)).
- **[sktime/sktime](https://github.com/sktime/sktime)** — **2 merged** ([#12419](https://github.com/sktime/sktime/pull/12419), [#12471](https://github.com/sktime/sktime/pull/12471)), 2 open ([#12418](https://github.com/sktime/sktime/pull/12418), [#12472](https://github.com/sktime/sktime/pull/12472)).
- **Active PRs:** [fairlearn/fairlearn#1867](https://github.com/fairlearn/fairlearn/pull/1867) (`nanquantile` bootstrap CIs) · [optuna/optuna#7036](https://github.com/optuna/optuna/pull/7036) (duplicate metric names) · [sktime/pytorch-forecasting#2604](https://github.com/sktime/pytorch-forecasting/pull/2604), [#2605](https://github.com/sktime/pytorch-forecasting/pull/2605) · [vllm-project/vllm#73846](https://github.com/vllm-project/vllm/pull/73846) (unpinned H2D copy).

### Publications

1. **Bridging the Synthetic-to-Real Gap with Hierarchical Adaptation for Few-Shot Cryo-ET Subtomogram Classification** — *ACCV 2026 Workshop (TrustFMI, Poster)* · [arXiv:2609.14097](https://arxiv.org/abs/2609.14097)
2. **Answer Correction with Verifiable Rewards: A Gemma-Family Study of Multi-View Driving QA** — *AAAI 2027 Workshop (GSR-VLM, Poster)* · [arXiv:2611.00828](https://arxiv.org/abs/2611.00828)
3. **Fewer Tokens, More Answers: Verifiable-Reward Tuning of an Ornith-Style VLM for Multi-View Driving QA** — *In review, AAAI 2027 Workshops* · [arXiv:2611.00833](https://arxiv.org/abs/2611.00833)

### Research & Engineering

- **Carnegie Mellon University (Xu Lab)** · *Researcher* (May 2026–Present) & *RA* (Oct 2024–Feb 2025) — Differentiable 3D STN + Swin3D sim-to-real adaptation for Cryo-ET with leak-free tomogram splits (**67.45%** Noble 5-shot, **+7.16%** Qiang 5-shot, **+13.67%** 3-shot).
- **NTU Singapore (VIDA Lab)** · *Research Intern* (Jul 2025–Present) — Curated and published an aligned [infographic generation dataset](https://www.kaggle.com/datasets/pranavvinodh/infographics-dataset) (cited in *InfoAffect*, 2025) and agentic hierarchical instruction synthesis pipeline.
- **NITK Surathkal (HALE Lab)** · *CV & AI Research Intern* (May–Jul 2026) — Multi-view WaymoQA GRPO post-training on Gemma (E4B–31B) & Ornith with a custom on-chip **Triton fused cross-entropy kernel** (>50% token reduction).
- **MBZUAI** · *Summer Research Intern* (May–Jul 2025) — Semi-supervised 3D Cryo-ET deep clustering (YOPO + constrained vectorized GMM).
- **IRIS, NITK** · *ML Developer* (Sep 2024–Present) — Production moderation transformer (>80% less manual review) and LLaMA-7B skill-extraction microservices serving **7,000+ campus users**.

### Selected Projects

- **[EdgeVLM-Studio](https://github.com/Pranav-Vinodh/EdgeVLM-Studio)** — Modular VLM fine-tuning & edge inference (Vision-LoRA, 4-bit DoRA, token pruning, Paged KV-cache): **−62.6%** peak VRAM (`15.8 → 5.9 GB`), **7.0×** faster TTFT.
- **[E-LongRAG](https://github.com/Pranav-Vinodh/Efficient-LongRAG-E-LongRAG)** — Hybrid FAISS + BM25 + RRF + MiniLM cross-encoder RAG: **−94.9%** prompt tokens (`5,134 → 261`), **19.7×** faster pre-fill, 100% recall on 10k-token contexts.
- **[OptiQuant-GPU](https://github.com/Pranav-Vinodh/OptiQuant-GPU)** — Gaussian HMM + HRP + OSQP portfolio engine with PyTorch CUDA kernels: **>300×** speedup (1M Monte Carlo paths in **14 ms**).

### Stack

**Languages:** Python, C++, C, Java, TypeScript, SQL · **ML/Systems:** PyTorch, Triton, CUDA, HuggingFace (Transformers, PEFT, bitsandbytes), OpenCV, FAISS, SciPy · **Infra:** Git, Docker, Linux, FastAPI, MLflow.

---

<p align="center">
  <img src="https://github-readme-stats.vercel.app/api?username=Pranav-Vinodh&show_icons=true&include_all_commits=true&hide_border=true&bg_color=00000000&title_color=58A6FF&icon_color=58A6FF&text_color=8B949E" alt="GitHub Stats" height="145" />
  <img src="https://github-readme-stats.vercel.app/api/top-langs/?username=Pranav-Vinodh&layout=compact&langs_count=6&hide_border=true&bg_color=00000000&title_color=58A6FF&text_color=8B949E" alt="Top Languages" height="145" />
</p>
