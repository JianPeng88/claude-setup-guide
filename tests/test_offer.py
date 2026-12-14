import importlib.util
from decimal import Decimal
from pathlib import Path
import unittest
from unittest.mock import patch

SOURCE = Path(__file__).resolve().parents[1] / "skills/claude-setup-guide/scripts/check_offer.py"
spec = importlib.util.spec_from_file_location("check_offer", SOURCE)
offer = importlib.util.module_from_spec(spec)
spec.loader.exec_module(offer)

# Synthetic catalogue, with the target in the second position.
CARD = """
<div class="card" id="product2">
  <div><h4 id="product2-name">美国9929精品网络双ISP住宅IP VPS - 精简版</h4></div>
  <span class="price-cls">68.00元</span><span>每月</span>
  <p id="product2-description"><strong>美国洛杉矶机房</strong></p>
  <ul><li>KVM 架构</li><li>1核 CPU</li><li>1G 内存</li>
  <li>10G 高性能NVMe固态 硬盘</li><li>50Mbps 带宽</li>
  <li>1000GB 流量</li><li>1 IPv4 IP</li></ul>
  <a href="cart.php?a=add&amp;pid=65" id="product2-order-button">立即订购</a>
</div>
"""
OTHER = CARD.replace("product2", "product1").replace("精简版", "基础版").replace("pid=65", "pid=66").replace("68.00", "48.00")


class PriceTests(unittest.TestCase):
    def test_only_quote_the_matching_card(self):
        result = offer.quote(OTHER + CARD, Decimal("60"))
        self.assertEqual(result["status"], "over_budget")
        self.assertEqual(result["over_by_cny"], "8.00")

    def test_changed_live_price_and_exact_budget(self):
        result = offer.quote(CARD.replace("68.00", "59.90"), Decimal("59.90"))
        self.assertEqual(result["status"], "within_list_budget")
        self.assertEqual(result["monthly_list_cny"], "59.90")
        self.assertFalse(result["checkout_verified"])

    def test_missing_budget_is_not_approval(self):
        self.assertEqual(offer.quote(CARD, None)["status"], "budget_unknown")

    def test_require_a_unique_offer(self):
        for page in ("", OTHER, CARD + CARD, CARD + OTHER.replace("pid=66", "pid=65")):
            with self.subTest(page=page[:40]), self.assertRaises(ValueError):
                offer.quote(page, Decimal("90"))

    def test_other_location_edition_billing_or_specs_block(self):
        for old, new in (("美国洛杉矶", "日本东京"), ("9929", "4837"),
                         ("精简版", "基础版"), ("每月", "每年"), ("pid=65", "pid=66"),
                         ("10G", "20G"), ("50Mbps", "150Mbps"),
                         ("68.00元", "$7"), ("68.00元", "0元"),
                         ("cart.php?", "https://example.com/cart.php?"),
                         ("立即订购", "售罄"), ("<a href", '<a class="disabled" href')):
            with self.subTest(new=new), self.assertRaises(ValueError):
                offer.quote(CARD.replace(old, new), Decimal("100"))

    def test_failed_fetch_does_not_return_the_historical_price(self):
        with patch.object(offer, "catalogue", side_effect=OSError):
            self.assertEqual(offer.check(Decimal("70"))["status"], "unverified")


if __name__ == "__main__":
    unittest.main()
