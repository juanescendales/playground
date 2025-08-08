from agent import YoutubeTranscriptionAgent
from agents import Runner
from openai.types.responses import ResponseTextDeltaEvent
import asyncio

def main():
    print("Hello from youtube-transcript-agent!")




async def execution():
    input_items = []
    print("=== YouTube Transcript Agent ===")
    print("Type 'exit' to end the conversation")
    print("Ask me anything about YouTube videos!")
    agent = YoutubeTranscriptionAgent
    while True:
        user_input = input("You: ")

        if user_input.lower() in ["exit", "quit", "stop", "bye"]:
            print("Goodbye!")
            break

        if not user_input.strip():
            continue

        input_items.append({
            "role": "user",
            "content": user_input
        })
        result = Runner.run_streamed(agent, input_items)

        async for event in result.stream_events():
            if event.type == "raw_response_event" and isinstance(event.data, ResponseTextDeltaEvent):
                print(event.data.delta, end="", flush=True)
            elif event.type == "run_item_stream_event":
                if event.item.type == "tool_call_item":
                    print("\n-- Fetching transcript...")
                elif event.item.type == "tool_call_output_item":
                    input_items.append({"content": f"Transcript:\n{event.item.output}", "role": "system"})
                    print("-- Transcript fetched.")
                elif event.item.type == "message_output_item":
                    input_items.append({"content": f"{event.item.raw_item}", "role": "assistant"})
        print("\n")


if __name__ == "__main__":
    asyncio.run(execution())