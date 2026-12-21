# finops-automation

Cloud costs and governance automation projects for AWS, built with Python and Infrastructure as Code.

## Status

Work in progress. Currently setting up the lab environment.

## Planned projects

1. Cost report and waste finder
2. IaC guardrail pipeline (security, tagging, and cost checks on pull requests)
3. Cost anomaly agent with human approval and audit logging

## Lab Environment

- Oracle Linux 10 VM
- Pythn 3.12 with a virtual environment
- Mocked AWS services (no real cloud account or costs)

## Setup

	python3 -m venv .venv
	source /.venv/bin/activate
	pip install -r requirements.txt
