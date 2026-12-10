"""ClickHouse + VictoriaMetrics Observability Compression & TCO FinOps Model."""


def calculate_monthly_tco(daily_gb: float, compression_ratio: float = 8.5, saas_per_gb: float = 1.70) -> dict:
    monthly_raw_gb = daily_gb * 30.0
    stored_gb = round(monthly_raw_gb / compression_ratio, 2)
    saas_cost = round(monthly_raw_gb * saas_per_gb, 2)
    clickhouse_cost = round(stored_gb * 0.08 + max(180.0, daily_gb * 1.4), 2)
    savings_pct = round(max(0.0, (1.0 - clickhouse_cost / saas_cost) * 100.0), 1) if saas_cost > 0 else 0.0
    return {
        "monthly_raw_gb": monthly_raw_gb,
        "compressed_stored_gb": stored_gb,
        "legacy_saas_monthly_usd": saas_cost,
        "clickhouse_monthly_usd": clickhouse_cost,
        "savings_pct": savings_pct,
    }
