import { connectLambda, getStore } from "@netlify/blobs";
import webpush from "web-push";
import { vapid } from "./_vapid.mjs";

const SITE = "https://aprimoramentohumano.netlify.app";
const un = (t) => t.replace(/&amp;/g, "&").replace(/&lt;/g, "<").replace(/&gt;/g, ">").replace(/&quot;/g, '"').replace(/&#x27;|&#39;/g, "'");

// Roda sozinha a cada deploy: compara o feed com os artigos já avisados e envia o push dos novos.
export const handler = async (event) => {
  connectLambda(event);
  const xml = await (await fetch(`${SITE}/feed.xml`)).text();
  const items = [...xml.matchAll(/<item><title>(.*?)<\/title><link>(.*?)<\/link>[\s\S]*?<description>(.*?)<\/description>/g)]
    .map((m) => ({ title: un(m[1]), url: un(m[2]), body: un(m[3]) }));
  if (!items.length) return { statusCode: 200, body: "feed vazio" };

  const seen = getStore("push-cfg");
  const known = await seen.get("notified", { type: "json" });
  const all = items.map((i) => i.url);
  await seen.setJSON("notified", [...new Set([...(known || []), ...all])]);
  if (!known) return { statusCode: 200, body: "primeira execução: feed semeado, nada enviado" };
  const fresh = items.filter((i) => !known.includes(i.url)).slice(0, 5);
  if (!fresh.length) return { statusCode: 200, body: "sem artigo novo" };

  const k = await vapid();
  webpush.setVapidDetails(SITE, k.publicKey, k.privateKey);
  const subs = getStore("push-subs");
  const { blobs } = await subs.list();
  let sent = 0;
  for (const { key } of blobs) {
    const sub = await subs.get(key, { type: "json" });
    if (!sub) continue;
    for (const a of fresh) {
      try {
        await webpush.sendNotification(sub, JSON.stringify({ title: "Novo na Caverna Biohacker", body: a.title, url: a.url }), { TTL: 86400 });
        sent++;
      } catch (err) {
        if (err.statusCode === 404 || err.statusCode === 410) { await subs.delete(key); break; }
      }
    }
  }
  return { statusCode: 200, body: `${fresh.length} artigo(s), ${sent} envio(s)` };
};
