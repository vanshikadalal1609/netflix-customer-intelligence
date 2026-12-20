from pathlib import Path
import sys
import pandas as pd
import streamlit as st
import plotly.express as px

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "cleaned_data"
MODELS = ROOT / "models"

st.set_page_config(page_title="Netflix Customer Intelligence", page_icon="🎬", layout="wide")
st.title("🎬 Netflix Customer Intelligence & AI Analytics Copilot")
st.caption("Customer analytics • churn intelligence • revenue forecasting • segmentation")
st.info("Independent portfolio demo using a Netflix-themed dataset. Not affiliated with Netflix.")

@st.cache_data
def read_csv(path):
    return pd.read_csv(path)

def get_data(name):
    path = DATA / name
    return read_csv(path) if path.exists() else None

available = {p.stem: p for p in DATA.glob("*.csv")} if DATA.exists() else {}
with st.sidebar:
    st.header("Workspace")
    page = st.radio("Navigate", ["Executive overview", "Data explorer", "Churn intelligence",
                                "Revenue forecast", "Customer segmentation", "Model governance"])
    st.divider()
    st.caption("Offline analytics snapshot")
    uploaded = st.file_uploader("Optional: upload a CSV for exploration", type=["csv"])

if uploaded is not None:
    try:
        uploaded_frame = pd.read_csv(uploaded)
    except Exception as exc:
        st.error(f"Could not read uploaded CSV: {exc}")
        st.stop()
else:
    uploaded_frame = None

customers = get_data("customers")
payments = get_data("payments")
viewing = get_data("viewing_activity")
tickets = get_data("support_tickets")
model_data = get_data("model_dataset")
customer_features = get_data("customer_features")

if page == "Executive overview":
    st.subheader("Executive snapshot")
    if customers is None:
        st.warning("Project datasets are not present in cleaned_data/. Add the supplied CSV files to enable dashboard analytics.")
        st.code("cleaned_data/customers.csv\ncleaned_data/payments.csv\ncleaned_data/viewing_activity.csv")
    else:
        cols = st.columns(4)
        cols[0].metric("Customers", f"{customers.customer_id.nunique():,}")
        if payments is not None:
            ok = payments.payment_status.astype(str).str.lower().eq("success")
            cols[1].metric("Successful payments", f"{int(ok.sum()):,}")
            cols[2].metric("Recorded successful revenue", f"{payments.loc[ok, 'amount'].sum():,.0f}")
        if viewing is not None:
            cols[3].metric("Viewing sessions", f"{len(viewing):,}")
        left, right = st.columns(2)
        with left:
            country = customers.country.fillna("Unknown").value_counts().head(10).rename_axis("country").reset_index(name="customers")
            st.plotly_chart(px.bar(country, x="country", y="customers", title="Customers by country"), use_container_width=True)
        with right:
            if payments is not None:
                status = payments.payment_status.value_counts().rename_axis("status").reset_index(name="records")
                st.plotly_chart(px.pie(status, names="status", values="records", title="Payment status mix"), use_container_width=True)

elif page == "Data explorer":
    st.subheader("Explore project datasets")
    names = sorted(available)
    if uploaded_frame is not None:
        st.success("Uploaded CSV loaded.")
        frame = uploaded_frame
    elif names:
        selected = st.selectbox("Choose a dataset", names)
        frame = get_data(selected + ".csv")
    else:
        st.warning("No local CSV files found. Upload a CSV using the sidebar.")
        st.stop()
    st.write(f"**Rows:** {len(frame):,} · **Columns:** {len(frame.columns)}")
    st.dataframe(frame.head(500), use_container_width=True)
    st.download_button("Download displayed dataset", frame.to_csv(index=False), "dataset_export.csv", "text/csv")
    st.subheader("Column completeness")
    completeness = frame.isna().mean().mul(100).sort_values(ascending=False).rename("missing_percent").reset_index(names="column")
    st.plotly_chart(px.bar(completeness.head(25), x="column", y="missing_percent", title="Missing values by column"), use_container_width=True)

