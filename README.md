<!-- Styled after the portfolio (shravnchandr.github.io): an LP, SC-2027, with an industry Side A and a
     research Side B. SVGs are built by github/build_profile.py (static) and github/update_analytics.py
     (daily, via GitHub Actions). Content mirrors the portfolio's html/*.html. -->

<a href="https://shravnchandr.github.io/">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./github/hero-dark.svg">
    <img src="./github/hero-light.svg" width="100%" alt="Shravan Chandra, Machine Learning Engineer, Vancouver. I build AI that actually works for the people who need it. Nearly five years at Bosch: production ML, 40 TB-scale data pipelines and multi-agent GenAI; now completing a Master of Data Science at UBC, graduating June 2027.">
  </picture>
</a>

<p>
  <a href="https://shravnchandr.github.io/"><picture><source media="(prefers-color-scheme: dark)" srcset="./github/btn-portfolio-dark.svg"><img src="./github/btn-portfolio-light.svg" height="34" alt="Play the record (portfolio)"></picture></a>
  <a href="https://shravnchandr.github.io/app"><picture><source media="(prefers-color-scheme: dark)" srcset="./github/btn-live-dark.svg"><img src="./github/btn-live-light.svg" height="34" alt="Try ASL Guide live"></picture></a>
  <a href="https://shravnchandr.github.io/Shravan_Chandra_Resume.pdf"><picture><source media="(prefers-color-scheme: dark)" srcset="./github/btn-resume-dark.svg"><img src="./github/btn-resume-light.svg" height="34" alt="Résumé (PDF)"></picture></a>
  <a href="https://linkedin.com/in/shravnchandr"><picture><source media="(prefers-color-scheme: dark)" srcset="./github/btn-linkedin-dark.svg"><img src="./github/btn-linkedin-light.svg" height="34" alt="LinkedIn"></picture></a>
  <a href="https://shravnchandr.github.io/#booking"><picture><source media="(prefers-color-scheme: dark)" srcset="./github/btn-contact-dark.svg"><img src="./github/btn-contact-light.svg" height="34" alt="Booking (contact)"></picture></a>
</p>

<br>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./github/h-tracklist-dark.svg">
  <img src="./github/h-tracklist-light.svg" width="100%" alt="Tracklist">
</picture>

<a href="https://shravnchandr.github.io/#tracks">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./github/tracklist-dark.svg">
    <img src="./github/tracklist-light.svg" width="100%" alt="Tracklist. Side A, industry: A1 Predictive maintenance, €300K+ a year and testing 4 months shorter; A2 Valfred, data requests from hours to 2 minutes; A3 40 TB telemetry pipeline, half the processing time and compute; A4 Circuit-board cost estimates, 60–90 minutes down to 5–10 with 30% less error; A5 Goldman Sachs, trade bookings 65% faster. Side B, research and accessible AI: B1 ASL Guide, 84% on signers it never saw; B2 Signer-independent recognition, 53% to 73% for new Deaf signers; B3 A Skip Is Not a No, 38% more artists people come to love; B4 IEEE ICCAR 2022, 90%+ on 15 sign phrases in real time; B5 Retinopathy classifier, 0.96 kappa; and a hidden track, ASL Guide live on your camera.">
  </picture>
</a>

<br><br>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./github/h-side-a-dark.svg">
  <img src="./github/h-side-a-light.svg" width="100%" alt="Side A · Industry">
</picture>

<sub>Internal work · no public code · described at a public-safe level</sub>

#### <img src="./github/track-a1.svg" height="22" alt="A1"> [Predictive maintenance](https://shravnchandr.github.io/a1/) · Bosch, production ML

Owned an autoencoder that learns what a normal 12-second sensor window looks like, end to end on 40+ TB of telemetry (Databricks/PySpark), run as scheduled jobs. Testing cycles got **4 months shorter**, an estimated **€300K+** a year.

<p>
<a href="https://shravnchandr.github.io/a1/"><picture><source media="(prefers-color-scheme: dark)" srcset="./github/btn-case-dark.svg"><img src="./github/btn-case-light.svg" height="34" alt="Read the full case"></picture></a>
</p>

#### <img src="./github/track-a2.svg" height="22" alt="A2"> [Valfred](https://shravnchandr.github.io/a2/) · Bosch, applied GenAI

Wrote the design doc, then orchestrated a multi-agent GPT-4o assistant that finds the relevant tables and columns with embeddings, turns questions into SQL and repairs failed queries from their own error messages. Engineers who used to wait an hour to a few days on a data request got an answer in **1–2 minutes**. Beta-tested with about 30 engineers and ready for production rollout; **~81%** of ~500 test queries answered correctly within three attempts.

