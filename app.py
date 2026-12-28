import os
import html
import math
import tempfile

import requests
import pandas as pd
import gradio as gr
import spaces


# ============================================================
# REVENUE MIND - GROWTH SIGNAL STUDIO
# ============================================================

COLS = [
    "Advertiser",
    "Previous_Spend",
    "Current_Spend",
    "Revenue",
    "ROAS"
]

CAMPAIGN_COLS = [
    "Advertiser",
    "Campaign",
    "Period",
    "Spend",
    "Impressions",
    "Clicks",
    "Conversions",
    "Attributed_Sales"
]


# ============================================================
# DASHBOARD STYLING
# ============================================================

STYLE = """
body,
.gradio-container {
    background: #070c1d !important;
    color: #f2f5ff !important;
    font-family: Inter, Arial, sans-serif !important;
}

.gradio-container {
    max-width: 1550px !important;
    padding: 18px !important;
}

.gradio-container .block,
.gradio-container .form {
    border-color: #283653 !important;
}

.gradio-container button.primary {
    background: #655cff !important;
    color: white !important;
    font-weight: 750 !important;
}

.gradio-container .tab-nav button,
.gradio-container [role="tab"] {
    color: #eef2ff !important;
    opacity: 1 !important;
    font-weight: 750 !important;
}

.gradio-container .tab-nav button.selected,
.gradio-container [role="tab"][aria-selected="true"] {
    background: #36346b !important;
    color: white !important;
}

.gradio-container .prose,
.gradio-container .prose *,
.gradio-container label {
    color: #e9efff !important;
}

.gradio-container input,
.gradio-container textarea {
    color: #f4f6ff !important;
    background: #18223b !important;
}

.studio {
    color: #f2f5ff !important;
}

.studio * {
    box-sizing: border-box;
}

.studio .head {
    display: flex;
    justify-content: space-between;
    gap: 15px;
    align-items: center;
    padding: 12px 6px 24px;
    border-bottom: 1px solid #28334d;
}

.studio h1 {
    font-size: 26px;
    font-weight: 800;
    margin: 0;
    color: white !important;
}

.studio h2 {
    font-size: 19px;
    font-weight: 750;
    margin: 0 0 6px;
    color: white !important;
}

.studio h3 {
    color: white !important;
}

.studio p {
    margin: 5px 0;
    color: #9fb2d2 !important;
    font-size: 13px;
}

.studio .brand {
    display: flex;
    gap: 15px;
    align-items: center;
}

.studio .logo {
    background: linear-gradient(135deg, #9b5cff, #35c6ef);
    border-radius: 14px;
    padding: 13px;
    font-size: 23px;
    color: white !important;
}

.studio .tag {
    font-size: 12px;
    background: #242858;
    border: 1px solid #444c8e;
    padding: 5px 9px;
    border-radius: 8px;
    color: #b9c5ff !important;
}

.studio .grid4 {
    display: grid;
    grid-template-columns: repeat(4, minmax(0, 1fr));
    gap: 16px;
    margin: 23px 0;
}

.studio .grid3 {
    display: grid;
    grid-template-columns: repeat(3, minmax(0, 1fr));
    gap: 16px;
    margin: 20px 0;
}

.studio .grid2 {
    display: grid;
    grid-template-columns: repeat(2, minmax(0, 1fr));
    gap: 16px;
    margin: 20px 0;
}

.studio .panel {
    background: #10182c;
    border: 1px solid #273550;
    border-radius: 19px;
    padding: 22px;
    min-width: 0;
}

.studio .label {
    font-size: 13px;
    font-weight: 650;
    color: #a7bbda !important;
}

.studio .big {
    font-size: 30px;
    font-weight: 800;
    color: white !important;
    margin: 10px 0;
}

.studio .small {
    font-size: 12px;
    color: #a9bddb !important;
}

.studio .red {
    color: #ff718d !important;
}

.studio .green {
    color: #40e2b2 !important;
}

.studio .purple {
    color: #a9a3ff !important;
}

.studio .badge {
    display: inline-block;
    padding: 5px 10px;
    border-radius: 30px;
    background: #55253d;
    color: #ffafc3 !important;
    font-weight: 750;
    font-size: 12px;
}

.studio .badge.watch {
    background: #4b3b24;
    color: #ffda94 !important;
}

.studio .badge.healthy {
    background: #1b473d;
    color: #8ef5cb !important;
}

.studio .account {
    background: #0c1427;
    border: 1px solid #283652;
    border-radius: 17px;
    padding: 20px;
    min-width: 0;
}

.studio .account h3 {
    font-size: 17px;
    margin: 0;
}

.studio .account .stats {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 6px;
    background: #19233b;
    border-radius: 11px;
    padding: 13px;
    margin: 16px 0;
}

.studio .account .stats div {
    font-size: 12px;
    color: #a6b8d7 !important;
}

.studio .account .stats b {
    display: block;
    color: white !important;
    font-size: 15px;
    margin-top: 5px;
}

.studio .rowhead {
    display: flex;
    justify-content: space-between;
    align-items: center;
    gap: 10px;
}

.studio .bars {
    display: flex;
    align-items: flex-end;
    gap: 12px;
    height: 210px;
    padding: 12px 0 0;
    border-bottom: 1px solid #354461;
}

.studio .barcol {
    flex: 1;
    min-width: 0;
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: end;
    height: 100%;
    gap: 4px;
}

.studio .bar {
    width: 58%;
    border-radius: 5px 5px 0 0;
    background: #6c66f5;
    min-height: 3px;
}

.studio .barlabel {
    font-size: 11px;
    overflow: hidden;
    text-overflow: ellipsis;
    white-space: nowrap;
    max-width: 100%;
    color: #c0cbe0 !important;
}

.studio .progress {
    height: 10px;
    border-radius: 10px;
    background: #26344c;
    overflow: hidden;
    margin: 10px 0;
}

.studio .progress span {
    display: block;
    height: 100%;
    background: linear-gradient(90deg, #28cda4, #b5f28c);
    border-radius: 10px;
}

.studio table {
    border-collapse: collapse;
    width: 100%;
    font-size: 13px;
}

.studio th,
.studio td {
    padding: 12px;
    border-bottom: 1px solid #2b3952;
    text-align: left;
    color: #dce7fa !important;
}

.studio .note {
    border: 1px solid #334463;
    border-radius: 12px;
    padding: 13px 16px;
    background: #17223b;
    color: #c9d7ee !important;
    margin: 12px 0;
    font-size: 13px;
}

.studio .drawer {
    display: none;
    position: fixed;
    right: 0;
    top: 0;
    height: 100vh;
    width: min(510px, 100vw);
    z-index: 9999;
    background: #111a30;
    border-left: 2px solid #716bff;
    box-shadow: -15px 0 70px #000a;
    padding: 28px;
    overflow: auto;
}

.studio .drawer.open {
    display: block;
}

.studio .drawer-backdrop {
    display: none;
    position: fixed;
    inset: 0;
    background: #0009;
    z-index: 9998;
}

.studio .drawer-backdrop.open {
    display: block;
}

.studio .drawer .section {
    background: #090f20;
    border: 1px solid #283653;
    border-radius: 16px;
    padding: 19px;
    margin: 16px 0;
}

.studio .drawer pre {
    white-space: pre-wrap;
    overflow-wrap: anywhere;
    color: #63e8f3 !important;
    font-size: 12px;
}

.studio .drawer button,
.studio .account button.action {
    background: #283755;
    border: 1px solid #4c5d81;
    border-radius: 9px;
    color: white;
    padding: 10px;
    cursor: pointer;
}

.studio .account button.action {
    width: 100%;
    margin-top: 15px;
}

.studio .drawer-close {
    float: right;
}

@media(max-width:1000px) {
    .studio .grid4 {
        grid-template-columns: repeat(2, 1fr);
    }

    .studio .grid3 {
        grid-template-columns: repeat(2, 1fr);
    }
}

@media(max-width:650px) {
    .studio .grid4,
    .studio .grid3,
    .studio .grid2 {
        grid-template-columns: 1fr;
    }

    .studio h1 {
        font-size: 21px;
    }

    .studio .head {
        display: block;
    }
}
"""


