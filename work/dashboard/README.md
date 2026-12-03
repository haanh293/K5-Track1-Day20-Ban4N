# Dashboard artifacts

- `dashboard.png`: full-page dashboard snapshot (overview, feature metrics, user segments, insights).
- `dashboard.html`: standalone source dashboard with the same aggregated metrics.
- `render_dashboard.py`: script used to regenerate the PNG snapshot.

The source contains summary figures only; it does not include raw event rows or learner-written text. KPI definitions and denominator choices are documented in [`../2-metrics-dashboard.md`](../2-metrics-dashboard.md).
