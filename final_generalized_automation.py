import asyncio
import sys
from playwright.async_api import async_playwright

async def run_automation(start_url):
    # Proxy configuration
    proxy_server = "http://212.8.249.142:443"
    proxy_username = "lxpbxwt0ep-corp.mobile.res-country-IN-state-1270260-city-1270642-hold-session-session-6a3c25c3572e0"
    proxy_password = "Z7kjBicBCvUmr9PE"
    
    async with async_playwright() as p:
        print(f"[*] Starting automation for: {start_url}")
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
            # Initial Navigation
            await page.goto(start_url, wait_until="networkidle", timeout=60000)
            
            # Phase 1: hittracks.in.net handling
            print("[*] Handling hittracks.in.net flow...")
            try:
                # Step 1: Verify button
                verify_btn = await page.wait_for_selector("text=VERIFY INSTITUTIONAL LIMITS", timeout=20000)
                await verify_btn.click()
                print("  [+] Verification started. Waiting for scan (20s)...")
                await asyncio.sleep(20)
                
                # Step 2: First Continue
                await page.evaluate("window.scrollTo(0, document.body.scrollHeight)")
                await asyncio.sleep(2)
                continue_btn = await page.wait_for_selector("text=CONTINUE", timeout=10000)
                await continue_btn.click()
                
                # Step 3: Second Verify
                verify_btn2 = await page.wait_for_selector("text=click to verify", timeout=20000)
                await verify_btn2.click()
                print("  [+] Waiting for countdown (12s)...")
                await asyncio.sleep(12)
                
                # Step 4: Second Continue
                await page.evaluate("window.scrollTo(0, document.body.scrollHeight)")
                await asyncio.sleep(2)
                continue_btn2 = await page.wait_for_selector("text=Continue", timeout=10000)
                await continue_btn2.click()
            except Exception as e:
                print(f"  [!] Note: hittracks.in.net steps might have been skipped or changed: {e}")

            # Phase 2: krishitalk.com article redirects
            print("[*] Handling article redirects...")
            for i in range(3): # Try up to 3 article pages
                try:
                    await page.wait_for_load_state("networkidle", timeout=15000)
                    await asyncio.sleep(5)
                    await page.evaluate("window.scrollTo(0, document.body.scrollHeight)")
                    await asyncio.sleep(3)
                    
                    # Look for CONTINUE button
                    btn = await page.wait_for_selector("text=CONTINUE", timeout=10000)
                    await btn.click()
                    print(f"  [+] Clicked CONTINUE on article page {i+1}")
                except:
                    if "vplink.in" in page.url and "Get link" in await page.content():
                        break # Reached the final page
                    print(f"  [!] No CONTINUE button on page {i+1}, checking next state...")

            # Phase 3: Final Link Generation
            print("[*] Handling final link generation...")
            try:
                get_link_btn = await page.wait_for_selector("text=Get link", timeout=45000)
                print("  [+] Waiting for final countdown (10s)...")
                await asyncio.sleep(10)
                await get_link_btn.click()
            except Exception as e:
                print(f"  [!] Final link button not found: {e}")

            # Final Result
            await page.wait_for_load_state("networkidle", timeout=30000)
            final_url = page.url
            print(f"\n[Verified Mark] DESTINATION REACHED: {final_url}")
            return final_url

        except Exception as e:
            print(f"\n[!] Automation failed: {e}")
            return None
        finally:
            await browser.close()

if __name__ == "__main__":
    if len(sys.argv) > 1:
        url = sys.argv[1]
    else:
        url = input("Enter the starting URL: ")
    
    asyncio.run(run_automation(url))
