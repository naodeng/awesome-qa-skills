# JMeter 性能测试安装与 CI 说明

## 本地设置

- 提供命令前先确认 JMeter、Java 版本和运行环境。
- runner 还需要 Python 3 执行 JTL 校验器；校验器只使用标准库。
- 不要把密钥、token 或环境专属值写进已提交测试文件。
- 将生成报告放到 reports 或 build-artifacts 一类目录，并避免误提交。

## 建议执行命令

可设置 `JMETER_REPORT_DIR` 指定可写报告目录，相对路径以调用时的工作目录为准。默认 `reports/` 位置只读时，自动使用用户缓存中的 `awesome-qa-skills/performance-test-jmeter/reports/`。

从 Skill 根目录运行，先明确设置已审核的 JMX 文件路径。每次运行使用独立的 reports/run.* 目录，保存 results.jtl、jmeter.log 和 html/。

~~~bash
export TEST_PLAN
bash scripts/run-tests.sh
~~~

JMeter 成功退出后，runner 要求 JTL 可读、非空且至少包含一个样本。支持 UTF-8 CSV JTL，列名须包含标准的 timeStamp、elapsed、label、responseCode、success；也支持根元素为 testResults、包含 sample 或 httpSample 记录且带 s 或 success 状态的 XML JTL。支持的默认格式要求每个样本使用毫秒 epoch 数字时间戳、非负整数耗时和非空标签。结果缺失、格式错误、不支持、样本失败或状态无法判定都会让 runner 失败。JMeter 非零退出码会原样返回。此检查只校验样本结果，不判定延迟、吞吐量、错误率或其他 SLO 门槛。

## CI 建议

- Pull Request 阶段运行冒烟覆盖。
- 发布分支或定时任务运行更完整回归。
- 如果工具会产生日志、截图、trace 或结果文件，将它们保存为 CI artifact。
- 明确断言失败时让 pipeline 失败；可选产物缺失不应导致失败。
