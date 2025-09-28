import asyncio
import os
from youtube_transcript_api import YouTubeTranscriptApi, TranscriptsDisabled, NoTranscriptFound, VideoUnavailable
from agents import Agent, Runner, WebSearchTool, function_tool, ItemHelpers
from dotenv import load_dotenv
from openai import OpenAI
from dataclasses import dataclass
from typing import List


@dataclass
class Post:
    platform: str
    content: str


# load env
load_dotenv()
OPEN_API_KEY = os.getenv("OPENAI_API_KEY")


#  Generate social media content from script
@function_tool
def generate_content(video_transcript: str, platform: str):
    print(f"Generating {platform} content...")

    # intialize OpenAI client
    client = OpenAI(api_key=OPEN_API_KEY)

    # generate content
    response = client.responses.create(
        model="gpt-4o",
        input=[
            {
                "role": "user",
                "content": f"Here is the new video transcript:\n {video_transcript}\n\n"
                f"Generate a social media post on my {platform} accounbased on my provided video transcript."
            }
        ],
        max_output_tokens=2500
    )

    return response.output_text


# Define agent (content writer agent)
content_writer_agent = Agent(
    name="Content Writer Agent",
    instructions="""You are a content writer for social media platform.
                    You will be given a video transcript and social media platforms.
                    You will generate a social media post based on the video transcript
                    and the social media platforms.
                    You may search the web for up-to-date information on the topic and
                    fill in some usefull details if needed""",
    model="gpt-4o-mini",
    tools=[generate_content,
           WebSearchTool()],
    output_type=List[Post]
)


#  define helper functions
#  fetch a transcript from a youtube video using the video id
def get_transcript(video_id: str) -> str:
    """
    Fetch and concatenate transcript from a YouTube video.
    
    Args:
        video_id: YouTube video ID
        
    Returns:
        Concatenated transcript text
        
    Raises:
        ValueError: If video_id is invalid or transcript cannot be retrieved
    """
    if not video_id or not video_id.strip():
        raise ValueError("Video ID cannot be empty")
    
    try:
        # Get transcript using the API
        # transcript = YouTubeTranscriptApi.get_transcript(video_id)
        ytt_api = YouTubeTranscriptApi()
        transcript = ytt_api.fetch(video_id)
        
        # Efficiently concatenate all text from transcript snippets
        transcript_text = " ".join(snippet.text for snippet in transcript)
        
        if not transcript_text.strip():
            raise ValueError("Transcript is empty")
            
        return transcript_text
        
    except TranscriptsDisabled:
        raise ValueError(f"Transcripts are disabled for video {video_id}")
    except NoTranscriptFound:
        raise ValueError(f"No transcript found for video {video_id}")
    except VideoUnavailable:
        raise ValueError(f"Video {video_id} is unavailable or doesn't exist")
    except Exception as e:
        raise ValueError(f"Failed to fetch transcript for video {video_id}: {str(e)}")


# Run the Agent
async def main():
    video_id = "OZ5OZZZ2cvk"
    transcript = get_transcript(video_id)
    
    msg = f"Generate a LinkedIn post based on this video transcript: {transcript}"

    #  package input for the agent
    input = [
        {
            "role": "user",
            "content": msg
        }
    ]

    #  run the agent
    result = await Runner.run(content_writer_agent, input)
    # output = ItemHelpers.text_message_output(result.new_items)
    print(f"Generated post: {result.final_output}")

if __name__ == "__main__":
    asyncio.run(main())