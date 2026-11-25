import streamlit as st

from styles import (
    page_header,
    show_graph,
    insight_card,
    section_header
)


def show():

    page_header(
        "Statistical Insights",
        "Statistical techniques used to examine distributions and relationships within the dataset."
    )

    tab1, tab2 = st.tabs([
        "Hourly Distribution",
        "Correlation Analysis"
    ])

    with tab1:
        section_header(
            "Crime Distribution by Hour of Day",
            "Examination of the incident hour extracted from the date field."
        )

        show_graph("crime_distribution_by_hour.png")

        insight_card(
            "Important Data Limitation",
            "The provided dataset does not include the any incident timestamp, hence the default value of 0 hours is takes for all 498 entries."
        )

    with tab2:
        section_header(
            "Correlation Between Crime-Related Features",
            "Pearson correlation coefficients between selected numerical variables."
        )

        show_graph("crime_correlation.png")

        insight_card(
            "Strongest Observed Relationship",
            "Community code and district code have the strongest "
            "observed coefficient, approximately -0.47."
        )

        insight_card(
            "Interpretation Caution",
            "Community and district codes are identifiers, not continuous "
            "measurements. Their numerical correlation should not be "
            "interpreted as a meaningful causal relationship."
        )