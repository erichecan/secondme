import asyncio
from playwright.async_api import async_playwright
import random

class AmazonBrowser:
    """
    A robust, stealthy browser for Amazon Research using Playwright.
    """
    def __init__(self):
        self.user_agents = [
            "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/119.0.0.0 Safari/537.36",
        ]

    async def fetch_page_content(self, url):
        print(f"[*] AmazonBrowser navigating to: {url[:60]}...")
        async with async_playwright() as p:
            # Launch with strict stealth args
            browser = await p.chromium.launch(headless=True, args=["--no-sandbox", "--disable-blink-features=AutomationControlled"])
            context = await browser.new_context(
                user_agent=random.choice(self.user_agents),
                viewport={"width": 1920, "height": 1080}
            )
            
            page = await context.new_page()
            
            try:
                # Go to page with timeouts and wait for DOM
                await page.goto(url, timeout=30000, wait_until="domcontentloaded")
                
                # Random interaction to prove humanity
                await page.mouse.move(random.randint(100, 500), random.randint(100, 500))
                await page.evaluate("window.scrollTo(0, 400)")
                await asyncio.sleep(2) 
                
                content = await page.content()
                
                # Check for blocking
                if "Type the characters you see below" in await page.inner_text("body"):
                    print("[!] Amazon CAPTCHA detected.")
                    return None
                    
                title = await page.title()
                print(f"    [+] Success. Title: {title[:50]}...")
                return content
                
            except Exception as e:
                print(f"    [!] Navigation failed: {e}")
                return None
            finally:
                await browser.close()

    async def search_products(self, keyword):
        """
        Search for products and return top 3 URLs and Titles.
        """
        search_url = f"https://www.amazon.com/s?k={keyword.replace(' ', '+')}"
        content = await self.fetch_page_content(search_url)
        if not content: return []
        
        # We would parse HTML here with BeautifulSoup if this were a scraping script,
        # but to keep dependencies light, let's try to do it via Playwright selectors in the future.
        # For now, we return the raw content for processing or use page.eval in fetch.
        return content

if __name__ == "__main__":
    # Test
    browser = AmazonBrowser()
    asyncio.run(browser.fetch_page_content("https://www.amazon.com/s?k=monitor+light+bar"))
