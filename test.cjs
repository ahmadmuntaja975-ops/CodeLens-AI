const assert=require('node:assert/strict')
const source=require('node:fs').readFileSync('index.html','utf8').split('<script>')[1].split('// UI start')[0]
eval(source+'\n'+"const a=analyze('def f(x, y=[]):\\n  return y.append(x)')\nassert.equal(a.issues.length,3);assert.equal(a.functions.length,1)\nassert.equal(analyze('# except:\\npass').issues.length,0)\nassert.match(scaffold(analyze('def add(x,y):').functions),/subject.add\\(1, 1\\)/)\n")
console.log('Core checks passed')
