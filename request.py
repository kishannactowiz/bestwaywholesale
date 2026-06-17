import requests
def page_request(BASE_URL):

    payload = {}
    headers = {
    'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7',
    'Accept-Language': 'en-US,en;q=0.9',
    'Connection': 'keep-alive',
    'Referer': 'https://www.bestwaywholesale.co.uk/',
    'Sec-Fetch-Dest': 'document',
    'Sec-Fetch-Mode': 'navigate',
    'Sec-Fetch-Site': 'same-origin',
    'Sec-Fetch-User': '?1',
    'Upgrade-Insecure-Requests': '1',
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/149.0.0.0 Safari/537.36',
    'sec-ch-ua': '"Google Chrome";v="149", "Chromium";v="149", "Not)A;Brand";v="24"',
    'sec-ch-ua-mobile': '?0',
    'sec-ch-ua-platform': '"Windows"',
    'Cookie': 'PHPSESSID=8saqp13cd1jqaccee43liru1fe; unbxd_depot=804; SERVERID=web-01; CookieControl={"necessaryCookies":["unbxd.visit","unbxd_depot","SERVERID","christmaswidgetclosed"],"optionalCookies":{"analytics":"accepted"},"statement":{},"consentDate":1781606768015,"consentExpiry":365,"interactedWith":true,"user":"ADE793B9-2CF1-478F-A7C4-AAEE7F7BB007"}; optimizelyEndUserId=oeu1781606768313r0.7537397191558243; _cs_mk=0.18818511428904938_1781606768424; _ga=GA1.3.481381506.1781606768; _gid=GA1.3.463318473.1781606768; _cs_c=0; _hjSession_2541033=eyJpZCI6IjJhZjlmNmUxLWM3ZTAtNDZkOS1hNmExLTRhNWY4MzNiZTg3NiIsImMiOjE3ODE2MDY3Njg4MjQsInMiOjAsInIiOjAsInNiIjowLCJzciI6MCwic2UiOjAsImZzIjoxLCJzcCI6MH0=; unbxd.userId=uid-1781606768933-8468; _hjSessionUser_2541033=eyJpZCI6IjU3MDYyOWVjLTAzNmMtNWQ3Ni1hZmZlLTViNjY5NzY4YzQwMiIsImNyZWF0ZWQiOjE3ODE2MDY3Njg4MjIsImV4aXN0aW5nIjp0cnVlfQ==; unbxd.visit=repeat; unbxd.visitId=visitId-1781608854647-47548; num_results=60; _dc_gtm_UA-30540227-1=1; _gat_UA-30540227-1=1; optimizelySession=1781609680320; _cs_cvars=%7B%222%22%3A%5B%22Page%20type%22%2C%22Homepage%20%20Guest%22%5D%2C%223%22%3A%5B%22Page%20title%22%2C%22UK%20Cash%20and%20Carry%20%20Food%20Drink%20Foodservice%20and%20Pet%20%20Bestway%22%5D%2C%224%22%3A%5B%22Account%20type%22%2C%22Guest%22%5D%2C%225%22%3A%5B%22Number%20Products%20in%20basket%22%2C%220%22%5D%7D; _cs_id=5a68af66-3604-a46d-acbd-7a8ac6311812.1781606768.1.1781609680.1781606768.1.1815770768631.1.x; _cs_s=28.0.U.9.1781611480598; _ga_SYMDX381EQ=GS2.3.s1781609680$o1$g0$t1781609680$j60$l0$h0; unbxd_depot=804'
    }

    response = requests.request("GET", BASE_URL, headers=headers, data=payload)

    print(response.status_code)
    if response.status_code==200:
        return response.text 
    else:
        print("error!!!")