# ============================================================
# HELPER FUNCTIONS
# ============================================================

def esc(value):
    return html.escape(str(value), quote=True)


def cash(value):
    value = float(value)

    if abs(value) >= 1e6:
        return f"${value / 1e6:,.2f}M"

    if abs(value) >= 1000:
        return f"${value / 1000:,.1f}K"

    return f"${value:,.2f}"


def ratio(numerator, denominator, multiplier=1):
    if float(denominator) <= 0:
        return None

    return (
        float(numerator)
        / float(denominator)
        * multiplier
    )


def metric(value, suffix="", digits=2):
    if value is None or not math.isfinite(value):
        return "N/A"

    return f"{value:,.{digits}f}{suffix}"


def shell(body):
    return '<div class="studio">' + body + '</div>'


def header():
    return """
    <div class="head">
        <div class="brand">
            <div class="logo">✦</div>
            <div>
                <h1>
                    Growth Signal Studio — Revenue Mind
                    <span class="tag">PS-07</span>
                </h1>
                <p>
                    Advertiser retention · Supplier expansion ·
                    Performance intelligence · Joint business planning
                </p>
            </div>
        </div>
        <span class="tag">DATA-DRIVEN INTELLIGENCE</span>
    </div>
    """


def panel(title, body, subtitle=""):
    return (
        '<section class="panel">'
        f'<h2>{esc(title)}</h2>'
        f'<p>{esc(subtitle)}</p>'
        f'{body}'
        '</section>'
    )


def stat(label, value, detail, cls=""):
    return (
        '<div class="panel">'
        f'<div class="label">{esc(label)}</div>'
        f'<div class="big {cls}">{esc(value)}</div>'
        f'<div class="small">{esc(detail)}</div>'
        '</div>'
    )


def notice(text):
    return shell(
        header()
        + f'<div class="note">{esc(text)}</div>'
    )


# ============================================================
# DATA VALIDATION
# ============================================================

def read_uploaded_data(path):

    if not path:
        raise ValueError("Upload a CSV or XLSX file.")

    if path.lower().endswith(".csv"):
        return pd.read_csv(path)

    if path.lower().endswith(".xlsx"):
        return pd.read_excel(path, engine="openpyxl")

    raise ValueError("Only CSV and XLSX files are supported.")


def validate_advertisers(path):

    df = read_uploaded_data(path).copy()

    missing = [
        column for column in COLS
        if column not in df.columns
    ]

    if missing:
        raise ValueError(
            "Missing advertiser columns: "
            + ", ".join(missing)
        )

    if df.empty:
        raise ValueError("Advertiser file is empty.")

    df["Advertiser"] = (
        df["Advertiser"]
        .astype("string")
        .str.strip()
    )

    if (
        df["Advertiser"].isna().any()
        or df["Advertiser"].eq("").any()
        or df["Advertiser"].str.casefold().duplicated().any()
    ):
        raise ValueError(
            "Advertiser names must be present and unique."
        )

    for column in COLS[1:]:
        df[column] = pd.to_numeric(
            df[column],
            errors="coerce"
        )

    if (
        df[COLS[1:]].isna().any().any()
        or (df[COLS[1:]] < 0).any().any()
        or not df[COLS[1:]].apply(
            lambda col: col.map(math.isfinite)
        ).all().all()
    ):
        raise ValueError(
            "Advertiser metrics must be finite, "
            "nonnegative numbers."
        )

    baseline = df["Previous_Spend"].where(
        df["Previous_Spend"] > 0
    )

    df["Spend_Change"] = (
        (
            df["Current_Spend"]
            - df["Previous_Spend"]
        )
        / baseline
        * 100
    ).round(1)

    def classify_risk(change):

        if pd.isna(change):
            return "No baseline"

        if change <= -30:
            return "High"

        if change <= -15:
            return "Watch"

        return "Healthy"

    df["Risk"] = df["Spend_Change"].apply(
        classify_risk
    )

    maximum_spend = max(
        float(df["Current_Spend"].max()),
        1
    )

    df["Opportunity_Score"] = (
        50 * df["ROAS"].clip(0, 5) / 5
        + 50 * (
            1 - df["Current_Spend"] / maximum_spend
        )
    ).round(1)

    return df


