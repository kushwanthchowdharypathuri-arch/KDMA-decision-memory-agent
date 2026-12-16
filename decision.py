import os, sys, json, urllib.request as u
B = "https://api.hindsight.vectorize.io/v1/default/banks/" + os.environ.get("BANK", "decision-memory")
def call(p, b):
    r = u.Request(B + p, json.dumps(b).encode(), {"Authorization": "Bearer " + os.environ["HINDSIGHT_API_KEY"], "Content-Type": "application/json"})
    return json.load(u.urlopen(r))
t = " ".join(sys.argv[2:])
if sys.argv[1] == "log":
    call("/memories", {"items": [{"content": t}]}); print("Saved")
else:
    print(call("/reflect", {"query": t})["text"])
