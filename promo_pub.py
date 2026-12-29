import json, urllib.request, urllib.parse

print("=== Публикация статьи Telegraph и поста в @gunt_network ===")
btok = input("Вставьте токен бота от @BotFather и нажмите Enter: ").strip()

acc_req = urllib.request.urlopen("https://api." + "telegra.ph/createAccount?short_name=GUNTNetwork&author_name=GUNT")
acc_token = json.loads(acc_req.read())["result"]["access_token"]

content = [
    {"tag": "p", "children": ["GUNT Network — децентрализованная витрина цифровых сервисов в сети Base Mainnet (ChatGPT Plus, Claude Pro, цифровые сертификаты, пополнение Steam и игр)."]},
    {"tag": "h4", "children": ["Механика смарт-контракта GUNT:"]},
    {"tag": "ul", "children": [
        {"tag": "li", "children": ["2% токенов сжигается навсегда при каждой оплате на витрине"]},
        {"tag": "li", "children": ["5% живого кешбэка покупателям + статус VIP Основателя от 500 000 GUNT"]},
        {"tag": "li", "children": ["+2% партнёрский бонус за покупки приглашённых друзей"]},
        {"tag": "li", "children": ["Народный старт: курс 1 USDC = 100 000 GUNT (цель 125 USDC до автозапуска на Uniswap v3)"]}
    ]},
    {"tag": "p", "children": ["Витрина dApp: https://github.io"]},
    {"tag": "p", "children": ["Бот заказов и раздачи 10 000 GUNT: https://t.me"]},
    {"tag": "p", "children": ["Контракт GUNT (Base): 0x603E1BD79259EbcbAaeD0c83eeC09cA0B89a5bcC"]}
]

page_data = urllib.parse.urlencode({
    "access_token": acc_token,
    "title": "GUNT Network (Base) — Витрина подписок, 2% сжигание и раздача 10 000 GUNT",
    "content": json.dumps(content, ensure_ascii=False)
}).encode()

page_res = json.loads(urllib.request.urlopen("https://api." + "telegra.ph/createPage", data=page_data).read())
tph_url = page_res["result"]["url"]
print("\n[OK] Статья Telegraph создана:", tph_url)

post_text = (
    "🎁 Раздаю по 10 000 GUNT первым 50 участникам в честь запуска криптовитрины в сети Base!\n\n"
    "✅ Подписки ChatGPT Plus / Claude Pro, сертификаты и пополнение Steam\n"
    "💎 5% кешбэк с каждой оплаты + 2% партнёрский бонус\n"
    "🔥 2% токенов сжигается навсегда при каждой покупке\n"
    "🪙 Народный старт: 1 USDC = 100 000 GUNT (цель 125 USDC до Uniswap v3)\n\n"
    "📖 Подробный обзор и контракты: " + tph_url + "\n"
    "🤖 Забрать 10 000 GUNT и открыть витрину: @gunt_ki_orders_bot\n"
    "📢 Официальный канал: @gunt_network"
)

tg_payload = json.dumps({
    "chat_id": "@gunt_network",
    "text": post_text,
    "reply_markup": {
        "inline_keyboard": [
            [{"text": "🎁 Забрать 10 000 GUNT / Открыть витрину", "url": "https://t." + "me/gunt_ki_orders_bot"}],
            [{"text": "📖 Подробнее о проекте (Telegraph)", "url": tph_url}]
        ]
    }
}).encode()

tg_req = urllib.request.Request(
    "https://api." + "telegram.org/bot" + btok + "/sendMessage",
    data=tg_payload,
    headers={"Content-Type": "application/json"}
)
print("[OK] Ответ Telegram:", urllib.request.urlopen(tg_req).read().decode())

