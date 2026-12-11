<!-- Styled after the portfolio (shravnchandr.github.io): NYC Subway signage. SVGs are built by
     github/build_profile.py (static) and github/update_analytics.py (daily, via GitHub Actions). -->

<a href="https://shravnchandr.github.io/">
  <img src="./github/hero.svg" width="100%" alt="Shravan Chandra, Machine Learning Engineer: Production ML, Applied GenAI, Accessible AI. Based in Vancouver; Master of Data Science at UBC, graduating June 2027.">
</a>

<p>
  <a href="https://shravnchandr.github.io/"><img src="./github/btn-portfolio.svg" height="34" alt="Portfolio"></a>
  <a href="https://asl-app-673053352013.us-central1.run.app"><img src="./github/btn-live.svg" height="34" alt="Try ASL Guide live"></a>
  <a href="https://shravnchandr.github.io/Shravan_Chandra_Resume.pdf"><img src="./github/btn-resume.svg" height="34" alt="Résumé (PDF)"></a>
  <a href="https://linkedin.com/in/shravnchandr"><img src="./github/btn-linkedin.svg" height="34" alt="LinkedIn"></a>
  <a href="https://shravnchandr.github.io/#contact"><img src="./github/btn-contact.svg" height="34" alt="Say hi"></a>
</p>

<br>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./github/h1-dark.svg">
  <img src="./github/h1-light.svg" width="100%" alt="1 · At a Glance">
</picture>

<a href="https://shravnchandr.github.io/#work">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./github/glance-dark.svg">
    <img src="./github/glance-light.svg" width="100%" alt="At a glance: predictive maintenance at Bosch shortened testing cycles by 4 months, an estimated €300K+ a year; Valfred answers data questions in 1–2 minutes instead of hours to days; ASL Guide recognizes fingerspelling at 84% accuracy on people it never saw.">
  </picture>
</a>

<br><br>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./github/h2-dark.svg">
  <img src="./github/h2-light.svg" width="100%" alt="2 · Experience">
</picture>

<a href="https://shravnchandr.github.io/#story">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./github/line-dark.svg">
    <img src="./github/line-light.svg" width="100%" alt="Career line map: Goldman Sachs intern 2021, Bosch Software Developer 2021–2023, ML Engineer 2023–2024, Senior ML Engineer 2025–2026, now Master of Data Science at UBC until June 2027. Lines: M Production ML, G Applied GenAI, D Data infrastructure, S Software and tooling.">
  </picture>
</a>

<details>
<summary><b>More about each stop</b></summary>
<br>

- **Senior ML Engineer, Bosch** (Jan 2025 – Jun 2026). Shortened component testing cycles by **4 months** (an estimated **€300K+** a year) with production anomaly detection; let engineers answer their own data questions in **1–2 minutes** with Valfred, instead of requests to data engineers that took an hour to a few days; **halved** processing time and Databricks compute on a 40+ TB PySpark pipeline. Technical point of contact for 5+ initiatives across India, Germany and China; mentored 3 interns into full-time roles.
- **ML Engineer, Bosch** (Aug 2023 – Dec 2024). Predicted system errors **30 seconds ahead at 0.92 recall** on recorded vehicle diagnostic (AUTOSAR) data, with an Elastic Net model benchmarked against XGBoost. Built online drift detection (KL divergence + hypothesis tests) across 100+ ECUs at **98% precision and 99.8% recall**, later adapted to trace a production model's decline to data drift and trigger retraining. Led the TensorFlow 1.x → PyTorch migration on multi-GPU Azure (DistributedDataParallel, tuned data loading), **roughly halving** training time across projects.
- **Software Developer, Bosch** (Aug 2021 – Aug 2023). Cut manual data-analysis time by **45%** for 25+ engineers; cut circuit-board cost-estimate error by 30% against the previous methods, and processing from 60–90 minutes to 5–10.
- **Junior Analyst (Intern), Goldman Sachs** (Jan – Jul 2021). Made trade bookings **65% faster** than the manual process by automating booking verification.
- **Earlier:** BTech, Electrical & Electronics, PES University (2017–2021); capstone published at IEEE ICCAR 2022.

</details>

