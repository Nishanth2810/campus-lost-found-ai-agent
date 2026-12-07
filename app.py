import streamlit as st
import pandas as pd
from database import init_db, add_report, get_reports, get_report_by_id, close_report
from agent import find_matches

st.set_page_config(page_title="Campus Lost & Found AI", page_icon="🔎", layout="wide")
init_db()

st.title("🔎 Campus Lost & Found – Intelligent AI Agent")
st.caption("A smart campus assistant that ranks possible lost-and-found matches.")
st.info("Demo application: use sample records to explore the matching agent. A match is only a suggestion; staff should verify ownership.")

with st.sidebar:
    st.header("Navigation")
    page = st.radio("Choose a module", ["Dashboard", "Report an Item", "AI Match Finder", "Manage Reports"])
    st.divider()
    st.caption("Python • Streamlit • TF-IDF • Cosine Similarity • SQLite")

reports = get_reports()
lost = [r for r in reports if r["status"] == "Lost" and not r["is_closed"]]
found = [r for r in reports if r["status"] == "Found" and not r["is_closed"]]

if page == "Dashboard":
    st.subheader("Campus overview")
    c1, c2, c3 = st.columns(3)
    c1.metric("Open lost reports", len(lost))
    c2.metric("Open found reports", len(found))
    c3.metric("Total reports", len(reports))
    st.markdown("### Recent reports")
    if reports:
        df = pd.DataFrame(reports)
        st.dataframe(df[["id", "status", "title", "category", "location", "date_reported", "is_closed"]].head(12),
                     use_container_width=True, hide_index=True)
    else:
        st.warning("No reports yet. Add a lost or found item, or load the demo records.")
    if st.button("Load sample demo records"):
        samples = [
            ("Lost", "Black wallet", "A small black leather wallet with a student card inside", "Wallet", "Library"),
            ("Found", "Dark leather purse", "Found a black leather wallet near the library entrance", "Wallet", "Library entrance"),
            ("Lost", "Blue water bottle", "Blue stainless steel bottle with a silver cap", "Bottle", "Cafeteria"),
            ("Found", "Steel bottle", "Blue metal water bottle with silver lid left on a cafeteria table", "Bottle", "Cafeteria"),
            ("Found", "Single notebook", "Green ruled notebook found in computer lab", "Books & stationery", "Computer lab"),
        ]
        for row in samples:
            add_report(*row, date_reported="2026-12-07")
        st.success("Sample records added. Open AI Match Finder to test the agent.")
        st.rerun()

elif page == "Report an Item":
    st.subheader("Submit a lost or found report")
    with st.form("report_form", clear_on_submit=True):
        status = st.selectbox("Report type", ["Lost", "Found"])
        title = st.text_input("Item title", placeholder="Example: Black wallet")
        description = st.text_area("Description", placeholder="Describe colour, material, brand, marks or other identifying details.")
        c1, c2 = st.columns(2)
        category = c1.selectbox("Category", ["Wallet", "Phone", "Bottle", "Books & stationery", "Keys", "Bag", "Clothing", "Electronics", "Other"])
        location = c2.text_input("Location", placeholder="Example: Library")
        date_reported = st.date_input("Date reported")
        submitted = st.form_submit_button("Save report", type="primary")
        if submitted:
            if not title.strip() or not description.strip() or not location.strip():
                st.error("Please complete the title, description and location.")
            else:
                add_report(status, title.strip(), description.strip(), category, location.strip(), str(date_reported))
                st.success("Report saved successfully. The AI agent can now search for matches.")

elif page == "AI Match Finder":
    st.subheader("Find possible matches")
    if not reports:
        st.warning("Add reports first, or load sample demo records from the Dashboard.")
    else:
        open_reports = [r for r in reports if not r["is_closed"]]
        if not open_reports:
            st.info("There are no open reports.")
        else:
            labels = {f'#{r["id"]} • {r["status"]}: {r["title"]} ({r["location"]})': r["id"] for r in open_reports}
            selected_label = st.selectbox("Choose a report to find its match", list(labels.keys()))
            selected = get_report_by_id(labels[selected_label])
            if st.button("Run AI matching agent", type="primary"):
                matches = find_matches(selected, reports)
                st.markdown("### Agent decision")
                if not matches:
                    st.warning("No suitable opposite-type report was found. Try again when more reports are submitted.")
                else:
                    st.success(f"The agent ranked {len(matches)} possible match(es).")
                    for rank, match in enumerate(matches, start=1):
                        with st.container(border=True):
                            a, b = st.columns([3, 1])
                            a.markdown(f"**#{rank} — {match['title']}**")
                            a.write(f"{match['status']} report • {match['location']} • {match['date_reported']}")
                            b.metric("Match score", f"{match['score']:.0f}%")
                            st.write(match["description"])
                            st.caption(f"Decision: {match['decision']} | Text similarity: {match['text_score']:.0f}% | Category: {match['category_score']:.0f}% | Location: {match['location_score']:.0f}%")
                    st.caption("Scores are ranking aids, not proof that two reports refer to the same object.")

elif page == "Manage Reports":
    st.subheader("Manage submitted reports")
    if not reports:
        st.info("No reports available.")
    else:
        for r in reports:
            with st.container(border=True):
                c1, c2, c3 = st.columns([3, 1, 1])
                c1.markdown(f"**#{r['id']} — {r['status']}: {r['title']}**")
                c1.write(f"{r['category']} • {r['location']} • {r['date_reported']}")
                c1.caption(r["description"])
                c2.write("Closed" if r["is_closed"] else "Open")
                if not r["is_closed"] and c3.button("Close", key=f"close_{r['id']}"):
                    close_report(r["id"])
                    st.rerun()