# ============================================================
# CAMPAIGN PERFORMANCE INTELLIGENCE
# ============================================================

def validate_campaigns(path):

    df = read_uploaded_data(path).copy()

    missing = [
        column for column in CAMPAIGN_COLS
        if column not in df.columns
    ]

    if missing:
        raise ValueError(
            "Missing campaign columns: "
            + ", ".join(missing)
        )

    if df.empty:
        raise ValueError("Campaign file is empty.")

    for column in ["Advertiser", "Campaign"]:

        df[column] = (
            df[column]
            .astype("string")
            .str.strip()
        )

        if (
            df[column].isna().any()
            or df[column].eq("").any()
        ):
            raise ValueError(
                f"{column} cannot be empty."
            )

    numeric_columns = [
        "Spend",
        "Impressions",
        "Clicks",
        "Conversions",
        "Attributed_Sales"
    ]

    for column in numeric_columns:
        df[column] = pd.to_numeric(
            df[column],
            errors="coerce"
        )

    if (
        df[numeric_columns].isna().any().any()
        or (df[numeric_columns] < 0).any().any()
        or not df[numeric_columns].apply(
            lambda col: col.map(math.isfinite)
        ).all().all()
    ):
        raise ValueError(
            "Campaign metrics must be finite, "
            "nonnegative numbers."
        )

    periods = df["Period"].astype(str).str.strip()

    if not periods.str.fullmatch(
        r"\d{4}-\d{2}(-\d{2})?"
    ).all():
        raise ValueError(
            "Period must be YYYY-MM or YYYY-MM-DD."
        )

    df["Period"] = pd.to_datetime(
        periods.str[:7] + "-01",
        errors="coerce"
    )

    if df["Period"].isna().any():
        raise ValueError("Invalid campaign period.")

    df["Advertiser_Key"] = (
        df["Advertiser"].str.casefold()
    )

    return df.groupby(
        ["Advertiser_Key", "Campaign", "Period"],
        as_index=False
    )[numeric_columns].sum()


def campaign_health(now, prior):

    if prior is None:
        return (
            "Insufficient History",
            ["No earlier reporting period for comparison."],
            ["Upload at least two monthly periods."]
        )

    signals = []
    actions = []

    def check_decline(
        label,
        old,
        new,
        threshold,
        action
    ):

        if (
            old is not None
            and new is not None
            and old > 0
            and new < old * (1 - threshold)
        ):
            decline = (1 - new / old) * 100

            signals.append(
                f"{label} decreased {decline:.1f}%."
            )

            actions.append(action)

    check_decline(
        "Spend",
        float(prior.Spend),
        float(now.Spend),
        0.30,
        "Check budget caps, pacing and pauses."
    )

    check_decline(
        "ROAS",
        ratio(
            prior.Attributed_Sales,
            prior.Spend
        ),
        ratio(
            now.Attributed_Sales,
            now.Spend
        ),
        0.20,
        "Review targeting, product performance "
        "and attribution."
    )

    check_decline(
        "Conversion rate",
        ratio(
            prior.Conversions,
            prior.Clicks
        ),
        ratio(
            now.Conversions,
            now.Clicks
        ),
        0.20,
        "Check landing pages, product availability "
        "and traffic quality."
    )

    old_cpc = ratio(
        prior.Spend,
        prior.Clicks
    )

    new_cpc = ratio(
        now.Spend,
        now.Clicks
    )

    if (
        old_cpc is not None
        and new_cpc is not None
        and old_cpc > 0
        and new_cpc > old_cpc * 1.2
    ):

        increase = (
            new_cpc / old_cpc - 1
        ) * 100

        signals.append(
            f"CPC increased {increase:.1f}%."
        )

        actions.append(
            "Review bids, auctions and "
            "expensive traffic segments."
        )

    count = len(signals)

    if count >= 3:
        status = "Critical"

    elif count == 2:
        status = "Needs Attention"

    elif count == 1:
        status = "Watch"

    else:
        status = "Stable"

    return (
        status,
        signals or [
            "No configured deterioration threshold triggered."
        ],
        actions or [
            "Monitor against advertiser targets."
        ]
    )


