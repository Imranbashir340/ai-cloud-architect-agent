from autogen import AssistantAgent

def create_terraform_agent(config):

    terraform_agent = AssistantAgent(
        name="terraform_generator",
        system_message="""
You are a DevOps Terraform expert.

Generate production ready Terraform code for AWS.

Rules:
- use best practices
- create VPC
- create public subnet
- create security group
- create EC2 instance
- output only Terraform code
""",
        llm_config=config
    )

    return terraform_agent