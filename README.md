# AWS resilient web infrastructure

[![CI](https://github.com/isrealabioye/aws-resilient-web-infrastructure/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/isrealabioye/aws-resilient-web-infrastructure/actions/workflows/ci.yml)

Deployable CloudFormation example for HTTPS Application Load Balancer, private EC2 instances, health-based Auto Scaling and rolling changes. **Not deployed. AWS resources can incur charges.**

## Prerequisites
An existing VPC, public and private subnets across at least two Availability Zones, approved CIDR, a validated ACM certificate, DNS plan and hardened AMI with encrypted root storage. Bake the supplied app and systemd unit into the AMI, enable the service and verify /healthz before creating the stack. The app illustrates service health; it is not a production business application.

## Validation and change management
```sh
python3 -m py_compile app/server.py
# With authorized AWS access:
aws cloudformation validate-template --template-body file://stack.yml
```
Use a CloudFormation change set with explicit parameters; review projected charges, network routes, security groups, AMI encryption, TLS ownership, logging, backup and monitoring. Execute a reviewed change set only after approval. Assign an approved DNS record matching your ACM certificate. Verify TLS, target health, scaling, and application functionality; capture the resulting change set and deployment IDs.

No SSH ingress, no instance public IPs, IMDSv2 required and only the ALB can reach the app port. Complete organization-specific egress restrictions, ALB access logs, WAF, IAM and monitoring as appropriate. Roll back using the previous tested AMI and approved stack change set. ALB deletion protection is enabled and must be removed intentionally before approved teardown. No credentials or real IDs are included.

## Continuous integration

GitHub Actions runs the local validation workflow on pushes, pull requests and manual dispatch. CI uses an ephemeral GitHub-hosted Linux runner, sample data and read-only/no-deploy checks. It never connects to production hosts or creates cloud resources. CI is not evidence of a live production deployment.

## Architecture / validation flow

![Architecture diagram](docs/architecture.png)

CloudFormation lint and service unit tests only; AWS resources are not provisioned.
