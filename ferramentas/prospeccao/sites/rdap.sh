#!/bin/bash
# Quem é o dono de cada domínio .com.br: consulta o registro.br (RDAP), devagar, um domínio por vez.
# Uso: bash ferramentas/prospeccao/sites/rdap.sh saida.jsonl dominio1.com.br dominio2.com.br ...
# Saída (uma linha por domínio): {"dom", "http", "ev": {registration, last changed, expiration}, "ns": [...],
#   "ent": [[papéis], [nomes]]}. http 404 = o domínio não está registrado. 403 ou 429 = o registro.br recusou
#   (ele limita as consultas): o script espera 30 s e tenta de novo até 3 vezes; entre um domínio e outro, 12 s.
# O .com e o .net não estão no registro.br: use https://rdap.verisign.com/com/v1/domain/<domínio> (ou /net/);
# .online e .site: https://rdap.radix.host/domain/<domínio> (muitos não mostram o dono).
# Usado nos lotes 1 de automotivo e de políticos (08/12/2026).
out=$1; shift
for d in "$@"; do
  for t in 1 2 3; do
    r=$(curl -s --max-time 20 -w '\n%{http_code}' "https://rdap.registro.br/domain/$d")
    code=$(echo "$r" | tail -1); body=$(echo "$r" | sed '$d')
    if [ "$code" = "200" ] || [ "$code" = "404" ]; then break; fi
    sleep 30
  done
  python3 -I -c '
import json,sys
d,code,body=sys.argv[1],sys.argv[2],sys.argv[3]
o={"dom":d,"http":code}
try:
    j=json.loads(body)
    o["ev"]={e.get("eventAction"):e.get("eventDate") for e in j.get("events",[])}
    o["ns"]=[n.get("ldhName") for n in j.get("nameservers",[])]
    o["ent"]=[[en.get("roles"),[x[3] for x in en.get("vcardArray",[None,[]])[1] if x[0]=="fn"]] for en in j.get("entities",[])]
except Exception as e: o["erro"]=str(e)[:80]
print(json.dumps(o,ensure_ascii=False))' "$d" "$code" "$body" >> "$out"
  sleep 12
done
