// Exercise the playground's in-memory WASI filesystem using the built assets.
import assert from 'node:assert/strict'
import { readFileSync } from 'node:fs'

const read = name => readFileSync('out/script-site/dist/' + name)
globalThis.self = globalThis
globalThis.fetch = async name => new Response(read(name))
await import('../out/script-site/dist/worker.js')

async function compile(data) {
  let result
  globalThis.postMessage = message => { result = message }
  await self.onmessage({data})
  return result
}

const examples = JSON.parse(read('examples.json'))
const script = 'examples/script/pipeline.jhps'
const averages = 'examples/script/averages.jhps'
const sales = 'examples/script/sales.jhps'
const logs = 'examples/script/logs.jhps'
const count = 'examples/script/count.jhps'
const top = 'examples/script/top.jhps'
const jsonl = 'examples/script/jsonl.jhps'
const orders = 'examples/script/orders.jhps'
const invoices = 'examples/script/invoices.jhps'
assert.equal(examples[script], readFileSync(script, 'utf8'))
assert.equal(examples[averages], readFileSync(averages, 'utf8'))
assert.equal(examples[sales], readFileSync(sales, 'utf8'))
assert.equal(examples[logs], readFileSync(logs, 'utf8'))
for (const path of [count, top, jsonl, orders, invoices]) assert.equal(examples[path], readFileSync(path, 'utf8'))
for (const [name, source] of Object.entries(examples)) {
  const result = await compile({name, source, project: 'examples'})
  assert.equal(result.error, 0, name + '\n' + result.output)
  assert.equal(result.status, 0, name)
  if (name === script) assert.equal(result.output, '20\n')
  if (name === averages) assert.deepEqual(JSON.parse(result.output), {서울: 19.75, 부산: 21.75, 제주: null})
  if (name === invoices) assert.equal(result.output, 'Mina 42\nRobin 50\n')
  if (name === orders) assert.deepEqual(JSON.parse(result.output), {서울: ['연필'], 미정: ['-', '책']})
  if (name === sales) assert.equal(result.output, '노트, A5  10,500원\n연필  2,400원\n합계  12,900원\n')
  if (name === logs) assert.equal(result.output, '/검색  2건  평균 36.0ms\n/  2건  평균 50.0ms\n오류  503 /\n')
}
console.log('Script playground examples passed')

// Arguments belong to the program. They must never be compiler options.
for (const [name, argv, stdin, expected] of [
  [sales, ['--json', '-n1', '-'], 'product,quantity,price\r\n봄,4,5\r\n가을,2,3\r\n',
    '{"products":{"봄":20},"total":26}\n'],
  [count, ['-o', '지 후', '-o'], '', '-o 2\n지 후 1\n'],
  [top, ['2'], '봄 봄 BLUE\nBlue 봄 여름', '봄 3\nblue 2\n'],
  [top, [], 'Straße STRASSE straße\nΟΣ ος', 'strasse 3\nοσ 2\n'],
  [jsonl, [], '{"quantity": 2}\n{"quantity": 40}', '{"total":42,"skipped":0}\n']
]) {
  const result = await compile({name, source: examples[name], argv, stdin})
  assert.deepEqual(result, {output: expected, status: 0, error: 0}, name)
}
const readTwo = {name: 'stdin.jhps', source: 'println(input(), len(read_stdin()))'}
assert.equal((await compile({...readTwo, stdin: '가\r\n' + '🎈'.repeat(4096)})).output, '가 16384\n')
assert.equal((await compile(readTwo)).output, 'null 0\n')
assert.match((await compile({...readTwo, argv: ['a\0b']})).output, /NUL/)
const streamed = await compile({name: 'output.jhps', source: `import "@std/csv.jhps" as csv
write_text("out.csv", csv.csv_lines(([i, "지후"] for i in range(1000))))
fn broken() { yield "partial"; throw "failed" }
try { write_text("out.csv", broken()) } catch e { println(e.message) }
let first, ..._, last = csv.csv_rows(lines("out.csv"))
println(first, last)`})
assert.deepEqual(streamed, {output: 'failed\n["0", "지후"] ["999", "지후"]\n', status: 0, error: 0})
console.log('Playground arguments, UTF-8 input and isolated runs passed')

// Feed the actual page contents to the same worker as a reader. An example
// should keep its mode, project and exact source in both translations.
const entities = {'&amp;': '&', '&quot;': '"', '&#39;': "'", '&lt;': '<', '&gt;': '>'}
const decode = html => html.replace(/&(?:amp|quot|#39|lt|gt);/g, key => entities[key])
function scriptLessons(dir) {
  const html = read(dir + 'script/index.html').toString()
  return Array.from(html.matchAll(/<code class="language-jhps">([^<]*)<\/code>/g), m => decode(m[1]))
}
const scripts = scriptLessons('docs/')
const answers = JSON.parse(readFileSync('tests/script_examples.json', 'utf8'))
assert.deepEqual(scriptLessons('docs/ko/'), scripts)
assert.deepEqual(scripts, Array.from(readFileSync('docs/script.md', 'utf8')
  .matchAll(/^```jhps\n([\s\S]*?)^```$/gm), m => m[1]))
assert.equal(scripts.length, answers.length)
for (const [i, source] of scripts.entries()) {
  const result = await compile({source, mode: 'run', project: 'script'})
  assert.deepEqual(result, {output: answers[i], status: 0, error: 0}, 'Script #' + (i + 1))
}
console.log(scripts.length, 'Jihoop Script lessons passed in both manuals')
