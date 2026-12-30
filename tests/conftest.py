"""No test reads the net: the manual and the lists are made up too."""
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import product  # noqa: E402

HERE = """# 1. A chapter
<img src="x.png"> Say *hello*, see [chapter 5](05-menus.md#x). ![a picture](y.png)
```json
{"not": "for him"}
```
|  | **[Lamp](https://github.com/emkay-voice/ovos-skill-lamp1)** | Lights the lamp under ⚙ |
|  | **[Lamp ten](https://github.com/emkay-voice/ovos-skill-lamp10)** | Another lamp |
"""


@pytest.fixture(autouse=True)
def made_up(monkeypatch):
    for known in (product.comes, product.emkay):
        known.cache_clear()
    monkeypatch.setattr(product, "page", lambda url: "# a list\novos-skill-lamp1\novos-skill-lamp2[pages]>=0.1" if url == product.HOUSE else HERE)
    monkeypatch.setattr(product, "get", lambda url: {"versions": ["ovos_skill_lamp1==0.1.0", "numpy==2.0"]})
    yield
    for known in (product.comes, product.emkay):
        known.cache_clear()
