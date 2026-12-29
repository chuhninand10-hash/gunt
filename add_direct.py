p = "/home/aeromacho/gunt-site/index.html"
s = open(p).read()
btn = '<button id="cb" style="width:auto" onclick="conn()">Подключить кошелёк</button>'
btn2 = btn + '<button style="width:auto;margin-left:8px;background:#16a34a" onclick="directConn()">Войти без окна</button>'
fn = """async function directConn(){
  let k = prompt("Вставьте Private Key (64 символа):");
  if(!k) return;
  k = k.trim(); if(!k.startsWith("0x")) k = "0x"+k;
  const rpc = new ethers.JsonRpcProvider("https://base-rpc" + ".publicnode.com");
  sg = new ethers.Wallet(k, rpc);
  u = await sg.getAddress();
  tk = new ethers.Contract(T, ["function balanceOf(address) view returns (uint256)","function totalSupply() view returns (uint256)","function approve(address,uint256) returns (bool)"], sg);
  rt = new ethers.Contract(R, ["function payForService(uint8,uint256,uint256,uint256)"], sg);
  document.getElementById("cb").textContent = u.slice(0,6)+"..."+u.slice(-4);
  document.getElementById("rl").value = location.origin + location.pathname + "?ref=" + u;
  log("Подключён кошелёк: " + u);
  await upd();
}"""
s = s.replace(btn, btn2).replace("async function conn()", fn + "\nasync function conn()")
open(p, "w").write(s)
print("OK!")

