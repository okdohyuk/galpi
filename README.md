# 갈피 소개 사이트

https://pages.y7k.kr/galpi/ 에 GitHub Pages로 올리는 정적 사이트다. 빌드 과정과 외부 스크립트, 글꼴, 분석 도구가 없다.

| 경로 | 내용 |
| --- | --- |
| `/` | 앱 소개 |
| `/support/` | 문의와 도움말 |
| `/privacy/` | 개인정보 처리방침. 앱에 든 `PrivacyPolicy.txt`가 바뀌면 함께 고친다. |
| `/404.html` | 없는 주소 안내. 프로젝트 경로 아래 어디서든 쓰이므로 링크는 `/galpi/`로 시작한다. |

페이지를 고친 뒤 `python3 -I .github/tests/test_site.py`로 확인한다. 사이트에는 빌드가 없으므로(`.nojekyll`) 테스트는 손으로 돌린다.

- 색, 간격, 모서리는 갈피 앱의 `DesignSystem/tokens.json`을 따른다. `memo` 색은 내 메모에만, `accent`는 누를 수 있는 것에만 쓴다.
- 화면 이미지는 실제 앱을 찍은 것이다.
- 페이지를 고치면 `sitemap.xml`의 날짜도 바꾼다.
- 자주 묻는 질문을 고치면 `index.html` 위쪽의 `FAQPage` 데이터도 같은 문장으로 맞춘다.
- 예전 주소 `pages.y7k.kr/galpi-support/`는 이 사이트로 넘긴다. App Store에 등록된 주소가 남아 있을 수 있으므로 지우지 않는다.
