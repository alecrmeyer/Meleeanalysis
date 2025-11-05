import requests

round_ids = [865042, 865043, 865044, 865045, 865046, 865047, 865048, 865049, 865050, 865051, 865052, 865053, 865054, 865055, 865056, 865061, 865062, 865063]

url = "https://melee.gg/Match/GetRoundMatches/"
headers = {
    'accept': 'application/json, text/javascript, */*; q=0.01',
    'accept-language':'en-US,en;q=0.9',
    'content-type':'application/x-www-form-urlencoded; charset=UTF-8',
    'origin':'https://melee.gg',
    'priority':'u=1, i',
    'sec-ch-ua':'"Google Chrome";v="141", "Not?A_Brand";v="8", "Chromium";v="141"',
    'sec-ch-ua-mobile':'?0',
    'sec-ch-ua-platform':'"Windows"',
    'sec-fetch-dest':'empty',
    'sec-fetch-mode':'cors',
    'sec-fetch-site':'same-origin',
    'user-agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/141.0.0.0 Safari/537.36',
    'x-requested-with':'XMLHttpRequest'
}

body = "draw=6&columns%5B0%5D%5Bdata%5D=TableNumber&columns%5B0%5D%5Bname%5D=TableNumber&columns%5B0%5D%5Bsearchable%5D=true&columns%5B0%5D%5Borderable%5D=true&columns%5B0%5D%5Bsearch%5D%5Bvalue%5D=&columns%5B0%5D%5Bsearch%5D%5Bregex%5D=false&columns%5B1%5D%5Bdata%5D=PodNumber&columns%5B1%5D%5Bname%5D=PodNumber&columns%5B1%5D%5Bsearchable%5D=true&columns%5B1%5D%5Borderable%5D=true&columns%5B1%5D%5Bsearch%5D%5Bvalue%5D=&columns%5B1%5D%5Bsearch%5D%5Bregex%5D=false&columns%5B2%5D%5Bdata%5D=Teams&columns%5B2%5D%5Bname%5D=Teams&columns%5B2%5D%5Bsearchable%5D=false&columns%5B2%5D%5Borderable%5D=false&columns%5B2%5D%5Bsearch%5D%5Bvalue%5D=&columns%5B2%5D%5Bsearch%5D%5Bregex%5D=false&columns%5B3%5D%5Bdata%5D=Decklists&columns%5B3%5D%5Bname%5D=Decklists&columns%5B3%5D%5Bsearchable%5D=false&columns%5B3%5D%5Borderable%5D=false&columns%5B3%5D%5Bsearch%5D%5Bvalue%5D=&columns%5B3%5D%5Bsearch%5D%5Bregex%5D=false&columns%5B4%5D%5Bdata%5D=ResultString&columns%5B4%5D%5Bname%5D=ResultString&columns%5B4%5D%5Bsearchable%5D=false&columns%5B4%5D%5Borderable%5D=false&columns%5B4%5D%5Bsearch%5D%5Bvalue%5D=&columns%5B4%5D%5Bsearch%5D%5Bregex%5D=false&order%5B0%5D%5Bcolumn%5D=0&order%5B0%5D%5Bdir%5D=asc&start=0&length=2000&search%5Bvalue%5D=&search%5Bregex%5D=false"
import json
with open("matchup_data.json", "a", encoding="utf-8") as f:
    for round_id in round_ids:
        url = f"https://melee.gg/Match/GetRoundMatches/{round_id}"
        data = requests.post(url, headers=headers, data=body).json()
        json.dump(data, f, indent=4)

