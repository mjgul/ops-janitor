import typer
from rich.console import Console
from ops_janitor import docker_ops, aws_ops

app = typer.Typer(help="Ops Janitor: A CLI tool for DevOps automation.")
console = Console()

@app.command()
def clean_docker(
    dry_run: bool = typer.Option(False, "--dry-run", help="Show what would be removed without actually removing it."),
    prune_containers: bool = typer.Option(False, "--prune-containers", help="Also check for stopped containers.")
):
    """
    Clean up dangling Docker images and optionally stopped containers.
    """
    console.print("[bold blue]Starting Docker Cleanup...[/bold blue]")
    docker_ops.cleanup_dangling_images(dry_run=dry_run)
    
    if prune_containers:
        docker_ops.cleanup_stopped_containers(dry_run=dry_run)

@app.command()
def stop_instances(
    dry_run: bool = typer.Option(False, "--dry-run", help="Show what would be stopped without actually stopping it."),
    region: str = typer.Option("us-east-1", help="AWS Region to check.")
):
    """
    Stop running EC2 instances tagged with Environment=Dev.
    """
    console.print(f"[bold blue]Checking for Dev instances in {region}...[/bold blue]")
    aws_ops.stop_dev_instances(dry_run=dry_run, region=region)

if __name__ == "__main__":
    app()
