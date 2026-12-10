
import os
from strands import Agent
from strands.models.anthropic import AnthropicModel


# STEP 1: Connect to Claude using Anthropic API key

model = AnthropicModel(
    client_args={
        "api_key": os.environ["ANTHROPIC_API_KEY"]
    },
    model_id="claude-haiku-4-5-20251001"
)


# STEP 2: Create Banking Agent

agent = Agent(
    model=model,
    system_prompt="""
    You are a banking assistant.
    Answer banking and financial questions
    in very simple language.
    """
)


# STEP 3: Ask a question

question = """
Explain the difference between a savings
account and a current account.
"""

print("\nCustomer Question:")
print(question)


# STEP 4: Execute the agent

response = agent(question)

print("\nAgent Response:")
print(response)


# STEP 5: Check token consumption


def check_token_usage(agent):

    metrics = agent.event_loop_metrics

    input_tokens = 0
    output_tokens = 0

    usage = metrics.accumulated_usage

    input_tokens = usage.get("inputTokens", 0)
    output_tokens = usage.get("outputTokens", 0)

    total_tokens = input_tokens + output_tokens

    print("\n========== TOKEN CONSUMPTION ==========")
    print("Input Tokens:", input_tokens)
    print("Output Tokens:", output_tokens)
    print("Total Tokens:", total_tokens)
    print("=======================================")


# STEP 6: Display token consumption

check_token_usage(agent)
