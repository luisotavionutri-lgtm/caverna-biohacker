import { getStore } from "@netlify/blobs";
import webpush from "web-push";

// Chaves VAPID geradas uma vez e guardadas no Blobs: dispensa variável de ambiente.
export async function vapid() {
  const s = getStore("push-cfg");
  let k = await s.get("vapid", { type: "json" });
  if (!k) {
    k = webpush.generateVAPIDKeys();
    await s.setJSON("vapid", k);
  }
  return k;
}
