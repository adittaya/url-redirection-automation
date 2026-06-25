import asyncio
import sys
from playwright.async_api import async_playwright

async def run_vplink_automation(vplink_url):
    # Specialized Proxy Configuration
    proxy_server = "http://212.8.249.142:443"
    proxy_username = "lxpbxwt0ep-corp.mobile.res-country-IN-state-1270260-city-1270642-hold-session-session-6a3c25c3572e0"
    proxy_password = "Z7kjBicBCvUmr9PE"
    
    async with async_playwright() as p:
        print(f"[*] Starting Specialized VPLINK Automation for: {vplink_url}")
        browser = await p.chromium.launch(headless=True)
        context = await browser.new_context(
            proxy={
                "server": proxy_server,
                "username": proxy_username,
                "password": proxy_password
            },
            user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
        )
        page = await context.new_page()
        
        try:
            # 1. Initial VPLINK Navigation
            print("[Step 1] Navigating to VPLINK...")
            await page.goto(vplink_url, wait_until="networkidle", timeout=60000)
            
            # 2. First Redirection (hittracks.in.net)
            print("[Step 2] Handling hittracks.in.net verification...")
            await page.wait_for_selector("text=VERIFY INSTITUTIONAL LIMITS", timeout=30000)
            await page.click("text=VERIFY INSTITUTIONAL LIMITS")
            print("  [+] Waiting for scan (20s)...")
            await asyncio.sleep(20)
            
            await page.evaluate("window.scrollTo(0, document.body.scrollHeight)")
            await asyncio.sleep(2)
            await page.click("text=CONTINUE")
            
            # 3. Second Redirection (hittracks.in.net page 2)
            print("[Step 3] Handling second verification page...")
            await page.wait_for_selector("text=click to verify", timeout=30000)
            await page.click("text=click to verify")
            print("  [+] Waiting for countdown (12s)...")
            await asyncio.sleep(12)
            
            await page.evaluate("window.scrollTo(0, document.body.scrollHeight)")
            await asyncio.sleep(2)
            await page.click("text=Continue")
            
            # 4. Article Page Loops (krishitalk.com)
            print("[Step 4] Handling article redirection loops...")
            while "krishitalk.com" in page.url:
                print(f"  [*] Processing article: {page.url}")
                await page.wait_for_load_state("networkidle")
                await asyncio.sleep(5)
                await page.evaluate("window.scrollTo(0, document.body.scrollHeight)")
                await asyncio.sleep(5)
                
                try:
                    # Look for the specific CONTINUE button
                    btn = await page.wait_for_selector("text=CONTINUE", timeout=10000)
                    await btn.click()
                    print("  [+] Clicked CONTINUE")
                except:
                    print("  [!] No CONTINUE button found, checking if redirected...")
                    break
            
            # 5. Final VPLINK Get Link
            print("[Step 5] Handling final VPLINK Get Link page...")
            await page.wait_for_selector("text=Get link", timeout=45000)
            print("  [+] Waiting for final countdown (10s)...")
            await asyncio.sleep(10)
            
            get_link_btn = await page.wait_for_selector("text=Get link")
            await get_link_btn.click()
            
            # Final Result Verification
            await page.wait_for_load_state("networkidle", timeout=30000)
            final_url = page.url
            print(f"\n[Verified Mark] VPLINK DESTINATION REACHED: {final_url}")
            return final_url

        except Exception as e:
            print(f"\n[!] VPLINK Automation failed: {e}")
            return None
        finally:
            await browser.close()

if __name__ == "__main__":
    if len(sys.argv) > 1:
        url = sys.argv[1]
    else:
        url = input("Enter the VPLINK URL (e.g., https://vplink.in/GoXHMs): ")
    
    asyncio.run(run_vplink_automation(url))
