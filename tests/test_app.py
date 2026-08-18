import re
import unittest
from pathlib import Path
from urllib.parse import unquote

from app import app


class SiteSmokeTests(unittest.TestCase):
    def setUp(self):
        app.config.update(TESTING=True)
        self.client = app.test_client()

    def test_public_pages(self):
        for path in ("/", "/cardapio", "/nossa-historia", "/contato"):
            with self.subTest(path=path):
                response = self.client.get(path)
                self.assertEqual(response.status_code, 200)
                self.assertIn(b"Assados Val", response.data)

    def test_support_routes(self):
        self.assertEqual(self.client.get("/robots.txt").status_code, 200)
        self.assertEqual(self.client.get("/sitemap.xml").status_code, 200)
        self.assertEqual(self.client.get("/pagina-inexistente").status_code, 404)

    def test_order_redirects_to_whatsapp(self):
        response = self.client.post(
            "/pedido",
            data={
                "name": "Cliente",
                "item": "Frango assado",
                "day": "Domingo",
                "details": "Retirada",
            },
        )
        self.assertEqual(response.status_code, 303)
        self.assertTrue(response.headers["Location"].startswith("https://wa.me/5511998449198"))

    def test_every_rendered_static_image_exists(self):
        static_root = Path(app.static_folder)
        for route in ("/", "/cardapio", "/nossa-historia", "/contato", "/pagina-inexistente"):
            response = self.client.get(route)
            html = response.get_data(as_text=True)
            sources = re.findall(r'src="/static/([^"?]+)', html)
            self.assertTrue(sources, f"Nenhuma imagem encontrada em {route}")
            for source in sources:
                with self.subTest(route=route, source=source):
                    self.assertTrue((static_root / unquote(source)).is_file())


if __name__ == "__main__":
    unittest.main()
