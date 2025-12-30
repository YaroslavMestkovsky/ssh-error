import os

with open(os.getenv("CONF")) as f:
    print(f.read())
