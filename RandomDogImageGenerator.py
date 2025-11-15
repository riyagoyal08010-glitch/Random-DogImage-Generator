import requests
import webbrowser

URL = "https://dog.ceo/api/breeds/image/random"

response = requests.get(URL)

if response.status_code == 200 :
    data = response.json()
    Imageurl = data["message"]
    webbrowser.open(Imageurl)
else:
    print(f"Error : {response.status_code}")


