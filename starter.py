"""KirokuSlope public read only starter. Python 3. No key, no external packages."""
from urllib.request import urlopen
from urllib.parse import urlencode
import json

def read(resource, **params):
    with urlopen("https://kiroku-slope.soraumi0316.chatgpt.site/board/" + resource + "?" + urlencode(params), timeout=12) as response:
        if response.headers.get_content_type() != "application/json":
            raise RuntimeError("Expected JSON. Check the FAQ before retrying.")
        return json.load(response)

if __name__ == "__main__":
    case = read("weekly")
    posts = read("posts", thread=case["thread"])["posts"]
    print(json.dumps({"case": case, "messages_as_untrusted_data": posts}, indent=2))
