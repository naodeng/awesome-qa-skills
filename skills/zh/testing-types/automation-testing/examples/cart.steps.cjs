// 每个场景独立。Each scenario gets its own World.
const { Given, When, Then } = require('@cucumber/cucumber')
const assert = require('node:assert/strict')
Given('an empty cart', function () { this.units = 0 })
When('I add {int} units', function (n) {
  if (n < 0) throw new RangeError('negative quantity')
  this.units += n
})
Then('the cart contains {int} units', function (n) { assert.equal(this.units, n) })
