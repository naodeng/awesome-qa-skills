# 性能测试快速上手指南

5 分钟快速掌握性能测试技能的使用方法。

## 📋 前置条件

- 了解基本的 HTTP 协议
- 熟悉命令行操作
- 了解性能测试基本概念

## 🚀 快速开始

### 步骤 1：选择性能测试工具

根据你的需求选择合适的工具：

| 工具 | 语言 | 学习曲线 | 适用场景 |
|------|------|---------|---------|
| K6 | JavaScript | 低 | 现代化、云原生 |
| JMeter | GUI/Java | 中 | 传统、功能丰富 |
| Gatling | Scala | 中 | 高性能、报告美观 |
| Locust | Python | 低 | 易学、分布式 |
| Artillery | YAML/JS | 低 | 配置简单 |

**推荐新手：** K6（脚本简单、文档完善）

### 步骤 2：安装 K6

```bash
# macOS
brew install k6

# Linux (Debian/Ubuntu)
sudo gpg -k
sudo gpg --no-default-keyring --keyring /usr/share/keyrings/k6-archive-keyring.gpg --keyserver hkp://keyserver.ubuntu.com:80 --recv-keys C5AD17C747E3415A3642D57D77C6C491D6AC1D69
echo "deb [signed-by=/usr/share/keyrings/k6-archive-keyring.gpg] https://dl.k6.io/deb stable main" | sudo tee /etc/apt/sources.list.d/k6.list
sudo apt-get update
sudo apt-get install k6

# Windows (Chocolatey)
choco install k6

# 验证安装
k6 version
```

### 步骤 3：运行第一个测试

先确认隔离目标、负载上限、停止条件和写入授权，再设置并导出 `BASE_URL`。下面的 `test.js` 需要目标根路径支持 GET。
```javascript
import http from 'k6/http';
import { check, sleep } from 'k6';

const target = __ENV.BASE_URL;
if (!target || !/^https?:\/\/[^/\s]+(?:\/\S*)?$/.test(target)) throw new Error('请设置已授权的 BASE_URL');

export const options = {
  vus: 10,        // 10 个虚拟用户
  duration: '30s', // 持续 30 秒
};

export default function () {
  const res = http.get(target);
  
  check(res, {
    '状态码是 200': (r) => r.status === 200,
    '响应时间 < 500ms': (r) => r.timings.duration < 500,
  });
  
  sleep(1);
}
```

运行测试：
```bash
k6 run test.js
```

**模拟输出（数值仅供说明）**
```
     ✓ 状态码是 200
     ✓ 响应时间 < 500ms

     checks.........................: 100.00% ✓ 600      ✗ 0
     data_received..................: 1.2 MB  40 kB/s
     http_req_duration..............: avg=250ms  p(95)=350ms
     http_reqs......................: 300     10/s
     vus............................: 10      min=10  max=10
```


### 步骤 4：运行示例项目

先读[示例说明](examples/k6-load-testing/README.md)。以下命令按授权范围选择，API 场景涉及写入与删除。

```bash
# 从本 Skill 根目录进入示例
cd examples/k6-load-testing || exit 1

# 2. 运行负载测试
./run-tests.sh load

# 3. 运行 API 测试
./run-tests.sh api

# 4. 查看报告
ls reports/
cd ../..
```

### 步骤 5：使用 AI 生成测试脚本

1. **打开提示词文件**
   ```bash
   cat prompts/performance-testing.md
   ```

2. **复制虚线以下的内容到 AI 对话**

3. **附加你的需求**，例如：
   ```
   为以下 API 生成性能测试脚本：
   
   API 端点：
   - GET /api/v1/products - 获取商品列表
   - GET /api/v1/products/{id} - 获取商品详情
   - POST /api/v1/orders - 创建订单
   
   性能要求：
   - 支持 100 并发用户
   - 95% 请求响应时间 < 500ms
   - 错误率 < 1%
   - 持续运行 5 分钟
   
   使用 K6 编写
   ```

4. **AI 将生成**：
   - 完整的 K6 测试脚本
   - 性能阈值配置
   - 测试场景设计
   - 运行说明

## 📝 核心概念

### 1. 测试类型

#### 负载测试 (Load Test)

**目的**: 验证系统在预期负载下的性能

```javascript
export const options = {
  stages: [
    { duration: '2m', target: 100 },  // 增加到 100 用户
    { duration: '5m', target: 100 },  // 保持 100 用户
    { duration: '2m', target: 0 },    // 降到 0
  ],
};
```

#### 压力测试 (Stress Test)

**目的**: 找出系统的性能极限

```javascript
export const options = {
  stages: [
    { duration: '2m', target: 100 },
    { duration: '5m', target: 200 },
    { duration: '5m', target: 300 },
    { duration: '5m', target: 400 },  // 持续增加
  ],
};
```

#### 尖峰测试 (Spike Test)

**目的**: 测试突发流量处理能力

```javascript
export const options = {
  stages: [
    { duration: '1m', target: 50 },
    { duration: '30s', target: 500 },  // 突然增加
    { duration: '1m', target: 500 },
    { duration: '30s', target: 50 },   // 快速降回
  ],
};
```

