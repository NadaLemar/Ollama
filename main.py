import re
import subprocess
import sys


# 필수 라이브러리 자동 설치 (지금 실행 중인 파이썬에 설치)
def install_deps():
    try:
        import ollama  # noqa: F401
        from youtube_transcript_api import YouTubeTranscriptApi  # noqa: F401
    except ImportError:
        print("Installing required libraries... Please wait.")
        subprocess.check_call(
            [sys.executable, "-m", "pip", "install", "ollama", "youtube-transcript-api"]
        )


install_deps()
import ollama
from youtube_transcript_api import YouTubeTranscriptApi

# 자막을 찾을 언어 우선순위
LANGUAGES = ["ko", "en"]


def extract_video_id(value):
    """영상 ID나 유튜브 주소(watch, youtu.be, shorts) 모두 받아서 ID만 꺼낸다."""
    value = value.strip()
    match = re.search(r"(?:v=|youtu\.be/|shorts/|embed/)([A-Za-z0-9_-]{11})", value)
    return match.group(1) if match else value


class YouTubeAI:
    def __init__(self):
        self.model = "llama3"
        self.api = YouTubeTranscriptApi()
        print("\n🚀 YouTube AI Controller Loaded (Unlimited Mode)")

    def get_text(self, v_id):
        """자막 텍스트를 반환한다. 실패하면 예외를 던진다."""
        try:
            fetched = self.api.fetch(v_id, languages=LANGUAGES)
        except Exception:
            # 한국어/영어 자막이 없으면, 있는 자막 중 아무거나 사용
            transcripts = list(self.api.list(v_id))
            if not transcripts:
                raise
            fetched = transcripts[0].fetch()
        return " ".join(snippet.text for snippet in fetched)

    def analyze(self, v_id, query):
        try:
            text = self.get_text(v_id)
        except Exception as e:
            return f"자막을 가져오지 못했습니다: {e}"

        prompt = (
            f"Context: {text}\n\n"
            f"Question: {query}\n\n"
            "Answer shortly, in the same language as the question:"
        )
        try:
            response = ollama.generate(model=self.model, prompt=prompt)
        except Exception as e:
            return f"Ollama 호출 실패 (ollama가 실행 중인지 확인하세요): {e}"
        return response["response"]


if __name__ == "__main__":
    ai = YouTubeAI()
    while True:
        raw = input("\nVideo ID or URL (or 'q' to quit): ")
        if raw.strip().lower() == "q":
            break
        v_id = extract_video_id(raw)
        query = input("Your Question: ")
        print("\nAnalyzing...\n" + ai.analyze(v_id, query))
