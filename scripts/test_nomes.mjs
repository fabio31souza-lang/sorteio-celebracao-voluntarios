// Confere a leitura da lista e o sorteio de nomes/index.html. Uso: node scripts/test_nomes.mjs
import assert from "node:assert/strict";
import fs from "node:fs";
const html = fs.readFileSync(new URL("../nomes/index.html", import.meta.url), "utf8");
const core = html.match(/function randBelow[\s\S]*?\n  }\n/)[0] + html.match(/nucleo:inicio[^\n]*\n([\s\S]*?)\/\* nucleo:fim/)[1];
const { parseNames, eligible, pick, keyOf } = new Function(core + "return { parseNames, eligible, pick, keyOf };")();

assert.deepEqual(parseNames("1. Ana\r\n2) João da  Silva\n\n- Zé\n\u2060• Bia \n3 - Caio"), ["Ana", "João da Silva", "Zé", "Bia", "Caio"]);
assert.deepEqual(parseNames("Ana, Bia; Caio"), ["Ana", "Bia", "Caio"]);
assert.deepEqual(parseNames("Silva, Ana\nSouza, Bia"), ["Silva, Ana", "Souza, Bia"]); // com linhas, vírgula faz parte do nome
assert.deepEqual(parseNames("Ana-Clara\n2Pac"), ["Ana-Clara", "2Pac"]);
assert.deepEqual(parseNames("  \n "), []);
assert.deepEqual(eligible(["Ana", "ANA", "Bia"], new Set([keyOf("ana")])), ["Bia"]);

const hits = { Ana: 0, Bia: 0, Caio: 0 };
for (let i = 0; i < 30000; i++) {
  const r = pick(2, ["Ana", "Bia", "Caio", "ana"]);
  assert.equal(new Set(r.map(keyOf)).size, 2); // nunca o mesmo nome duas vezes
  hits[pick(1, ["Ana", "Bia", "Caio"])[0]]++;
}
for (const n in hits) assert.ok(Math.abs(hits[n] - 10000) < 500, `${n}: ${hits[n]}`);
assert.equal(pick(5, ["Ana", "Bia"]).length, 2);
console.log("ok", hits);
