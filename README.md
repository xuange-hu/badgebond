# badgebond


[![ci](https://github.com/xuange-hu/badgebond/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/xuange-hu/badgebond/actions/workflows/ci.yml) [![v1](https://img.shields.io/badge/tag-v1-blue)](https://github.com/xuange-hu/badgebond/releases/tag/v1)

**README 徽章写着 288 passed，CI 实际收集 272 条——访客读到的第一个数字就是假的。badgebond 把徽章数字和测试收集数绑在一起。** 零依赖 Python 3.10+；text/json 双出口共用同一份 Report；每条结论带可复核证据。

## 三步跑通

```bash
cd badgebond
python -m pip install "badgebond @ git+https://github.com/xuange-hu/badgebond@v1"
python -m badgebond --readme config/README.md --collect config/collect.txt
python -m badgebond --readme config/README.md --collect config/collect.txt --format json
python -m badgebond --readme config/README.md --collect config/collect.txt --fail-on critical
```

第一条命令输出：

```text
badgebond report
  scanned   : 5
  findings  : 1
  [critical] BB001 README.md:3 badge count mismatch
             evidence: badge=288 collected=272
```

## 规则表

| ID | 严重度 | 判据 |
|---|---|---|
| BB001 | critical | badge number differs from collected test count |
| BB002 | high | README has no tests badge to bond |
| BB003 | high | collect output has no parseable test count |
| BB004 | low | badge color is not passing green |

## 设计要点

- Only the special `tests-N` badge shape is bonded; unrelated badges are ignored.
- Collected count is parsed with the `-o addopts=` safe reading of the summary line.
- A missing badge or missing count is a finding, never a silent pass.

## 输出契约

- 零命中必须写 note，明确「未命中 ≠ 安全」。
- 解析失败写 errors，不静默跳过。
- text/json 只消费同一个 Report，格式化阶段禁止二次筛选。
- `--fail-on` 控制 findings 退出码；`none` 对 findings 恒为 0；解析或 I/O 错误固定退出 2。

## 热点交叉

这是轩哥 23 个仓库反复踩过的真实坑（12-05/12-08 徽章漂移）。它同时是通用工具：任何项目都能用 CI 守护「徽章 != 收集数」。

## 许可

MIT — xuange-hu
