import boto3
from rich.console import Console
from rich.table import Table

console = Console()

def get_ec2_client(region="us-east-1"):
    try:
        return boto3.client("ec2", region_name=region)
    except Exception as e:
        console.print(f"[bold red]Error connecting to AWS:[/bold red] {e}")
        return None

def stop_dev_instances(dry_run: bool = False, region: str = "us-east-1"):
    ec2 = get_ec2_client(region)
    if not ec2:
        return

    # Filter for instances that are running and have the tag Environment=Dev
    filters = [
        {"Name": "instance-state-name", "Values": ["running"]},
        {"Name": "tag:Environment", "Values": ["Dev"]}
    ]

    try:
        response = ec2.describe_instances(Filters=filters)
    except Exception as e:
        console.print(f"[red]Failed to fetch instances:[/red] {e}")
        return

    instances_to_stop = []
    for reservation in response["Reservations"]:
        for instance in reservation["Instances"]:
            instances_to_stop.append(instance["InstanceId"])

    if not instances_to_stop:
        console.print("[green]No running 'Dev' instances found.[/green]")
        return

    table = Table(title=f"Dev Instances to Stop ({region})")
    table.add_column("Instance ID", style="cyan")
    
    for iid in instances_to_stop:
        table.add_row(iid)
    
    console.print(table)

    if dry_run:
        console.print("[yellow]Dry run: No instances were stopped.[/yellow]")
        return

    try:
        ec2.stop_instances(InstanceIds=instances_to_stop)
        console.print(f"[green]Stopped {len(instances_to_stop)} instances.[/green]")
    except Exception as e:
        console.print(f"[red]Failed to stop instances:[/red] {e}")
