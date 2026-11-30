# Kaya Robinson | rithmsAI

Enterprise technology, applied machine learning and software engineering portfolio.

## Independent projects

- **rithmsAI** is Kaya Robinson’s engineering portfolio brand. The demonstrations below show applied ML, evaluation, API design, testing, and defensive engineering.
- **Santol** is an independent project.
- [**ModernHabit OS**](https://github.com/rithmsAI/modern-habit-os) is an independent software project with its own repository.

- [RithmScope — Market Forecast Lab](projects/market-forecast-lab/): interactive forecasting engineering demonstration using independently generated fictional data, chronological evaluation, uncertainty exploration and cost-sensitive simulations. [Live synthetic dashboard](https://rithmsai.github.io/tripleten-portfolio/projects/market-forecast-lab/). No real market-performance claim; 16 Python and 15 JavaScript tests.

- [TraceBench — AI Evaluation Workbench](projects/tracebench/): React/TypeScript comparison dashboard, validated imports, paired regressions, configurable release gates, reproducible JSON reports and 26 automated tests. [Live demo](https://rithmsai.github.io/tripleten-portfolio/projects/tracebench/).
- [Incident Response Workbench](projects/incidents/): fictional incident investigation UI, separate local FastAPI/SQLite implementation, 17 Python tests and 22 JavaScript assertions.
- [Transaction Anomaly Lab](https://github.com/rithmsAI/transaction-anomaly-lab): synthetic anomaly evaluation, local API, SQL audit behavior and 30 tests.
- [Data-Center Sustainability Analytics](https://github.com/rithmsAI/datacenter-sustainability): public-source resource analysis with provenance, reproducible notebook and 9 tests.

- [AuthLog](projects/authlog-cpp/): Detect repeated authentication failures in an ordered event stream while rejecting ambiguous or oversized input. [Case study](https://rithmsai.github.io/tripleten-portfolio/projects/authlog-cpp/).
- [Telemetry Shift Lab](projects/torch-telemetry/): Compare a linear classifier and a small neural network, then observe what happens when the telemetry distribution shifts. [Case study](https://rithmsai.github.io/tripleten-portfolio/projects/torch-telemetry/).
- [Access Control Lab](projects/access-control-lab/): Exercise analyst/admin authorization, event validation and atomic audit records in a constrained local container. [Case study](https://rithmsai.github.io/tripleten-portfolio/projects/access-control-lab/).

These are independent projects, not professional software-engineering employment or production deployments. Each project documents its data provenance and limitations. AI-assisted development was used. TraceBench evaluates supplied outputs using deterministic checks; bundled outputs and measurements are synthetic, and no model provider is called.

## TripleTen AI & ML coursework

TripleTen is Kaya’s formal AI and machine learning training. Coursework includes Python, scikit-learn, FastAPI, Swagger/OpenAPI, Docker images and containers, and Docker Desktop/WSL2 concepts.

- [**Sprint 11 — Titanic Survival Prediction API**](https://github.com/rithmsAI/titanic-ml-project): random-forest classifier with 82.68% accuracy on a single 179-passenger validation split, reproducible EDA, single and batch predictions, 57 automated API/preprocessing/health-probe tests, and Docker health monitoring verified through failure and recovery. The original model and datasets are preserved. The verified serving image with Docker HEALTHCHECK is available on [Docker Hub](https://hub.docker.com/r/rithmsai/titanic-api/tags) as `rithmsai/titanic-api:1.1` and `latest`.
- The `titanic-ml-project` folder is a Git submodule linked to the dedicated project repository. It keeps one canonical codebase accessible from this portfolio. See [local setup and update instructions](docs/TITANIC_WORKFLOW.md).

- [**Sprint 13 — AWS Diabetes Prediction**](projects/aws-diabetes-prediction/): end-to-end S3, EC2 and IAM cloud training workflow with a reproducible Random Forest script, 74.68% test accuracy on the observed 154-record split, feature importance and successful temporary-lab model upload. Final Codio auto-grader pass was not confirmed.

These are educational projects. Validation scores describe the documented local dataset split, not production performance. The repository URL retains the original TripleTen name.

## Technical review for prospective partners

[Portfolio evidence and demonstration guide](docs/CONTRACT_EVIDENCE.md) maps implemented behavior to a proposed delivery role, gives reviewer walkthroughs, and identifies production work that remains. These are founder portfolio examples, not customer references or completed government contracts.
