(() => {
  const b = document.getElementById("push-btn");
  if (!b || !("serviceWorker" in navigator) || !("PushManager" in window)) return; // iPhone: só funciona com o site na tela inicial
  b.hidden = false;
  const post = (m, body) => fetch("/api/push-subscribe", { method: m, headers: { "content-type": "application/json" }, body: JSON.stringify(body) });
  const key = (s) => Uint8Array.from(atob(s.replace(/-/g, "+").replace(/_/g, "/")), (c) => c.charCodeAt(0));
  const label = (on) => (b.textContent = on ? "Desativar avisos de novos artigos" : "Receber aviso de novos artigos");
  navigator.serviceWorker.register("/sw.js").then((r) => r.pushManager.getSubscription()).then((s) => label(!!s));
  b.onclick = async () => {
    try {
      const r = await navigator.serviceWorker.ready;
      const cur = await r.pushManager.getSubscription();
      if (cur) { await post("DELETE", { endpoint: cur.endpoint }); await cur.unsubscribe(); return label(false); }
      if ((await Notification.requestPermission()) !== "granted") return alert("Permita as notificações no navegador para receber os avisos.");
      const pub = await (await fetch("/api/push-key")).text();
      const s = await r.pushManager.subscribe({ userVisibleOnly: true, applicationServerKey: key(pub) });
      await post("POST", s.toJSON());
      label(true);
    } catch { alert("Não foi possível ativar os avisos neste navegador."); }
  };
})();
