from agents import function_tool
from youtube_transcript_api import YouTubeTranscriptApi
import re

transcriptor = YouTubeTranscriptApi()
@function_tool
async def fetch_transcript(url: str) -> str:
    """
    Extract the transcript of a Youtube video URL and format it for LLM consumption

    Args:
        url(str): The URL of the YouTube video

    Returns:
        str: Formatted transcript with timestamps, where each entry is on a new line
             in the format: "[MM:SS] Text"
    """
    
    video_id_pattern = r"(?:v=|\/)([0-9A-Za-z_-]{11}).*"
    match = re.search(video_id_pattern, url)
    
    if not match:
        raise ValueError("Invalid YouTube URL")
    
    video_id = match.group(1)
    try:
        transcript = transcriptor.fetch(video_id)
    except Exception as e:
        raise ValueError(f"Failed to fetch transcript: {e}")
    
    formated_entries = []
    for snippet in transcript:
        minutes = int(snippet.start // 60)
        seconds = int(snippet.start % 60)
        formated_entries.append(f"[{minutes:02d}:{seconds:02d}] {snippet.text}")

    return "\n".join(formated_entries)

@function_tool
async def finish_conversation() -> None:
    """
    Finish the conversation

    Args:
        None

    Returns:
        None
    """
    return "Conversation finished"