import { vapid } from "./_vapid.mjs";

export default async () => new Response((await vapid()).publicKey, { headers: { "content-type": "text/plain", "cache-control": "public, max-age=3600" } });
