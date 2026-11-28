import os
from datetime import datetime

import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import requests
import streamlit as st
from streamlit_autorefresh import st_autorefresh


API = os.getenv("API_BASE_URL", "http://127.0.0.1:8000").rstrip("/")
CATEGORIES = ["Electronics", "Home", "Fashion", "Beauty", "Sports", "Books", "Kitchen", "Toys", "Grocery", "Other"]

st.set_page_config(
    page_title="PricePulse | Revenue Intelligence",
    page_icon="PP",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.markdown(
    """
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Manrope:wght@600;700;800&display=swap');
:root {
  --navy:#07111f; --panel:#101c2d; --panel-2:#15243a; --line:#26384e;
  --text:#edf4ff; --muted:#93a4ba; --cyan:#39d5c7; --blue:#5b78ff;
  --green:#43c59e; --yellow:#f3b95f; --red:#ff7185;
}
html, body, [class*="css"] { font-family:'DM Sans',sans-serif; }
.stApp { background:linear-gradient(135deg,#07111f 0%,#0a1525 58%,#0c1a2b 100%) !important; color:var(--text); }
.block-container { max-width:1540px; padding:1.35rem 2.1rem 3rem 2.1rem; }
h1,h2,h3,h4 { font-family:'Manrope',sans-serif !important; color:var(--text) !important; letter-spacing:-.035em; }
h1 { font-size:2rem !important; font-weight:800 !important; }
h2 { font-size:1.22rem !important; }
[data-testid="stSidebar"] { background:linear-gradient(180deg,#091524 0%,#0d1a2d 100%); border-right:1px solid #1c2c43; min-width:255px; }
[data-testid="stSidebar"] * { color:#dce8f7 !important; }
[data-testid="stSidebar"] [data-testid="stRadio"] label { border-radius:9px; padding:.42rem .62rem; margin:.08rem 0; font-size:.84rem; }
[data-testid="stSidebar"] [data-testid="stRadio"] label:hover { background:#1a2b43; }
[data-testid="stSidebar"] [data-testid="stRadio"] div[role="radiogroup"] label[data-baseweb="radio"] > div:first-child { display:none; }
[data-testid="stSidebar"] [data-testid="stRadio"] label:has(input:checked) { background:linear-gradient(90deg,#233a60,#1a3554); border-left:3px solid var(--cyan); }
.brand { display:flex; align-items:center; gap:.65rem; font:800 1.25rem 'Manrope'; padding:.35rem .35rem 1.15rem; }
.brand-mark { width:34px;height:34px;border-radius:10px;display:grid;place-items:center;
  background:linear-gradient(135deg,#5b78ff,#2fd0c5); color:white!important; box-shadow:0 8px 22px #2e75b83d; }
.brand span { color:#62ded2; } .side-label { color:#7187a3!important;font-size:.68rem;font-weight:800;letter-spacing:.13em;margin:.2rem .5rem .35rem;text-transform:uppercase; }
[data-testid="stMetric"] { background:linear-gradient(145deg,#101d2e,#142238); border:1px solid var(--line); border-radius:14px; padding:14px 16px; box-shadow:0 8px 28px #02081726; min-height:112px; }
[data-testid="stMetricLabel"] { color:#9aabc1; font-size:.78rem; font-weight:700; text-transform:none; }
[data-testid="stMetricValue"] { color:#f4f8ff; font:800 1.48rem 'Manrope'; }
[data-testid="stMetricDelta"] { font-size:.72rem; }
.stButton>button, .stFormSubmitButton>button { border:1px solid #3b5575; border-radius:9px; background:linear-gradient(100deg,#4d69d8,#168f9b); color:#fff!important; font-weight:700; min-height:2.55rem; }
.stButton>button:hover, .stFormSubmitButton>button:hover { border-color:#64dcd2; box-shadow:0 8px 20px #256ca52b; }
.stTextInput input,.stNumberInput input,.stSelectbox div[data-baseweb="select"],.stTextArea textarea { background:#101c2c!important;border:1px solid #2a3d55!important;border-radius:9px!important;color:#edf4ff!important; }
div[data-baseweb="popover"] { background:#101c2c!important; }
.stTabs [data-baseweb="tab-list"] { gap:.4rem; } .stTabs [data-baseweb="tab"] { background:#101c2c;border:1px solid #26384e;border-radius:9px;color:#aab8ca!important; }
.stTabs [aria-selected="true"] { background:#1a2d48!important;color:#fff!important;border-color:#4b6688!important; }
[data-testid="stDataFrame"] { border:1px solid #26384e;border-radius:12px;overflow:hidden;background:#101c2c; }
.stDataFrame [data-testid="stDataFrameResizable"] { background:#101c2c; }
div[data-testid="stVerticalBlockBorderWrapper"] { background:#101c2c;border:1px solid #26384e!important;border-radius:14px!important; }
div[data-testid="stExpander"] { background:#101c2c;border:1px solid #26384e;border-radius:12px; }
.stAlert { border-radius:10px!important; } [data-testid="stTooltipIcon"] { color:#93a4ba!important; }
.eyebrow { color:#57d5c7;font-size:.68rem;font-weight:800;letter-spacing:.14em;text-transform:uppercase;margin-bottom:.35rem; }
.subtitle { color:#93a4ba;font-size:.92rem;margin:-.35rem 0 1.15rem; }
.hero { margin:.15rem 0 1.15rem;padding:1.25rem 1.45rem;border:1px solid #2a4b67;border-radius:16px;
  background:linear-gradient(115deg,#172b48 0%,#173950 58%,#125666 100%);box-shadow:0 15px 35px #02081738;position:relative;overflow:hidden; }
.hero:after { content:'';position:absolute;width:180px;height:180px;right:-70px;top:-110px;border-radius:50%;background:#55d4c412;border:1px solid #55d4c428; }
.hero h2 { margin:0 0 .28rem 0;font-size:1.42rem!important; } .hero p { color:#bdd0df;margin:0;font-size:.88rem; }
.panel { background:#101c2c;border:1px solid #26384e;border-radius:14px;padding:.85rem 1rem;box-shadow:0 10px 28px #02081720; }
.section-title { color:#edf4ff;font:700 1rem 'Manrope';margin:.2rem 0 .65rem; }
.status { display:inline-block;border-radius:30px;padding:.28rem .58rem;font-size:.72rem;font-weight:800; }
.status-good { background:#183d38;color:#67dabf; } .status-warn { background:#483925;color:#f4c77a; } .status-bad { background:#4a2732;color:#ff93a2; }
.login-shell { max-width:430px;margin:7vh auto 0;background:#101c2c;border:1px solid #26384e;border-radius:18px;padding:2rem;box-shadow:0 25px 70px #02081755; }
.login-shell h1 { margin:.2rem 0 .15rem; }.login-shell p { color:#93a4ba;margin-top:0; }
.footer { border-top:1px solid #26384e;margin-top:2.2rem;padding-top:.9rem;color:#71869e;font-size:.72rem; }
.control-row { background:#101c2c;border:1px solid #26384e;border-radius:12px;padding:.8rem 1rem;margin:.25rem 0 .8rem; }
@media (max-width: 900px) {
  .block-container { padding:.8rem 1rem 2rem; } [data-testid="stSidebar"] { min-width:230px; }
  [data-testid="stMetric"] { min-height:100px; } h1 { font-size:1.65rem!important; }
}
</style>
""",
    unsafe_allow_html=True,
)

if "token" not in st.session_state:
    st.session_state.token = None
if "username" not in st.session_state:
    st.session_state.username = ""


def api(method, path, **kwargs):
    headers = dict(kwargs.pop("headers", {}) or {})
    if st.session_state.get("token"):
        headers["Authorization"] = "Bearer " + st.session_state.token
    try:
        response = requests.request(method, API + path, headers=headers, timeout=25, **kwargs)
        if response.status_code == 401 and st.session_state.get("token"):
            st.session_state.token = None
            st.warning("Your session expired. Please sign in again.")
            st.rerun()
        if not response.ok:
            try:
                detail = response.json().get("detail", response.text)
            except Exception:
                detail = response.text
            st.error(f"{response.status_code} · {detail}")
            return None
        return response.json() if response.content else {}
    except requests.RequestException as exc:
        st.error(f"Cannot connect to PricePulse API at {API}. Start the backend first.")
        st.caption(str(exc))
        return None


def money(value):
    try:
        return f"₹{float(value):,.2f}"
    except (TypeError, ValueError):
        return "₹0.00"


def heading(kicker, title, subtitle=""):
    st.markdown(f'<div class="eyebrow">{kicker}</div><h1 style="margin:0">{title}</h1>', unsafe_allow_html=True)
    if subtitle:
        st.markdown(f'<div class="subtitle">{subtitle}</div>', unsafe_allow_html=True)


def table(data, empty="No records found."):
    if data is None:
        return
    if data:
        st.dataframe(pd.DataFrame(data), use_container_width=True, hide_index=True)
    else:
        st.info(empty)


def product_options(products):
    return {f"{p['name']}  ·  SKU {p['sku']}  ·  #{p['id']}": p["id"] for p in products}


def dark_plot(fig, height=320):
    fig.update_layout(
        height=height,
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(family="DM Sans", color="#9aabc1", size=12),
        margin=dict(l=12, r=12, t=18, b=10),
        legend=dict(orientation="h", y=-0.18),
        xaxis=dict(gridcolor="#22344a", zeroline=False),
        yaxis=dict(gridcolor="#22344a", zeroline=False),
    )
    st.plotly_chart(fig, use_container_width=True)


if not st.session_state.token:
    st.markdown(
        '<div class="login-shell"><div class="eyebrow">GLOWLOGICS · REVENUE INTELLIGENCE</div>'
        '<h1>Price<span style="color:#62ded2">Pulse</span></h1>'
        '<p>Adaptive Dynamic Pricing &amp; Revenue Optimization</p>',
        unsafe_allow_html=True,
    )
    with st.form("login_form"):
        username = st.text_input("Username", value="admin")
        password = st.text_input("Password", type="password")
        submitted = st.form_submit_button("Sign in to workspace", use_container_width=True)
    if submitted:
        result = api("POST", "/auth/login", json={"username": username, "password": password}, headers={})
        if result and result.get("access_token"):
            st.session_state.token = result["access_token"]
            st.session_state.username = result.get("username", username)
            st.rerun()
    st.caption("Use the administrator credentials configured in your project environment.")
    st.markdown("</div>", unsafe_allow_html=True)
    st.stop()


NAV = [
    ("Overview Dashboard", "⌂"),
    ("Products Management", "▦"),
    ("Orders Management", "⇄"),
    ("Inventory Management", "▤"),
    ("Competitor Price Intelligence", "◎"),
    ("Demand Forecasting", "◈"),
    ("Price Elasticity Analysis", "↗"),
    ("AI Price Recommendations", "✦"),
    ("Price Optimization", "⌁"),
    ("What-If Price Simulator", "◉"),
    ("Flash Sale Detection", "ϟ"),
    ("Price Approval Center", "✓"),
    ("Price History", "◷"),
    ("Analytics & Reports", "▥"),
    ("Real-Time Monitoring", "◉"),
    ("Settings", "⚙"),
]

with st.sidebar:
    st.markdown('<div class="brand"><div class="brand-mark">PP</div>Price<span>Pulse</span></div>', unsafe_allow_html=True)
    st.markdown('<div class="side-label">Workspace</div>', unsafe_allow_html=True)
    labels = [f"{icon}  {name}" for name, icon in NAV]
    selected_label = st.radio("Navigation", labels, label_visibility="collapsed")
    page = next(name for name, icon in NAV if f"{icon}  {name}" == selected_label)
    st.markdown("<hr>", unsafe_allow_html=True)
    st.caption(f"Signed in as **{st.session_state.username}**")
    live_refresh = st.toggle("Live refresh", value=True)
    if st.button("↪  Sign out", use_container_width=True):
        try:
            api("POST", "/auth/logout")
        finally:
            st.session_state.token = None
            st.rerun()

if live_refresh and page in ("Overview Dashboard", "Flash Sale Detection", "Real-Time Monitoring"):
    st_autorefresh(interval=5000, key="pricepulse_refresh")


if page == "Overview Dashboard":
    heading("COMMAND CENTER", "Business overview", "Live operational intelligence across revenue, pricing and inventory.")
    summary = api("GET", "/dashboard/summary")
    if summary is not None:
        st.markdown('<div class="hero"><h2>Make every price decision count.</h2><p>Monitor revenue, protect margins and respond to market movements from one workspace.</p></div>', unsafe_allow_html=True)
        c1, c2, c3, c4 = st.columns(4)
        c1.metric("Total Products", f"{summary.get('total_products', 0):,}", "Active catalogue")
        c2.metric("Total Revenue", money(summary.get("total_revenue")), "Completed orders")
        c3.metric("Average Selling Price", money(summary.get("average_price")), "Across active products")
        c4.metric("Total Orders", f"{summary.get('total_orders', 0):,}", "Lifetime")
        c1, c2, c3, c4 = st.columns(4)
        c1.metric("Average Profit Margin", money(summary.get("gross_profit")), "Gross profit")
        c2.metric("Revenue Growth", "Live", "Based on order timeline")
        c3.metric("Pending Approvals", summary.get("pending_recommendations", 0), "Requires review")
        c4.metric("Active Alerts", summary.get("low_stock_products", 0), "Low-stock products")

        left, right = st.columns([1.55, 1])
        with left:
            st.markdown('<div class="section-title">Revenue trend</div>', unsafe_allow_html=True)
            revenue = api("GET", "/dashboard/revenue")
            if revenue:
                rdf = pd.DataFrame(revenue)
                rdf["date"] = pd.to_datetime(rdf["date"])
                fig = px.area(rdf, x="date", y="revenue")
                fig.update_traces(line_color="#39d5c7", fillcolor="rgba(57,213,199,.12)", marker=dict(size=6))
                dark_plot(fig)
            else:
                st.info("Revenue activity will appear here after orders are created.")
        with right:
            st.markdown('<div class="section-title">Inventory distribution</div>', unsafe_allow_html=True)
            inv = api("GET", "/dashboard/inventory")
            if inv:
                idf = pd.DataFrame(inv).groupby("category", as_index=False)["stock"].sum()
                fig = px.pie(idf, names="category", values="stock", hole=.68, color_discrete_sequence=["#5b78ff","#39d5c7","#43c59e","#f3b95f","#9c78f2"])
                fig.update_traces(textfont_color="#edf4ff")
                dark_plot(fig)
            else:
                st.info("Add products to see inventory distribution.")

        left, right = st.columns(2)
        with left:
            st.markdown('<div class="section-title">Sales performance</div>', unsafe_allow_html=True)
            sales = api("GET", "/sales/analytics")
            if sales:
                sdf = pd.DataFrame(sales)
                fig = px.bar(sdf, x="category", y="revenue", color="units", color_continuous_scale=["#1c6b8f","#39d5c7"])
                dark_plot(fig)
            else:
                st.info("Sales will appear after products are included in completed orders.")
        with right:
            st.markdown('<div class="section-title">Latest pricing recommendations</div>', unsafe_allow_html=True)
            recs = api("GET", "/pricing/recommendations", params={"status": "pending"})
            if recs:
                table([{ "Product": r["product_id"], "Current": money(r["current_price"]), "Recommended": money(r["recommended_price"]), "Impact": money(r["expected_profit"]), "Status": r["status"] } for r in recs[:8]])
            else:
                st.info("No pending recommendations.")


elif page == "Products Management":
    heading("CATALOGUE", "Products management", "Maintain the product catalogue used by pricing and operations.")
    products = api("GET", "/products", params={"skip": 0, "limit": 500})
    if products is not None:
        search, category = st.columns([3, 1])
        query = search.text_input("Search products", placeholder="Name or SKU")
        category_filter = category.selectbox("Category", ["All"] + CATEGORIES)
        filtered = [p for p in products if query.lower() in (p["name"] + " " + p["sku"]).lower() and (category_filter == "All" or p["category"] == category_filter)]

        c1, c2, c3 = st.columns(3)
        c1.metric("Active products", len(products))
        c2.metric("Low stock", sum(p["stock"] <= p["reorder_threshold"] for p in products))
        c3.metric("Out of stock", sum(p["stock"] == 0 for p in products))
        table([{"Product": p["name"], "ID": p["id"], "SKU": p["sku"], "Category": p["category"], "Current price": money(p["current_price"]), "Cost": money(p["cost_price"]), "Stock": p["stock"], "Status": "Low" if p["stock"] <= p["reorder_threshold"] else "Healthy"} for p in filtered], "No products match the current filters.")

        tabs = st.tabs(["Add product", "Edit product"])
        with tabs[0]:
            with st.form("create_product", clear_on_submit=True):
                c1,c2,c3 = st.columns(3)
                sku=c1.text_input("SKU *"); name=c2.text_input("Product name *"); cat=c3.selectbox("Category",CATEGORIES)
                desc=st.text_area("Description", height=70)
                c1,c2,c3,c4=st.columns(4)
                cost=c1.number_input("Cost price",min_value=.01,value=100.0); price=c2.number_input("Selling price",min_value=.01,value=150.0); minp=c3.number_input("Minimum price",min_value=.01,value=110.0); maxp=c4.number_input("Maximum price",min_value=.01,value=250.0)
                c1,c2,c3,c4=st.columns(4)
                stock=c1.number_input("Opening stock",min_value=0,value=50); threshold=c2.number_input("Reorder threshold",min_value=0,value=10); comp=c3.number_input("Competitor price",min_value=0.0,value=155.0); season=c4.selectbox("Season",["all","summer","winter","monsoon","festive"])
                create=st.form_submit_button("Add product",use_container_width=True)
            if create:
                if not sku.strip() or not name.strip():
                    st.warning("SKU and product name are required.")
                elif minp > maxp or not minp <= price <= maxp:
                    st.warning("Selling price must be between minimum and maximum prices.")
                else:
                    r=api("POST","/products",json={"sku":sku.strip(),"name":name.strip(),"category":cat,"description":desc,"cost_price":cost,"current_price":price,"min_price":minp,"max_price":maxp,"stock":int(stock),"reorder_threshold":int(threshold),"competitor_price":comp,"season":season})
                    if r:
                        st.success("Product created."); st.rerun()
        with tabs[1]:
            if products:
                opts=product_options(products); selected=st.selectbox("Select product",list(opts)); pid=opts[selected]
                current=next(p for p in products if p["id"]==pid)
                with st.form("edit_product"):
                    c1,c2,c3=st.columns(3)
                    ename=c1.text_input("Name",current["name"]); esku=c2.text_input("SKU",current["sku"]); ecat=c3.selectbox("Category",CATEGORIES,index=CATEGORIES.index(current["category"]) if current["category"] in CATEGORIES else 0)
                    c1,c2,c3,c4=st.columns(4)
                    ecost=c1.number_input("Cost",min_value=.01,value=float(current["cost_price"])); eprice=c2.number_input("Selling",min_value=.01,value=float(current["current_price"])); emin=c3.number_input("Minimum",min_value=.01,value=float(current["min_price"])); emax=c4.number_input("Maximum",min_value=.01,value=float(current["max_price"]))
                    c1,c2,c3=st.columns(3)
                    estock=c1.number_input("Stock",min_value=0,value=int(current["stock"])); ethreshold=c2.number_input("Reorder",min_value=0,value=int(current["reorder_threshold"])); ecomp=c3.number_input("Competitor",min_value=0.0,value=float(current["competitor_price"] or 0))
                    edesc=st.text_area("Description","",height=70)
                    save=st.form_submit_button("Save changes")
                if save:
                    if emin > emax or not emin <= eprice <= emax:
                        st.warning("Selling price must be within configured bounds.")
                    else:
                        r=api("PUT",f"/products/{pid}",json={"sku":esku,"name":ename,"category":ecat,"description":edesc,"cost_price":ecost,"current_price":eprice,"min_price":emin,"max_price":emax,"stock":int(estock),"reorder_threshold":int(ethreshold),"competitor_price":ecomp,"season":current["season"]})
                        if r:
                            st.success("Product updated."); st.rerun()
                if st.button("Deactivate product",type="secondary"):
                    r=api("DELETE",f"/products/{pid}")
                    if r:
                        st.success("Product deactivated."); st.rerun()


elif page == "Orders Management":
    heading("OPERATIONS", "Orders management", "Create and review real customer order records.")
    orders=api("GET","/orders"); products=api("GET","/products",params={"limit":500}) or []
    if orders is not None:
        c1,c2,c3=st.columns(3)
        c1.metric("Total orders",len(orders)); c2.metric("Order value",money(sum(float(o["total"]) for o in orders))); c3.metric("Completed",sum(o["status"]=="completed" for o in orders))
        table([{ "Order ID":o["id"],"Product details":"See order items","Quantity":"—","Amount":money(o["total"]),"Date":o["created_at"],"Status":o["status"] } for o in orders],"No orders yet.")
    if products:
        with st.expander("Create order",expanded=not bool(orders)):
            opts=product_options(products)
            with st.form("create_order"):
                selected=st.selectbox("Product",list(opts)); p=next(p for p in products if p["id"]==opts[selected])
                qty=st.number_input(f"Quantity · Stock {p['stock']}",min_value=1,max_value=max(1,int(p["stock"])),value=1)
                submit=st.form_submit_button("Create order")
            if submit:
                r=api("POST","/orders",json={"items":[{"product_id":opts[selected],"quantity":int(qty)}]})
                if r:
                    st.success(f"Order #{r['order_id']} created · {money(r['total'])}"); st.rerun()
    else:
        st.info("Add a product before creating an order.")


elif page == "Inventory Management":
    heading("STOCK CONTROL", "Inventory management", "Monitor available, low and out-of-stock products.")
    inv=api("GET","/inventory"); products=api("GET","/products",params={"limit":500}) or []
    if inv is not None:
        low=[x for x in inv if x["status"]=="low"]; out=[x for x in inv if x["stock"]==0]
        c1,c2,c3,c4=st.columns(4)
        c1.metric("Tracked products",len(inv)); c2.metric("Available units",sum(x["stock"] for x in inv)); c3.metric("Low stock",len(low)); c4.metric("Out of stock",len(out))
        table([{ "Product":x["name"],"Available":x["stock"],"Reorder threshold":x["threshold"],"Status":"Out of stock" if x["stock"]==0 else "Low stock" if x["status"]=="low" else "Healthy"} for x in inv],"No inventory records.")
        if inv:
            idf=pd.DataFrame(inv)
            fig=px.bar(idf,x="name",y="stock",color="status",color_discrete_map={"normal":"#39d5c7","low":"#f3b95f"})
            dark_plot(fig,300)
        if products:
            opts=product_options(products)
            with st.expander("Update stock"):
                with st.form("stock_update"):
                    selected=st.selectbox("Product",list(opts)); qty=st.number_input("New quantity",min_value=0,value=0)
                    save=st.form_submit_button("Update inventory")
                if save:
                    r=api("PUT",f"/inventory/{opts[selected]}",params={"quantity":int(qty)})
                    if r:
                        st.success("Inventory updated."); st.rerun()


elif page == "Competitor Price Intelligence":
    heading("MARKET WATCH", "Competitor price intelligence", "Compare recorded competitor observations with your live catalogue.")
    products=api("GET","/products",params={"limit":500}) or []; comp=api("GET","/competitors")
    if products:
        if comp:
            cdf=pd.DataFrame(comp)
        else:
            cdf=pd.DataFrame(columns=["product_id","competitor","price"])
        combined=[]
        for p in products:
            observations=cdf[cdf["product_id"]==p["id"]] if not cdf.empty else pd.DataFrame()
            combined.append({"Product":p["name"],"Our price":p["current_price"],"Lowest competitor":float(observations["price"].min()) if not observations.empty else None})
        valid=[x for x in combined if x["Lowest competitor"] is not None]
        c1,c2,c3=st.columns(3)
        c1.metric("Catalogue products",len(products)); c2.metric("Recorded observations",len(comp or [])); c3.metric("Lowest observed",money(min([x["Lowest competitor"] for x in valid])) if valid else "N/A")
        if comp:
            table([{ "Competitor":x["competitor"],"Product ID":x["product_id"],"Observed price":money(x["price"]),"Observed at":x["observed_at"] } for x in comp],"No competitor observations.")
            if valid:
                fig=go.Figure()
                fig.add_bar(name="Our price",x=[x["Product"] for x in valid],y=[x["Our price"] for x in valid],marker_color="#5b78ff")
                fig.add_bar(name="Lowest competitor",x=[x["Product"] for x in valid],y=[x["Lowest competitor"] for x in valid],marker_color="#39d5c7")
                fig.update_layout(barmode="group")
                dark_plot(fig)
        else:
            st.info("No competitor observations recorded yet.")
    with st.expander("Record competitor price"):
        if products:
            opts=product_options(products)
            with st.form("competitor"):
                chosen=st.selectbox("Product",list(opts)); rival=st.text_input("Competitor name","Market Rival"); cp=st.number_input("Observed price",min_value=.01,value=500.0)
                save=st.form_submit_button("Save observation")
            if save:
                r=api("POST","/competitors/prices",json={"product_id":opts[chosen],"competitor":rival,"price":cp})
                if r:
                    st.success("Competitor price recorded."); st.rerun()


elif page == "Demand Forecasting":
    heading("MACHINE LEARNING", "Demand forecasting", "Train demand models and run demand predictions.")
    c1,c2=st.columns([1,3])
    if c1.button("Retrain models",use_container_width=True):
        with st.spinner("Training demand models…"):
            r=api("POST","/ml/train")
        if r:
            st.success("Training completed.")
    c2.info("Training uses the local synthetic sales dataset and does not automatically change product prices.")
    metrics=api("GET","/ml/metrics")
    if metrics:
        if metrics.get("metrics"):
            rows=[{"Model":name,"MAE":round(v["mae"],4),"RMSE":round(v["rmse"],4),"R²":round(v["r2"],4),"Train rows":v["train_size"],"Test rows":v["test_size"]} for name,v in metrics["metrics"].items()]
            table(rows)
        else:
            st.warning("No trained model metadata found. Retrain the models to create it.")
    with st.expander("Run demand prediction",expanded=True):
        with st.form("demand_predict"):
            c1,c2,c3=st.columns(3)
            cat=c1.selectbox("Category",CATEGORIES); price=c2.number_input("Candidate price",min_value=.01,value=500.0); comp=c3.number_input("Competitor price",min_value=0.0,value=520.0)
            c1,c2,c3,c4=st.columns(4)
            stock=c1.number_input("Stock",min_value=0,value=30); recent=c2.number_input("Recent average",min_value=0.0,value=5.0); discount=c3.slider("Discount %",0,80,0); period=c4.selectbox("Forecast period",["Next 7 days","Next 30 days","Next quarter"])
            run=st.form_submit_button("Predict demand")
        if run:
            r=api("POST","/ml/predict",json={"category":cat,"price":price,"competitor_price":comp,"stock":int(stock),"day_of_week":datetime.now().weekday(),"month":datetime.now().month,"festival":0,"recent_avg":recent,"discount_pct":discount})
            if r:
                c1,c2=st.columns(2); c1.metric("Predicted demand",f"{r['demand']:,.2f} units"); c2.metric("Selected model",r["model"])


elif page == "Price Elasticity Analysis":
    heading("MARKET RESPONSE", "Price elasticity analysis", "Estimate product-wise demand sensitivity from recorded sales observations.")
    products=api("GET","/products",params={"limit":500}) or []
    if products:
        opts=product_options(products)
        selected=st.selectbox("Product",list(opts))
        if st.button("Calculate elasticity"):
            r=api("GET",f"/ml/elasticity/{opts[selected]}")
            if r:
                c1,c2,c3=st.columns(3)
                c1.metric("Elasticity coefficient","N/A" if r["elasticity"] is None else f"{r['elasticity']:,.3f}")
                c2.metric("Reliability","Reliable" if r["reliable"] else "Insufficient")
                c3.metric("Model R²","N/A" if r.get("r2") is None else f"{r['r2']:,.3f}")
                st.info(r["message"])
    else:
        st.info("Add products to analyze elasticity.")


elif page in ("AI Price Recommendations", "Price Optimization", "Price Approval Center"):
    if page == "AI Price Recommendations":
        heading("PRICING INTELLIGENCE", "AI price recommendations", "Generate explainable recommendations under live product constraints.")
    elif page == "Price Optimization":
        heading("REVENUE ENGINE", "Price optimization", "Compare pricing objectives and optimization impact.")
    else:
        heading("APPROVAL WORKFLOW", "Price approval center", "Approve or reject pending recommendations; approvals update live prices.")
    products=api("GET","/products",params={"limit":500}) or []
    if products:
        opts=product_options(products)
        with st.form("recommendation"):
            c1,c2,c3=st.columns(3)
            selected=c1.selectbox("Product",list(opts)); objective=c2.selectbox("Objective",["profit","revenue","balanced"]); movement=c3.slider("Max change",1,50,15,format="%d%%")
            generate=st.form_submit_button("Generate recommendation")
        if generate:
            r=api("POST","/pricing/recommend",json={"product_id":opts[selected],"objective":objective,"max_change_pct":movement})
            if r:
                c1,c2,c3,c4=st.columns(4)
                c1.metric("Current",money(r["current_price"])); c2.metric("Recommended",money(r["recommended_price"]),f"{r['change_pct']:+.2f}%")
                c3.metric("Expected revenue",money(r["expected_revenue"])); c4.metric("Expected profit",money(r["expected_profit"]))
                st.info(r["explanation"])
        st.markdown('<div class="section-title">Pending recommendations</div>',unsafe_allow_html=True)
        recs=api("GET","/pricing/recommendations",params={"status":"pending"})
        if recs:
            table([{ "Recommendation":r["id"],"Product":r["product_id"],"Current":money(r["current_price"]),"Recommended":money(r["recommended_price"]),"Demand":round(r["predicted_demand"],2),"Revenue":money(r["expected_revenue"]),"Profit":money(r["expected_profit"]),"Explanation":r["explanation"] } for r in recs],"No pending recommendations.")
            ids={f"Recommendation #{r['id']} · Product #{r['product_id']}":r["id"] for r in recs}
            with st.form("decision"):
                chosen=st.selectbox("Recommendation",list(ids)); decision=st.radio("Decision",["approve","reject"],horizontal=True)
                confirm=st.form_submit_button("Submit decision")
            if confirm:
                r=api("POST","/pricing/approve",json={"recommendation_id":ids[chosen],"decision":decision})
                if r:
                    st.success(f"Recommendation {decision}d."); st.rerun()
        else:
            st.info("No pending recommendations.")
    else:
        st.info("Add products to enable recommendations.")


elif page == "What-If Price Simulator":
    heading("SCENARIO PLANNING", "What-if price simulator", "Explore hypothetical prices without changing live catalogue values.")
    products=api("GET","/products",params={"limit":500}) or []
    if products:
        opts=product_options(products)
        with st.form("simulator"):
            c1,c2,c3=st.columns(3)
            selected=c1.selectbox("Product",list(opts)); p=next(p for p in products if p["id"]==opts[selected])
            hypothetical=c2.number_input("Proposed price",min_value=.01,value=float(p["current_price"]),step=10.0); movement=c3.slider("Allowed movement",1,50,50)
            objective=st.selectbox("Objective",["profit","revenue","balanced"])
            run=st.form_submit_button("Run simulation")
        if run:
            r=api("POST","/pricing/simulate",params={"hypothetical_price":hypothetical},json={"product_id":opts[selected],"objective":objective,"max_change_pct":movement})
            if r:
                c1,c2,c3,c4=st.columns(4)
                c1.metric("Current price",money(p["current_price"])); c2.metric("Demand",f"{r['demand']:,.2f}"); c3.metric("Expected revenue",money(r["revenue"])); c4.metric("Expected profit",money(r["profit"]))
                fig=go.Figure(data=[
                    go.Bar(name="Current revenue",x=["Revenue"],y=[p["current_price"]*r["units"]],marker_color="#5b78ff"),
                    go.Bar(name="Simulated revenue",x=["Revenue"],y=[r["revenue"]],marker_color="#39d5c7"),
                ])
                dark_plot(fig)
                st.caption(f"Estimate source: {r['source']} · {r['note']}")
    else:
        st.info("Add products to run a simulation.")


elif page in ("Flash Sale Detection", "Real-Time Monitoring"):
    if page == "Flash Sale Detection":
        heading("REAL-TIME MONITOR", "Flash sale detection", "Observe unusual demand activity and event-driven alerts.")
    else:
        heading("SYSTEM TELEMETRY", "Real-time monitoring", "Review Kafka, Redis and PricePulse event stream status.")
    realtime=api("GET","/realtime/status")
    if realtime is not None:
        c1,c2,c3,c4=st.columns(4)
        c1.metric("Events processed",f"{realtime.get('events_processed',0):,}")
        c2.metric("Flash alerts",realtime.get("flash_alerts",0))
        c3.metric("Redis","Connected" if realtime.get("redis_connected") else "Offline")
        c4.metric("Kafka","Configured" if realtime.get("kafka_configured") else "Not configured")
        st.caption(f"Rolling window: {realtime.get('window_seconds',300)//60} minutes · Flash threshold: {realtime.get('flash_sale_order_threshold',5)}")
        table(realtime.get("recent_events",[]),"No realtime events processed.")
        if realtime.get("last_event"):
            st.markdown('<div class="section-title">Latest event</div>',unsafe_allow_html=True)
            st.json(realtime["last_event"])
        if not realtime.get("redis_connected"):
            st.warning("Realtime services are offline. Start Kafka and Redis from Docker Compose to enable event processing.")
    st.markdown('<div class="section-title">Historical flash-sale scan</div>',unsafe_allow_html=True)
    if st.button("Run historical scan"):
        r=api("POST","/monitoring/flash-sales")
        if r:
            c1,c2=st.columns(2); c1.metric("Events detected",r["detected"]); c2.metric("Scan status","Complete")
            table(r["alerts"],"No unusual sales spikes detected.")


elif page == "Price History":
    heading("AUDIT TRAIL", "Price history", "Review approved price changes and their recorded timestamps.")
    history=api("GET","/pricing/history")
    if history is not None:
        table([{ "Product":h["product_id"],"Previous":money(h["previous_price"]),"Updated":money(h["new_price"]),"Change %":round((h["new_price"]/h["previous_price"]-1)*100,2) if h["previous_price"] else 0,"Timestamp":h["created_at"],"Actor":h["actor"],"Reason":h["reason"] } for h in history],"No approved price changes recorded.")
        if history:
            hdf=pd.DataFrame(history); hdf["created_at"]=pd.to_datetime(hdf["created_at"])
            fig=px.line(hdf,x="created_at",y="new_price",color=hdf["product_id"].astype(str),markers=True)
            dark_plot(fig)


elif page == "Analytics & Reports":
    heading("INSIGHTS", "Analytics & reports", "Review sales, inventory and model performance reports.")
    tabs=st.tabs(["Sales","Inventory","Models"])
    with tabs[0]:
        sales=api("GET","/sales/analytics")
        if sales:
            sdf=pd.DataFrame(sales)
            c1,c2=st.columns(2); c1.metric("Category revenue",money(sdf["revenue"].sum())); c2.metric("Units sold",f"{int(sdf['units'].sum()):,}")
            fig=px.bar(sdf,x="category",y=["units","revenue"],barmode="group")
            dark_plot(fig)
        else:
            st.info("No sales analytics available.")
    with tabs[1]:
        inv=api("GET","/inventory")
        if inv:
            idf=pd.DataFrame(inv)
            fig=px.bar(idf,x="name",y="stock",color="status",color_discrete_map={"normal":"#39d5c7","low":"#f3b95f"})
            dark_plot(fig)
            table(inv)
        else:
            st.info("No inventory records available.")
    with tabs[2]:
        metrics=api("GET","/ml/metrics")
        if metrics and metrics.get("metrics"):
            table([{"Model":name,**values} for name,values in metrics["metrics"].items()])
        else:
            st.info("No trained model metrics available.")


elif page == "Settings":
    heading("WORKSPACE CONFIGURATION", "Settings", "Review API connectivity and system safeguards.")
    health=api("GET","/health"); status=api("GET","/monitoring/status")
    c1,c2=st.columns(2)
    with c1:
        st.markdown('<div class="section-title">API connection</div>',unsafe_allow_html=True)
        if health:
            st.success(f"{health.get('service','PricePulse API')} · {health.get('status','unknown')}")
        st.code(API)
    with c2:
        st.markdown('<div class="section-title">Pricing safeguards</div>',unsafe_allow_html=True)
        if status:
            st.success("Automatic pricing disabled" if not status.get("automatic_pricing") else "Automatic pricing enabled")
            st.caption(status.get("mode",""))
    st.warning("Recommendations require manual approval. Simulations do not change product prices.")
    st.markdown('<div class="section-title">Data storage</div>',unsafe_allow_html=True)
    st.write("The active development configuration uses the local SQLite database file `pricepulse.db`.")


st.markdown('<div class="footer">PRICEPULSE · GLOWLOGICS &nbsp; | &nbsp; Adaptive Dynamic Pricing &amp; Revenue Optimization Engine</div>', unsafe_allow_html=True)