<br>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./github/h3-dark.svg">
  <img src="./github/h3-light.svg" width="100%" alt="3 · Selected Work">
</picture>

#### <img src="./github/bullet-ag.svg" height="22" alt="Lines A and G"> [ASL Guide](https://github.com/shravnchandr/ASL-App) · personal project, live on Cloud Run

I built the whole platform end to end: recognition, translation and practice.

- **84%** fingerspelling accuracy on people the model never saw, across 36 classes (**91%** leaving out handshapes a single frame can't tell apart). Recognition runs in the browser, so camera frames never leave the device.
- English → ASL in **one Gemini 3.1 Flash-Lite call** applying 11 ASL grammar rules, with 3.5 Flash-Lite as fallback. A 31-phrase evaluation picked the model from seven candidates and showed one call matched the earlier two-step pipeline (**31/31**) at **2–3× the speed** (2.4 s vs 7.0 s).
- A beta Signs mode recognizes 250 signs on the device; a 100-sign course over 10 levels uses SM-2 spaced repetition.
- 462 automated tests; every push to `main` deploys to Cloud Run once they pass, with keyless auth (Workload Identity Federation).

<p>
<a href="https://asl-app-673053352013.us-central1.run.app"><img src="./github/btn-live.svg" height="34" alt="Try ASL Guide live"></a>
<a href="https://github.com/shravnchandr/ASL-App"><img src="./github/btn-source.svg" height="34" alt="Source on GitHub"></a>
</p>

#### <img src="./github/bullet-m.svg" height="22" alt="Line M"> [Predictive maintenance](https://shravnchandr.github.io/#case-maintenance) · Bosch, production ML

Owned an autoencoder that learns what a normal 12-second sensor window looks like, end to end on 40+ TB of telemetry (Databricks/PySpark), run as scheduled jobs. Testing cycles got **4 months shorter**, an estimated **€300K+** a year.

#### <img src="./github/bullet-g.svg" height="22" alt="Line G"> [Valfred](https://shravnchandr.github.io/#case-valfred) · Bosch, applied GenAI

Wrote the design doc, then orchestrated a multi-agent GPT-4o assistant that finds the relevant tables and columns with embeddings, turns questions into SQL and repairs failed queries from their own error messages. Engineers who used to wait an hour to a few days on a data request got an answer in **1–2 minutes**. Beta-tested with about 30 engineers and ready for production rollout; **~81%** of ~500 test queries answered correctly within three attempts.

<p>
<a href="https://shravnchandr.github.io/#work"><img src="./github/btn-case.svg" height="34" alt="Case studies"></a>
</p>

<br><br>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./github/h4-dark.svg">
  <img src="./github/h4-light.svg" width="100%" alt="4 · Research">
</picture>

#### <img src="./github/bullet-a.svg" height="22" alt="Line A"> [Signer-Independent Sign Recognition](https://github.com/shravnchandr/Sign-Language-Translation) · 2024–present

From 250 isolated signs toward continuous signing, tested on people and cameras the model has never seen.

- **Found why sign models fail on new people:** 97% on signers it trained on, 68% on new ones (7 folds grouped by signer). A bigger model didn't close the gap; more varied signers did, taking accuracy for 11 Deaf signers it never saw from **53% to 73%**.
- **84.0%** on new signers from a second public dataset (WLASL). **85%** right when confident, which it is for 72% of signs; below that it says "Not sure".
- **Checked the data before trusting the numbers:** an audit found hand-tracking errors in 22% of clips; every dataset was rebuilt under one validated data contract, and candidates were judged against criteria set before the results.
- Runs on the user's device through ONNX Runtime Web, in beta in ASL Guide.

<p>
<a href="https://github.com/shravnchandr/Sign-Language-Translation"><img src="./github/btn-source.svg" height="34" alt="Source on GitHub"></a>
<a href="https://github.com/shravnchandr/Sign-Language-Translation/tree/main/docs/experiments"><img src="./github/btn-log.svg" height="34" alt="Experiment log"></a>
</p>

#### <img src="./github/bullet-a.svg" height="22" alt="Line A"> Dynamic Sign Language Translator · IEEE ICCAR 2022

Real-time recognition of 15 sign phrases from MediaPipe hand landmarks with XGBoost, **90%+** accuracy.

<p>
<a href="https://doi.org/10.1109/ICCAR55106.2022.9782661"><img src="./github/btn-paper.svg" height="34" alt="IEEE paper"></a>
</p>

#### <img src="./github/bullet-r.svg" height="22" alt="Line R"> [Diabetic Retinopathy Classifier](https://github.com/shravnchandr/Diabetic-Retinopathy)

ResNet50 transfer learning on fundus images (EyePACS → APTOS): **0.96** quadratic weighted kappa and **92.95%** accuracy over 5 severity grades, with Grad-CAM, Grad-CAM++ and Score-CAM maps so each prediction can be checked against the regions that drove it.

<br>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./github/h5-dark.svg">
  <img src="./github/h5-light.svg" width="100%" alt="5 · Live Demo">
</picture>

Two demos run on the portfolio, entirely in your browser: **Try live** reads your fingerspelling from the webcam (MediaPipe Hands → 63 landmark values → a small MLP; nothing is uploaded), and the **pipeline replay** in the ASL Guide case study walks HELLO WORLD through recognition and a prototype grammar pass.

<p>
<a href="https://shravnchandr.github.io/#demo"><img src="./github/btn-demo.svg" height="34" alt="Open the live demo"></a>
</p>

<br>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./github/h6-dark.svg">
  <img src="./github/h6-light.svg" width="100%" alt="6 · Stack">
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./github/stack-dark.svg">
  <img src="./github/stack-light.svg" width="100%" alt="Stack. Machine learning: PyTorch, TensorFlow, Scikit-Learn, XGBoost, Transformers, OpenCV, MediaPipe, TensorFlow.js, ONNX, NLTK. Generative AI: Gemini API, GPT-4o, LangGraph, LangChain, RAG, prompt engineering, AI agents, LLM evaluation, Chroma. Data and MLOps: PySpark, Databricks, Azure ML, MLflow, Unity Catalog. Infrastructure: Docker, Kubernetes, Cloud Run, Git, FastAPI, PostgreSQL, Redis, Flask. Languages: Python, JavaScript, TypeScript, SQL, R.">
</picture>

<br><br>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./github/h7-dark.svg">
  <img src="./github/h7-light.svg" width="100%" alt="7 · Now">
</picture>

- Testing my 250-sign recognition model in the live ASL Guide app (Signs mode, beta), running on-device.
- Testing sign models on people they've never seen, against criteria set before the results.
- Reading *Designing Machine Learning Systems* (Chip Huyen).

<a href="https://github.com/shravnchandr?tab=repositories">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./github/activity-dark.svg">
    <img src="./github/activity-light.svg" width="100%" alt="GitHub activity over the last 12 months: contributions, original repositories, active days and top languages. Refreshed daily.">
  </picture>
</a>

<br><br>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./github/h8-dark.svg">
  <img src="./github/h8-light.svg" width="100%" alt="8 · Next Stop">
</picture>

**ML Engineer or Data Scientist roles.** Based in Vancouver, open to relocating in Canada and the US, or remote. Accessibility-tech collaborations always welcome.

Accessibility is personal for me: a deaf childhood friend was routinely left out of conversations, which is what got me building sign-language systems. Projects like [Project Euphonia](https://sites.research.google/euphonia/about/) and [Project Relate](https://sites.research.google/relate/) are the kind of work I want to spend my career on. Away from a terminal, I'm playing guitar or hunting for good 80s music.

<p>
<a href="https://shravnchandr.github.io/#contact"><img src="./github/btn-contact.svg" height="34" alt="Say hi"></a>
<a href="https://linkedin.com/in/shravnchandr"><img src="./github/btn-linkedin.svg" height="34" alt="LinkedIn"></a>
<a href="https://shravnchandr.github.io/Shravan_Chandra_Resume.pdf"><img src="./github/btn-resume.svg" height="34" alt="Résumé (PDF)"></a>
</p>

<sub>End of the line · styled after the 1970 NYCTA Graphics Standards Manual, like <a href="https://shravnchandr.github.io/">shravnchandr.github.io</a></sub>
