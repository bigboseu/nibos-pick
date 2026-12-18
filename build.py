#!/usr/bin/env python3
"""products.json 을 index.html 안의 데이터 블록에 주입한다.

사용법:
    python3 build.py            # products.json -> index.html 반영
    python3 build.py --check    # 반영 없이 검증만

새 상품 추가 방법:
    products.json 의 "products" 배열 끝에 새 상품을 추가한다.
    "number" 는 기존 최대 번호 + 1 (예: "11"), "url" 은 제휴 단축링크.
    그다음 build.py 를 실행하고 nibos-link-page 폴더를 Netlify 에 다시 배포한다.
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DATA_FILE = ROOT / "products.json"
HTML_FILE = ROOT / "index.html"
PATTERN = re.compile(
    r'(<script id="products-data" type="application/json">)(.*?)(</script>)',
    re.DOTALL,
)


def main() -> int:
    data = json.loads(DATA_FILE.read_text(encoding="utf-8"))
    products = data["products"]
    numbers = [p["number"] for p in products]
    assert len(numbers) == len(set(numbers)), "중복된 상품 번호가 있습니다"
    for p in products:
        for key in ("number", "name", "store", "url"):
            assert p.get(key), f"상품 {p.get('number')} 에 {key} 가 없습니다"
    payload = json.dumps(
        {"updatedAt": data.get("updatedAt", ""), "products": products},
        ensure_ascii=False,
        separators=(",", ":"),
    )
    html = HTML_FILE.read_text(encoding="utf-8")
    if not PATTERN.search(html):
        print("index.html 에서 products-data 블록을 찾지 못했습니다", file=sys.stderr)
        return 1
    if "--check" in sys.argv:
        embedded = json.loads(PATTERN.search(html).group(2))
        if embedded["products"] != products:
            print("index.html 이 products.json 과 다릅니다")
            return 1
        print(f"ok: {len(products)} products in sync")
        return 0
    # `</script>` 가 JSON 안에 들어가지 않도록 이스케이프
    payload = payload.replace("</", "<\\/")
    new_html = PATTERN.sub(lambda m: m.group(1) + payload + m.group(3), html, count=1)
    HTML_FILE.write_text(new_html, encoding="utf-8")
    print(f"ok: injected {len(products)} products into index.html")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
