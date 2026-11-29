<div align="center">

<!-- Material 3 Expressive Hero Bento (auto-adapts to GitHub Dark & Light themes) -->
<a href="https://shravnchandr.github.io/">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./github/hero-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="./github/hero-light.svg">
    <img alt="Shravan Chandra — Machine Learning Engineer: Production ML, Applied GenAI, Accessible AI" src="./github/hero-dark.svg" width="100%">
  </picture>
</a>

<br/>

<!-- M3 Expressive Jade & Terracotta Action Pills (zero purple) -->
<p>
  <a href="https://shravnchandr.github.io/">
    <img src="https://img.shields.io/badge/Portfolio-shravnchandr.github.io-006C51?style=for-the-badge&logo=googlechrome&logoColor=A6F7D8" alt="Portfolio"/>
  </a>
  <a href="https://asl-app-673053352013.us-central1.run.app">
    <img src="https://img.shields.io/badge/Live_App-Try_ASL_Guide-A64B00?style=for-the-badge&logo=googlecloud&logoColor=FFDCC2" alt="Try ASL Guide Live"/>
  </a>
  <a href="https://shravnchandr.github.io/Shravan_Chandra_Resume.pdf">
    <img src="https://img.shields.io/badge/R%C3%A9sum%C3%A9-Download_PDF-006494?style=for-the-badge&logo=readthedocs&logoColor=CBE7FF" alt="Download Résumé PDF"/>
  </a>
  <a href="https://linkedin.com/in/shravnchandr">
    <img src="https://img.shields.io/badge/LinkedIn-Connect-1C221F?style=for-the-badge&logo=linkedin&logoColor=6CE5BA" alt="LinkedIn"/>
  </a>
  <a href="mailto:schandra.nyc@gmail.com">
    <img src="https://img.shields.io/badge/Email-Say_Hi-123128?style=for-the-badge&logo=gmail&logoColor=FFB77C" alt="Email Shravan"/>
  </a>
</p>

<!-- At a Glance: 3 Color-Blocked M3E KPI Bento Cards -->
<a href="https://shravnchandr.github.io/#work">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./github/impact-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="./github/impact-light.svg">
    <img alt="At a Glance: 4 months shorter testing cycles at Bosch, 1 to 2 minute lookups with Valfred GenAI, 84 percent unseen-signer accuracy on ASL Guide" src="./github/impact-dark.svg" width="100%">
  </picture>
</a>

</div>

---

### ✦ What I'm Building

<table>
<tr>
<td width="50%" valign="top">

#### 🤟 [ASL Guide](https://github.com/shravnchandr/ASL-App)
<sub><b>ACCESSIBLE AI · GENAI · LIVE ON CLOUD RUN</b></sub>

Full-stack ASL learning platform running on-device recognition, single-call Gemini translation, and spaced practice.

- **84%** fingerspelling accuracy on unseen signers across 36 classes (**91%** excluding look-alike handshapes), verified against PyTorch on all 200 test inputs — zero camera frames uploaded
- **Single-call Gemini 3.1 Flash-Lite** (with **3.5 Flash-Lite** fallback) applying **11** ASL grammar rules: **31/31** eval, **2–3× faster** (2.4 s vs 7.0 s), and ~120 MB less RAM after replacing LangGraph with direct `google-genai`
- **250-sign beta Signs mode** via ONNX Runtime Web (`phrases05` + `frozen phrases07`) & **100-sign SM-2 course** in `localStorage`
- **462 automated tests** (262 Vitest + 200 pytest) & keyless GitHub Actions → Cloud Run CI/CD via Workload Identity Federation

<p>
  <a href="https://asl-app-673053352013.us-central1.run.app"><img src="https://img.shields.io/badge/Try_Live_App-006C51?style=flat-square&logo=googlecloud&logoColor=FFFFFF" alt="Try Live App"/></a>
  <a href="https://github.com/shravnchandr/ASL-App"><img src="https://img.shields.io/badge/Source_Code-1C221F?style=flat-square&logo=github&logoColor=6CE5BA" alt="Source Code"/></a>
