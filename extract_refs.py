from html.parser import HTMLParser

class Parser(HTMLParser):
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)

        if tag == "script" and a.get("src"):
            print("SCRIPT:", a["src"])

        elif tag == "link" and a.get("href"):
            print("LINK:", a["href"])

        elif tag == "form":
            print("FORM:",
                  "method=" + a.get("method", "GET"),
                  "action=" + a.get("action", ""))

        elif tag == "input":
            print("INPUT:",
                  "type=" + a.get("type", ""),
                  "name=" + a.get("name", ""),
                  "id=" + a.get("id", ""))

p = Parser()
with open("router_page.html", encoding="utf-8", errors="replace") as f:
    p.feed(f.read())