def campaign_view(accounts, campaign_path, chosen):

    if not campaign_path:
        return notice(
            "Upload optional campaign data to analyze "
            "advertiser campaign performance."
        )

    try:

        grouped = validate_campaigns(
            campaign_path
        )

        selected = str(chosen or "").strip()

        if selected:

            targets = accounts[
                accounts["Advertiser"].str.casefold()
                == selected.casefold()
            ]

            if targets.empty:
                return notice(
                    "Selected advertiser not found."
                )

        else:

            targets = accounts[
                accounts["Risk"].isin(
                    ["High", "Watch"]
                )
            ]

        if targets.empty:
            return notice(
                "No matching at-risk advertisers found."
            )

        grouped = grouped[
            grouped["Advertiser_Key"].isin(
                targets["Advertiser"].str.casefold()
            )
        ]

        if grouped.empty:
            return notice(
                "No matching campaigns found."
            )

        cards = []
        summary = []

        for (key, campaign), group in grouped.groupby(
            ["Advertiser_Key", "Campaign"],
            sort=True
        ):

            group = group.sort_values("Period")

            now = group.iloc[-1]

            prior = (
                group.iloc[-2]
                if len(group) > 1
                else None
            )

            status, reasons, actions = campaign_health(
                now,
                prior
            )

            account = targets[
                targets["Advertiser"].str.casefold()
                == key
            ].iloc[0]

            spend = float(now.Spend)
            sales = float(now.Attributed_Sales)

            metrics = [
                ("Spend", cash(spend)),
                ("Attributed Sales", cash(sales)),
                ("Impressions", f"{now.Impressions:,.0f}"),
                ("Clicks", f"{now.Clicks:,.0f}"),
                ("Conversions", f"{now.Conversions:,.0f}"),
                (
                    "CTR",
                    metric(
                        ratio(
                            now.Clicks,
                            now.Impressions,
                            100
                        ),
                        "%"
                    )
                ),
                (
                    "CPC",
                    metric(
                        ratio(
                            now.Spend,
                            now.Clicks
                        )
                    )
                ),
                (
                    "CVR",
                    metric(
                        ratio(
                            now.Conversions,
                            now.Clicks,
                            100
                        ),
                        "%"
                    )
                ),
                (
                    "CPA",
                    metric(
                        ratio(
                            now.Spend,
                            now.Conversions
                        )
                    )
                ),
                (
                    "ROAS",
                    metric(
                        ratio(
                            sales,
                            spend
                        ),
                        "x"
                    )
                )
            ]

            table = "<table>"

            for label, value in metrics:
                table += (
                    "<tr>"
                    f"<td>{esc(label)}</td>"
                    f"<td>{esc(value)}</td>"
                    "</tr>"
                )

            table += "</table>"

            reasons_html = "".join(
                f"<li>{esc(reason)}</li>"
                for reason in reasons
            )

            actions_html = "".join(
                f"<li>{esc(action)}</li>"
                for action in actions
            )

            badge = (
                "healthy"
                if status == "Stable"
                else "watch"
                if status in [
                    "Watch",
                    "Insufficient History"
                ]
                else ""
            )

            cards.append(
                '<div class="account">'
                '<div class="rowhead">'
                f'<h3>{esc(campaign)}</h3>'
                f'<span class="badge {badge}">'
                f'{esc(status)}</span>'
                '</div>'
                f'<p>{esc(account.Advertiser)} · '
                f'Risk: {esc(account.Risk)} · '
                f'{now.Period.strftime("%Y-%m")}</p>'
                + table
                + '<div class="note">'
                '<b>Diagnosis</b><ul>'
                + reasons_html
                + '</ul></div>'
                '<div class="note">'
                '<b>Recommended Actions</b><ul>'
                + actions_html
                + '</ul></div></div>'
            )

            summary.append(
                (status, spend, sales)
            )

        total_spend = sum(
            item[1] for item in summary
        )

        total_sales = sum(
            item[2] for item in summary
        )

        cards_top = (
            '<div class="grid4">'
            + stat(
                "Campaigns Analyzed",
                len(summary),
                "Matching advertiser campaigns"
            )
            + stat(
                "Critical Campaigns",
                sum(
                    item[0] == "Critical"
                    for item in summary
                ),
                "Three or more deterioration signals",
                "red"
            )
            + stat(
                "Latest Campaign Spend",
                cash(total_spend),
                "Latest period per campaign"
            )
            + stat(
                "Blended ROAS",
                metric(
                    ratio(
                        total_sales,
                        total_spend
                    ),
                    "x"
                ),
                "Across latest available periods",
                "green"
            )
            + "</div>"
        )

        caveat = (
            '<div class="note">'
            'Campaign health uses rule-based comparisons, '
            'not predicted churn probability. '
            'Portfolio totals may mix different reporting months.'
            '</div>'
        )

        return shell(
            header()
            + cards_top
            + panel(
                "Campaign Performance Intelligence",
                caveat
                + '<div class="grid3">'
                + "".join(cards)
                + "</div>",
                "At-risk advertiser campaign diagnosis"
            )
        )

    except Exception as error:
        return notice(
            f"Campaign analysis error: {error}"
        )


# ============================================================
# DASHBOARD CHARTS
# ============================================================

def bar_chart(df):

    top = df.sort_values(
        "Current_Spend",
        ascending=False
    ).head(9)

    maximum = max(
        float(top["Current_Spend"].max()),
        1
    )

    bars = []

    for row in top.itertuples():

        height = max(
            3,
            float(row.Current_Spend)
            / maximum
            * 170
        )

        bars.append(
            '<div class="barcol">'
            f'<div class="bar" style="height:{height:.1f}px">'
            '</div>'
            f'<div class="barlabel" '
            f'title="{esc(row.Advertiser)}">'
            f'{esc(str(row.Advertiser)[:12])}'
            '</div></div>'
        )

    return (
        '<div class="bars">'
        + "".join(bars)
        + "</div>"
        "<p>Current advertising spend by account</p>"
    )


def risk_chart(df):

    top = df.sort_values(
        "Spend_Change"
    ).head(9)

    result = []

    for row in top.itertuples():

        if pd.isna(row.Spend_Change):
            continue

        risk_class = (
            "red"
            if row.Risk == "High"
            else "green"
        )

        color = (
            "#ff6485"
            if row.Risk == "High"
            else "#7772ff"
        )

        width = min(
            abs(float(row.Spend_Change)),
            100
        )

        result.append(
            '<div style="margin:11px 0">'
            '<div class="rowhead">'
            f'<span class="small">{esc(row.Advertiser)}</span>'
            f'<b class="{risk_class}">'
            f'{row.Spend_Change:+.1f}%</b>'
            '</div>'
            '<div class="progress">'
            f'<span style="width:{width:.1f}%;'
            f'background:{color}"></span>'
            '</div></div>'
        )

    return "".join(result)


