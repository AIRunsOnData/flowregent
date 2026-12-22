# FlowRegent™

**The AI workflow engine that learns from every run.** By [AI Runs on Data™](https://airunsondata.com).

FlowRegent runs workflows in which each step can be an AI agent. It survives worker crashes
without paying for finished steps twice, and it learns from its own run data which model is good
enough for each kind of step.

> **Status: planning (v0.0.2).** The repository structure is in place; the engine is being built.
> Nothing below is released yet.

## Planned

- **Crash-safe runs:** each step is claimed with a lease; when a worker dies, another one carries
  on from the last finished step.
- **Run data as a product:** every run emits events into bronze, silver and gold tables.
- **A learning model router:** picks the cheapest model likely to be good enough for each step,
  and records why.
- **An honest benchmark:** cost against quality, including where the router does not help.

## Target interface

```python
from flowregent import Workflow, agent, code

wf = Workflow("product_brief")
plan = wf.add(
    agent("plan", step_type="planning", prompt="Split this request into three questions: {request}")
)
answers = [
    wf.add(
        agent(f"answer_{i}", step_type="reasoning", prompt=f"Answer question {i} from: {{plan}}"),
        after=[plan],
    )
    for i in range(1, 4)
]
merge = wf.add(code("merge", fn=merge_answers), after=answers)
wf.add(
    agent("write", step_type="writing", prompt="Write a one-page brief from: {merge}"),
    after=[merge],
)
```

```bash
flowregent run product_brief.py --input request="Compare three laptop types"
flowregent status <run_id>
```

## Layout

| Path | Purpose |
|---|---|
| `src/flowregent/` | SDK, CLI, Postgres store, engine, model adapters, events, routing, quality |
| `pipeline/` | PySpark jobs: bronze, silver and gold tables |
| `benchmark/` | Task generator, baselines and report |
| `tests/` | Unit, integration and crash tests |
| `docs/` | [Architecture](docs/architecture.md) and design records |

## Licence

Apache 2.0. See [LICENSE](LICENSE).

FlowRegent™ and AI Runs on Data™ are trademarks of Rakesh Chaudhary.
