# Social Media Agent

An AI-powered social media content generator that creates platform-specific posts from YouTube video transcripts using OpenAI's GPT models and intelligent agents.

## Features

- **YouTube Transcript Extraction**: Automatically fetches and processes YouTube video transcripts
- **AI-Powered Content Generation**: Uses OpenAI's GPT-4o and GPT-4o-mini models to create engaging social media posts
- **Multi-Platform Support**: Generates content tailored for different social media platforms (LinkedIn, Twitter, etc.)
- **Web Search Integration**: Agents can search the web for up-to-date information to enhance content
- **Error Handling**: Robust error handling for various YouTube API scenarios

## Architecture

The application uses an agent-based architecture with the following components:

- **Content Writer Agent**: Main AI agent responsible for generating social media content
- **YouTube Transcript API**: Fetches video transcripts from YouTube
- **OpenAI Integration**: Powers the content generation with GPT models
- **Web Search Tool**: Provides real-time information to enhance content quality

## Installation

1. **Clone the repository**:
   ```bash
   git clone <repository-url>
   cd social_media_agent
   ```

2. **Create a virtual environment**:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables**:
   Create a `.env` file in the project root:
   ```env
   OPENAI_API_KEY=your_openai_api_key_here
   ```

## Dependencies

The project requires the following Python packages:

- `asyncio` - Asynchronous programming support
- `youtube-transcript-api` - YouTube transcript extraction
- `agents` - AI agent framework
- `python-dotenv` - Environment variable management
- `openai` - OpenAI API client
- `dataclasses` - Data structure support
- `typing` - Type hints

## Usage

### Basic Usage

Run the main script to generate a LinkedIn post from a YouTube video:

```bash
python social_media_agent.py
```

The script will:
1. Extract the transcript from the specified YouTube video
2. Generate a LinkedIn post based on the transcript content
3. Display the generated content

### Customizing the Video

To use a different YouTube video, modify the `video_id` variable in the `main()` function:

```python
async def main():
    video_id = "YOUR_YOUTUBE_VIDEO_ID"  # Replace with your video ID
    # ... rest of the code
```

### YouTube Video ID

To find a YouTube video ID:
1. Go to the YouTube video
2. Copy the URL: `https://www.youtube.com/watch?v=VIDEO_ID`
3. Extract the part after `v=` (e.g., `OZ5OZZZ2cvk`)

## Code Structure

```
social_media_agent/
├── social_media_agent.py    # Main application file
├── venv/                    # Virtual environment
├── .env                     # Environment variables (create this)
└── README.md               # This file
```

### Key Components

- **`Post` dataclass**: Represents a social media post with platform and content
- **`generate_content()` function**: AI-powered content generation tool
- **`content_writer_agent`**: Main AI agent configuration
- **`get_transcript()` function**: YouTube transcript extraction with error handling
- **`main()` function**: Application entry point

## Configuration

### Agent Configuration

The content writer agent is configured with:
- **Model**: GPT-4o-mini for cost efficiency
- **Tools**: Content generation and web search capabilities
- **Output Type**: List of Post objects
- **Instructions**: Detailed prompt for social media content creation

### OpenAI Configuration

- **Content Generation Model**: GPT-4o
- **Max Output Tokens**: 2500
- **API Key**: Retrieved from environment variables

## Error Handling

The application handles various error scenarios:

- **Invalid Video ID**: Empty or malformed video IDs
- **Transcript Issues**: Disabled transcripts, missing transcripts, or unavailable videos
- **API Errors**: Network issues or API failures
- **Empty Content**: Ensures generated content is not empty

## Example Output

The agent generates platform-specific social media posts based on video transcripts. For example, given a YouTube video about AI technology, it might generate:

```
Generated post: [Post(platform='LinkedIn', content='Exciting insights on AI technology from this video! The discussion covers...')]
```

## Contributing

1. Fork the repository
2. Create a feature branch: `git checkout -b feature-name`
3. Make your changes
4. Commit your changes: `git commit -m 'Add feature'`
5. Push to the branch: `git push origin feature-name`
6. Submit a pull request

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Troubleshooting

### Common Issues

1. **OpenAI API Key Error**: Ensure your `.env` file contains a valid `OPENAI_API_KEY`
2. **YouTube Video Not Found**: Verify the video ID is correct and the video is publicly available
3. **Transcript Not Available**: Some videos may have transcripts disabled or unavailable
4. **Import Errors**: Ensure all dependencies are installed in your virtual environment

### Getting Help

If you encounter issues:
1. Check the error messages for specific guidance
2. Verify your environment setup
3. Ensure all dependencies are correctly installed
4. Check that your OpenAI API key has sufficient credits

## Future Enhancements

Potential improvements for the project:
- Support for multiple social media platforms simultaneously
- Content scheduling and posting capabilities
- Image generation for visual posts
- Analytics and performance tracking
- Batch processing for multiple videos
- Custom prompt templates for different content types
