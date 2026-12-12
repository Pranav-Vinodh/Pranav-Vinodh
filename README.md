<div align="center">

# Hi there, I'm Pranav Vinodh 👋
### AI/ML Researcher & Systems Engineer

<p align="center">
  <img src="https://readme-typing-svg.herokuapp.com?font=Share+Tech+Mono&pause=1000&color=38BDF8&center=true&vcenter=true&width=640&lines=Carnegie+Mellon+University+Researcher+(Xu+Lab);Multimodal+VLMs%2C+GRPO+Post-Training+%26+Triton+Kernels;Few-Shot+3D+Domain+Adaptation+%26+Efficient+RAG;ACCV+%26+AAAI+Workshop+Author+%7C+PyTorch+%26+HuggingFace" alt="Typing SVG" />
</p>

[![Profile Views](https://komarev.com/ghpvc/?username=Pranav-Vinodh&label=Profile%20Views&color=38BDF8&style=flat-square)](https://github.com/Pranav-Vinodh)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-0A66C2?style=flat-square&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/pranav-vinodh/)
[![Portfolio](https://img.shields.io/badge/Portfolio-000000?style=flat-square&logo=nextdotjs&logoColor=white)](https://pranavvinodh.vercel.app/)
[![GitHub](https://img.shields.io/badge/GitHub-181717?style=flat-square&logo=github&logoColor=white)](https://github.com/Pranav-Vinodh)
[![Email](https://img.shields.io/badge/Email-D14836?style=flat-square&logo=gmail&logoColor=white)](mailto:prnv2005@gmail.com)

</div>

---

### 👨‍💻 About Me

I am a B.Tech Information Technology student at **NITK Surathkal** (CGPA: **8.6 / 10.0**, graduating May 2027) focusing on **Multimodal Vision-Language Models**, **LLM/VLM Post-Training (GRPO/DPO)**, **Custom GPU/Triton Kernels**, **Domain Adaptation**, and **Efficient RAG Systems**.

- 🔬 **Researcher @ Xu Lab, Carnegie Mellon University (CMU)** — Differentiable sim-to-real 3D domain adaptation for few-shot Cryo-ET subtomogram classification.
- 🧪 **Research Intern @ VIDA Lab, NTU Singapore** — Large-scale infographic dataset curation & agentic LLM instruction synthesis pipelines.
- 🤖 **CV & AI Research Intern @ HALE Lab, NITK** — GRPO verifiable-reward post-training on Gemma VLMs (E4B–31B) & custom on-chip Triton fused cross-entropy kernels.
- 🏢 **ML Developer @ IRIS, NITK** — Production transformer & LLM microservices serving 7,000+ active campus users.

---

### 📄 Publications & Preprints

1. **Bridging the Synthetic-to-Real Gap with Hierarchical Adaptation for Few-Shot Cryo-ET Subtomogram Classification**  
   Siddhant Bharadwaj, Ashish Vashist, Rashi Singh, **Pranav Vinodh**, Nishanth Artham, Runmin Jiang, Xingjian Li, Min Xu.  
   *Accepted at ACCV 2026 Workshop on Trustworthy Foundation Models in Medical Imaging (TrustFMI)* — [[arXiv:2609.14097](https://arxiv.org/abs/2609.14097)] · [[PDF](https://arxiv.org/pdf/2609.14097)]

2. **Answer Correction with Verifiable Rewards: A Gemma-Family Study of Multi-View Driving QA**  
   T N Rickesh, **Pranav Vinodh**, Sowmya Kamath S.  
   *Accepted at AAAI 2027 Workshop on Geometric and Spatial Reasoning in Vision-Language Models (GSR-VLM)* — [[arXiv:2611.00828](https://arxiv.org/abs/2611.00828)] · [[PDF](https://arxiv.org/pdf/2611.00828)]

3. **Fewer Tokens, More Answers: Verifiable-Reward Tuning of an Ornith-Style VLM for Multi-View Driving QA**  
   T N Rickesh, **Pranav Vinodh**, Sowmya Kamath S.  
   *In review at AAAI 2027 Workshops* — [[arXiv:2611.00833](https://arxiv.org/abs/2611.00833)] · [[PDF](https://arxiv.org/pdf/2611.00833)]

---

### 💼 Research & Engineering Experience

- **Carnegie Mellon University (Xu Lab)** | *Researcher* `(May 2026 – Present)` · *Research Assistant* `(Oct 2024 – Feb 2025)`
  - Engineered a differentiable sim-to-real domain adaptation framework coupling 3D Spatial Transformer Networks (STN) and Difference-of-Gaussians filtering with Swin3D feature moment alignment (CORAL & MMD).
  - Eliminated test-set leakage via a strict 3-way parent-tomogram stratified split across 10 seeds; achieved **67.45%** (Noble 5-shot) and **59.24%** (Qiang 5-shot, **+7.16%** over target-only baseline), and **+13.67%** in 3-shot (`54.75%` vs `41.08%`).
  - Automated high-throughput Cryo-EM/ET volume reconstruction pipelines using EMAN2, CryoSPARC, and Warp.

- **Nanyang Technological University (VIDA Lab)** | *Research Intern* `(Jul 2025 – Present)`
  - Built and released an aligned image–instruction infographic dataset on [Kaggle](https://www.kaggle.com/datasets/pranavvinodh/infographics-dataset) (cited in *InfoAffect*, 2025) alongside an agentic hierarchical instruction synthesis pipeline.
  - Surveyed 50 papers (IEEE VIS, IEEE TVCG, ACM CHI) and designed a compute-efficient Stable Diffusion fine-tuning strategy under memory and annotation constraints.

- **NITK Surathkal (HALE Lab)** | *Computer Vision & AI Research Intern* `(May 2026 – Jul 2026)`
  - Investigated 360° spatial perception across 8 synchronized camera feeds on WaymoQA (5,519 questions); resolved backward GPU OOM on a 20 GB RTX 3080 via dynamic view subsampling and a **custom on-chip Triton fused cross-entropy kernel**.
  - Audited GRPO verifiable-reward post-training on Gemma models (E4B–31B) and reasoning VLMs (Ornith), isolating answer compression (>50% token reduction) and option-selection shifts vs. true 3D spatial grounding.

- **Mohamed bin Zayed University of AI (MBZUAI)** | *Summer Research Intern* `(May 2025 – Jul 2025)`
  - Designed a semi-supervised deep clustering framework for 3D cryo-electron tomograms in PyTorch coupling a YOPO feature extractor with vectorized GMMs and pairwise constraints.

- **IRIS, NITK** | *Machine Learning Developer* `(Sep 2024 – Present)`
  - Deployed production ML microservices on IRIS ERP serving **7,000+ active campus users** (sentiment/profanity filtering transformer cutting manual moderation queues by >80%, plus LLaMA-7B skill extraction across 10+ years of placement data).

---

### 🚀 Featured Projects

- **[EdgeVLM-Studio](https://github.com/Pranav-Vinodh/EdgeVLM-Studio)** — Modular fine-tuning & quantized edge inference engine for VLMs (SmolVLM-2B, PaliGemma-2) cutting peak backward VRAM by **62.6%** (`15.8 GB → 5.9 GB`) via decoupled Vision-LoRA & 4-bit DoRA (NF4), and accelerating multi-turn TTFT by **7.0×** via spatial cross-attention token pruning & Paged KV-cache reuse.
- **[E-LongRAG](https://github.com/Pranav-Vinodh/Efficient-LongRAG-E-LongRAG)** — Hybrid RAG pipeline (FAISS + Okapi BM25 + RRF + HyDE + MiniLM cross-encoder) slashing prompt payload by **94.9%** (`5,134 → 261` tokens) and pre-fill latency by **19.7×** with 100% recall across 10k-token contexts.
- **[OptiQuant-GPU](https://github.com/Pranav-Vinodh/OptiQuant-GPU)** — Regime-adaptive quantitative portfolio engine (3-state Gaussian HMM + HRP + OSQP) accelerating 1M-path Monte Carlo simulations from 4.2s CPU to **14 ms** (**>300× speedup**) via vectorized PyTorch CUDA kernels.
- **[Hierarchical Cryo-ET Domain Adaptation](https://github.com/Pranav-Vinodh/cryot-et-nshot)** — Few-shot 3D subtomogram classification using Swin3D, 3D STN, MMD, and CORAL losses.
- **[Imagined Risk](https://github.com/Pranav-Vinodh/imagined-risk)** — Geometric world models and multi-view vision-language RL for autonomous driving perception.
- **[Full-Stack AI Developer Platform](https://github.com/Pranav-Vinodh/Professional-Portfolio)** — Next.js 16 + React 19 portfolio with interactive CLI shell.

---

### 🛠️ Technical Stack

- **Languages:** Python, C++, C, Java, JavaScript, TypeScript, SQL
- **ML & Systems:** PyTorch, HuggingFace Transformers, PEFT (LoRA/DoRA), bitsandbytes, Triton, PyTorch CUDA, FAISS, TensorFlow, OpenCV, YOLOv5
- **Infra & Web:** Git, Docker, Linux/Bash, FastAPI, MLflow, Next.js 16, React, LaTeX, Multiprocessing
- **Research Domains:** Multimodal VLMs, LLM/VLM Post-Training & Alignment (GRPO, DPO), 3D Representation Learning, Sim-to-Real Domain Adaptation, Efficient RAG

---

### 📊 GitHub Stats & Contribution Analytics

<p align="center">
  <img src="https://github-readme-stats.vercel.app/api?username=Pranav-Vinodh&show_icons=true&include_all_commits=true&count_private=true&hide_border=true&theme=tokyonight" alt="GitHub Stats" width="48%" />
  <img src="https://github-readme-stats.vercel.app/api/top-langs/?username=Pranav-Vinodh&layout=compact&langs_count=8&hide_border=true&theme=tokyonight" alt="Top Languages" width="48%" />
</p>

<p align="center">
  <img src="https://github-readme-streak-stats.herokuapp.com/?user=Pranav-Vinodh&theme=tokyonight&hide_border=true" alt="Streak Stats" width="48%" />
  <img src="https://github-readme-activity-graph.vercel.app/graph?username=Pranav-Vinodh&hide_border=true&theme=react-dark" alt="Activity Graph" width="48%" />
</p>

---

<p align="center">
  <sub>Connect with me via <a href="https://www.linkedin.com/in/pranav-vinodh/">LinkedIn</a> or explore my <a href="https://pranavvinodh.vercel.app/">Live Portfolio Website</a>.</sub>
</p>
