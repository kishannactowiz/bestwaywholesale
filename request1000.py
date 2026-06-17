import requests
from concurrent.futures import ThreadPoolExecutor, as_completed
from collections import Counter
import threading
import json


URL = "https://www.bestwaywholesale.co.uk/bread-cakes"
TOTAL_REQUESTS = 1500
MAX_THREADS = 10

headers = {
    'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7',
    'Accept-Language': 'en-US,en;q=0.9',
    'Cache-Control': 'max-age=0',
    'Connection': 'keep-alive',
    'Referer': 'https://www.bestwaywholesale.co.uk/bread-cakes',
    'Sec-Fetch-Dest': 'document',
    'Sec-Fetch-Mode': 'navigate',
    'Sec-Fetch-Site': 'same-origin',
    'Sec-Fetch-User': '?1',
    'Upgrade-Insecure-Requests': '1',
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/149.0.0.0 Safari/537.36',
    'sec-ch-ua': '"Google Chrome";v="149", "Chromium";v="149", "Not)A;Brand";v="24"',
    'sec-ch-ua-mobile': '?0',
    'sec-ch-ua-platform': '"Windows"',
    # 'Cookie': 'PHPSESSID=8saqp13cd1jqaccee43liru1fe; unbxd_depot=804; SERVERID=web-01; CookieControl={"necessaryCookies":["unbxd.visit","unbxd_depot","SERVERID","christmaswidgetclosed"],"optionalCookies":{"analytics":"accepted"},"statement":{},"consentDate":1781606768015,"consentExpiry":365,"interactedWith":true,"user":"ADE793B9-2CF1-478F-A7C4-AAEE7F7BB007"}; optimizelyEndUserId=oeu1781606768313r0.7537397191558243; _cs_mk=0.18818511428904938_1781606768424; _ga=GA1.3.481381506.1781606768; _gid=GA1.3.463318473.1781606768; _cs_c=0; unbxd.userId=uid-1781606768933-8468; _hjSessionUser_2541033=eyJpZCI6IjU3MDYyOWVjLTAzNmMtNWQ3Ni1hZmZlLTViNjY5NzY4YzQwMiIsImNyZWF0ZWQiOjE3ODE2MDY3Njg4MjIsImV4aXN0aW5nIjp0cnVlfQ==; _hjSession_2541033=eyJpZCI6ImYyZjU2ZTgwLWI5YTctNGIyZS1iYzY1LTkxZGVmOThiNjAzNSIsImMiOjE3ODE2OTM4NzU0MjQsInMiOjAsInIiOjAsInNiIjowLCJzciI6MCwic2UiOjAsImZzIjowLCJzcCI6MH0=; unbxd.visit=repeat; unbxd.visitId=visitId-1781693876145-43247; num_results=100; _dc_gtm_UA-30540227-1=1; _gat_UA-30540227-1=1; optimizelySession=1781694630091; _cs_cvars=%7B%222%22%3A%5B%22Page%20type%22%2C%22Category%203%20Listing%20Page%20%20Bread%20and%20Cakes%20%3E%20Bread%20and%20Morning%20Goods%20%3E%20Bread%22%5D%2C%223%22%3A%5B%22Page%20title%22%2C%22Baker%20Street%20White%20Sliced%20550g%20%20Bestway%22%5D%2C%224%22%3A%5B%22Account%20type%22%2C%22Guest%22%5D%2C%225%22%3A%5B%22Number%20Products%20in%20basket%22%2C%220%22%5D%7D; _cs_id=5a68af66-3604-a46d-acbd-7a8ac6311812.1781606768.6.1781694630.1781693876.1.1815770768631.1.x; _cs_s=9.0.U.9.1781696430126; _ga_SYMDX381EQ=GS2.3.s1781694630$o1$g0$t1781694630$j60$l0$h0',
}

# with open("chrome.txt", "r", encoding="utf-8") as f:
#     USER_AGENTS = [line.strip() for line in f if line.strip()]
status_counter = Counter()

# Used to save only one successful response
save_lock = threading.Lock()
saved = False

def make_request(i):
    global saved
    try:
        response = requests.get(URL, headers=headers, timeout=10)
        print(f"Request {i}: {response.status_code}")
        # Save only the FIRST 200 response
        if response.status_code == 200:
            with save_lock:
                if not saved:
                    with open("response.html", "w", encoding="utf-8") as f:
                        f.write(response.text)
                        # json.dump(response.json(), f, ensure_ascii=False, indent=4)
                    print(f"\n✓ Saved file from Request {i} into response\n")
                    saved = True
        return response.status_code
    except Exception as e:
        print(f"Request {i}: ERROR - {e}")
        return "ERROR"
with ThreadPoolExecutor(max_workers=MAX_THREADS) as executor:
    futures = [executor.submit(make_request, i) for i in range(1, TOTAL_REQUESTS + 1)]
    for future in as_completed(futures):
        status = future.result()
        status_counter[status] += 1
print("\n" + "=" * 50)
print("FINAL STATUS CODE COUNT")
print("=" * 50)
for status, count in sorted(status_counter.items(), key=lambda x: str(x[0])):
    print(f"Status {status}: {count}")
print("\nSummary:")
print(f"200 Count: {status_counter[200]}")
print(f"403 Count: {status_counter[403]}")
print(f"Total Requests Sent: {TOTAL_REQUESTS}")
print(f"Total Responses Received: {sum(status_counter.values())}")
