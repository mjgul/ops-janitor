# Ops Janitor 🧹

**Ops Janitor** is a Python CLI tool designed to automate common DevOps maintenance tasks. It helps you keep your development environment clean and save on cloud costs by managing unused resources.

![License](https://img.shields.io/badge/license-MIT-blue.svg)
![Python](https://img.shields.io/badge/python-3.9%2B-blue)

## 🚀 Features

- **Docker Cleanup**: Automatically find and remove dangling Docker images to free up disk space.
- **AWS Cost Saver**: Identify and stop running EC2 instances tagged with `Environment=Dev` (perfect for nightly cron jobs).
- **Dry Run Mode**: Preview exactly what will happen before any destructive action is taken.
- **Pretty Output**: Uses [Rich](https://github.com/Textualize/rich) for beautiful, readable terminal output.

## 🛠️ Installation

Clone the repository and install the package:

```bash
git clone https://github.com/mjgul/ops-janitor.git
cd ops-janitor
pip install .
```

For development (editable mode):

```bash
pip install -e .
```

## 📖 Usage

The tool provides a simple CLI interface.

### 1. Clean Docker Resources

Remove dangling images (images with `<none>` tag):

```bash
ops-janitor clean-docker
```

**Options:**
- `--dry-run`: List images that would be removed without deleting them.
- `--prune-containers`: Also list/check for stopped containers.

### 2. Stop Dev EC2 Instances

Stop all running EC2 instances in a specific region that have the tag `Environment=Dev`.

```bash
ops-janitor stop-instances --region us-east-1
```

**Options:**
- `--dry-run`: List instances that would be stopped.
- `--region`: Specify the AWS region (default: `us-east-1`).

## 🧪 Running Tests

This project uses `pytest` for testing. The tests use mocks to simulate Docker and AWS interactions, so you don't need live credentials to run them.

```bash
pip install pytest
pytest tests/
```

## 📂 Project Structure

```
ops-janitor/
├── src/
│   └── ops_janitor/
│       ├── cli.py        # Main Typer CLI application
│       ├── docker_ops.py # Docker SDK logic
│       └── aws_ops.py    # Boto3 (AWS) logic
├── tests/                # Unit tests
├── pyproject.toml        # Project configuration & dependencies
└── README.md             # This file
```

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the project
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📄 License

Distributed under the MIT License. See `LICENSE` for more information.
