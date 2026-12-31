# Module 5: Monitoring

[Course page](https://datatalks.club/courses/llm-zoomcamp/05-monitoring)

Conversations, cost and feedback in PostgreSQL, shown in Grafana.

## Lessons

1. [Introduction](01-intro.md): what can go wrong after release
2. [Storing conversations](02-store-conversations.md): tokens, time and cost
3. [User feedback](03-user-feedback.md): thumbs up, thumbs down
4. [The Grafana dashboard](04-grafana.md): seeing it at a glance
5. [Next steps](05-next-steps.md): what to remember and where to go

## Code in this repository

- `src/ragapp/monitoring.py`: tables and inserts
- `src/ragapp/ui.py`: thumbs up/down
- `monitoring/grafana/`: provisioned data source and dashboard

## To do

- [ ] Set `LLM_INPUT_PRICE` and `LLM_OUTPUT_PRICE` for your model
- [ ] Ask questions, give feedback and watch the dashboard
- [ ] Run the judge on live answers and add a relevance panel

## My notes
