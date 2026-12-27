"""Grava em content/videos.json os 3 vídeos longos mais recentes do canal (roda seg, qua e sex no GitHub Actions)."""
import json, re, sys, urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

FEED = "https://www.youtube.com/feeds/videos.xml?playlist_id=UULF9Q_czDQ4YNEcSjsEUUXNQg"  # UULF = só vídeos longos, sem Shorts
NS = {"a": "http://www.w3.org/2005/Atom", "yt": "http://www.youtube.com/xml/schemas/2015"}


def recentes(xml):
    vs = [{"id": x.findtext("yt:videoId", "", NS), "title": x.findtext("a:title", "", NS).strip(), "date": x.findtext("a:published", "", NS)}
          for x in ET.fromstring(xml).findall("a:entry", NS)]
    vs = [v for v in vs if re.fullmatch(r"[\w-]{11}", v["id"]) and v["title"]]
    return sorted(vs, key=lambda v: v["date"], reverse=True)[:3]


if __name__ == "__main__":
    vs = recentes(urllib.request.urlopen(FEED, timeout=30).read())
    if len(vs) < 3:
        sys.exit("feed veio incompleto; mantidos os vídeos atuais")
    (Path(__file__).parent / "content/videos.json").write_text(json.dumps(vs, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(*(v["date"][:10] + " " + v["title"] for v in vs), sep="\n")