<p>
<a href="https://shravnchandr.github.io/a2/"><picture><source media="(prefers-color-scheme: dark)" srcset="./github/btn-case-dark.svg"><img src="./github/btn-case-light.svg" height="34" alt="Read the full case"></picture></a>
</p>

#### <img src="./github/track-a3.svg" height="22" alt="A3"> [40 TB telemetry pipeline](https://shravnchandr.github.io/#notes-a3) · Bosch, data infrastructure

Architected the Databricks/PySpark batch pipeline that preprocesses high-frequency sensor data for anomaly detection and other projects, using query optimisations and broadcast joins: **half** the processing time and compute.

#### <img src="./github/track-a4.svg" height="22" alt="A4"> [Circuit-board cost estimates](https://shravnchandr.github.io/#notes-a4) · Bosch, Software Developer

A Python and Flask tool that estimates the price of a circuit board's components, from an Excel file to an Excel estimate: processing time from **60–90 minutes to 5–10**, with **30%** less estimate error against quoted prices.

#### <img src="./github/track-a5.svg" height="22" alt="A5"> [Goldman Sachs](https://shravnchandr.github.io/#notes-a5) · Junior Analyst (Intern), 2021

Automated the step where people copied trade details from one form to another and checked them, making trade bookings **65% faster** than the manual process.

<br>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./github/h-side-b-dark.svg">
  <img src="./github/h-side-b-light.svg" width="100%" alt="Side B · Research and accessible AI">
</picture>

*Research on the people models miss: Deaf signers they've never seen, and artists too small to be heard.*

#### <img src="./github/track-b1.svg" height="22" alt="B1"> [ASL Guide](https://github.com/shravnchandr/ASL-App) · personal project, live on Cloud Run

I built the whole platform end to end: recognition, translation and practice.

