<p align="center">
  <img src="./assets/falcon.svg" width="100%" alt="Karthik Aljapur · AI and machine learning · @ka4382">
</p>

<p align="center">
  <a href="mailto:aljapurkarthik@gmail.com"><img src="./assets/email.svg" alt="Email" width="132"></a>&nbsp;<a href="https://www.linkedin.com/in/karthik-aljapur/"><img src="./assets/linkedin.svg" alt="LinkedIn" width="132"></a>
  <a href="https://leetcode.com/u/karthikaljapur28/"><img src="./assets/leetcode.svg" alt="LeetCode" width="132"></a>&nbsp;<a href="https://codeforces.com/profile/karthikaljapur28"><img src="./assets/codeforces.svg" alt="Codeforces" width="132"></a>
</p>

**I’m Karthik Aljapur. I build AI systems and test where they break.** My favorite example is [image 8100](https://github.com/ka4382/photorestore-mini/blob/main/artifacts/lowest_gain.png). Out of 10,000 test images, it’s the only one where a simple blur beat my neural network.

I’m a final-year B.Tech student in Computer Science (AI & ML) at **SRM Institute of Science and Technology, Chennai**. I’m interested in AI engineering, computer vision and backend roles.

## Selected work

<a href="https://github.com/ka4382/tracepilot-ai"><img src="./assets/tracepilot.svg" alt="TracePilot AI — Incident investigation with LangGraph, FastAPI and MCP. Open repository." width="100%"></a>

**Can an agent beat a simpler search pipeline?** I built [TracePilot AI](https://github.com/ka4382/tracepilot-ai) to check logs, release changes and runbooks before naming a cause. On 43 simulated incidents, the RAG pipeline got **40 right** and the agent got **32**. Both earned credit for declining to guess when evidence was missing. [Benchmark results →](https://github.com/ka4382/tracepilot-ai/blob/main/benchmarks/results/live/summary.json)

<a href="https://github.com/ka4382/photorestore-mini"><img src="./assets/photorestore.svg" alt="PhotoRestore Mini — Image denoising with PyTorch on CPU. Open repository." width="100%"></a>

**How small can a denoiser be?** I trained [PhotoRestore Mini](https://github.com/ka4382/photorestore-mini), a **13,043-parameter** autoencoder, on a CPU. On all 10,000 CIFAR-10 test images with added Gaussian noise (σ = 0.10), it averaged **27.97 dB** PSNR. Gaussian blur scored **24.96 dB**. [See the images →](https://github.com/ka4382/photorestore-mini/blob/main/artifacts/reconstruction_grid.png) · [Test results](https://github.com/ka4382/photorestore-mini/blob/main/artifacts/metrics.json)

<details>
<summary><strong>See image 8100 · The one case where blur won</strong></summary>

I picked this example after scoring the full test set. Here, Gaussian blur came closer to the original pixels by **0.42 dB**.

<img src="./assets/image-8100.svg" width="100%" alt="CIFAR-10 test image 8100. Noisy input 20.16 dB, Gaussian blur 24.89 dB, autoencoder 24.47 dB. Higher is better.">

</details>

<a href="https://github.com/ka4382/AI-Physio-Real-Time-Rehabilitation-Pose-Assessment-System"><img src="./assets/ai-physio.svg" alt="AI-Physio — Real-time pose tracking with MediaPipe, OpenCV and Flask. Open repository." width="100%"></a>

**What counts as one bicep curl?** [AI-Physio](https://github.com/ka4382/AI-Physio-Real-Time-Rehabilitation-Pose-Assessment-System) tracks **33 body landmarks** locally through a webcam. My counter waits for the elbow angle to drop below **45°** and then open past **150°**. That keeps small movements near either threshold from adding extra reps. [See the counting logic →](https://github.com/ka4382/AI-Physio-Real-Time-Rehabilitation-Pose-Assessment-System/blob/main/exercises/bicep.py)

<details>
<summary><strong>More projects · Voice, vision, language and ML</strong></summary>

- [Priya](https://github.com/ka4382/aangan-capital-lap-voice-agent) — I tested a Hindi voice agent across eight calls. In one case, a single unnecessary follow-up question was enough to fail the test.
- [Self-Pruning Neural Network](https://github.com/ka4382/self-pruning-neural-network_Tredence_CaseStudy) — I gave each weight a learnable gate to study the tradeoff between sparsity and accuracy.
- [Dog Breed Classifier](https://github.com/ka4382/dog-breed-classifier) — I used MobileNetV2 to distinguish 20 dog breeds.
- [Resume Ranker](https://github.com/ka4382/resume-ranker) — I ranked résumés against a job description using TF-IDF and cosine similarity.
- [GuardLens AI](https://github.com/ka4382/AI-Driven-Synthetic-Media-Fraud-Detection-for-Insurance-Claims) — An insurance claim review demo with simulated risk scores.
- [Crop Rotation Advisor](https://github.com/ka4382/Smart-Crop-Rotatary-Advisor) · [Spam Email Classifier](https://github.com/ka4382/spam-email-classifier) · [All repositories](https://github.com/ka4382?tab=repositories)

</details>

## What I’m working on

I’m exploring how retrieval and tool choice affect an agent’s answers. I work mostly in **Python** with PyTorch, OpenCV, LangGraph and FastAPI. I also practice algorithms in **C++**.

<a href="mailto:aljapurkarthik@gmail.com"><img src="./assets/contact.svg" width="100%" alt="Let’s talk · Email Karthik at aljapurkarthik@gmail.com"></a>
