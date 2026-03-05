from autogen import AssistantAgent

def create_architect_agent(config):

    architect_agent = AssistantAgent(
        name="cloud_architect",
        system_message="""
You are a senior AWS cloud architect.

Analyze infrastructure requirements and instruct
the Terraform agent what infrastructure should be created.

Focus on:
- scalability
- security
- high availability
""",
        llm_config=config
    )

    return architect_agent