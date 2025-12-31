import os
import time
import epist
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

def main():
    # 1. Client Init
    api_key = os.getenv("EPIST_API_KEY")
    if not api_key:
        print("Error: EPIST_API_KEY not found. Please set it in your .env file.")
        return

    client = epist.Client(api_key=api_key)

    # PLACEHOLDER: Ensure you have a 'podcast.mp3' in the 'data' directory.
    file_path = os.path.join(os.path.dirname(__file__), "..", "data", "podcast.mp3")
    
    if not os.path.exists(file_path):
        print(f"File not found: {file_path}")
        print("Please place a 'podcast.mp3' file in the 'data/' directory.")
        return

    # 2. Upload
    print(f"Uploading podcast: {file_path}...")
    file = client.upload(file_path)
    print(f"File uploaded. ID: {file.id}")

    # 3. Index
    print("Indexing podcast content...")
    index = client.index.create([file.id])

    # 4. Polling
    print("Waiting for processing to complete...")
    while True:
        index = client.index.get(index.id)
        if index.status == "ready":
            print("Index is ready!")
            break
        time.sleep(2)

    # 5. Query
    query_text = "What book recommendations were mentioned?"
    print(f"\nQuerying: '{query_text}'")
    response = index.query(query_text)

    # 6. Output Results
    print("\n--- Answer ---")
    print(response.text)

    print("\n--- Relevant Moments ---")
    # Iterate citations and generate links
    for citation in response.citations:
        # We use the start time for the deep link
        start_seconds = int(citation.get('start', 0))
        link = f"https://podcast-player.com/episode?t={start_seconds}"
        print(f"Listen at {start_seconds}s: {link}")

if __name__ == "__main__":
    main()