</p>

</td>
<td width="50%" valign="top">

#### 🔬 [Signer-Independent Sign Recognition](https://github.com/shravnchandr/Sign-Language-Translation)
<sub><b>RESEARCH · 2024–PRESENT · PYTORCH + ONNX</b></sub>

From 250 isolated signs toward continuous signing, evaluated strictly on signers and cameras the model has never seen.

- **Diagnosed the 29-pt signer gap**: 7-fold signer-grouped validation showed **97%** seen vs **68%** unseen-signer accuracy — proving signer variety, not model size, was the bottleneck
- **GraphConformer + 250-sign CTC** across ASL Signs, WLASL & PopSign ASL: **53.7% → 72.4%** on 51 unseen Deaf signers (`phrases01 → 05`) and **70.4% → 73.2%** on the audited 11-signer test split (`frozen 05 → 07`, *p* = 2.3e-7)
- **84.0%** on held-out WLASL signers · **85%** right when confident (72% coverage; below that it says *"Not sure"*) · **87%** research-only (unshipped under license)
- **Audited every dataset** after catching tracking errors in **22%** of clips & ghost hands in PopSign; rejected two candidates that failed pre-registered criteria

<p>
  <a href="https://github.com/shravnchandr/Sign-Language-Translation"><img src="https://img.shields.io/badge/Research_Repo-A64B00?style=flat-square&logo=github&logoColor=FFFFFF" alt="Research Repo"/></a>
  <a href="https://github.com/shravnchandr/Sign-Language-Translation/tree/main/docs/experiments"><img src="https://img.shields.io/badge/Experiment_Log-1C221F?style=flat-square&logo=bookstack&logoColor=FFB77C" alt="Experiment Log"/></a>
</p>

</td>
</tr>
</table>

---

### ✦ Experience Snapshot

I'm completing a **Master of Data Science at UBC** (June 2027) after **nearly five years at Bosch** (~3 in ML, most recently **Senior ML Engineer**) and an internship at **Goldman Sachs**.

<details>
<summary><b>▸ Expand Bosch &amp; industry engineering highlights</b></summary>
<br/>

- **Predictive maintenance (Production ML):** Owned an autoencoder anomaly-detection pipeline end to end on **40+ TB** of high-frequency sensor telemetry (Databricks / PySpark) — shortened component testing cycles by **4 months**, saving an estimated **€300K+/year**, and cut per-partition processing time by **50%+**.
- **Valfred (Applied GenAI):** Orchestrated a multi-agent natural-language SQL assistant on Databricks (MLflow + Unity Catalog) with vector schema retrieval (~4× smaller prompts) and self-healing SQL retries — cut routine lookups from 10–15 min to **1–2 min** (**~81%** accuracy within 3 attempts across ~500 test queries, ~30 beta users).
- **Distributed ML & drift monitoring:** Predicted vehicle diagnostic errors (AUTOSAR) **30 s in advance at 0.92 recall**, built online KL-divergence drift detection across **100+ ECUs** (**98% precision / 99.8% recall**), and led a **TF 1.x → PyTorch** migration cutting multi-GPU Azure training time by **48%**.
- **Leadership & earlier engineering:** Technical SPOC for 5+ cross-site initiatives (India, Germany, China), mentored 3 interns into full-time roles, cut manual analysis time by **45%** for 25+ engineers, and sped up trade-booking verification by **65%** at Goldman Sachs.

</details>

---

### ✦ Selected Research & Publications

<table>
<tr>
<td width="33%" valign="top">

