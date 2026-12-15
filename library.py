import requests as req

res = req.get("https://api.github.com/")

print(res.status_code)  # Print the status code of the response