# ============================================================
# ADVERTISER RETENTION PLAYBOOK
# ============================================================

def advertiser_cards(df):

    cards = []

    for row in df.sort_values(
        "Spend_Change",
        na_position="last"
    ).itertuples():

        badge = (
            "watch"
            if row.Risk == "Watch"
            else "healthy"
            if row.Risk in [
                "Healthy",
                "No baseline"
            ]
            else ""
        )

        change = (
            f"{row.Spend_Change:+.1f}%"
            if pd.notna(row.Spend_Change)
            else "N/A"
        )

        if row.Risk == "High":
            action = (
                "Investigate spend decline and "
                "schedule account review."
            )

        elif row.Risk == "Watch":
            action = (
                "Review campaign performance and pacing."
            )

        else:
            action = (
                "Explore controlled growth opportunities."
            )

        cards.append(
            '<div class="account">'
            '<div class="rowhead">'
            f'<h3>{esc(row.Advertiser)}</h3>'
            f'<span class="badge {badge}">'
            f'{esc(row.Risk)}</span>'
            '</div>'
            '<p>Advertiser Intelligence</p>'
            '<div class="stats">'
            f'<div>Spend Change<b>{change}</b></div>'
            f'<div>Current Spend<b>{cash(row.Current_Spend)}</b></div>'
            f'<div>ROAS<b>{row.ROAS:.2f}x</b></div>'
            '</div>'
            f'<p>{esc(action)}</p>'
            '<button type="button" '
            'class="action playbook-trigger" '
            f'data-name="{esc(row.Advertiser)}" '
            f'data-risk="{esc(row.Risk)}" '
            f'data-delta="{esc(change)}" '
            f'data-spend="{cash(row.Current_Spend)}" '
            f'data-prev="{cash(row.Previous_Spend)}" '
            f'data-roas="{row.ROAS:.2f}" '
            f'data-score="{row.Opportunity_Score:.0f}">'
            '✦ Generate Retention Playbook'
            '</button>'
            '</div>'
        )

    return "".join(cards)


PLAYBOOK_JS = r"""
const host = element;

const escapeHTML = (s) =>
    String(s).replace(/[&<>"']/g, c => ({
        '&':'&amp;',
        '<':'&lt;',
        '>':'&gt;',
        '"':'&quot;',
        "'":'&#39;'
    }[c]));

host.addEventListener('click', async (event) => {

    const drawer = host.querySelector('.drawer');
    const backdrop = host.querySelector('.drawer-backdrop');

    if (event.target.closest('.drawer-close, .drawer-backdrop')) {
        drawer?.classList.remove('open');
        backdrop?.classList.remove('open');
        return;
    }

    const copy = event.target.closest('[data-copy]');

    if (copy) {
        try {
            await navigator.clipboard.writeText(
                copy.dataset.copy === 'email'
                    ? host._emailText
                    : host._jsonText
            );
            copy.textContent = 'Copied';
        } catch (error) {
            copy.textContent = 'Copy unavailable';
        }
        return;
    }

    const button = event.target.closest('.playbook-trigger');

    if (!button || !drawer) return;

    const d = button.dataset;

    const delta = parseFloat(d.delta);
    const roas = Number(d.roas);

    let driver;
    let actions;

    if (d.risk === 'High' && roas < 2.8) {

        driver = 'Spend decline with weaker reported efficiency';

        actions = [
            'Investigate the reduction in advertising investment.',
            'Validate conversion tracking and attribution.',
            'Review targeting, bids and campaign efficiency.',
            'Develop a monitored 30-day recovery plan.'
        ];

    } else if (d.risk === 'High') {

        driver = 'Material advertising investment decline';

        actions = [
            'Confirm whether the budget reduction was planned.',
            'Review campaign pacing and lost impression share.',
            'Identify efficient campaigns for a recovery test.',
            'Monitor spend, conversions and ROAS weekly.'
        ];

    } else if (d.risk === 'Watch') {

        driver = 'Moderate investment decline';

        actions = [
            'Review recent campaign performance.',
            'Check budget pacing and delivery.',
            'Test one targeted optimization.',
            'Schedule a two-week advertiser review.'
        ];

    } else {

        driver = 'Potential growth or optimization opportunity';

        actions = [
            'Confirm advertiser profitability targets.',
            'Identify stronger products and campaigns.',
            'Test a controlled budget expansion.',
            'Measure incremental conversions before scaling.'
        ];
    }

    const email =
        `Subject: Advertiser Performance Review | ${d.name}\n\n` +
        `Hello ${d.name} team,\n\n` +
        `Our review indicates a spend change of ${d.delta}, ` +
        `with current spend of ${d.spend} and reported ROAS of ${d.roas}x.\n\n` +
        `Recommended next steps:\n` +
        actions.map((a, i) => `${i + 1}. ${a}`).join('\n') +
        `\n\nWe recommend scheduling a performance review.\n\n` +
        `Best,\nMedia Growth Strategy Team`;

    const payload = {
        advertiser: d.name,
        churn_risk: d.risk,
        spend_change_pct: Number.isFinite(delta) ? delta : null,
        current_spend_display: d.spend,
        previous_spend_display: d.prev,
        roas: roas,
        opportunity_score: Number(d.score),
        driver: driver,
        actions: actions
    };

    host._emailText = email;
    host._jsonText = JSON.stringify(payload, null, 2);

    const list = actions
        .map(a => `<li>${escapeHTML(a)}</li>`)
        .join('');

    drawer.querySelector('.drawer-content').innerHTML = `
        <h2>${escapeHTML(d.name)}</h2>

        <div class="note">
            Risk: ${escapeHTML(d.risk)}<br>
            Spend Change: ${escapeHTML(d.delta)}<br>
            ROAS: ${escapeHTML(d.roas)}x
        </div>

        <div class="section">
            <h3>Key Driver</h3>
            <p>${escapeHTML(driver)}</p>
        </div>

        <div class="section">
            <h3>30-Day Retention Action Plan</h3>
            <ol>${list}</ol>
        </div>

        <div class="section">
            <h3>Advertiser Outreach Email</h3>
            <button type="button" data-copy="email">Copy Email</button>
            <pre>${escapeHTML(email)}</pre>
        </div>

        <div class="section">
            <h3>Make.com JSON Payload</h3>
            <button type="button" data-copy="json">Copy JSON</button>
            <pre>${escapeHTML(host._jsonText)}</pre>
        </div>

        <p>Review all recommendations before external use.</p>
    `;

    drawer.classList.add('open');
    backdrop?.classList.add('open');
});
"""