#### 浸泡测试 (Soak Test)

**目的**: 验证长时间运行的稳定性

```javascript
export const options = {
  stages: [
    { duration: '5m', target: 100 },
    { duration: '8h', target: 100 },  // 长时间运行
    { duration: '5m', target: 0 },
  ],
};
```

### 2. 性能指标

| 指标 | 说明 | 目标值示例 |
|------|------|-----------|
| http_req_duration | 请求响应时间 | p(95) < 500ms |
| http_req_failed | 请求失败率 | < 1% |
| http_reqs | 每秒请求数 (RPS) | > 1000 |
| vus | 虚拟用户数 | 100 |
| iterations | 迭代次数 | 根据场景 |

### 3. 百分位数 (Percentiles)

```
p(50) = 200ms  → 50% 的请求 < 200ms（中位数）
p(90) = 350ms  → 90% 的请求 < 350ms
p(95) = 450ms  → 95% 的请求 < 450ms
p(99) = 800ms  → 99% 的请求 < 800ms
```

**为什么使用 p95 而不是平均值？**
- 平均值会被极端值影响
- p95 更能反映大多数用户的体验
- 行业标准通常使用 p95 或 p99

### 4. 阈值设置

```javascript
export const options = {
  thresholds: {
    // 响应时间
    'http_req_duration': ['p(95)<500', 'p(99)<1000'],
    
    // 错误率
    'http_req_failed': ['rate<0.01'],  // < 1%
    
    // 检查通过率
    'checks': ['rate>0.95'],  // > 95%
    
    // 特定 API 的阈值
    'http_req_duration{api:users}': ['p(95)<300'],
  },
};
```

## 🔧 常用命令速查

### K6 命令

```bash
# 基本运行
k6 run test.js

# 指定虚拟用户数和持续时间
k6 run --vus 100 --duration 5m test.js

# 生成 JSON 报告
k6 run --out json=results.json test.js

# 查看版本
k6 version

# 查看帮助
k6 run --help
```

### 测试脚本结构

```javascript
import http from 'k6/http';
import { check, sleep } from 'k6';

const target = __ENV.BASE_URL;
if (!target || !/^https?:\/\/[^/\s]+(?:\/\S*)?$/.test(target)) throw new Error('请设置已授权的 BASE_URL');

// 1. 配置选项
export const options = {
  vus: 10,
  duration: '30s',
  thresholds: {
    'http_req_duration': ['p(95)<500'],
  },
};

// 2. 设置函数（可选）
export function setup() {
  // 测试前执行一次
  return { data: 'test' };
}

// 3. 主测试函数
export default function (data) {
  // 每个虚拟用户重复执行
  const res = http.get(target);
  check(res, { '状态码是 200': (r) => r.status === 200 });
  sleep(1);
}

// 4. 清理函数（可选）
export function teardown(data) {
  // 测试后执行一次
}
```

## 📊 实战示例

### 示例 1：电商网站性能测试

**需求：**
```
测试电商网站的性能：
- 首页浏览
- 商品搜索
- 商品详情
- 加入购物车
- 下单

性能要求：
- 支持 200 并发用户
- p95 响应时间 < 1s
- 错误率 < 0.5%
```

**AI 输出：** 完整的测试脚本 + 场景设计

### 示例 2：API 压力测试

**需求：**
```
找出 REST API 的性能极限：
- 逐步增加负载
- 从 50 到 500 用户
- 每个阶段持续 5 分钟
- 记录系统崩溃点
```

**AI 输出：** 压力测试脚本 + 监控指标

## 🎯 性能测试检查清单

### 测试前

- [ ] 确定测试目标和指标
- [ ] 准备测试环境
- [ ] 准备测试数据
- [ ] 通知相关团队
- [ ] 备份重要数据

### 测试中

- [ ] 监控系统资源
- [ ] 记录异常情况
- [ ] 观察错误日志
- [ ] 检查数据库性能
- [ ] 监控网络状况

### 测试后

- [ ] 分析测试结果
- [ ] 生成测试报告
- [ ] 识别性能瓶颈
- [ ] 提出优化建议
- [ ] 归档测试数据

## ❓ 遇到问题？

1. [故障排除](references/troubleshooting.md)
2. **查看示例代码**：[examples/k6-load-testing/](examples/k6-load-testing/)
3. **参考官方文档**：
   - [K6 文档](https://k6.io/docs/)
   - [K6 示例](https://k6.io/docs/examples/)

## 🎓 下一步

- ✅ 完成快速上手
- 📖 阅读完整的 [SKILL.md](SKILL.md)
- 🔨 运行示例项目
- 🚀 为你的项目创建性能测试
- 🤖 使用 AI 提示词生成更多测试脚本
- 📚 学习进阶主题（分布式测试、监控集成）

## 📚 推荐资源

- [K6 官方文档](https://k6.io/docs/)
- [性能测试最佳实践](https://k6.io/docs/testing-guides/)
- [K6 示例库](https://k6.io/docs/examples/)
- [性能测试指南](https://www.perfmatrix.com/)

---

**预计学习时间：** 5-10 分钟  
**难度级别：** 中级到高级  
**最后更新：** 2026-02-06
