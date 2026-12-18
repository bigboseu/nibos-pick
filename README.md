# 니보스 제품 번호찾기 페이지 (nibos-pick)

- 공개 주소: https://nibos-pick.netlify.app
- Netlify 사이트 이름: `nibos-pick` (계정 yude1212@gmail.com, Google 로그인, Public 공개)
- 구성 파일
  - `products.json` — 상품 데이터 원본 (번호·이름·가격·판매처·제휴 링크·검색 키워드)
  - `index.html` — 정적 페이지 (products.json 내용을 `<script id="products-data">` 블록에 주입해 둠)
  - `build.py` — products.json → index.html 주입 스크립트
- 번호 규칙: 01부터 고정 번호. 새 상품은 기존 최대 번호 + 1 (11, 12…)로 `products.json` 배열 끝에 추가.
  페이지는 번호가 큰 상품(최신)부터 위에 보이도록 자동 정렬한다(10 → 01).
- 추가·수정 절차
  1. `products.json` 에 상품 추가 (url 은 쿠팡 파트너스/알리익스프레스 단축링크, store 는 `쿠팡` 또는 `알리익스프레스`)
  2. `python3 build.py` 실행 (검증: `python3 build.py --check`)
  3. `index.html` 과 `products.json` 을 zip 으로 묶어 Netlify 사이트(nibos-pick) 화면의 **Drop new files** 로 업로드 → **Publish new version**
     (zip 안에 두 파일이 루트에 바로 오도록: `zip -j out.zip index.html products.json`)
- 검색: 번호(`01`·`1`·`#01`·`01번`), 상품명·키워드(예: `토스트`, `가습기`), 판매처(`쿠팡`) 모두 즉시 필터링. URL 뒤에 `#01` 을 붙이면 해당 번호로 바로 검색된 상태로 열린다.
- 하단 대가성 문구는 고정 바. Netlify 무료 플랜의 `Powered by Netlify` 배지(우측 하단)와 겹치지 않도록 좁은 화면(≤960px)에서는 바의 아래 여백을 68px 두었다.
