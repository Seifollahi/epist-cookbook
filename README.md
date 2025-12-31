# Epist.ai Cookbook

Recipes for building audio intelligence apps with the Epist SDK.

## Quickstart

1. **Clone the repository:**
   ```bash
   git clone https://github.com/your-org/epist-cookbook.git
   cd epist-cookbook
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Set your API Key:**
   Copy the example environment file and add your `EPIST_API_KEY`:
   ```bash
   cp .env.example .env
   # Edit .env with your actual API key
   ```

4. **Add Audio Data:**
   Place your mp3 files in the `data/` directory.

5. **Run the recipes:**
   Execute the scripts from the root or their respective directories.
   ```bash
   python 01_basics/hello_world.py
   ```

## Recipes

* [01. Hello World](01_basics/hello_world.py) - Basic upload, index, and query flow.
* [02. Deep Search](02_podcasts/deep_search.py) - Searching long-form content and generating timestamped links.
* [03. Action Items](03_meetings/action_items.py) - Extracting tasks and assignees from meeting recordings.
