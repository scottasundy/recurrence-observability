// Run the offline document's actual script without a browser or network.
import fs from 'node:fs';
import assert from 'node:assert/strict';
import vm from 'node:vm';
const html = fs.readFileSync(new URL('../Explore-Recurrence.html', import.meta.url), 'utf8');
const elements=new Map();
for (const id of html.matchAll(/\bid="([^"]+)"/g))
  elements.set(id[1], {setAttribute(){}, add(){}, value:''});
for(const [id,value] of Object.entries({sensor:'site0',memory:8,length:8,case:64}))
  elements.get(id).value=value;
const context=vm.createContext({document:{getElementById:id=>elements.get(id)},Option:class {}});
const run=code=>vm.runInContext(code,context);
run(html.split('<script>')[1].split('</script>')[0]);
assert.equal(run('entries.length'),229376);
assert.equal(run('new Set(entries.map(x=>prev[x])).size'),229376);
assert.equal(run('entries.every(x=>prev[next[x]]===x)'),true);
assert.equal(run('Object.keys(names).length'),12);
for(const [state,k,m,count,periods,choices] of [
 [64,'site0',88,44,'6,8,20,26,34','0'],
 [64,'site0_plus_gap',88,24,'6','0'],
 [5231,'site0_plus_gap',88,2,'26','0'],
 [2041,'site0',87,4,'84,132','0,6'],
 [2041,'site0',88,2,'84','0'],
 [15835,'site0',88,2,'132','6'],
 [64,'sites012',4,1,'6','0']
]){
  run(`globalThis.matches=search(${state},'${k}',${m})`);
  assert.equal(run('matches.length'),count);
  for(const [expr,expected] of [['period[x]',periods],['center(next[x])',choices]])
    assert.equal(run(`[...new Set(matches.map(x=>${expr}))].sort((a,b)=>a-b).join(',')`),expected);
}
console.log('PASS offline record search and seven example histories');
