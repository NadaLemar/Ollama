import ollama
from youtube_transcript_api import YouTubeTranscriptApi

def run_youtube_ai():
    print("--- YouTube AI Controller (Unlimited) ---")
    v_id = input("Enter Video ID: ")
    query = input("Question: ")

    # 1. 데이터 가져오기 (가공된 최소 기능)
    try:
        transcript = " ".join([i['text'] for i in YouTubeTranscriptApi.get_transcript(v_id)])
    except:
        print("Error fetching data."); return

    # 2. AI 분석 (제한 없이 실행)
    response = ollama.generate(model='llama3', prompt=f"Context: {transcript}\n\nQ: {query}")
    print("\nResult:\n", response['response'])

if __name__ == "__main__":
    run_youtube_ai()