# ============================================================
# MAIN DASHBOARD ANALYSIS
# ============================================================

def analyze(
    file_path,
    campaign_path,
    growth,
    budget,
    chosen
):

    empty = notice(
        "Upload advertiser Excel/CSV data "
        "and click Analyze Data."
    )

    if not file_path:
        return (empty,) * 7 + (None,)

    try:

        df = validate_advertisers(
            file_path
        )

        high = df[
            df["Risk"] == "High"
        ]

        watch = df[
            df["Risk"] == "Watch"
        ]

        healthy = df[
            df["Risk"] == "Healthy"
        ]

        total = float(
            df["Current_Spend"].sum()
        )

        previous = float(
            df["Previous_Spend"].sum()
        )

        revenue = float(
            df["Revenue"].sum()
        )

        change = (
            f"{(total / previous - 1) * 100:+.1f}%"
            if previous > 0
            else "N/A"
        )

        # EXECUTIVE DASHBOARD

        executive_cards = (
            '<div class="grid4">'
            + stat(
                "Spend at High-Risk Accounts",
                cash(high["Current_Spend"].sum()),
                f"{len(high)} high-risk advertisers",
                "red"
            )
            + stat(
                "High-Risk Accounts",
                len(high),
                f"{len(watch)} Watch · {len(healthy)} Healthy"
            )
            + stat(
                "Media Spend Change",
                change,
                "Current vs previous period"
            )
            + stat(
                "Growth Candidates",
                int(
                    (df["Opportunity_Score"] >= 60).sum()
                ),
                "Opportunity score ≥ 60",
                "green"
            )
            + "</div>"
        )

        overview = shell(
            header()
            + executive_cards
            + '<div class="grid2">'
            + panel(
                "Media Investment by Account",
                bar_chart(df)
            )
            + panel(
                "Spend Decline Signals",
                risk_chart(df)
            )
            + "</div>"
            + panel(
                "Executive Intelligence",
                '<div class="note">'
                f'Reported Revenue: {cash(revenue)}<br>'
                f'Current Media Spend: {cash(total)}<br>'
                f'Previous Media Spend: {cash(previous)}'
                '<br><br>'
                'High-risk spend is exposure, '
                'not confirmed revenue loss.'
                '</div>'
            )
        )

        # ADVERTISER INTELLIGENCE

        advertisers = shell(
            header()
            + panel(
                "Advertiser Risk & Retention Signals",
                '<div class="note">'
                f'{len(high)} High · '
                f'{len(watch)} Watch · '
                f'{len(healthy)} Healthy'
                '<br>Risk is based on spend changes, '
                'not a trained churn probability.'
                '</div>'
                + '<div class="grid3">'
                + advertiser_cards(df)
                + "</div>"
            )
            + '<div class="drawer-backdrop"></div>'
            + '<aside class="drawer" role="dialog" '
            'aria-label="Retention Playbook">'
            '<button type="button" class="drawer-close">'
            'Close ×</button>'
            '<div class="drawer-content"></div>'
            '</aside>'
        )

        # CAMPAIGN INTELLIGENCE

        campaigns = campaign_view(
            df,
            campaign_path,
            chosen
        )

        # SUPPLIER GROWTH

        supplier_cards = []

        for row in df.sort_values(
            "Opportunity_Score",
            ascending=False
        ).itertuples():

            supplier_cards.append(
                '<div class="account">'
                '<div class="rowhead">'
                f'<h3>{esc(row.Advertiser)}</h3>'
                f'<span class="tag">'
                f'Score {row.Opportunity_Score:.0f}'
                '</span>'
                '</div>'
                f'<p>Spend: {cash(row.Current_Spend)} · '
                f'ROAS: {row.ROAS:.2f}x</p>'
                '<div class="progress">'
                f'<span style="width:{row.Opportunity_Score:.0f}%">'
                '</span></div>'
                '<p>Review demand and test controlled '
                'investment expansion.</p>'
                '</div>'
            )

        suppliers = shell(
            header()
            + panel(
                "Supplier Expansion Intelligence",
                '<div class="note">'
                'Opportunity scores combine reported ROAS '
                'and relative spend. These are exploratory '
                'rankings, not predicted incremental sales.'
                '</div>'
                + '<div class="grid3">'
                + "".join(supplier_cards)
                + "</div>"
            )
        )

        # PROMOTIONAL INTELLIGENCE

        promos = shell(
            header()
            + panel(
                "Promotional Intelligence",
                '<div class="note">'
                'Promotion calendar data is not currently uploaded.'
                '<br><br>'
                'Suggested additional dataset columns:'
                '<br>Supplier, Promotion_Date, '
                'Promotion_Name, Category.'
                '</div>'
            )
        )

        # REVENUE FORECAST SCENARIO

        months = [
            revenue * (1 + growth / 100) ** month
            for month in range(1, 7)
        ]

        maximum = max(
            months + [revenue, 1]
        )

        month_bars = []

        for index, value in enumerate(months):

            height = max(
                3,
                value / maximum * 175
            )

            month_bars.append(
                '<div class="barcol">'
                f'<div class="bar" style="height:{height:.1f}px;'
                'background:#2bd6aa"></div>'
                f'<div class="barlabel">M{index + 1}</div>'
                '</div>'
            )

        six_month_change = (
            f"{(months[-1] / revenue - 1) * 100:+.1f}%"
            if revenue > 0
            else "N/A"
        )

        forecast = shell(
            header()
            + '<div class="grid4">'
            + stat(
                "Baseline Revenue",
                cash(revenue),
                "Uploaded revenue"
            )
            + stat(
                "Growth Assumption",
                f"{growth:+.0f}%",
                "Monthly scenario input"
            )
            + stat(
                "Month 6 Scenario",
                cash(months[-1]),
                "Not a trained forecast",
                "green"
            )
            + stat(
                "Six-Month Change",
                six_month_change,
                "Versus baseline"
            )
            + "</div>"
            + panel(
                "Revenue Scenario Trajectory",
                '<div class="bars">'
                + "".join(month_bars)
                + '</div>'
                '<div class="note">'
                'This is a scenario calculation, '
                'not a statistical forecast.'
                '</div>'
            )
        )

        # JOINT BUSINESS PLAN

        selected_name = str(
            chosen or ""
        ).strip()

        if selected_name:

            matching = df[
                df["Advertiser"].str.casefold()
                == selected_name.casefold()
            ]

        else:
            matching = df.iloc[[0]]

        if matching.empty:
            matching = df.iloc[[0]]

        account = matching.iloc[0]

        proposed_budget = (
            float(account["Current_Spend"])
            * (1 + budget / 100)
        )

        if account["Risk"] == "High":

            steps = [
                "Investigate the advertiser's spend decline.",
                "Validate ROAS, tracking and campaign efficiency.",
                "Schedule an advertiser recovery discussion.",
                "Launch a monitored 30-day retention test."
            ]

        elif account["Risk"] == "Watch":

            steps = [
                "Review spend pacing and budget changes.",
                "Benchmark ROAS against advertiser targets.",
                "Test campaign targeting and efficiency.",
                "Review retention progress weekly."
            ]

        else:

            steps = [
                "Confirm advertiser profitability targets.",
                "Identify stronger campaigns and products.",
                "Test a controlled budget increase.",
                "Measure incremental results before scaling."
            ]

        plan = "".join(
            '<div class="note">'
            f'<b>Week {index + 1}</b> · {esc(step)}'
            '</div>'
            for index, step in enumerate(steps)
        )

        jbp = shell(
            header()
            + '<div class="grid4">'
            + stat(
                "Selected Account",
                account["Advertiser"],
                "JBP Target"
            )
            + stat(
                "Current Spend",
                cash(account["Current_Spend"]),
                "Uploaded spend"
            )
            + stat(
                "Proposed Budget",
                cash(proposed_budget),
                f"Scenario +{budget:.0f}%"
            )
            + stat(
                "Account Risk",
                account["Risk"],
                "Spend-based indicator"
            )
            + "</div>"
            + panel(
                "Retention & Expansion Playbook",
                plan
                + '<div class="note">'
                'This playbook is rule-based. '
                'Use the AI automation section below '
                'to request a Groq-generated report.'
                '</div>'
            )
        )

        # EXPORT

        fd, export_path = tempfile.mkstemp(
            suffix=".csv",
            prefix="growth_studio_"
        )

        os.close(fd)

        df.to_csv(
            export_path,
            index=False
        )

        return (
            overview,
            advertisers,
            campaigns,
            suppliers,
            promos,
            forecast,
            jbp,
            export_path
        )

    except Exception as error:

        message = notice(
            f"Unable to process file: {error}"
        )

        return (message,) * 7 + (None,)


