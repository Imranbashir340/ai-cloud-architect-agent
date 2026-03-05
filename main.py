import os
from autogen import UserProxyAgent
from agents.architect_agent import create_architect_agent
from agents.terraform_generator import create_terraform_agent

config = {
    "model": "gpt-4",
    "api_key": os.getenv("OPENAI_API_KEY")
}

architect = create_architect_agent(config)
terraform = create_terraform_agent(config)

user = UserProxyAgent(
    name="devops_engineer",
    human_input_mode="NEVER"
)

request = """
Create AWS infrastructure for a web application.

Requirements:
- VPC
- public subnet
- security group allowing port 80
- EC2 instance
"""

user.initiate_chat(
    architect,
    message=request
)

architect.initiate_chat(terraform, message=request)