elif page == "Churn intelligence":
    st.subheader("Churn risk scoring")
    model_path = MODELS / "churn_model.joblib"
    if model_data is None or not model_path.exists():
        st.warning("Churn model or model_dataset.csv is not present. Add the validated model artifact and dataset to enable scoring.")
    else:
        try:
            import joblib
            model = joblib.load(model_path)
            columns = list(model.feature_names_in_)
            missing = [c for c in columns if c not in model_data]
            if missing:
                st.error(f"Missing model features: {missing}")
            else:
                threshold = st.slider("Alert threshold", 0.05, 0.95, 0.50, 0.01)
                probabilities = model.predict_proba(model_data[columns])[:, list(model.classes_).index(1)]
                scored = model_data[["customer_id"]].copy()
                scored["churn_probability"] = probabilities
                scored["flagged"] = probabilities >= threshold
                a,b,c = st.columns(3)
                a.metric("Customers scored", f"{len(scored):,}")
                b.metric("Flagged customers", f"{int(scored.flagged.sum()):,}")
                c.metric("Flagged share", f"{scored.flagged.mean():.1%}")
                st.plotly_chart(px.histogram(scored, x="churn_probability", nbins=30), use_container_width=True)
                st.dataframe(scored.sort_values("churn_probability", ascending=False).head(100), use_container_width=True)
                st.download_button("Download churn scores", scored.to_csv(index=False), "churn_scores.csv", "text/csv")
        except Exception as exc:
            st.error(f"Could not load or score churn model: {exc}")

elif page == "Revenue forecast":
    st.subheader("Six-month future revenue forecast")
    model_path = MODELS / "clv_model_v2_six_month_revenue.joblib"
    if not model_path.exists():
        st.warning("CLV v2 model artifact is not present in models/.")
    elif any(get_data(n) is None for n in ["customers", "payments", "subscriptions", "viewing_activity", "support_tickets"]):
        st.warning("Required source CSV files are missing from cleaned_data/.")
    else:
        st.info("The validated model predicts successful payment revenue from 2025-10-01 through 2026-03-31 using historical features through 2025-09-30.")
        st.caption("Use scripts/verify_runtime.py to check artifact and feature-schema compatibility.")

elif page == "Customer segmentation":
    st.subheader("Exploratory customer segmentation")
    model_path = MODELS / "segmentation_model.joblib"
    pre_path = MODELS / "segmentation_preprocessor.joblib"
    if customer_features is None or not model_path.exists() or not pre_path.exists():
        st.warning("Segmentation inputs or model artifacts are missing.")
    else:
        try:
            import joblib
            pre, model = joblib.load(pre_path), joblib.load(model_path)
            columns = list(pre.feature_names_in_)
            valid = customer_features.dropna(subset=columns).copy()
            valid["cluster"] = model.predict(pre.transform(valid[columns])).astype(str)
            counts = valid.cluster.value_counts().rename_axis("cluster").reset_index(name="customers")
            st.plotly_chart(px.bar(counts, x="cluster", y="customers", title="Cluster sizes"), use_container_width=True)
            st.dataframe(valid[["customer_id", "cluster"]].head(500), use_container_width=True)
            st.download_button("Download segment assignments", valid[["customer_id", "cluster"]].to_csv(index=False), "customer_segments.csv", "text/csv")
            st.caption("Recorded silhouette score: 0.2119. Treat these clusters as exploratory.")
        except Exception as exc:
            st.error(f"Segmentation failed: {exc}")

else:
    st.subheader("Model governance")
    st.markdown("""
    - Churn metrics are retrospective on all available labelled rows; independent holdout status is unverified.
    - Revenue forecast is a six-month successful-payment revenue estimate, not discounted multi-year CLV.
    - Revenue evaluation used a random customer-level holdout; temporal validation remains necessary.
    - Segmentation silhouette is approximately 0.212, indicating modest separation.
    - Scores should support human review, not automated adverse customer decisions.
    - This project uses a supplied Netflix-themed dataset and is not a live Netflix integration.
    """)
    st.caption("See MODEL_CARD.md, SECURITY.md and docs/ for the full limitations and intended use.")
