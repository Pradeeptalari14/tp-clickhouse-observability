import pathlib
from src.tco_model import calculate_monthly_tco


def test_clickhouse_ddl_uses_zstd_and_ttl():
    ddl = pathlib.Path("clickhouse_otel_schema.sql").read_text()
    assert "ENGINE = MergeTree()" in ddl
    assert "ZSTD(3)" in ddl
    assert "TTL" in ddl


def test_tco_achieves_high_savings():
    res = calculate_monthly_tco(daily_gb=500.0)
    assert res["savings_pct"] >= 80.0
