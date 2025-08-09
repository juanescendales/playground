from agents import Agent
from tools import fetch_transcript, finish_conversation

YoutubeTranscriptionAgent = Agent(
    name="YoutubeTranscriptionAgent",
    instructions="You provide help with tasks related to YouTube videos. Always ask the user if needs something else, in case they want to finish the conversation please use the finish_conversation tool.",
    tools=[fetch_transcript, finish_conversation],
)