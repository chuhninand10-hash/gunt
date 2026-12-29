p = "/home/aeromacho/gunt-site/index.html"
s = open(p).read()

guide = """<div class="c" style="margin-bottom:14px;border-color:#30363d">
  <h3 style="margin-top:0">Как купить GUNT и оплатить услугу за 2 минуты (памятка)</h3>
  <div style="font-size:13px;color:#c9d1d9;line-height:1.5">
    1. Установите кошелёк <b>MetaMask</b>, <b>Rabby</b> или <b>Trust Wallet</b> и выберите сеть <b>Base</b>.<br>
    2. Пополните кошелёк в сети <b>Base</b> через P2P (Bybit / Telegram Wallet): нужно от <b>5 USDC</b> для покупки + <b>$0.2 в ETH (Base)</b> на комиссию сети.<br>
    3. Нажмите <b>«Купить GUNT за USDC»</b> в блоке выше и подтвердите <b>2 окна</b> в кошельке (1/2 одобрение USDC, 2/2 получение GUNT), затем выберите нужную услугу. Нет кошелька? Пишите в <b>@gunt_ki_orders_bot</b>.
  </div>
  <button style="margin-top:10px;background:#7c3aed" onclick="launchDex()">Запустить торги на Uniswap v3 (после сбора 125 USDC)</button>
</div>"""

dex_js = """async function launchDex(){
  if(!sg){ log("Сначала войдите в кошелёк!"); return; }
  try{
    const pool = new ethers.Contract(P, ["function launchUniswapPool()"], sg);
    log("Отправка транзакции запуска пула Uniswap v3...");
    await (await pool.launchUniswapPool()).wait();
    log("Пул ликвидности GUNT/USDC успешно запущен на Uniswap v3!");
  }catch(e){ log("Запуск доступен после сбора 125 USDC (или через 30 дней): " + (e.reason || e.message)); }
}\n"""

s = s.replace('<div class="g">\n  <div class="c"><h3>Нейросети</h3>', guide + '\n<div class="g">\n  <div class="c"><h3>Нейросети</h3>')
s = s.replace('async function buyGunt()', dex_js + 'async function buyGunt()')
open(p, "w").write(s)
print("OK: инструкция и кнопка Uniswap добавлены!")

