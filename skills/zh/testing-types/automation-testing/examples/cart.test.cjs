// 只接受整数列和固定关键字。Only integer fields and known keywords.
const { test } = require('node:test')
const assert = require('node:assert/strict')
const fs = require('node:fs')
const path = require('node:path')
function run(steps) {
  let count = 0
  for (const [key, n] of steps) {
    if (key === 'reset') { count = 0; continue }
    if (!Number.isSafeInteger(n) || n < 0) throw new RangeError('invalid units')
    if (key === 'add') count += n
    else if (key === 'check') assert.equal(count, n)
    else throw new Error('unknown keyword')
  }
}
const rows = fs.readFileSync(path.join(__dirname, 'cart.csv'), 'utf8').trim().split(/\r?\n/)
assert.equal(rows.shift(), 'units,expected')
for (const row of rows) {
  test(row, () => {
    assert.match(row, /^\d+,\d+$/)
    const [units, expected] = row.split(',').map(Number)
    run([['add', units], ['check', expected]])
  })
}
test('keyword flow', () => run(require('./cart.json')))
test('negative control', () => {
  assert.throws(() => run([['add', -1]]), RangeError)
  assert.throws(() => run([['other', 1]]), /unknown keyword/)
  assert.throws(() => run([['add', 2], ['check', 1]]), assert.AssertionError)
})