**📄 [IEEE ICCAR 2022](https://doi.org/10.1109/ICCAR55106.2022.9782661)**<br/>
<sub><i>Dynamic Sign Language Translator</i></sub><br/><br/>
Real-time recognition of **15** ASL phrases via MediaPipe hand landmarks + XGBoost (**90%+ accuracy**). Peer-reviewed PES University capstone.

</td>
<td width="33%" valign="top">

**🩺 [Diabetic Retinopathy XAI](https://github.com/shravnchandr/Diabetic-Retinopathy)**<br/>
<sub><i>Interpretable Fundus Grading</i></sub><br/><br/>
**ResNet50** transfer learning (EyePACS → APTOS): **0.96 QWK** & **92.95% accuracy** across 5 grades, with **Grad-CAM, Grad-CAM++ & Score-CAM** saliency maps.

</td>
<td width="33%" valign="top">

**🔍 [Propaganda XAI](https://github.com/shravnchandr/Propaganda-XAI)**<br/>
<sub><i>Explainable Persuasion Detection</i></sub><br/><br/>
**RoBERTa** models detecting persuasion techniques using emotion signals from GoEmotions, with word-level `transformers-interpret` explanations.

</td>
</tr>
</table>

---

### ✦ What I Reach For

<div align="center">

<!-- Primary Jade: ML & Deep Learning -->
<p>
  <img src="https://img.shields.io/badge/PyTorch-07543E?style=for-the-badge&logo=pytorch&logoColor=A6F7D8" alt="PyTorch"/>
  <img src="https://img.shields.io/badge/TensorFlow.js-07543E?style=for-the-badge&logo=tensorflow&logoColor=A6F7D8" alt="TensorFlow.js"/>
  <img src="https://img.shields.io/badge/ONNX-07543E?style=for-the-badge&logo=onnx&logoColor=A6F7D8" alt="ONNX"/>
  <img src="https://img.shields.io/badge/Scikit--Learn-07543E?style=for-the-badge&logo=scikitlearn&logoColor=A6F7D8" alt="Scikit-Learn"/>
  <img src="https://img.shields.io/badge/Transformers-07543E?style=for-the-badge&logo=huggingface&logoColor=A6F7D8" alt="Transformers"/>
  <img src="https://img.shields.io/badge/MediaPipe-07543E?style=for-the-badge&logo=google&logoColor=A6F7D8" alt="MediaPipe"/>
  <img src="https://img.shields.io/badge/XGBoost-07543E?style=for-the-badge&logo=python&logoColor=A6F7D8" alt="XGBoost"/>
  <img src="https://img.shields.io/badge/OpenCV-07543E?style=for-the-badge&logo=opencv&logoColor=A6F7D8" alt="OpenCV"/>
</p>

<!-- Secondary Terracotta: GenAI & LLMs -->
<p>
  <img src="https://img.shields.io/badge/Gemini_API-6E3906?style=for-the-badge&logo=googlegemini&logoColor=FFDCC2" alt="Gemini API"/>
  <img src="https://img.shields.io/badge/LangGraph-6E3906?style=for-the-badge&logo=langchain&logoColor=FFDCC2" alt="LangGraph"/>
  <img src="https://img.shields.io/badge/LangChain-6E3906?style=for-the-badge&logo=langchain&logoColor=FFDCC2" alt="LangChain"/>
  <img src="https://img.shields.io/badge/RAG_%26_Agents-6E3906?style=for-the-badge&logo=openai&logoColor=FFDCC2" alt="RAG and Agents"/>
  <img src="https://img.shields.io/badge/Prompt_Eval-6E3906?style=for-the-badge&logo=checkmarx&logoColor=FFDCC2" alt="Prompt Eval"/>
</p>

<!-- Tertiary Ocean Sky: Data & MLOps -->
<p>
  <img src="https://img.shields.io/badge/Databricks-004C72?style=for-the-badge&logo=databricks&logoColor=CBE7FF" alt="Databricks"/>
  <img src="https://img.shields.io/badge/PySpark-004C72?style=for-the-badge&logo=apachespark&logoColor=CBE7FF" alt="PySpark"/>
  <img src="https://img.shields.io/badge/MLflow-004C72?style=for-the-badge&logo=mlflow&logoColor=CBE7FF" alt="MLflow"/>
  <img src="https://img.shields.io/badge/Azure_ML-004C72?style=for-the-badge&logo=microsoftazure&logoColor=CBE7FF" alt="Azure ML"/>
  <img src="https://img.shields.io/badge/Pandas-004C72?style=for-the-badge&logo=pandas&logoColor=CBE7FF" alt="Pandas"/>
  <img src="https://img.shields.io/badge/Power_BI-004C72?style=for-the-badge&logo=powerbi&logoColor=CBE7FF" alt="Power BI"/>
</p>

<!-- Charcoal Sage: Backend, Infra & Languages -->
<p>
  <img src="https://img.shields.io/badge/Python-252D29?style=for-the-badge&logo=python&logoColor=6CE5BA" alt="Python"/>
  <img src="https://img.shields.io/badge/TypeScript-252D29?style=for-the-badge&logo=typescript&logoColor=6CE5BA" alt="TypeScript"/>
  <img src="https://img.shields.io/badge/SQL-252D29?style=for-the-badge&logo=postgresql&logoColor=6CE5BA" alt="SQL"/>
  <img src="https://img.shields.io/badge/R-252D29?style=for-the-badge&logo=r&logoColor=6CE5BA" alt="R"/>
  <img src="https://img.shields.io/badge/FastAPI-252D29?style=for-the-badge&logo=fastapi&logoColor=FFB77C" alt="FastAPI"/>
  <img src="https://img.shields.io/badge/React-252D29?style=for-the-badge&logo=react&logoColor=FFB77C" alt="React"/>
  <img src="https://img.shields.io/badge/Docker-252D29?style=for-the-badge&logo=docker&logoColor=89CEFF" alt="Docker"/>
  <img src="https://img.shields.io/badge/Cloud_Run-252D29?style=for-the-badge&logo=googlecloud&logoColor=89CEFF" alt="Cloud Run"/>
  <img src="https://img.shields.io/badge/PostgreSQL-252D29?style=for-the-badge&logo=postgresql&logoColor=89CEFF" alt="PostgreSQL"/>
  <img src="https://img.shields.io/badge/Redis-252D29?style=for-the-badge&logo=redis&logoColor=89CEFF" alt="Redis"/>
  <img src="https://img.shields.io/badge/GitHub_Actions-252D29?style=for-the-badge&logo=githubactions&logoColor=89CEFF" alt="GitHub Actions"/>
</p>

</div>

---

### ✦ GitHub Telemetry

<div align="center">

<!-- Adaptive M3 Expressive GitHub Analytics (auto-refreshed daily by GitHub Actions) -->
<a href="https://github.com/shravnchandr?tab=repositories">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./github/analytics-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="./github/analytics-light.svg">
    <img alt="GitHub Analytics — 12-month contributions, 52-week heatmap, and top languages" src="./github/analytics-dark.svg" width="100%">
  </picture>
</a>

</div>

---

### ✦ Beyond the Models

Accessibility is personal for me — a deaf childhood friend was routinely left out of conversations, which is what got me building sign-language systems in the first place. Projects like [Project Euphonia](https://sites.research.google/euphonia/about/) and [Project Relate](https://sites.research.google/relate/) are the kind of work I want to spend my career on. When I'm away from a terminal, I'm playing guitar or hunting for good 80s music.

> **Open to ML Engineer & Data Scientist roles:** **part-time from January 2027** (up to 24 h/week via Canadian study permit) and **full-time from July 2027** (PGWP-eligible · no sponsorship required in Canada). Based in Vancouver — open to relocating across Canada & the US, or remote.

<div align="center">
  <sub>Styled in <b>Material 3 Expressive</b> (Jade &amp; Terracotta · zero purple) to match <a href="https://shravnchandr.github.io/">shravnchandr.github.io</a></sub>
</div>
