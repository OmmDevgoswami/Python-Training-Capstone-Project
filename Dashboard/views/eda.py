import streamlit as st

from styles import (
    page_header,
    show_graph,
    insight_card,
    section_header
)


def show():

    page_header(
        "Exploratory Data Analysis",
        "Exploring crime trends, categories, arrest patterns and community distributions.")

    tab1, tab2, tab3, tab4 = st.tabs([
        "Yearly Trends",
        "Crime Categories",
        "Time Analysis",
        "Community Analysis"
    ])

    with tab1:
        section_header(
            "Crime Distribution Across Years",
            "Annual distribution of records from 2012 to 2016."
        )

        show_graph("crime_trend_over_years.png")

        insight_card(
            "Key Observation",
            "According to the provided dataset, 490 out of 498 records belong to 2016, which limits reliable comparisons with earlier years."
            "Hence, concluding the rate of crime is not possible from this dataset."
        )

    with tab2:
        section_header(
            "Top 10 Crime Categories",
            "Distribution of the most frequently recorded crime categories."
        )

        show_graph("top_10_crime_categories.png")

        insight_card(
            "Category Findings",
            "THEFT leads with 21.08% as of 105 records, followed by BATTERY "
            "with 17.07% and CRIMINAL DAMAGE with 9.84%."
        )

    with tab3:
        section_header(
            "Crime Frequency by Month and Day",
            "A heatmap showing the distribution of crime records by month and weekday."
        )

        show_graph("crime_month_day_heatmap.png")

        insight_card(
            "Highest Recorded Combination",
            "May and Wednesday have the highest combination, "
            "with 299 records in the supplied dataset."
        )
        
    with tab4:
        section_header(
            "Top 10 Community Areas",
            "Community areas ranked by the number of recorded incidents."
        )

        show_graph("top_10_community_areas.png")

        insight_card(
            "Community Findings",
            "Austin leads with 34 records. Near North Side and "
            "Humboldt Park follow with 20 records each."
        )
