# One web request, and what comes back besides the page
# pip install requests   (already there in Colab)

import requests

response = requests.get("https://example.com", timeout=10)

print("status:      ", response.status_code)                 # 200 = here it is
print("server:      ", response.headers.get("Server"))       # the program that answered
print("content type:", response.headers.get("Content-Type"))
print("size:        ", len(response.text), "characters")
print("page title:  ", response.text.split("<title>")[1].split("</title>")[0])
