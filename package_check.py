import requests

r = requests.get("https://www.python.org", timeout=10)
print(r.status_code)
print(b"Python" in r.content)

name = "Python Learner"
print(f"Hello, {name}!")
name = "FLM Learner"
print(name)
