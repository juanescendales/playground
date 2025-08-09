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
    conversation_finished = False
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
                if event.item.type == "tool_call_item" and event.item.raw_item.name == "fetch_transcript":
                    print("\n-- Fetching transcript...")
                elif event.item.type == "tool_call_output_item":
                    input_items.append({"content": f"Last tool call output:\n{event.item.output}", "role": "system"})
                elif event.item.type == "tool_call_item" and event.item.raw_item.name == "finish_conversation":
                    print("-- Conversation finished.")
                    conversation_finished = True
                elif event.item.type == "message_output_item":
                    input_items.append({"content": f"{event.item.raw_item}", "role": "assistant"})
        print("\n")

        if conversation_finished:
            break


if __name__ == "__main__":
    asyncio.run(execution())