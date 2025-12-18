import requests

url = 'https://api.line.me/v2/bot/message/push'
headers = {
    'Content-Type': 'application/json',
    'Authorization': 'Bearer J0oKAoQRtctQlaKo8vm0gmOe9Ltm8yM1T6dv2hqOFT10/zRcXonDpNpHj9A1CbmptZV/3JxJkgW62QHKgfSnOFmDjyQJNL7qagV3a8tknBMu3H4FWUCQswTOcxiTnxRMZzBvPPKeMFukPJppJu3mLwdB04t89/1O/w1cDnyilFU='
}
data = {
    'to': 'U28cd3959fc30296f79f398561c6743ee',
    'messages': [{'type': 'text', 'text': 'お疲れ様です。オフラインを開始しました。'}]
}
response = requests.post(url, headers=headers, json=data)
print(f'Status: {response.status_code}')
print(f'Response: {response.text}')

