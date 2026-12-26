"""Offline v1 policy tests. Run from the assets repo root."""
import unittest
from check_policy import validate, ZERO

URL = "https://danikcn.github.io/stars-connect-assets/downloads/Stars-Connect-Android.apk"


class Policy(unittest.TestCase):
    def test_default(self):
        validate({})
        validate({"schemaVersion":1})
        with self.assertRaises(ValueError):
            validate({"schemaVersion":2})

    def test_silent(self):
        validate({"update":{"android":{"latest":"1.0.0","url":URL}}})

    def test_thresholds(self):
        for low, prompt in [(ZERO,"0.2.0"),("0.2.0","0.2.0"),("0.2.0","0.9.0")]:
            validate({"update":{"android":dict(minimum=low,recommended=prompt,latest="0.10.0",url=URL)}})

    def test_prompt(self):
        def check(prompt):
            validate({"update":{"android":{"prompt":prompt}}})
        check({})
        check({"style":"compact","repeat":"once","ja":{"title":"新しい星空"},"en":{"message":"Try it"}})
        check({"repeat":"daily","pt-BR":{"retry":"Tentar novamente"}})
        for p in [None,{"repeat":"never"},{"style":"full"},{"en":{"message":"X"*101}},
                  {"en":{"title":"<b>Title</b>"}},{"zh":{}},{"es":{"secondary":3}}]:
            with self.assertRaises(ValueError):
                check(p)

    def test_blank_text(self):
        for blank in [None,"","  ","\t\n","\u3000"]:
            prompt={"repeat":blank,"style":blank,"ja":{"title":"有効"},
                    "en":dict.fromkeys(["title","message","primary","secondary","retry"],blank)}
            rule=dict(minimum=blank,recommended=blank,latest=blank,url=blank,prompt=prompt)
            data={"background":blank,"icon":blank,"update":{"android":rule},"disabledLevels":[2],
                  "features":{"mapDownload":{"enabled":False,"minVersion":blank,"excludeVersions":[blank," 0.1.1 "]}}}
            self.assertEqual(validate(data),[])
            rule["minimum"]=" 0.2.0 "
            self.assertEqual(validate(data),["android"])
            rule["url"]=" "+URL+" "
            self.assertEqual(validate(data),[])
            rule["latest"]="0.1.0"
            with self.assertRaises(ValueError):
                validate(data)

    def test_wrong_type(self):
        for d in ({"background":False},{"icon":[]},{"update":{"android":{"latest":False}}},
                  {"update":{"android":{"url":42}}},{"features":{"mapDownload":{"enabled":None}}},
                  {"disabledLevels":""},{"update":{"android":{"prompt":{"en":{"primary":0}}}}}):
            with self.assertRaises(ValueError):
                validate(d)

    def test_invalid(self):
        for r in [dict(recommended="2.0.0",latest="1.0.0",url=URL),dict(latest="1.0.0",url="http://example.org")]:
            with self.assertRaises(ValueError):
                validate({"update":{"android":r}})

    def test_rules(self):
        validate({"features":{"mapDownload":dict(enabled=True,minVersion="0.1.1",excludeVersions=["0.1.2"])}})
        with self.assertRaises(ValueError):
            validate({"features":{"mapDownload":{"enabled":"false"}}})


if __name__=="__main__":
    unittest.main()
