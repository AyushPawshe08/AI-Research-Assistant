from agent.create_agent import build_agent

agent = build_agent()

response = agent.invoke(
    {
        "messages" : [
            {
                "role" : "user",
                "content" : "What are the latest AI Trends in 2026 ? "
            }
        ]
    }
)

print("\nFINAL RESPONSE:\n")



final_message = response["messages"][-1].content

print(final_message)