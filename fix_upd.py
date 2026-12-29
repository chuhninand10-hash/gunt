p = "/home/aeromacho/gunt-site/index.html"
s = open(p).read()
old = s[s.index("async function upd()"):s.index("async function buy(")]
new = """async function upd() {
  try {
    const url = "https://mainnet" + ".base.org";
    const call = async (data) => {
      const r = await fetch(url, {method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify({jsonrpc:"2.0",id:1,method:"eth_call",params:[{to:T,data},"latest"]})});
      const j = await r.json();
      return BigInt(j.result || "0x0");
    };
    const bal = await call("0x70a08231000000000000000000000000" + u.slice(2).toLowerCase());
    const sup = await call("0x18160ddd");
    const bNum = Number(ethers.formatEther(bal));
    document.getElementById("b").textContent = bNum.toLocaleString() + " GUNT";
    document.getElementById("s").textContent = Number(ethers.formatEther(sup)).toLocaleString() + " GUNT";
    document.getElementById("v").textContent = bNum >= 10000 ? "VIP Основатель" : "Базовый";
  } catch (e) { log("Ошибка чтения сети Base: " + e.message); }
}\n\n"""
open(p, "w").write(s.replace(old, new))
print("OK: upd обновлён!")

