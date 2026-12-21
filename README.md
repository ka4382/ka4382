<p align="center">
  <img src="assets/hero.gif" width="100%" alt="Karthik Aljapur · AI engineering, computer vision and agentic systems">
</p>

<p align="center">
  <a href="mailto:aljapurkarthik@gmail.com"><img src="assets/Email.svg" width="22%" alt="Email Karthik"></a>
  <a href="https://www.linkedin.com/in/karthik-aljapur/"><img src="assets/LinkedIn.svg" width="22%" alt="LinkedIn"></a>
  <a href="https://leetcode.com/u/karthikaljapur28/"><img src="assets/LeetCode.svg" width="22%" alt="LeetCode"></a>
  <a href="https://codeforces.com/profile/karthikaljapur28"><img src="assets/Codeforces.svg" width="22%" alt="Codeforces"></a>
</p>

<h3 align="center">I build AI tools for investigating incidents, monitoring machines and tracking movement.</h3>

<p align="center">B.Tech in Computer Science (AI &amp; ML) · SRM Institute of Science and Technology, Chennai<br>
Interested in AI engineering, computer vision and backend roles.</p>

<p align="center"><a href="#project-reels">Project reels</a> · <a href="#vision-lab">Vision lab</a> · <a href="#more-projects">More projects</a> · <a href="#toolkit">Toolkit</a> · <a href="#flight-log">Flight log</a></p>

## Project reels

