from youtube_transcript_api import YouTubeTranscriptApi

def scrape_youtube(video_id):

    transcript = YouTubeTranscriptApi().fetch(video_id)

    text = [t.text for t in transcript]

    return {
        "source_type": "youtube",
        "video_id": "7eh4d6sabA0",
        "content": text
    }