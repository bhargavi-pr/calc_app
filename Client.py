import requests

data_to_be_sent = {
    'number1':'2.5',
    'number2':'2',
    'process':'div'
}

url = 'http://127.0.0.1:5000/operations'

response = requests.post(url = url, data = data_to_be_sent)

if response.status_code == 200:
    print(response.text)
else:
    print(f'Existing with error code {response.status_code}')