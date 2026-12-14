"""Check one public LisaHost listing. Never visit the order link or use cookies."""
import argparse
from decimal import Decimal
from html.parser import HTMLParser
from http.client import HTTPException
import json
import re
from urllib.parse import urljoin
from urllib.request import HTTPRedirectHandler, build_opener

CATALOGUE = "https://lisahost.com/cart.php?gid=12"
ORDER = "https://lisahost.com/cart.php?a=add&pid=65"
NAME = "美国9929精品网络双ISP住宅IPVPS-精简版"
FEATURES = {"KVM架构", "1核CPU", "1G内存", "10G高性能NVMe固态硬盘",
            "50Mbps带宽", "1000GB流量", "1IPv4IP"}
MONEY = r"[0-9]{1,7}(?:\.[0-9]{1,2})?"


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, *args):
        raise ValueError("Unexpected redirect")


def catalogue():
    with build_opener(NoRedirect()).open(CATALOGUE, timeout=15) as response:
        raw = response.read(1_000_001)
        if response.status != 200 or len(raw) > 1_000_000:
            raise ValueError("Unexpected response")
        return raw.decode("utf-8")


class Cards(HTMLParser):
    """Keep fields grouped by product. Never infer the SKU from display order."""

    def __init__(self):
        super().__init__()
        self.cards = []
        self.depth = 0
        self.field = None

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "div":
            if not self.depth and re.fullmatch(r"product\d+", attrs.get("id") or ""):
                self.card = dict(name=[], price=[], cycle=[], location=[], features=[],
                                 orders=[], available=True)
                self.depth = 1
            elif self.depth:
                self.depth += 1
        if not self.depth:
            return
        classes = (attrs.get("class") or "").split()
        if "disabled" in classes or "disabled" in attrs or attrs.get("aria-disabled") == "true":
            self.card["available"] = False
        if tag == "a":
            self.card["orders"].append(urljoin(CATALOGUE, attrs.get("href") or ""))
        if self.field is None:
            key = {"h4": "name", "li": "features", "p": "location",
                   "span": "price" if "price-cls" in classes else "cycle"}.get(tag)
            if key:
                self.field = (tag, key, [])

    def handle_data(self, data):
        if self.depth and re.search(r"售[罄完]|缺货|无库存|已下架|out of stock|sold out", data, re.I):
            self.card["available"] = False
        if self.field:
            self.field[2].append(data)

    def handle_endtag(self, tag):
        if self.field and tag == self.field[0]:
            _, key, chunks = self.field
            self.card[key].append("".join("".join(chunks).split()))
            self.field = None
        if tag == "div" and self.depth:
            self.depth -= 1
            if not self.depth:
                self.cards.append(self.card)
                self.field = None


def quote(html, ceiling):
    parser = Cards()
    parser.feed(html)
    parser.close()
    matches = [c for c in parser.cards if NAME in c["name"] or ORDER in c["orders"]]
    if parser.depth or len(matches) != 1:
        raise ValueError("No unique complete listing")
    card = matches[0]
    if not (card["name"] == [NAME] and card["orders"] == [ORDER] and card["available"]
            and len(card["location"]) == 1 and card["location"][0].startswith("美国洛杉矶机房")
            and FEATURES == set(card["features"][:7]) and card["cycle"] == ["每月"]
            and len(card["price"]) == 1 and re.fullmatch(MONEY + "元", card["price"][0])):
        raise ValueError("Listing changed or unavailable")
    monthly = Decimal(card["price"][0][:-1])
    if monthly <= 0:
        raise ValueError("Invalid price")
    over = None if ceiling is None else max(Decimal("0"), monthly - ceiling)
    status = "budget_unknown" if over is None else "over_budget" if over else "within_list_budget"
    return {"status": status, "pid": 65, "monthly_list_cny": f"{monthly:.2f}",
            "over_by_cny": None if over is None else f"{over:.2f}", "checkout_verified": False}


def check(ceiling):
    try:
        return quote(catalogue(), ceiling)
    except (OSError, HTTPException, ValueError):
        return {"status": "unverified", "checkout_verified": False}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--budget", help="User's monthly VPS ceiling, in CNY")
    args = parser.parse_args()
    if args.budget is not None and not re.fullmatch(MONEY, args.budget):
        parser.error("Invalid monthly budget")
    result = check(None if args.budget is None else Decimal(args.budget))
    print(json.dumps(result))
    return {"within_list_budget": 0, "unverified": 1, "over_budget": 3, "budget_unknown": 4}[result["status"]]


if __name__ == "__main__":
    raise SystemExit(main())
