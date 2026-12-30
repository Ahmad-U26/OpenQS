// Run with node --test test_openqs.cjs from the project directory.
const test = require('node:test');
const assert = require('node:assert/strict');
const html = require('node:fs').readFileSync('OpenQS.html','utf8');
const {schema,calculate} = require('node:vm').runInNewContext(
  html.slice(html.indexOf('const fields='),html.indexOf('let mode='))+';({schema,calculate})');
function values(i,edits={}){
 const inputs=Object.fromEntries(schema(i).map(([k,,v])=>[k,v]));
 return calculate(i,{...inputs,...edits}).map(row=>row[2]);
}
test('slab with opening and 5% allowance',()=>assert.ok(Math.abs(values(0)[3]-7.56)<1e-10));
test('slab without openings',()=>assert.equal(values(0,{o:0,pct:0})[3],7.5));
test('wall rounds after waste',()=>assert.equal(values(1)[3],280));
test('partial block rounds up',()=>assert.equal(values(1,{l:1,w:1,o:0,pct:0})[3],10));
test('paint rounds to tins',()=>assert.equal(values(2)[3],2));
test('exact tin boundary',()=>assert.equal(values(2,{o:0,pct:0,tin:3})[3],2));
test('labour per coat and other materials',()=>assert.equal(values(2,{price:100,hours:0.5,pay:10,extra:30})[7],500));
test('net unit rate',()=>assert.equal(values(0,{price:100,pct:0,hours:1,pay:10})[8],110));
for(const [i,x] of [[0,{o:50}],[0,{depth:0}],[1,{bw:0}],[2,{coats:1.5}],[2,{cover:0}],[2,{tin:0}],[1,{price:-1}],[0,{l:NaN}]]){
 test('reject invalid '+Object.keys(x)[0],()=>assert.throws(()=>values(i,x)));
}
