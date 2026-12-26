"""Offline regression checks for old clients. Run from the assets repo root."""
import unittest
from sync_policy import project, ZERO

URL = "https://danikcn.github.io/stars-connect-assets/downloads/Stars-Connect-Android.apk"


class Policy(unittest.TestCase):
    def test_default(self):
        old = project({})
        self.assertFalse(old['mapDownloadsEnabled'])
        self.assertEqual(old['android'],dict(minimum=ZERO,latest=ZERO,url=""))

    def test_silent(self):
        self.assertEqual(project({"update":{"android":{"latest":"1.0.0","url":URL}}})["android"],
                         dict(minimum=ZERO,latest=ZERO,url=""))

    def test_legacy_thresholds(self):
        for minimum, recommended in [(ZERO,"0.2.0"),("0.2.0","0.2.0"),("0.2.0","0.9.0")]:
            old = project({"update":{"android":dict(minimum=minimum,recommended=recommended,latest="0.10.0",url=URL)}})
            self.assertEqual(old["android"],dict(minimum=minimum,latest=recommended,url=URL))
            self.assertEqual(old["ios"]["latest"],ZERO)

    def test_invalid(self):
        for r in [dict(recommended="2.0.0",latest="1.0.0",url=URL),dict(latest="1.0.0",url="http://example.org")]:
            with self.assertRaises(ValueError):
                project({"update":{"android":r}})

    def test_restricted_legacy(self):
        for rule in [dict(minVersion="0.1.1"),dict(excludeVersions=["0.1.1"])]:
            self.assertFalse(project({"features":{"mapDownload":dict(enabled=True,**rule)}})["mapDownloadsEnabled"])


if __name__=="__main__":
    unittest.main()
