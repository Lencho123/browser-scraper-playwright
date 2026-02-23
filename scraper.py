import json
import time
from playwright.sync_api import sync_playwright

def scrape_fb_comments(post_url):
    output_file = "fb_comments_pw.jsonl"
    
    with sync_playwright() as p:
        # Launch browser (headless=False lets the interviewer see it working)
        browser = p.chromium.launch(headless=False) 
        context = browser.new_context(viewport={'width': 1280, 'height': 800})
        page = context.new_page()

        print(f"🚀 Navigating to: {post_url}")
        page.goto(post_url)

        # 1. Handle "Allow all cookies" or "Login" popups if they appear
        try:
            # Wait for and click "Allow all cookies" if it pops up (common in some regions)
            page.get_by_role("button", name="Allow all cookies").click(timeout=3000)
        except:
            pass

        # 2. Scroll down to load more comments
        print("⏳ Scrolling to load comments...")
        for _ in range(2):
            page.mouse.wheel(0, 1000)
            time.sleep(2)

        # 3. Target Comment Elements
        # Facebook uses complex classes. We look for the main comment container.
        # This selector targets the text inside comments specifically.
        comment_elements = page.locator('div[role="article"]')
        
        count = 0
        print(f"📝 Found {comment_elements.count()} potential comment blocks.")
        print(comment_elements)
        with open(output_file, 'a', encoding='utf-8') as f:
            for i in range(comment_elements.count()):
                try:
                    element = comment_elements.nth(i)
                    
                    # Extract text - looking for the span containing the comment
                    # Facebook comments are usually inside a div with dir="auto"
                    text = element.locator('div[dir="auto"]').first.inner_text()
                    
                    if text:
                        record = {
                            "comment_id": f"pw_{int(time.time())}_{i}", # Generated ID
                            "post_id": post_url.split('/')[-1], # Extracting ID from URL
                            "comment_text": text.strip()
                        }
                        f.write(json.dumps(record, ensure_ascii=False) + "\n")
                        count += 1
                except:
                    continue

        print(f"✅ Finished! Collected {count} comments.")
        print(f"📂 Data saved to: {output_file}")
        
        # Keep browser open for 5 seconds so they see the result
        time.sleep(5)
        browser.close()

if __name__ == "__main__":
    # Use a public post URL for the demo
    # Example: A post from a major news organization
    DEMO_POST = "https://web.facebook.com/AbdiiSabaaFb/posts/pfbid02QdKfzqEQ8ydz1gA4gexkhB5rvSdVE5mA8TnweWjw7WyydvyUJhaHuCCemRDCSboLl" 
    
    # Let the user input a URL during the interview to be flexible
    target = input("Enter FB Post URL (or press Enter for demo): ")
    if not target:
        target = DEMO_POST
        
    scrape_fb_comments(target)