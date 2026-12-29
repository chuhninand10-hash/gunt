export default {
  async fetch(request, env) {
    const headers = {
      "Access-Control-Allow-Origin": "*",
      "Access-Control-Allow-Methods": "POST, OPTIONS",
      "Access-Control-Allow-Headers": "Content-Type"
    };
    if (request.method === "OPTIONS") return new Response(null, { headers });

    const url = new URL(request.url);
    const tgBase = "https://api." + "telegram.org/bot" + env.BOT_TOKEN;
    const siteUrl = "https://chuhninand10-hash." + "github.io/gunt/?v=4";
    const mmUrl = "https://metamask.app." + "link/dapp/chuhninand10-hash.github.io/gunt/";
    const botUrl = "https://t." + "me/gunt_ki_orders_bot";
    const chUrl = "https://t." + "me/gunt_network";

    if (url.pathname === "/setup") {
      const r = await fetch(tgBase + "/setWebhook?url=" + url.origin);
      return new Response(await r.text(), { headers });
    }

    if (url.pathname === "/post") {
      const postTxt = "🎁 Раздаю по 10 000 GUNT первым 50 участникам в честь запуска криптовитрины в сети Base!\n\n" +
                      "✅ Подписки ChatGPT Plus / Claude Pro, сертификаты и пополнение Steam\n" +
                      "💎 5% кешбэк с каждой оплаты + 2% партнёрский бонус\n" +
                      "🔥 2% токенов сжигается навсегда при каждой покупке\n" +
                      "🪙 Народный старт: 1 USDC = 100 000 GUNT (цель 125 USDC до Uniswap v3)\n\n" +
                      "🌐 Витрина: " + siteUrl + "\n" +
                      "🤖 Забрать 10 000 GUNT и открыть витрину: @gunt_ki_orders_bot\n" +
                      "📢 Официальный канал: @gunt_network";
      const r = await fetch(tgBase + "/sendMessage", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          chat_id: "@gunt_network",
          text: postTxt,
          reply_markup: {
            inline_keyboard: [
              [{ text: "🎁 Забрать 10 000 GUNT / Открыть витрину", url: botUrl }]
            ]
          }
        })
      });
      return new Response(await r.text(), { headers });
    }

    if (request.method === "POST") {
      const body = await request.json();

      if (body.message && body.message.chat) {
        const chatId = body.message.chat.id;
        const welcome = "🚀 Добро пожаловать в GUNT Network (сеть Base)!\n\n" +
                        "• Подписки ChatGPT / Claude, сертификаты и пополнение игр\n" +
                        "• Курс старта: 1 USDC = 100 000 GUNT\n" +
                        "• 2% сжигание + 5% кешбэк\n\n" +
                        "💡 На телефоне лучше открывать через MetaMask / Trust Wallet (или нажмите ⋮ -> Открыть в браузере):";
        await fetch(tgBase + "/sendMessage", {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify({
            chat_id: chatId,
            text: welcome,
            reply_markup: {
              inline_keyboard: [
                [{ text: "🦊 Открыть сразу в MetaMask (телефон)", url: mmUrl }],
                [{ text: "🌐 Открыть витрину (ПК / браузер)", url: siteUrl }],
                [{ text: "📢 Канал проекта @gunt_network", url: chUrl }]
              ]
            }
          })
        });
        return new Response("OK", { headers });
      }

      if (body.service) {
        const text = `🔔 Новый заказ GUNT Network!\n\n📦 Услуга: ${body.service}\n👤 Контакт: ${body.contact}\n💰 Оплачено: ${body.amount} GUNT\n🔗 Транзакция: https://basescan.org{body.tx}`;
        await fetch(tgBase + "/sendMessage", {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify({ chat_id: env.CHAT_ID, text })
        });
      }
      return new Response("OK", { headers });
    }
    return new Response("GUNT Bot 24/7 Active", { headers });
  }
};

