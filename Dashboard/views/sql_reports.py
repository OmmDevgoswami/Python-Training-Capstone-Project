import streamlit as st

from styles import (
    page_header,
    show_graph,
    insight_card,
    section_header
)


def show():

    page_header(
        "SQL Reports & Database Integration",
        "Visual reports generated from SQLite summary tables and database views."
    )

    tab1, tab2, tab3 = st.tabs([
        "Yearly Crime Summary",
        "Crime Categories",
        "Arrest Rate"
    ])

    # TAB 1

    with tab1:

        section_header(
            "Yearly Crime Distribution",
            "Annual crime counts retrieved from the SQL reporting layer."
        )

        st.markdown(
            '<div class="eyebrow">SOURCE: VW_CRIME_YEARLY</div>',
            unsafe_allow_html=True
        )

        show_graph("sql_yearly_crimes.png")

        insight_card(
            "SQL Finding",
            "The yearly SQL report shows 490 records in 2016, "
            "compared with very small counts in the earlier years."
        )

    # TAB 2

    with tab2:

        section_header(
            "Top Crime Categories",
            "Crime-category summary from the SQL reporting layer."
        )

        st.markdown(
            '<div class="eyebrow">SOURCE: VW_CRIME_BY_CATEGORY</div>',
            unsafe_allow_html=True
        )

        show_graph("sql_top_crime_categories.png")

        insight_card(
            "SQL Finding",
            "THEFT is the most frequent category with 105 records, "
            "followed by BATTERY with 85."
        )

    # TAB 3

    with tab3:

        section_header(
            "Yearly Arrest Rate",
            "Comparison of the percentage of records resulting in arrest across years."
        )

        st.markdown(
            '<div class="eyebrow">SOURCE: SQL ARREST SUMMARY</div>',
            unsafe_allow_html=True
        )

        show_graph("sql_yearly_arrest_rate.png")

        insight_card(
            "Year-wise Interpretation",
            "The displayed rates are 100% for 2012, 100% for 2013, "
            "0% for 2014, 50% for 2015 and 24.29% for 2016."
        )

        st.warning(
            "The 2012–2015 rates are based on extremely small record "
            "counts. They should not be interpreted as stable yearly trends."
        )

    st.divider()

    insight_card(
        "Database Integration",
        "These visualizations demonstrate the SQL reporting results "
        "used in the project. They are displayed as finalized outputs "
        "rather than recalculated by the Streamlit frontend."
    )