- **84%** fingerspelling accuracy on people the model never saw, across 36 classes (**91%** leaving out handshapes a single frame can't tell apart). Recognition runs in the browser, so camera frames never leave the device.
- English → ASL in **one Gemini 3.1 Flash-Lite call** applying 11 ASL grammar rules, with 3.5 Flash-Lite as fallback. A 31-phrase evaluation picked the model from seven candidates and showed one call matched the earlier two-step pipeline (**31/31**) at **2–3× the speed** (2.4 s vs 7.0 s).
- A beta Signs mode recognizes 250 signs on the device; a 100-sign course over 10 levels uses SM-2 spaced repetition.
- 462 automated tests; every push to `main` deploys to Cloud Run once they pass, with keyless auth (Workload Identity Federation).

<p>
<a href="https://shravnchandr.github.io/app"><picture><source media="(prefers-color-scheme: dark)" srcset="./github/btn-live-dark.svg"><img src="./github/btn-live-light.svg" height="34" alt="Try ASL Guide live"></picture></a>
<a href="https://github.com/shravnchandr/ASL-App"><picture><source media="(prefers-color-scheme: dark)" srcset="./github/btn-source-dark.svg"><img src="./github/btn-source-light.svg" height="34" alt="Source on GitHub"></picture></a>
<a href="https://shravnchandr.github.io/b1/"><picture><source media="(prefers-color-scheme: dark)" srcset="./github/btn-case-dark.svg"><img src="./github/btn-case-light.svg" height="34" alt="Read the full case"></picture></a>
</p>

#### <img src="./github/track-b2.svg" height="22" alt="B2"> [Signer-independent recognition](https://github.com/shravnchandr/Sign-Language-Translation) · 2024–present

From 250 isolated signs toward continuous signing, tested on people and cameras the model has never seen.

- **Found why sign models fail on new people:** 97% on signers it trained on, 68% on new ones (7 folds grouped by signer). A bigger model didn't close the gap; more varied signers did, taking accuracy for 11 Deaf signers it never saw from **53% to 73%**.
- **84.0%** on new signers from a second public dataset (WLASL). **85%** right when confident, which it is for 72% of signs; below that it says "Not sure".
- **Checked the data before trusting the numbers:** an audit found hand-tracking errors in 22% of clips; every dataset was rebuilt under one validated data contract, and candidates were judged against criteria set before the results.
- Runs on the user's device through ONNX Runtime Web, in beta in ASL Guide.

<p>
<a href="https://github.com/shravnchandr/Sign-Language-Translation"><picture><source media="(prefers-color-scheme: dark)" srcset="./github/btn-source-dark.svg"><img src="./github/btn-source-light.svg" height="34" alt="Source on GitHub"></picture></a>
<a href="https://github.com/shravnchandr/Sign-Language-Translation/tree/main/docs/experiments"><picture><source media="(prefers-color-scheme: dark)" srcset="./github/btn-log-dark.svg"><img src="./github/btn-log-light.svg" height="34" alt="Experiment log"></picture></a>
<a href="https://shravnchandr.github.io/b2/"><picture><source media="(prefers-color-scheme: dark)" srcset="./github/btn-case-dark.svg"><img src="./github/btn-case-light.svg" height="34" alt="Read the full case"></picture></a>
</p>

#### <img src="./github/track-b3.svg" height="22" alt="B3"> [A Skip Is Not a No](https://github.com/shravnchandr/music_discovery) · research, music discovery

Should a music app show you an artist again after you skip them? Tested on ten months of public listening logs from Yandex Music (Yambda).

- **Penalising skips didn't help;** it made recommendations slightly worse. Next to a similar song never heard, a skipped song was **3×** as likely to be chosen and finished later, so artists people sampled but never finished turned out to be some of the best places to look.
- An XGBoost ranking model that knows *how* people skipped found **38% more loved discoveries** than a simple mix of two baselines, and **2.5×** as many by smaller artists, in one pre-registered test on 140,891 listeners kept aside from the start (58% more for smaller artists without their stated boost).
- Every experiment is logged, including the ones that failed, with what the results don't show.

<p>
<a href="https://github.com/shravnchandr/music_discovery"><picture><source media="(prefers-color-scheme: dark)" srcset="./github/btn-source-dark.svg"><img src="./github/btn-source-light.svg" height="34" alt="Source on GitHub"></picture></a>
<a href="https://github.com/shravnchandr/music_discovery/blob/main/EXPERIMENTS.md"><picture><source media="(prefers-color-scheme: dark)" srcset="./github/btn-log-dark.svg"><img src="./github/btn-log-light.svg" height="34" alt="Experiment log"></picture></a>
<a href="https://shravnchandr.github.io/b3/"><picture><source media="(prefers-color-scheme: dark)" srcset="./github/btn-case-dark.svg"><img src="./github/btn-case-light.svg" height="34" alt="Read the full case"></picture></a>
</p>

#### <img src="./github/track-b4.svg" height="22" alt="B4"> Dynamic Sign Language Translator · IEEE ICCAR 2022

Real-time recognition of 15 sign phrases from MediaPipe hand landmarks with XGBoost, **90%+** accuracy.

<p>
<a href="https://doi.org/10.1109/ICCAR55106.2022.9782661"><picture><source media="(prefers-color-scheme: dark)" srcset="./github/btn-paper-dark.svg"><img src="./github/btn-paper-light.svg" height="34" alt="IEEE paper"></picture></a>
</p>

#### <img src="./github/track-b5.svg" height="22" alt="B5"> [Diabetic Retinopathy Classifier](https://github.com/shravnchandr/Diabetic-Retinopathy)

ResNet50 transfer learning on fundus images (EyePACS → APTOS): **0.96** quadratic weighted kappa and **92.95%** accuracy over 5 severity grades, with Grad-CAM, Grad-CAM++ and Score-CAM maps so each prediction can be checked against the regions that drove it.

<br>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./github/h-hidden-dark.svg">
  <img src="./github/h-hidden-light.svg" width="100%" alt="Side B · 06 · Hidden track: Try ASL Guide live">
</picture>

The same fingerspelling model as ASL Guide (A–Z and 0–9, 84% on people it never saw) runs on your camera, in the portfolio page: hand landmarks → 63 values → a small network. Nothing is uploaded. With sound on, the letters A–G play their notes and are written on a staff as you spell.

<p>
<a href="https://shravnchandr.github.io/#bonus"><picture><source media="(prefers-color-scheme: dark)" srcset="./github/btn-demo-dark.svg"><img src="./github/btn-demo-light.svg" height="34" alt="Open the hidden track"></picture></a>
</p>

<br>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./github/h-discography-dark.svg">
  <img src="./github/h-discography-light.svg" width="100%" alt="Discography · experience, newest first">
</picture>

<a href="https://shravnchandr.github.io/#discography">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./github/discography-dark.svg">
    <img src="./github/discography-light.svg" width="100%" alt="Discography, newest first: Master of Data Science, UBC, 2026–27 (now); Senior Machine Learning Engineer, Bosch, 2025–26; Machine Learning Engineer, Bosch, 2023–24; Software Developer, Bosch, 2021–23; Junior Analyst (Intern), Goldman Sachs, 2021; BTech, Electrical and Electronics, PES University, 2017–21.">
  </picture>
</a>

<details>
<summary><b>Liner notes for each role</b></summary>
<br>

- **Senior ML Engineer, Bosch** (Jan 2025 – Jun 2026). Shortened component testing cycles by **4 months** (an estimated **€300K+** a year) with production anomaly detection; let engineers answer their own data questions in **1–2 minutes** with Valfred, instead of requests to data engineers that took an hour to a few days; **halved** processing time and Databricks compute on a 40+ TB PySpark pipeline. Technical point of contact for 5+ initiatives across India, Germany and China; mentored 3 interns into full-time roles.
- **ML Engineer, Bosch** (Aug 2023 – Dec 2024). Predicted system errors **30 seconds ahead at 0.92 recall** on recorded vehicle diagnostic (AUTOSAR) data, with an Elastic Net model benchmarked against XGBoost. Flagged sensor anomalies across 100+ ECUs at **98% precision and 99.8% recall** with online distribution-shift detection, later used to trace a production model's decline to data drift and trigger retraining. Led the TensorFlow 1.x → PyTorch migration across a multi-GPU Azure environment: training **30–70% faster** depending on the model.
- **Software Developer, Bosch** (Aug 2021 – Aug 2023). Cut manual data-analysis time by **45%** for 25+ engineers; cut circuit-board cost-estimate error by 30% against quoted prices, and processing time from 60–90 minutes to 5–10.
- **Junior Analyst (Intern), Goldman Sachs** (Jan – Jul 2021). Made trade bookings **65% faster** than the manual process by automating booking verification.
- **BTech, Electrical & Electronics, PES University** (2017–2021); capstone published at IEEE ICCAR 2022.

</details>

<br>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./github/h-personnel-dark.svg">
  <img src="./github/h-personnel-light.svg" width="100%" alt="Personnel · skills, the credits">
</picture>

<a href="https://shravnchandr.github.io/#personnel">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./github/personnel-dark.svg">
    <img src="./github/personnel-light.svg" width="100%" alt="Personnel: bold tools play on at least one track. Machine learning: PyTorch (B1, B2, B3, B5), TensorFlow, Scikit-learn, XGBoost (B3, B4), Transformers, OpenCV (B4, B5), MediaPipe (B1, B2, B4), TensorFlow.js (B1), ONNX (B2), NLTK. Generative AI: Gemini API (B1), GPT-4o (A2), LangGraph, LangChain, RAG (A2), prompt engineering, AI agents (A2), LLM evaluation (A2, B1), Chroma. Data and MLOps: PySpark (A1, A3), Databricks (A1, A2, A3), Azure ML, MLflow (A2), Unity Catalog (A2), Polars (B3). Infrastructure: Docker, Cloud Run, FastAPI, PostgreSQL, Redis (all B1), Flask (A4), Kubernetes, Git. Languages: Python (every track but A5), JavaScript, TypeScript, SQL (A2), R.">
  </picture>
</a>

<br><br>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./github/h-now-dark.svg">
  <img src="./github/h-now-light.svg" width="100%" alt="Now playing">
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
  <source media="(prefers-color-scheme: dark)" srcset="./github/h-booking-dark.svg">
  <img src="./github/h-booking-light.svg" width="100%" alt="Back cover · Let's make the next record">
</picture>

**ML Engineer and Data Scientist roles:** production ML, applied GenAI, and AI that works for the people who need it. Based in Vancouver; open to relocation, or remote. Accessibility-tech collaborations always welcome.

Accessibility is personal for me: a deaf childhood friend was routinely left out of conversations, which is what got me building sign-language systems. Projects like [Project Euphonia](https://sites.research.google/euphonia/about/) and [Project Relate](https://sites.research.google/relate/) are the kind of work I want to spend my career on. Away from a terminal, I'm playing guitar or hunting for good 80s music.

<p>
<a href="https://shravnchandr.github.io/#booking"><picture><source media="(prefers-color-scheme: dark)" srcset="./github/btn-contact-dark.svg"><img src="./github/btn-contact-light.svg" height="34" alt="Booking (contact)"></picture></a>
<a href="https://linkedin.com/in/shravnchandr"><picture><source media="(prefers-color-scheme: dark)" srcset="./github/btn-linkedin-dark.svg"><img src="./github/btn-linkedin-light.svg" height="34" alt="LinkedIn"></picture></a>
<a href="https://shravnchandr.github.io/Shravan_Chandra_Resume.pdf"><picture><source media="(prefers-color-scheme: dark)" srcset="./github/btn-resume-dark.svg"><img src="./github/btn-resume-light.svg" height="34" alt="Résumé (PDF)"></picture></a>
</p>

<sub>SC-2027 · Stereo · the profile edition of the record at <a href="https://shravnchandr.github.io/">shravnchandr.github.io</a></sub>
