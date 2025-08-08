from agents import Agent
from tools import fetch_transcript

YoutubeTranscriptionAgent = Agent(
    name="YoutubeTranscriptionAgent",
    instructions="You provide help with tasks related to YouTube videos.",
    tools=[fetch_transcript],
)