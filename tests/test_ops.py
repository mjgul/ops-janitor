import pytest
from unittest.mock import MagicMock, patch
from ops_janitor import docker_ops, aws_ops

@patch("ops_janitor.docker_ops.docker.from_env")
def test_cleanup_dangling_images(mock_docker):
    # Setup mock
    mock_client = MagicMock()
    mock_docker.return_value = mock_client
    
    mock_img = MagicMock()
    mock_img.short_id = "abc12345"
    mock_img.tags = []
    mock_img.attrs = {"Size": 10485760} # 10MB
    
    mock_client.images.list.return_value = [mock_img]

    # Run function
    docker_ops.cleanup_dangling_images(dry_run=False)

    # Verify
    mock_client.images.list.assert_called_with(filters={"dangling": True})
    mock_client.images.remove.assert_called_with(mock_img.id)

@patch("ops_janitor.aws_ops.boto3.client")
def test_stop_dev_instances(mock_boto):
    # Setup mock
    mock_ec2 = MagicMock()
    mock_boto.return_value = mock_ec2

    mock_ec2.describe_instances.return_value = {
        "Reservations": [
            {
                "Instances": [
                    {"InstanceId": "i-1234567890abcdef0"}
                ]
            }
        ]
    }

    # Run function
    aws_ops.stop_dev_instances(dry_run=False)

    # Verify
    mock_ec2.stop_instances.assert_called_with(InstanceIds=["i-1234567890abcdef0"])
