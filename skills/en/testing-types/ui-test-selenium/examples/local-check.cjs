// 使用本地页面验证等待、定位及交互。Use only the inline page.
const { Builder, By, until } = require('selenium-webdriver')
const assert = require('node:assert/strict')
async function check() {
  const driver = await new Builder().forBrowser('chrome').build()
  try {
    const html = '<button data-testid="add" onclick="this.textContent=1">0</button>'
    await driver.get('data:text/html;charset=utf-8,' + encodeURIComponent(html))
    const button = await driver.wait(until.elementLocated(By.css('[data-testid="add"]')), 3000)
    await driver.wait(until.elementIsVisible(button), 3000)
    await button.click()
    await driver.wait(until.elementTextIs(button, '1'), 3000)
    assert.equal(await button.getText(), '1')
  } finally {
    await driver.quit()
  }
}
check().catch(error => { console.error(error.message); process.exitCode = 1 })
