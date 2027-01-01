![jusyind-afk — Python, retrieval and machine learning](banner.svg)

I'm an undergraduate learning how to build Python services and evaluate machine learning systems. I like experiments where you can change **one assumption** and see what breaks.

[Explore the portfolio](https://jusyind-afk.github.io/) · [Field notes](https://jusyind-afk.github.io/blog/) · [简体中文](https://github.com/jusyind-afk/jusyind-afk/blob/main/README.zh-CN.md)

### Try it in the browser

| Source | What to try | Live demo |
| --- | --- | --- |
| [FlowPilot](https://github.com/jusyind-afk/flowpilot) | Trace a workflow in the simulator. Locally, [watch a worker recover an abandoned job](https://github.com/jusyind-afk/flowpilot/blob/main/check_recovery.py). | [Run a workflow ↗](https://jusyind-afk.github.io/flowpilot/) |
| [RAGForge](https://github.com/jusyind-afk/ragforge) | Why can two methods have equal recall but put the answer in different places? | [Compare scores](https://jusyind-afk.github.io/ragforge/evaluation.html) · [Citations](https://jusyind-afk.github.io/ragforge/knowledge.html) · [Rankings](https://jusyind-afk.github.io/ragforge/) |
| [DataForge](https://github.com/jusyind-afk/dataforge) | Compare five-fold validation by visit and by person on the same 960 synthetic rows. | [Compare splits ↗](https://jusyind-afk.github.io/dataforge/) |
| [TraceDock](https://github.com/jusyind-afk/tracedock) | Filter sample requests by time. Which model has the highest P99 latency? | [Explore traces ↗](https://jusyind-afk.github.io/tracedock/) |
| [NeuralLab](https://github.com/jusyind-afk/neural-lab) | Change the learning rate and watch a classifier redraw its decision boundary. | [Train a network ↗](https://jusyind-afk.github.io/neural-lab/) |
| [RepoCanvas](https://github.com/jusyind-afk/repo-canvas) | Turn a repository description into a shareable SVG or PNG. | [Make a card ↗](https://jusyind-afk.github.io/repo-canvas/) |

### Three questions you can reproduce locally

- [LeaseQueue](https://github.com/jusyind-afk/leasequeue) — What stops a late acknowledgement from completing another worker's job?
- [RagCheck](https://github.com/jusyind-afk/ragcheck-local) — When will increasing the retrieval cutoff **not** find the answer?
- [SplitProbe](https://github.com/jusyind-afk/splitprobe) — How can a classifier score 100% on random labels with no duplicate rows?

All three run with Python 3.11+ and the standard library. Each includes a small dataset or simulation, tests and a Chinese guide.
