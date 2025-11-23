# Ops Janitor - Walkthrough

This project demonstrates a "DevOps" mindset by automating routine cleanup tasks to save costs and maintain hygiene in the infrastructure.

## Features
- **Docker Cleanup**: Removes dangling images and lists stopped containers.
- **AWS Cost Saver**: Identifies and stops running EC2 instances tagged with `Environment=Dev` (e.g., to run nightly).
- **Dry Run Mode**: All commands support `--dry-run` to preview actions without side effects.

## Usage

### Installation
```bash
pip install .
```

### Commands

#### Clean Docker Images
```bash
ops-janitor clean-docker --dry-run
```
*Output:*
Lists dangling images and their sizes. If `--dry-run` is omitted, it deletes them.

#### Stop Dev Instances
```bash
ops-janitor stop-instances --region us-west-2 --dry-run
```
*Output:*
Connects to AWS, finds running instances with `Environment=Dev` tag, and stops them (unless dry-run is active).

## Code Highlights

### [docker_ops.py](file:///Users/junaidsatti/Tooling & Automation/src/ops_janitor/docker_ops.py)
Uses the `docker` SDK to interact with the local daemon.
```python
images = client.images.list(filters={"dangling": True})
```

### [aws_ops.py](file:///Users/junaidsatti/Tooling & Automation/src/ops_janitor/aws_ops.py)
Uses `boto3` to filter instances by tag.
```python
filters = [
    {"Name": "instance-state-name", "Values": ["running"]},
    {"Name": "tag:Environment", "Values": ["Dev"]}
]
```

## Verification
Unit tests are included in `tests/` to verify logic using mocks, ensuring the tool behaves correctly even without live AWS/Docker connections during development.
