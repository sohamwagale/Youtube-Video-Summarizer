from urllib.parse import urlparse, parse_qs
import os
from dotenv import load_dotenv
from google import genai
from youtube_transcript_api import YouTubeTranscriptApi
from youtube_transcript_api._errors import (
  NoTranscriptFound,
  TranscriptsDisabled
)


CHUNK_SIZE = 5000
MODEL = "gemini-2.5-flash-lite"

load_dotenv()
client = genai.Client(
  api_key = os.getenv("GEMINI_API_KEY")  
)


def extract_id(url):
  parsed = urlparse(url)
  if parsed.hostname == "youtu.be":
    return parsed.path[1:]
  
  if "youtube.com" in parsed.hostname:
    return parse_qs(parsed.query).get("v", [None])[0]
  
  return None


def get_transcript(video_id,style):
  try:
    yttapi = YouTubeTranscriptApi()
    transcript = yttapi.fetch(video_id)

    if style == "Time Stamped":
      result = ""
      for snippet in transcript:
        minutes = int(snippet.start // 60)
        seconds = int(snippet.start % 60)

        timestamp = f"{minutes:02}:{seconds:02}"
        result += f"[{timestamp}] {snippet.text}\n"  
      return result

    else:
      return " ".join(snippet.text for snippet in transcript)
  
  except NoTranscriptFound:
    raise Exception("No transcript was found for this ancient video")
  
  except TranscriptsDisabled:
    raise Exception("The owner of this video has disabled the transcript")



def chunk_text(text,chunk_size=CHUNK_SIZE):
  words = text.split()

  chunks = []
  current_chunk = []

  for word in words:
    current_chunk.append(word)

    if(len(" ".join(current_chunk)) > chunk_size):
      chunks.append(" ".join(current_chunk))
      current_chunk = []

  if current_chunk: # remaining words in current_chunk
    chunks.append(" ".join(current_chunk))

  return chunks


def summarize(text,style="bullet points"):
  try:
    if style == "Time Stamped":
      response = client.models.generate_content(
        model=MODEL,
        contents=f"""
        Summarize this transcript into sections.

        For each section provide:

        ## [MM:SS] Topic

        - Key point 1
        - Key point 2

        Transcript:

        {text}
        """
      )
    else:
      response = client.models.generate_content(
        model=MODEL,
        contents=f"""
        Summarize the following YouTube transcript into concise {style}.

        Transcript:
        {text}
        """
      )
    return response.text
  except Exception as e:
    raise Exception(
        f"Gemini API error: {str(e)}"
    )


def chunk_summarize(transcript,style):
  partial_summary = []
  chunks = chunk_text(transcript,CHUNK_SIZE)

  for chunk in chunks:
    summarized_chunk = summarize(chunk,style)
    if summarized_chunk is not None:
      partial_summary.append(summarized_chunk)

  combined_summary = "\n".join(partial_summary)
  return summarize(combined_summary,style)


def summarize_video(url,style):
  video_id = extract_id(url)
  if video_id is None:
    raise Exception("Invalid YouTube URL")
  transcript = get_transcript(video_id,style)


  if len(transcript) > 5000:
    summary = chunk_summarize(transcript,style)
  else:
    summary= summarize(transcript,style)

  return summary


if __name__ == "__main__":
  url = input("Paste the YouTube URL : ")
  summary = summarize_video(url,style="Bullet Points")
  print("Summary: ",summary)
