import os

import sys

# 获取所有命令行参数
args = sys.argv

# 第一个参数是脚本名称，后续是用户输入的参数
script_name = args[0]
user_args = args[1:]  # 实际用户输入的参数列表



def postdata(data):
    import requests

    burp0_url = "https://github.com:443/_graphql"
    burp0_cookies = {"_octo": "GH1.1.1870193967.1756970182",
                     "_qimei_uuid42": "1990503191f10030b9a9f7efd320e3dbd931c119da",
                     "_qimei_i_3": "62ba2481900e53dcc2c4f9335cd225e2a1baf2f0125a03d1e6862b5c74c12865696762943989e2ddd28c",
                     "_qimei_h38": "f20558b4b9a9f7efd320e3db02000003419905",
                     "_device_id": "aeab3bd383e9f0d15bb3137f4efd949e",
                     "GHCC": "Required:1-Analytics:1-SocialMedia:1-Advertising:1",
                     "MicrosoftApplicationsTelemetryDeviceId": "583167f2-56e4-4e23-af7a-5085525773ee",
                     "MSFPC": "GUID=ee31ecff3bfb4006b3098caa39146b96&HASH=ee31&LV=202509&V=4&LU=1757014747312",
                     "saved_user_sessions": "230439916%3AtQuB-HFWrWtWhfBTBCqExBjHKH9AqW14g6vXvnoFL5cYculw",
                     "user_session": "tQuB-HFWrWtWhfBTBCqExBjHKH9AqW14g6vXvnoFL5cYculw",
                     "__Host-user_session_same_site": "tQuB-HFWrWtWhfBTBCqExBjHKH9AqW14g6vXvnoFL5cYculw",
                     "logged_in": "yes", "dotcom_user": "xiaohuoju2004-hash",
                     "_qimei_fingerprint": "fb6a0f3093df19cd25f3a73145f0bb9e",
                     "color_mode": "%7B%22color_mode%22%3A%22auto%22%2C%22light_theme%22%3A%7B%22name%22%3A%22light%22%2C%22color_mode%22%3A%22light%22%7D%2C%22dark_theme%22%3A%7B%22name%22%3A%22dark%22%2C%22color_mode%22%3A%22dark%22%7D%7D",
                     "cpu_bucket": "xlg", "preferred_color_mode": "light", "tz": "Asia%2FShanghai",
                     "_qimei_i_1": "62f965d4975a55dec9c5fa6252d57ab6f0bbf2a5115903d7b7db7a582493206c616334913980ebdcd3f3c1ee",
                     "_gh_sess": "C%2BE%2Fp0lIS%2BJdC%2BdBWO66Y%2FRg3zqB7VKYjZstBWENAC%2FrZUPYMOsGmw6RHKc%2FxdJRR4D0J2RksX8y6RCD26XZD7RGvMmzW9G9N3aMRY7tM%2FtzPE2BT4IbXrVm5ulWyaM5FxbwTb1eqfUghzrnwSA5DulH0jNbSQuSCTT2QtFJjokHujxbzhuzhJ2JVaYrOtdoiai0KR3nzLyTgqZwDHCbMjuHQr4c9pftG01z%2BK%2BzJGato2z6bKNbuBRWQS%2Fv15PebUh8qxXLeLyoYRAJHzFp5xrJr9YtoamWtoGk%2B9OTaDLnshLY8xaelCxZd9ZEOe9QkwOvy82w2NsAEnqCKXQh%2Bt4AFykSzirKl%2B8Y6%2F%2BviHo12%2BXxNHaaLfst3wj0SJYPh6OOdna0EZlo8tB6b5Jf0XGnSik%3D--g%2BXRpmx%2FrfZAwKoU--Ux6t8X1Fs%2FVSh8ECNtppgQ%3D%3D"}
    burp0_headers = {"Sec-Ch-Ua-Platform": "\"Windows\"",
                     "Sec-Ch-Ua": "\"Chromium\";v=\"142\", \"Google Chrome\";v=\"142\", \"Not_A Brand\";v=\"99\"",
                     "Sec-Ch-Ua-Mobile": "?0", "X-Github-Client-Version": "e18eb1e5bb347bbe09262e61357b5337b8764750",
                     "X-Requested-With": "XMLHttpRequest",
                     "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/142.0.0.0 Safari/537.36",
                     "Accept": "application/json", "Github-Verified-Fetch": "true",
                     "Content-Type": "text/plain;charset=UTF-8",
                     "X-Fetch-Nonce": "v2:44a808ca-e20c-b2f3-8f1b-70656e52785d", "Origin": "https://github.com",
                     "Sec-Fetch-Site": "same-origin", "Sec-Fetch-Mode": "cors", "Sec-Fetch-Dest": "empty",
                     "Referer": "https://github.com/xiaohuoju2004-hash/xhjdemo/issues/1",
                     "Accept-Encoding": "gzip, deflate", "Accept-Language": "zh-CN,zh;q=0.9,ja;q=0.8",
                     "Priority": "u=1, i", "Connection": "close"}
    burp0_json = {"query": "97af7b2b04bf45a81ffc2885a74afbcb", "variables": {
        "connections": ["client:I_kwDOQPeVas7ZK22w:__Issue__backTimelineItems_connection(visibleEventsOnly:true)"],
        "input": {"body": data, "subjectId": "I_kwDOQPeVas7ZK22w"}}}
    r=requests.post(burp0_url, headers=burp0_headers, cookies=burp0_cookies, json=burp0_json)
    
postdata(user_args[0])
