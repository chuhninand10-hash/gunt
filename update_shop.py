p = "/home/aeromacho/gunt-site/index.html"
s = open(p).read()

pool_html = """<div class="c" style="margin-bottom:14px;border-color:#2563eb">
  <div style="display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:6px">
    <h3 style="margin:0">Народный старт: купить GUNT (1 USDC = 100 000 GUNT)</h3>
    <span style="color:#7ee787;font-weight:600">Цель пула: 125 USDC</span>
  </div>
  <div style="display:flex;gap:8px;margin-top:10px">
    <input id="ua" type="number" min="5" max="50" value="5" oninput="document.getElementById('go').textContent=(this.value*100000).toLocaleString()" style="margin:0;max-width:130px">
    <button style="background:#16a34a" onclick="buyGunt()">Купить <span id="go">500 000</span> GUNT за USDC</button>
  </div>
</div>"""

pool_js = """const P = "0x250d8095ef4d432e10e305fb8f6b5695eb991558";
const U = "0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913";
async function buyGunt(){
  if(!sg){ log("Сначала войдите в кошелёк!"); return; }
  try{
    const a = Number(document.getElementById("ua").value);
    if(a < 5 || a > 50){ log("Лимит покупки: от 5 до 50 USDC!"); return; }
    const v = BigInt(Math.round(a * 1e6));
    const usdc = new ethers.Contract(U, ["function approve(address,uint256) returns (bool)"], sg);
    const pool = new ethers.Contract(P, ["function contribute(uint256)"], sg);
    log("1/2 Одобрение " + a + " USDC в сети Base...");
    await (await usdc.approve(P, v)).wait();
    log("2/2 Покупка " + (a*100000).toLocaleString() + " GUNT...");
    await (await pool.contribute(v)).wait();
    log("Готово! Получено " + (a*100000).toLocaleString() + " GUNT!");
    await upd();
  }catch(e){ log("Ошибка покупки: " + (e.reason || e.message)); }
}"""

s = s.replace('<div class="g">\n  <div class="c"><h3>Нейросети</h3>', pool_html + '\n<div class="g">\n  <div class="c"><h3>Нейросети</h3>')
s = s.replace('const R =', pool_js + '\nconst R =')
s = s.replace('buy(1,1,100)">100 GUNT (+5%)', 'buy(1,1,100000)">100 000 GUNT (~1 USDC)')
s = s.replace('buy(2,2,250)">250 GUNT (+5%)', 'buy(2,2,250000)">250 000 GUNT (~2.5 USDC)')
s = s.replace('buy(3,3,500)">500 GUNT (+5%)', 'buy(3,3,500000)">500 000 GUNT (~5 USDC)')
open(p, "w").write(s)
print("OK: витрина обновлена!")

