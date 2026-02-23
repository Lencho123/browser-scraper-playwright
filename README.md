## 📘 Facebook Comment Scraper (Playwright + Python)
=================================================
- A simple Facebook post comment scraper built using Python and Playwright.
- This script navigates to a Facebook post, scrolls to load comments, extracts visible comments, and saves them into a structured .jsonl file.

# 🚀 Features
-----------
- ✅ Automated browser control using Playwright
- ✅ Handles cookie popup ("Allow all cookies")
- ✅ Scrolls to dynamically load comments
- ✅ Extracts comment text from Facebook post
- ✅ Saves data in JSON Lines (.jsonl) format
- ✅ Generates unique comment IDs
- ✅ Accepts custom Facebook post URL input

🛠️ Tech Stack
-------------
- Python 3.8+
- Playwright (Sync API)
- JSON for structured output

# 📂 Project Structure
--------------------
- .base-folder
- ├── fb_scraper.py          # Main - script
- ├── fb_comments_pw.jsonl   # Output file (generated after running)
- └── README.md              # Project documentation


# 📦 Installation
---------------
- 1️⃣ Clone the Repository
git clone https://github.com/yourusername/fb-comment-scraper.git
cd fb-comment-scraper

- 2️⃣ Create Virtual Environment (Recommended)
python -m venv venv
source venv/bin/activate      # Mac/Linux
venv\Scripts\activate         # Windows

- 3️⃣ Install Dependencies
    pip install playwright
- 4️⃣ Install Playwright Browsers
    playwright install

# ▶️ Usage
---------
- Run the script:
- python fb_scraper.py
- You will be prompted:

# Enter FB Post URL (or press Enter for demo):

- Paste a public Facebook post URL
OR press Enter to use the demo URL

# 📄 Output Format
-----------------
Comments are saved in:
fb_comments_pw.jsonl
Each line contains a JSON object:

# {
  "comment_id": "pw_1700000000_1",
  "post_id": "pfbid02QdKfzqEQ8ydz1gA4gexkhB5rvSdVE5mA8TnweWjw7WyydvyUJhaHuCCemRDCSboLl",
  "comment_text": "This is a sample comment"
# }

# ⚙️ How It Works
----------------
- Launches Chromium browser (non-headless mode)
- Navigates to the target Facebook post
- Attempts to click "Allow all cookies"
- Scrolls page to load comments
- Locates comment containers using:
    div[role="article"]
- Extracts comment text from:
    div[dir="auto"]
- Saves extracted comments into .jsonl file
- Keeps browser open for 5 seconds before closing

# ⚠️ Limitations
--------------
Works best on public posts
Facebook DOM structure changes frequently (selectors may need updates)
Only scrapes currently visible comments (limited scroll depth)
Does not handle login-required content
No pagination handling for deep comment threads

# 🔐 Ethical & Legal Notice
--------------------------
This tool is for educational purposes only
Always comply with Facebook’s Terms of Service
Avoid scraping private or restricted content
Use responsibly and ethically

# 🧪 Demo Mode
-------------
If no URL is provided, the script uses a predefined demo post:

DEMO_POST = "https://web.facebook.com/AbdiiSabaaFb/posts/..."

# 🔧 Possible Improvements
-------------------------
- Add automatic login support
- Implement deeper scrolling / "View more comments" click automation
- Add reply extraction
- Store results in CSV or database
- Add CLI arguments instead of input()
- Add headless mode option
- Add error logging system

# 🧑‍💻 Author: Lencho Lachisa
--------------------------
- Developed for demonstration and interview purposes for Afaan Oromoo Large Language Model.