const assert = require("node:assert/strict");

function stableByScore(records) {
  return records.slice().sort((a, b) => a.score - b.score);
}

const rows = [{id:"a",score:2},{id:"b",score:1},{id:"c",score:2}];
assert.deepEqual(stableByScore(rows).map(x => x.id), ["b","a","c"]);
assert.deepEqual(rows.map(x => x.id), ["a","b","c"]);
console.log("JavaScript example passed");
