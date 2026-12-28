from html.parser import HTMLParser
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[2]


class Document(HTMLParser):
    def __init__(self, path: Path) -> None:
        super().__init__()
        self.tags: list[tuple[str, dict[str, str | None]]] = []
        self.feed(path.read_text(encoding='utf-8'))

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        self.tags.append((tag, dict(attrs)))


class SiteTest(unittest.TestCase):
    def test_mac_is_upcoming_on_intro_and_support(self) -> None:
        # 소개 페이지는 해요체, 지원 페이지는 합니다체라 같은 사실을 각 페이지의 말투로 적는다.
        pages = [('index.html', 'Mac 앱은 출시를 준비하고 있어요.'),
                 ('support/index.html', '<li>Mac: 출시를 준비하고 있습니다</li>')]
        for relative, sentence in pages:
            with self.subTest(page=relative):
                text = (ROOT / relative).read_text(encoding='utf-8')
                self.assertIn(sentence, text)
                self.assertNotIn('<li>Mac: macOS 14 이상</li>', text)

    def test_three_screens_include_responsive_variants(self) -> None:
        document = Document(ROOT / 'index.html')
        images = {a['src']: a for tag, a in document.tags if tag == 'img'}
        for screen in ('cards', 'categories', 'search'):
            with self.subTest(screen=screen):
                path = f'img/iphone-{screen}'
                image = images[path + '.webp']
                self.assertEqual(image['srcset'], f'{path}-480.webp 480w, {path}.webp 780w')
                self.assertEqual(image['loading'], 'lazy')
                self.assertTrue(image['alt'])
                self.assertTrue(all((ROOT / (path + suffix)).is_file() for suffix in ('-480.webp', '.webp')))

    def test_safari_sharing_is_available_and_mac_extension_is_upcoming(self) -> None:
        html = (ROOT / 'index.html').read_text(encoding='utf-8')
        self.assertIn('공유 메뉴를 열고 ‘갈피’를 선택하면 보던 페이지를 담을 수 있어요.', html)
        self.assertIn('Mac용 Chrome 확장은 Mac 앱과 함께 준비하고 있어요.', html)

    def test_missing_page_uses_project_base_from_any_failed_url(self) -> None:
        tags = Document(ROOT / '404.html').tags
        self.assertIn(('meta', {'name': 'robots', 'content': 'noindex'}), tags)
        self.assertIn(('a', {'class': 'button', 'href': '/galpi/'}), tags)
        stylesheet = next(attrs['href'] for tag, attrs in tags if tag == 'link' and attrs['rel'] == 'stylesheet')
        self.assertTrue((ROOT / stylesheet.removeprefix('/galpi/')).is_file())


if __name__ == '__main__':
    unittest.main()
