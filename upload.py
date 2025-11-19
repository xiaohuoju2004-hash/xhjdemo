import os

import sys

# 获取所有命令行参数
args = sys.argv

# 第一个参数是脚本名称，后续是用户输入的参数
script_name = args[0]
user_args = args[1:]  # 实际用户输入的参数列表



def postdata(data):
    cmd = """curl 'https://github.com/_graphql' \
      -H 'accept: application/json' \
      -H 'accept-language: zh-CN,zh;q=0.9,ja;q=0.8' \
      -H 'content-type: text/plain;charset=UTF-8' \
      -b '_octo=GH1.1.1870193967.1756970182; _qimei_uuid42=1990503191f10030b9a9f7efd320e3dbd931c119da; _qimei_i_3=62ba2481900e53dcc2c4f9335cd225e2a1baf2f0125a03d1e6862b5c74c12865696762943989e2ddd28c; _qimei_h38=f20558b4b9a9f7efd320e3db02000003419905; _device_id=aeab3bd383e9f0d15bb3137f4efd949e; GHCC=Required:1-Analytics:1-SocialMedia:1-Advertising:1; MicrosoftApplicationsTelemetryDeviceId=583167f2-56e4-4e23-af7a-5085525773ee; MSFPC=GUID=ee31ecff3bfb4006b3098caa39146b96&HASH=ee31&LV=202509&V=4&LU=1757014747312; saved_user_sessions=230439916%3AtQuB-HFWrWtWhfBTBCqExBjHKH9AqW14g6vXvnoFL5cYculw; user_session=tQuB-HFWrWtWhfBTBCqExBjHKH9AqW14g6vXvnoFL5cYculw; __Host-user_session_same_site=tQuB-HFWrWtWhfBTBCqExBjHKH9AqW14g6vXvnoFL5cYculw; logged_in=yes; dotcom_user=xiaohuoju2004-hash; _qimei_fingerprint=fb6a0f3093df19cd25f3a73145f0bb9e; color_mode=%7B%22color_mode%22%3A%22auto%22%2C%22light_theme%22%3A%7B%22name%22%3A%22light%22%2C%22color_mode%22%3A%22light%22%7D%2C%22dark_theme%22%3A%7B%22name%22%3A%22dark%22%2C%22color_mode%22%3A%22dark%22%7D%7D; cpu_bucket=xlg; preferred_color_mode=light; tz=Asia%2FShanghai; _qimei_i_1=73ef2ed4975a55dec9c5fa6252d57ab6f0bbf2a5115903d7b7db7a582493206c616334913980ebdcd391e5da; _gh_sess=54b%2BHj8iupbKUYg0pnH7h9uXn8CEYZYUo8Cv%2BaLh8gjoQmzqZI7o%2BNB1eR8kL8tJhQ3H3c4okFh00BsyXPNYGE5Dp9Kma3jhS5Uw41cryKYzcwbW9tWVDjLUa%2FeFC0Tqu24z9loOXObEqWMcISQtoTHdDRvtaNPzsGmG2dwWBGtKVDsSl6KnPkrBN5%2Fwt4cf9yr70KDZVOMBIkJCtcERJ9c1X3A0zeiVbCZ9DgpYYMpPB3ZG3o1QMXOiGcRd57RAfZ3U8DmiHenA5%2BEbTLceUb47mRaaJrGp%2Fucpunr%2FHAticwg8sOvoq2RS5SIFFS9Rk9NHLGpOSgjgrInD0rZIzC%2BIGxFROxljrhpsEIDb1rG1dyccSO%2F0SlH6Of9lEBl0j9O6wbKJ0Qjgm%2BV088buJpo1IWjJDI9P0DjlMg1Ol2QQPAe6GylSxrvtpLrn96yrEZO0B6IjX2HnBidT4%2BPN4hQbhOgcArGwD9ZymsfEI3wzOCfa24vRRwQW2pgE0SCrM%2FJgzq%2BRqvy7%2FtBHYyh37LTSesXE8jcz9n%2FAkhw%2BKO7z4U7fy2P4BJXKD9IlWHrdkTvSvzuUh4tWe9Zj2Ak0fg6yjnDB4JiUOuz0LA%2FGBNVBQM7yFyrOe5AWqMgu4ze1DOc%2BfUEkLWRP1Tqj7r%2BU%2FWbP66wyMkOzDvIB6w0tcMe0m%2BXs0nq5oh428rGFSJZdgTja0KEcapeeqzbxv0yzdzpNfwk%3D--9%2B1g7XIF3T5mmdm9--faoQohdMoaSXJHx0f6SExA%3D%3D' \
      -H 'github-verified-fetch: true' \
      -H 'origin: https://github.com' \
      -H 'priority: u=1, i' \
      -H 'referer: https://github.com/xiaohuoju2004-hash/xhjdemo/issues/new' \
      -H 'sec-ch-ua: "Chromium";v="142", "Google Chrome";v="142", "Not_A Brand";v="99"' \
      -H 'sec-ch-ua-mobile: ?0' \
      -H 'sec-ch-ua-platform: "Windows"' \
      -H 'sec-fetch-dest: empty' \
      -H 'sec-fetch-mode: cors' \
      -H 'sec-fetch-site: same-origin' \
      -H 'user-agent: Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/142.0.0.0 Safari/537.36' \
      -H 'x-fetch-nonce: v2:828df2fd-bf20-8ea9-cd58-342387c9baf6' \
      -H 'x-github-client-version: f54405df3a7a5171c1d6961d00c6be279052c38f' \
      -H 'x-requested-with: XMLHttpRequest' \
      --data-raw '{"query":"0198a2c5745a80475b22cd004e1d9672","variables":{"fetchParent":false,"input":{"body":\"""" + data + """\","isDuplicated":false,"issueFields":null,"issueTypeId":null,"parentIssueId":null,"repositoryId":"R_kgDOQPeVag","title":"test"}}}'"""

postdata(user_args[0])
