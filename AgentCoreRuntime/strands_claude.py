
from strands import Agent, tool
from strands_tools import calculator
import argparse
import json
from strands.models import BedrockModel
from bedrock_agentcore.runtime import BedrockAgentCoreApp

app = BedrockAgentCoreApp()

@tool
def weather():
    return "very hot and UV levels are around 11"

model_id = "us.anthropic.claude-3-5-haiku-20241022-v1:0"

model = BedrockModel(
    model_id = model_id
)

agent = Agent(
    model = model,
    tools = [calculator,weather],
    system_prompt= "You are a helpful assistant. You can help with math calculations, and tell the weather"
)

@app.entrypoint
def strands_agent_bedrock(payload):
    user_input = payload.get("prompt")
    response = agent(user_input)
    return response.message['content'][0]['text']

if __name__ == "__main__":
    app.run()
    

