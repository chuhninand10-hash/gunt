p = "/home/aeromacho/gunt-site/index.html"
s = open(p).read()
old = s[s.index("async function buy("):]
new = """async function buy(id, sid, amt) {
  if (!sg) { log("Сначала войдите в кошелёк!"); return; }
  const names = {1: "Нейросети (ChatGPT / Claude)", 2: "Маркетплейсы (Сертификат)", 3: "Игры и P2P пополнение"};
  const contact = prompt("Введите ваш @username в Telegram или E-mail для выдачи заказа:");
  if (!contact) return;
  try {
    const v = ethers.parseEther(String(amt));
    log("1/2 Одобрение " + amt.toLocaleString() + " GUNT...");
    await (await tk.connect(sg).approve(R, v)).wait();
    log("2/2 Оплата услуги в сети Base...");
    const tx = await rt.payService(id, sid, v, ref);
    await tx.wait();
    const botUrl = "https://gunt-bot" + ".chuhnin-and10.workers.dev";
    await fetch(botUrl, {
      method: "POST",
      headers: {"Content-Type": "application/json"},
      body: JSON.stringify({service: names[id] || "Услуга #" + id, contact, amount: amt.toLocaleString(), tx: tx.hash})
    });
    log("Оплачено! Заявка отправлена оператору в Telegram. Хэш: " + tx.hash);
    await upd();
  } catch (e) { log("Ошибка оплаты: " + (e.reason || e.message)); }
}\n"""
open(p, "w").write(s.replace(old, new))
print("OK: Telegram-бот встроен в витрину!")

