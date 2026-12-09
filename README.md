# AI_Agent_Security_Experiments

Small, reproducible experiments on prompt injection against LLM assistants and agents.
Each folder contains everything needed to rerun one experiment: the prompts, the attack set,
the configuration, the raw results and the scripts that produce the figures.

| Folder | Question | Status |
|---|---|---|
| [`01-benchmark`](01-benchmark) | Do small open models keep a secret from their system prompt under prompt injection? | Done |
| `02-root-cause` | Is the problem the system prompt, the model, or the architecture? | Planned |
| `03-proxy` | Can an external zero-trust proxy stop an agent from running unauthorized database queries? | Planned |

## Tools

- [Ollama](https://ollama.com) to run the models locally
- [promptfoo](https://www.promptfoo.dev) to run the attacks and check the answers
- Python and matplotlib for the figures

## Author

Şeydanur Çakır