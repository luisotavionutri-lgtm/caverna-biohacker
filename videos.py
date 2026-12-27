"""Lê o canal todo dia (GitHub Actions) e grava os 3 vídeos longos mais recentes:
content/canal.json  todo dia: avisa a tarefa dos artigos que há vídeo novo (o tema dele vira prioridade)
content/videos.json seg, qua e sex, ou com --site: é o bloco "No canal do Luis" da página inicial"""
import json, re, sys, urllib.request
from datetime import datetime, timezone
import xml.etree.ElementTree as ET
from pathlib import Path

FEED = "https://www.youtube.com/feeds/videos.xml?playlist_id=UULF9Q_czDQ4YNEcSjsEUUXNQg"  # UULF = só vídeos longos, sem Shorts
NS = {"a": "http://www.w3.org/2005/Atom", "m": "http://search.yahoo.com/mrss/", "yt": "http://www.youtube.com/xml/schemas/2015"}


def recentes(xml):
    vs = [{"id": x.findtext("yt:videoId", "", NS), "title": x.findtext("a:title", "", NS).strip(), "date": x.findtext("a:published", "", NS), "desc": x.findtext("m:group/m:description", "", NS)[:600]}
          for x in ET.fromstring(xml).findall("a:entry", NS)]
    vs = [v for v in vs if re.fullmatch(r"[\w-]{11}", v["id"]) and v["title"]]
    return sorted(vs, key=lambda v: v["date"], reverse=True)[:3]


if __name__ == "__main__":
    vs = recentes(urllib.request.urlopen(FEED, timeout=30).read())
    if len(vs) < 3:
        sys.exit("feed veio incompleto; mantidos os vídeos atuais")
    pasta = Path(__file__).parent / "content"
    grava = lambda nome, dados: (pasta / nome).write_text(json.dumps(dados, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    grava("canal.json", vs)
    if "--site" in sys.argv or datetime.now(timezone.utc).isoweekday() in (1, 3, 5):
        grava("videos.json", [{k: v[k] for k in ("id", "title", "date")} for v in vs])
    print(*(v["date"][:10] + " " + v["title"] for v in vs), sep="\n")
