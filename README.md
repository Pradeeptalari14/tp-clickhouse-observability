# ClickHouse & VictoriaMetrics High-Cardinality Observability Studio

> Design petabyte-scale OpenTelemetry logs & traces ingestion on ClickHouse MergeTree + VictoriaMetrics, benchmark ZSTD columnar compression, and model 80%+ TCO savings vs legacy SaaS APMs.

- **Live Interactive Studio**: https://talaripradeep.info/tools/clickhouse-observability/
- **Production Study Guide**: https://talaripradeep.info/tools/clickhouse-observability/learn.html
- **Visual Flow Workspace**: https://talaripradeep.info/studios/flow/?studio=clickhouse-observability
- **Portfolio Hub (360 Studios)**: https://talaripradeep.info/studios/

## Quickstart & Local Verification

```bash
git clone https://github.com/Pradeeptalari14/tp-clickhouse-observability.git
cd tp-clickhouse-observability
python3 -m pip install pytest
PYTHONPATH=. pytest -v
```

## Security & Governance
- 100% SHA-pinned GitHub Actions CI (`persist-credentials: false`, least-privilege `contents: read`, job timeouts)
- Dependabot alerts & automated security updates enabled
- Real-time telemetry & interactive sandbox available in the live studio above
