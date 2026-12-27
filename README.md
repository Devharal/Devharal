<img src="./hero.svg" width="100%" alt="Who is Dev? Data Scientist at Xenvolt AI." />

<p align="center">
  <a href="#model-card">Model card</a> · <a href="#inside-the-head">Internals</a> · <a href="#training-history">History</a> · <a href="#evaluations">Projects</a> · <a href="mailto:devharal777@gmail.com">Email</a>
</p>

<picture>
  <source media="(prefers-color-scheme: dark)"
    srcset="https://raw.githubusercontent.com/devharal/devharal/output/github-snake-dark.svg" />
  <source media="(prefers-color-scheme: light)"
    srcset="https://raw.githubusercontent.com/devharal/devharal/output/github-snake.svg" />
  <img alt="GitHub Contribution Snake"
    src="https://raw.githubusercontent.com/devharal/devharal/output/github-snake.svg" />
</picture>


## Model card

This profile is documented the way I’d document a model.

| Field | Value |
|:--|:--|
| Model | `dev-haral-1.0` |
| Base | Mechanical Engineering, IIT Mandi |
| Fine-tuned on | Data Science (minor, IIT Mandi) |
| Deployed at | Xenvolt AI, as AI Engineer |
| Current focus | LLM inference and intelligent systems |
| Licence | Open to good problems |

```python
reply = dev.chat.completions.create(
    messages=[{"role": "user", "content": "Can you make this model faster?"}],
    tools=["profiler", "quantization", "batching", "kv_cache"],
)
# "Let’s measure it first."
```

## Inside the head

<img src="./attention.svg" width="100%" alt="Illustrative causal attention map" />

I like knowing why a transformer behaves the way it does, not only which API to call.

## Making models fit

<img src="./quantization.svg" width="100%" alt="Weight memory of a 7B model at FP32, FP16, INT8 and INT4" />

Smaller weights cost something. The real work is checking what accuracy you gave up, using GPTQ, AWQ, INT8, INT4 or pruning.

## Keeping the GPU busy

<img src="./batching.svg" width="100%" alt="Continuous batching across four slots" />

vLLM, TensorRT-LLM and llama.cpp are where I explore serving, scheduling and the KV cache.

## Training history

<img src="./journey.svg" width="100%" alt="From Mechanical Engineering to LLM inference" />

## Evaluations

Projects are the benchmark. Click a card to open the code.

<p>
  <a href="https://github.com/Devharal/CuraRAG-Contextual-Research-Assistant"><img src="./card-curarag.svg" width="49%" alt="curRAG" /></a>
  <a href="https://github.com/Devharal/DenseNet-Optimization-MLOps-Kubernetes"><img src="./card-densenet.svg" width="49%" alt="DenseNet Optimization" /></a>
  <a href="https://github.com/Devharal/Retail-Sales-MLOps"><img src="./card-retail.svg" width="49%" alt="Retail Sales MLOps" /></a>
  <a href="https://github.com/Devharal/ICapNet-2023"><img src="./card-icapnet.svg" width="49%" alt="ICapNet 2023" /></a>
</p>

<details>
<summary><b>curRAG: from a question to an answer</b></summary>

```mermaid
flowchart LR
  Q[Question] --> R[Retrieve arXiv papers] --> C[Build context] --> A[Summary or answer]
  K[(Local knowledge base)] --> R
```
</details>

<details>
<summary><b>DenseNet: benchmark, optimize, deploy</b></summary>

```mermaid
flowchart LR
  B[DenseNet-121 baseline] --> P[Profile] --> O[Quantize / prune / distil / TensorRT] --> D[Docker] --> K[KNative on Kubernetes] --> M[Prometheus]
```
</details>

<details>
<summary><b>Retail Sales: the streaming pipeline</b></summary>

```mermaid
flowchart LR
  S[Sales data] --> K[Kafka] --> P[(PostgreSQL)] --> T[XGBoost + MLflow] --> F[FastAPI] --> U[React dashboard]
  A[Airflow] -.orchestrates.-> T
  F --> G[Prometheus + Grafana]
```
</details>

## Toolbox

<img src="https://skillicons.dev/icons?i=python,pytorch,tensorflow,fastapi,docker,kubernetes,aws,linux,git,typescript,nestjs,nextjs,postgres&theme=dark" alt="Python, PyTorch, TensorFlow, FastAPI, Docker, Kubernetes, AWS, Linux, Git, TypeScript, NestJS, Next.js, Postgres" />

| Layer | What I work with |
|:--|:--|
| Models | Transformers, fine-tuning, evaluation |
| Retrieval and agents | RAG, multi-agent systems, tool calling, MCP, orchestration |
| Inference | Quantization, KV cache, batching, model serving |
| Operations | ML pipelines, deployment, monitoring, distributed systems |

## Known limitations

- Will ask for the benchmark before believing the speed-up.
- Tends to open the library source when the docs say “it just works”.
- Knowledge cutoff: none. Still learning.

## Project map

<picture>
  <source media="(prefers-color-scheme: light)" srcset="https://www.gitskins.com/api/section/map-graph?username=devharal&mode=light" />
  <img src="https://www.gitskins.com/api/section/map-graph?username=devharal&mode=dark" width="100%" alt="A map of my GitHub projects" />
</picture>

<p align="center"><b>Understand the internals. Build the system. Measure what matters.</b></p>
