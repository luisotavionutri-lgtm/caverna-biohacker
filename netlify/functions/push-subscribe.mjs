import { createHash } from "node:crypto";
import { getStore } from "@netlify/blobs";

const id = (endpoint) => createHash("sha256").update(endpoint).digest("hex");

// POST = inscrever, DELETE = cancelar. Corpo: a PushSubscription (POST) ou {endpoint} (DELETE).
export default async (req) => {
  if (req.method !== "POST" && req.method !== "DELETE") return new Response("method", { status: 405 });
  const raw = await req.text();
  if (raw.length > 4000) return new Response("grande", { status: 413 });
  let b;
  try { b = JSON.parse(raw); } catch { return new Response("json", { status: 400 }); }
  if (typeof b?.endpoint !== "string" || !b.endpoint.startsWith("https://") || b.endpoint.length > 1000) return new Response("endpoint", { status: 400 });
  const s = getStore("push-subs");
  if (req.method === "DELETE") { await s.delete(id(b.endpoint)); return new Response("ok"); }
  if (typeof b.keys?.p256dh !== "string" || typeof b.keys?.auth !== "string") return new Response("keys", { status: 400 });
  await s.setJSON(id(b.endpoint), { endpoint: b.endpoint, keys: { p256dh: b.keys.p256dh, auth: b.keys.auth } });
  return new Response("ok");
};