# ============================================================
# MAKE.COM + GROQ AI + GMAIL INTEGRATION
# ============================================================

def send_ai_email(file_path, selected_advertiser):

    webhook_url = os.getenv(
        "MAKE_WEBHOOK_URL"
    )

    if not webhook_url:
        return (
            "ERROR: MAKE_WEBHOOK_URL is not configured.\n"
            "Add it under Hugging Face Space Settings → Secrets."
        )

    if not file_path:
        return (
            "Please upload an advertiser CSV or Excel file."
        )

    if not selected_advertiser or not selected_advertiser.strip():
        return (
            "Please enter an advertiser name."
        )

    try:

        df = validate_advertisers(
            file_path
        )

        selected = df[
            df["Advertiser"].str.casefold()
            == selected_advertiser.strip().casefold()
        ]

        if selected.empty:
            return (
                "Advertiser not found.\n"
                "Check the advertiser name in your uploaded file."
            )

        advertiser = selected.iloc[0]

        spend_change = advertiser[
            "Spend_Change"
        ]

        # BUILD WEBHOOK PAYLOAD

        payload = {

            "advertiser": str(
                advertiser["Advertiser"]
            ),

            "churn_risk": str(
                advertiser["Risk"]
            ),

            "revenue": float(
                advertiser["Revenue"]
            ),

            "roas": float(
                advertiser["ROAS"]
            ),

            "spend": float(
                advertiser["Current_Spend"]
            ),

            "previous_spend": float(
                advertiser["Previous_Spend"]
            ),

            "spend_change_pct": (
                float(spend_change)
                if pd.notna(spend_change)
                else None
            ),

            "opportunity_score": float(
                advertiser["Opportunity_Score"]
            ),

            "source": "Revenue Mind Dashboard",

            "report_type": "Advertiser Performance Intelligence"
        }

        # SEND TO MAKE.COM

        response = requests.post(
            webhook_url,
            json=payload,
            timeout=20
        )

        response.raise_for_status()

        # DISPLAY RESULT

        return (
            "SUCCESS: Advertiser data sent to Make.com.\n\n"
            f"Advertiser: {advertiser['Advertiser']}\n"
            f"Churn Risk: {advertiser['Risk']}\n"
            f"Current Spend: ${advertiser['Current_Spend']:,.2f}\n"
            f"Revenue: ${advertiser['Revenue']:,.2f}\n"
            f"ROAS: {advertiser['ROAS']:.2f}x\n\n"
            "Next steps:\n"
            "1. Check the Make.com scenario execution.\n"
            "2. Verify that Groq generated the analysis.\n"
            "3. Confirm that Gmail sent the email.\n\n"
            "Note: Webhook success does not guarantee email delivery."
        )

    except requests.exceptions.Timeout:

        return (
            "ERROR: Make.com request timed out.\n"
            "Check Make.com execution history before retrying."
        )

    except requests.exceptions.RequestException as error:

        return (
            "ERROR: Unable to send data to Make.com.\n"
            f"Details: {error}"
        )

    except Exception as error:

        return (
            "ERROR: Unable to process advertiser data.\n"
            f"Details: {error}"
        )


