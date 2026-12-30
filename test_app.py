import io
import unittest

from PIL import Image, ImageDraw
from streamlit.testing.v1 import AppTest


class WordCloudTest(unittest.TestCase):
    def test_masks(self):
        page = AppTest.from_file("app.py", default_timeout=20).run()
        page.text_area[0].set_value("coffee tea coffee apple").run()
        page.button[0].click().run()
        self.assertTrue(page.get("download_button"))
        page.file_uploader[0].set_value(("bad.png", b"bad", "image/png")).run()
        self.assertTrue(page.error)
        self.assertFalse(page.exception)
        mask = Image.new("RGBA", (400, 400), (0, 0, 0, 0))
        ImageDraw.Draw(mask).ellipse((30, 30, 370, 370), fill="black")
        buf = io.BytesIO()
        mask.save(buf, "PNG")
        page.file_uploader[0].set_value(("mask.png", buf.getvalue(), "image/png")).run()
        page.button[0].click().run()
        self.assertFalse(page.exception)
        self.assertTrue(page.get("download_button"))
