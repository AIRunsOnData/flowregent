# Architecture (planned)

FlowRegent has two halves: one runs workflows reliably, the other learns from what happened.
They are separate on purpose: if the event stream, Spark or the trainer stops, workflows still
run on the last saved policy.

## Run side

- **SDK and CLI:** define a workflow in Python and start a run.
- **Coordinator:** checks the DAG (no cycles, no missing or unreachable steps) and recovers steps
  whose lease has expired.
- **Postgres:** runs, steps, leases and an outbox. It is the source of truth for runs.
- **Workers:** claim ready steps, run agents and save one result per step.

Execution is at-least-once with one saved result per step. A step that changes something outside
the system is not retried automatically; it waits for a person to decide.

## Learning side

- **Event stream (Kafka API):** ordered events per run, relayed from the outbox.
- **PySpark:** removes duplicates, handles late events, writes bronze, silver and gold Delta tables.
- **Policy trainer and model router:** learn quality and cost by step type, and pick the cheapest
  model likely to be good enough.