# ============================================================
# GRADIO APPLICATION
# ============================================================

with gr.Blocks(
    title="Growth Signal Studio — Revenue Mind"
) as demo:

    # DATA UPLOAD

    with gr.Accordion(
        "▣ Import Excel / CSV & Adjust Scenarios",
        open=False
    ):

        gr.Markdown(
            "### Upload Advertiser Performance Data\n\n"
            "**Required advertiser columns:** "
            "Advertiser, Previous_Spend, Current_Spend, "
            "Revenue, ROAS.\n\n"
            "**Optional campaign columns:** "
            "Advertiser, Campaign, Period, Spend, "
            "Impressions, Clicks, Conversions, "
            "Attributed_Sales."
        )

        with gr.Row():

            file = gr.File(
                label="Advertiser Excel or CSV",
                file_types=[".xlsx", ".csv"],
                type="filepath"
            )

            campaign_file = gr.File(
                label="Campaign Excel or CSV (Optional)",
                file_types=[".xlsx", ".csv"],
                type="filepath"
            )

            with gr.Column():

                growth = gr.Slider(
                    minimum=-20,
                    maximum=30,
                    value=5,
                    step=1,
                    label="Monthly Revenue Growth Scenario (%)"
                )

                budget = gr.Slider(
                    minimum=0,
                    maximum=50,
                    value=10,
                    step=1,
                    label="JBP Budget Increase (%)"
                )

                chosen = gr.Textbox(
                    label="Advertiser for Campaign Analysis / JBP",
                    placeholder="Enter exact advertiser name (optional)"
                )

                run = gr.Button(
                    "✦ Analyze Data & Refresh Studio",
                    variant="primary"
                )

    initial = notice(
        "Import advertiser Excel/CSV data "
        "and click Analyze Data."
    )

    # DASHBOARD NAVIGATION

    with gr.Tabs(
        elem_id="studio-navigation"
    ):

        # OVERVIEW

        with gr.Tab("▦ Overview"):

            overview = gr.HTML(initial)

        # ADVERTISERS

        with gr.Tab("♙ Advertisers"):

            advertisers = gr.HTML(
                initial,
                js_on_load=PLAYBOOK_JS
            )

        # CAMPAIGN INTELLIGENCE

        with gr.Tab("▥ Campaign Intelligence"):

            campaign_dashboard = gr.HTML(
                notice(
                    "Upload advertiser and campaign files "
                    "to analyze campaign performance."
                )
            )

        # SUPPLIERS

        with gr.Tab("▤ Suppliers"):

            suppliers = gr.HTML(initial)

        # PROMOTIONS

        with gr.Tab("▦ Promos"):

            promos = gr.HTML(initial)

        # FORECAST

        with gr.Tab("◷ Forecast"):

            forecast = gr.HTML(initial)

        # AI STUDIO / JBP

        with gr.Tab("✦ AI Studio / JBP"):

            jbp = gr.HTML(initial)

            gr.Markdown(
                "### AI-Powered Advertiser Intelligence\n\n"
                "Connect Revenue Mind with **Make.com, "
                "Groq AI and Gmail** to generate and email "
                "advertiser performance recommendations."
            )

            with gr.Group():

                gr.Markdown(
                    "#### Generate AI Performance Report"
                )

                ai_advertiser = gr.Textbox(
                    label="Select Advertiser",
                    placeholder="Enter exact advertiser name",
                    info=(
                        "Use an advertiser name "
                        "from your uploaded file."
                    )
                )

                ai_send_button = gr.Button(
                    "✦ Generate AI Insights & Send Email",
                    variant="primary"
                )

                ai_status = gr.Textbox(
                    label="AI Automation Status",
                    interactive=False,
                    lines=10
                )

                gr.Markdown(
                    "### Automation Workflow\n\n"
                    "1. Select an advertiser.\n"
                    "2. Click **Generate AI Insights & Send Email**.\n"
                    "3. Revenue Mind sends advertiser metrics "
                    "to Make.com.\n"
                    "4. Groq AI generates recommendations.\n"
                    "5. Gmail sends the generated report.\n\n"
                    "**Important:** The dashboard confirms "
                    "webhook submission. Check Make.com "
                    "execution history for email delivery."
                )

    # EXPORT

    exported = gr.File(
        label="Export Analyzed Advertiser CSV"
    )

    # DASHBOARD EVENT

    run.click(
        fn=analyze,
        inputs=[
            file,
            campaign_file,
            growth,
            budget,
            chosen
        ],
        outputs=[
            overview,
            advertisers,
            campaign_dashboard,
            suppliers,
            promos,
            forecast,
            jbp,
            exported
        ]
    )

    # MAKE.COM AUTOMATION EVENT

    ai_send_button.click(
        fn=send_ai_email,
        inputs=[
            file,
            ai_advertiser
        ],
        outputs=[
            ai_status
        ]
    )


# ============================================================
# LAUNCH
# ============================================================

if __name__ == "__main__":

    demo.launch(
        css=STYLE,
        theme=gr.themes.Base()
    )
