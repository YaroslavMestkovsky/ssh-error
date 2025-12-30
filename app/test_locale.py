import locale
import sys
import os

print("Locale preferred encoding:", locale.getpreferredencoding())
print("sys.stdout.encoding:", sys.stdout.encoding)
print("sys.stdin.encoding:", sys.stdin.encoding)
print("LC_ALL:", os.environ.get("LC_ALL"))
print("LANG:", os.environ.get("LANG"))
print("Environment keys:", [k for k in os.environ.keys() if "LANG" in k or "LC_" in k])
