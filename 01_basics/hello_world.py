import os
import time
import epist
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

def main():
    # 1. Client Init
    api_key = os.getenv("EPIST_API_KEY")
    if not api_key:
        print("Error: EPIST_API_KEY not found. Please set it in your .env file.")
        return

    client = epist.Client(api_key=api_key)

    # PLACEHOLDER: Ensure you have a 'sample.mp3' in the 'data' directory.
    # You can configure the file path here.
    file_path = os.path.join(os.path.dirname(__file__), "..", "data", "sample.mp3")
    
    if not os.path.exists(file_path):
        print(f"File not found: {file_path}")
        print("Please place a 'sample.mp3' file in the 'data/' directory.")
        return

    # 2. Upload
    print(f"Uploading {file_path}...")
    file = client.upload(file_path)
    print(f"File uploaded. ID: {file.id}")

    # 3. Index
    print("Creating index...")
    index = client.index.create([file.id])
    print(f"Index created. ID: {index.id}")

    # 4. Polling
    print("Waiting for index to be ready...")
    # Poll client.index.get(index.id) until .status == "ready"
    while True:
        index = client.index.get(index.id)
        if index.status == "ready":
            print("Index is ready!")
            break
        
        print(f"Status: {index.status}. Waiting 2 seconds...")
        time.sleep(2)

    # 5. Query
    query_text = "What is this recording about?"
    print(f"\nQuerying: '{query_text}'")
    response = index.query(query_text)

    # 6. Response Object matches
    # - .text (The string answer)
    # - .citations (A list of dicts: [{'start': 10.5, 'end': 15.2, 'confidence': 0.98}])

    print("\n--- Answer ---")
    print(response.text)

    if response.citations:
        first_citation = response.citations[0]
        print(f"\n--- First Citation ---")
        # Assuming citations are dicts or objects with get/access
        print(f"Start: {first_citation.get('start')}s")
        print(f"End: {first_citation.get('end')}s")
    else:
        print("\nNo citations found.")

if __name__ == "__main__":
    main()
