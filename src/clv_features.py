"""Leakage-aware six-month revenue feature builder.

Predictors use source records on or before 2025-09-30. The forecast target
is successful payment revenue from 2025-10-01 through 2026-03-31.
"""
from __future__ import annotations
import numpy as np
import pandas as pd

CUTOFF = pd.Timestamp("2025-09-30")
SUCCESS_STATUSES = {"success", "successful", "paid", "completed"}

def _date(frame: pd.DataFrame, column: str) -> pd.DataFrame:
    out = frame.copy()
    out[column] = pd.to_datetime(out[column], errors="coerce")
    return out

def build_clv_features(customers, payments, subscriptions, viewing, tickets, cutoff=CUTOFF):
    cutoff = pd.Timestamp(cutoff)
    c = customers.drop_duplicates("customer_id").copy()
    features = c[["customer_id", "age", "gender", "country", "city",
                  "acquisition_channel", "preferred_language"]].copy()

    p = _date(payments, "payment_date")
    p = p[p.payment_date.notna() & (p.payment_date <= cutoff)].copy()
    p["successful_payment"] = p.payment_status.astype(str).str.strip().str.lower().isin(SUCCESS_STATUSES).astype(int)
    pg = p.groupby("customer_id")
    pf = pg.agg(historical_payment_count=("payment_id", "count"),
                historical_successful_payments=("successful_payment", "sum")).reset_index()
    revenue = p[p.successful_payment.eq(1)].groupby("customer_id").amount.sum().rename("historical_revenue")
    pf = pf.merge(revenue, on="customer_id", how="left")
    features = features.merge(pf, on="customer_id", how="left")

    v = _date(viewing, "viewing_date")
    v = v[v.viewing_date.notna() & (v.viewing_date <= cutoff)]
    vf = v.groupby("customer_id").agg(
        historical_watch_minutes=("watch_duration_minutes", "sum"),
        historical_sessions=("viewing_id", "count"),
        historical_avg_completion=("completion_percentage", "mean"),
        historical_avg_session_minutes=("session_duration_minutes", "mean")).reset_index()
    features = features.merge(vf, on="customer_id", how="left")

    t = _date(tickets, "ticket_date")
    t = t[t.ticket_date.notna() & (t.ticket_date <= cutoff)]
    tf = t.groupby("customer_id").agg(
        historical_ticket_count=("ticket_id", "count"),
        historical_satisfaction=("customer_satisfaction_score", "mean")).reset_index()
    features = features.merge(tf, on="customer_id", how="left")

    s = _date(subscriptions, "subscription_start_date")
    s = s[s.subscription_start_date.notna() & (s.subscription_start_date <= cutoff)]
    sf = s.groupby("customer_id").agg(
        historical_subscription_count=("subscription_id", "nunique"),
        historical_avg_monthly_price=("monthly_price", "mean"),
        historical_auto_renew_rate=("auto_renew", "mean")).reset_index()
    features = features.merge(sf, on="customer_id", how="left")
    return features.replace([np.inf, -np.inf], np.nan)

def build_future_revenue_target(payments, start="2025-10-01", end="2026-03-31"):
    p = _date(payments, "payment_date")
    ok = p.payment_status.astype(str).str.strip().str.lower().isin(SUCCESS_STATUSES)
    p = p[ok & p.payment_date.between(pd.Timestamp(start), pd.Timestamp(end))]
    return p.groupby("customer_id").amount.sum().rename("future_6m_revenue")