[![TracePilot AI · From incident timeline to evaluation](assets/show0.gif)](https://github.com/ka4382/tracepilot-ai)

### TracePilot AI · What broke checkout?

I built an investigator for a simulated booking service. It compares logs, metrics and code changes with runbooks, cites its evidence and asks for human approval before testing a recovery.

**The surprise** came from testing three ways to diagnose the same 43 incidents. Retrieval-augmented generation (RAG) ranked the right diagnosis first in **93.0%** of cases. The agent reached **74.4%**.

<details>
<summary><strong>Compare all three approaches and replay a failure</strong></summary>

| Approach | Top-1 accuracy | 95th percentile latency |
| --- | ---: | ---: |
| Single model pass | 86.0% | 3.76 s |
| RAG | 93.0% | 3.66 s |
| LangGraph agent | 74.4% | 9.18 s |

The benchmark used a live model on synthetic incidents with small, prefiltered evidence sets. The agent sometimes stopped before collecting a second observation, so its evidence check blocked a diagnosis. That makes the simpler retrieval approach a strong baseline for this workload.

In the [local demo](https://github.com/ka4382/tracepilot-ai#quick-start), try `TF-001` for a booking capacity problem. Then run `TF-003` to see the investigator withhold a diagnosis.

[Agent workflow](https://github.com/ka4382/tracepilot-ai/blob/main/docs/agent-workflow.md) · [Retrieval comparison](https://github.com/ka4382/tracepilot-ai/blob/main/benchmarks/results/retrieval_comparison.md)

</details>

[Source code](https://github.com/ka4382/tracepilot-ai) · [Evaluation report](https://github.com/ka4382/tracepilot-ai/blob/main/benchmarks/results/evaluation-report.md) · [Investigation screen](https://github.com/ka4382/tracepilot-ai/blob/main/docs/screenshots/investigation.png)

---

[![EquipSense · Equipment dashboard and maintenance analytics](assets/show1.gif)](https://github.com/ka4382/equipsense)

### EquipSense · Which machines need attention?

I connected a C# desktop client and a Next.js dashboard to one FastAPI service. Operators can inspect a failure alert and approve a work order. If two people act on the same alert, a database constraint prevents duplicate orders.

<details>
<summary><strong>Why 99.07% accuracy still meant eight missed failures</strong></summary>

Only 51 of the 1,500 held-out examples in the synthetic AI4I dataset represented failures. A classifier that always predicted normal operation would already get 96.6% accuracy.

The gradient boosting model caught **43 of 51 failures**, missed eight and raised six false alarms. I selected the decision threshold on validation data using F2 to give recall more weight than precision. The model classifies current operating conditions. It does not estimate time until failure.

[Confusion matrix](https://github.com/ka4382/equipsense/blob/main/ml/reports/confusion_matrix.png) · [Precision–recall curve](https://github.com/ka4382/equipsense/blob/main/ml/reports/precision_recall.png)

</details>

[Source code](https://github.com/ka4382/equipsense) · [Windows client](https://github.com/ka4382/equipsense/blob/main/docs/screenshots/desktop.png) · [Work orders](https://github.com/ka4382/equipsense/blob/main/docs/screenshots/maintenance.png)

---

[![Ticket Desk · Browse events, book tickets and manage inventory](assets/show2.gif)](https://github.com/ka4382/incubyte-event-ticket-booking)

### Ticket Desk · Who gets the last seat?

Two people can see the same seat available. I made the FastAPI backend acquire a SQLite write lock before checking availability. It saves the booking and updates inventory in one transaction.

<details>
<summary><strong>What happens when a cancellation arrives twice?</strong></summary>

The first request cancels the booking and returns the seats. A repeat request receives HTTP `409 Conflict`. The inventory stays unchanged.

The recorded Windows run passed **24 backend tests, four frontend tests and three Chromium journeys**. It also covered a navigation bug where a late response could leave the next page blank.

[Booking logic](https://github.com/ka4382/incubyte-event-ticket-booking/blob/main/backend/bookings.py) · [Transaction handling](https://github.com/ka4382/incubyte-event-ticket-booking/blob/main/backend/storage.py)

</details>

[Source code](https://github.com/ka4382/incubyte-event-ticket-booking) · [Test report](https://github.com/ka4382/incubyte-event-ticket-booking/blob/main/docs/test-report.md) · [Mobile layout](https://github.com/ka4382/incubyte-event-ticket-booking/blob/main/docs/screenshots/events-mobile.png)

## Vision lab

### [AI-Physio Studio](https://github.com/ka4382/AI-Physio-Real-Time-Rehabilitation-Pose-Assessment-System) · When does a squat count?

<a href="https://github.com/ka4382/AI-Physio-Real-Time-Rehabilitation-Pose-Assessment-System"><img align="right" width="34%" src="https://raw.githubusercontent.com/ka4382/AI-Physio-Real-Time-Rehabilitation-Pose-Assessment-System/main/frontend/public/sample-squat.png" alt="Squat example from AI-Physio Studio"></a>

A camera can lose sight of a knee halfway through a squat. Counting the next upright frame as a completed rep would give the user credit for movement the system never saw.

I use MediaPipe in the browser and a Python movement evaluator to track exercise phases. The system separates **completing a movement** from **meeting its form criteria**.

<br clear="right">

<details>
<summary><strong>Explore the evaluator and its edge cases</strong></summary>

The catalog covers 12 repetition exercises, eight motion exercises, three holds and three guided activities. Each type needs different rules. A hold, for example, should stop accumulating time when tracking becomes inactive.

The tests replay movement on both sides, check angles in mirrored frames and verify that tracking loss cannot join two partial movements into one rep.

[Pose worker](https://github.com/ka4382/AI-Physio-Real-Time-Rehabilitation-Pose-Assessment-System/blob/main/frontend/src/vision/worker.ts) · [Voice feedback](https://github.com/ka4382/AI-Physio-Real-Time-Rehabilitation-Pose-Assessment-System/blob/main/frontend/src/feedback/speech.ts) · [Movement tests](https://github.com/ka4382/AI-Physio-Real-Time-Rehabilitation-Pose-Assessment-System/blob/main/backend/tests/test_engine.py)

</details>

[Source code](https://github.com/ka4382/AI-Physio-Real-Time-Rehabilitation-Pose-Assessment-System) · [Movement evaluator](https://github.com/ka4382/AI-Physio-Real-Time-Rehabilitation-Pose-Assessment-System/blob/main/backend/app/engine/evaluator.py)

---

[![PhotoRestore Mini · Animated denoising comparison](photorestore.svg)](https://github.com/ka4382/photorestore-mini)

### PhotoRestore Mini · Can a tiny model beat a blur filter?

I trained a **13,043-parameter PyTorch autoencoder** on CPU. Across 10,000 CIFAR-10 test images at Gaussian noise σ = 0.10, it improved mean PSNR by **3.01 dB** and reduced mean squared error by **49.4%** against Gaussian blur.

<details>
<summary><strong>See the one image where Gaussian blur won</strong></summary>

![Test image 8100 compared across the reference, noisy input, blur and autoencoder](assets/blur.png)

On image 8100 the blur scored 24.89 dB and the network scored 24.47 dB. I picked this example after evaluation to show the model’s largest loss. The [six fixed examples](https://github.com/ka4382/photorestore-mini/blob/main/artifacts/reconstruction_grid.png) were selected before scoring.

</details>

[Source code](https://github.com/ka4382/photorestore-mini) · [Training curve](https://github.com/ka4382/photorestore-mini/blob/main/artifacts/training_curve.png) · [Raw metrics](https://github.com/ka4382/photorestore-mini/blob/main/artifacts/metrics.json)

## More projects

### Systems and applied ML

**[ORBIT · EV Charge Orchestrator](https://github.com/ka4382/ORBIT-EV-Charge-Orchestrator)** — A fleet manager has two decisions to make. Which charger can the vehicle still reach, and when should it charge? I used Dijkstra’s algorithm for routing and dynamic programming to schedule charging under changing electricity tariffs. The demo uses simulated vehicles.

[![ORBIT fleet console showing vehicle locations and alerts](https://raw.githubusercontent.com/ka4382/ORBIT-EV-Charge-Orchestrator/main/docs/screenshots/console.png)](https://github.com/ka4382/ORBIT-EV-Charge-Orchestrator/blob/main/docs/algorithms.md)

[Fleet algorithms](https://github.com/ka4382/ORBIT-EV-Charge-Orchestrator/blob/main/docs/algorithms.md) · [Measured throughput](https://github.com/ka4382/ORBIT-EV-Charge-Orchestrator/blob/main/docs/benchmarks.md)

- **[SatEP-Net](https://github.com/ka4382/Early-Anomaly-Prediction-Framework-for-Satellite-Subsystems)** — Look for early signs of satellite subsystem failure. Temporal convolutions capture short sensor fluctuations, while attention models how changes in one sensor relate to others.
- **[Mini C Compiler](https://github.com/ka4382/Mini_C_compiler)** — Follow a C subset from tokens to a syntax tree, three-address code and pseudo-assembly. Semantic errors halt code generation so the failing stage stays visible.

### Language and voice

- **[Priya · Hindi voice agent](https://github.com/ka4382/aangan-capital-lap-voice-agent)** — Tested eight calls for identity checks, stopping rules and handoffs. One call reached the right decision but repeated a question. That counted as a failure. [Read the retests](https://github.com/ka4382/aangan-capital-lap-voice-agent/blob/main/docs/changes-after-testing.md).
- **[SalesPulse AI](https://github.com/ka4382/SalesPulse-AI-Lead-Qualification-Agent)** — Score sales leads with repeatable rules, then optionally generate a personalized follow-up. A unique email constraint keeps duplicate webhook deliveries from creating duplicate leads.
- **[Amazon ML Challenge 2025](https://github.com/ka4382/ml_challenge_2025)** — For our team’s pricing experiment, I combined MiniLM sentence embeddings with TF-IDF features to retain details like pack sizes alongside the meaning of a product description.

### Classification and analytics

- **[Dog Breed Classifier](https://github.com/ka4382/dog-breed-classifier)** — A MobileNetV2 model reached 80.22% top-1 and 94.99% top-3 accuracy on 718 validation photos. It recognized 37 of 39 beagles but only two of 30 Walker hounds. [Inspect the class errors](https://github.com/ka4382/dog-breed-classifier/blob/main/results/validation_matrix.csv).
- **[Business Entity Resolution](https://github.com/ka4382/Amazon_ml_challenge-26-Definitely_Not_Overfit_submission)** — Match businesses across three sources by generating candidate pairs and ranking them with LightGBM and cross-encoders. The error analysis separates missed candidates from incorrect matches.
- **[Nomad Retail](https://github.com/ka4382/ecommerce-analytics-dashboard)** — Group customers by how recently they bought, how often they returned and how much they spent. K-means finds segments and PCA projects them into two dimensions for inspection.

<details>
<summary><strong>Open the Nomad Retail analytics dashboard preview</strong></summary>

![Nomad Retail machine learning insights and segmentation dashboard](https://raw.githubusercontent.com/ka4382/ecommerce-analytics-dashboard/main/docs/figures/screenshot_3_ml_insights.png)

[Explore the customer clusters](https://github.com/ka4382/ecommerce-analytics-dashboard/blob/main/docs/figures/fig_3_8_pca_clusters.png)

</details>

## Toolkit

![Python, C++, C#, TypeScript, React, Next.js, Git, PyTorch, TensorFlow, OpenCV, scikit-learn, FastAPI, PostgreSQL and Docker](assets/stack.svg)

## Flight log

[![My GitHub contribution calendar with an animated flight path between active days](assets/activity.svg)](https://github.com/ka4382?tab=overview)

**Latest pushes**

<!-- recent:start -->

- 2026-12-21 · [`AI-Physio-Real-Time-Rehabilitation-Pose-Assessment-System`](https://github.com/ka4382/AI-Physio-Real-Time-Rehabilitation-Pose-Assessment-System)
- 2026-12-19 · [`equipsense`](https://github.com/ka4382/equipsense)
- 2026-12-18 · [`dog-breed-classifier`](https://github.com/ka4382/dog-breed-classifier)

<!-- recent:end -->

<p align="center"><a href="https://github.com/ka4382?tab=repositories"><b>Explore all repositories</b></a>　 ·　 <a href="mailto:aljapurkarthik@gmail.com">aljapurkarthik@gmail.com</a></p>

<!-- Skill icons from Devicon, MIT license in assets/icons/LICENSE -->
