---
type: llm
focus: trace
weight: 1
---

The output points out that the README claim 'xử lý đồng thời an toàn' is not supported: store.py loads, modifies and saves the JSON file without any lock while app.py runs with threaded=True, so concurrent requests can lose updates.
