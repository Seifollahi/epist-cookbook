import os
import time
import epist
from dotenv import load_dotenv

load_dotenv()

def format_timestamp(seconds):
    """Converts seconds (float) to [MM:SS] format string."""
    m = int(seconds // 60)
    s = int(seconds % 60)
    return f"[{m:02d}:{s:02d}]"

def main():
    api_key = os.getenv("EPIST_API_KEY")
    if not api_key:
        print("Error: EPIST_API_KEY not found.")
        return

    client = epist.Client(api_key=api_key)

    # PLACEHOLDER: Ensure you have a 'meeting.mp3' in the 'data' directory.
    file_path = os.path.join(os.path.dirname(__file__), "..", "data", "meeting.mp3")
    
    if not os.path.exists(file_path):
        print(f"File not found: {file_path}")
        print("Please place a 'meeting.mp3' file in the 'data/' directory.")
        return

    print("Uploading meeting recording...")
    file = client.upload(file_path)

    print("Indexing...")
    index = client.index.create([file.id])

    while True:
        index = client.index.get(index.id)
        if index.status == "ready":
            break
        print(f"Status: {index.status}")
        time.sleep(2)

    query = "List all action items and who is responsible for them."
    print(f"\nQuerying: '{query}'")
    response = index.query(query)

    print("\n--- Summary Answer ---")
    print(response.text)

    print("\n--- Citations & Evidence ---")
    # In a real application, you might match specific sentences in the text
    # to these citations. Here we list the timestamps where relevant info was found.
    for cit in response.citations:
        ts_str = format_timestamp(cit.get('start', 0))
        # Hypothetical output format based on citations
        print(f"{ts_str} - Potential Action Item Reference (Confidence: {cit.get('confidence')})")

if __name__ == "__main__":
    main()
