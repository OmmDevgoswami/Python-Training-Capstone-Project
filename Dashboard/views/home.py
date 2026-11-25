
import streamlit as st

from styles import (
    page_header,
    show_graph,
    insight_card,
    section_header
)


def show():
    page_header(
        "Chicago Crime Analytical Dashboard",
        "Welcome to the 'Chicago Crime Analytical Dashboard', a comprehensive data intelligence portal for exploring crime trends, categories, and community distributions in Chicago. This dashboard provides insights into the dataset covering the years 2012 to 2016"
        
        "Note: The provided dataset in the assessment is heavily overpopulated with entries from 2016, such that 498 records 490 belonging to that year 2016. Therefore, the analysis is just a sample demonstration."
    )

    st.markdown(
        '<div class="eyebrow">DATASET SNAPSHOT</div>',
        unsafe_allow_html=True
    )

    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Total Records", "498")
    c2.metric("Total Arrests", "124")
    c3.metric("Arrest Rate", "24.90%")
    c4.metric("Community Areas", "70")

    st.caption(
        "Dataset coverage: 2012–2016 | Analysis sample: 498 records"
    )

    st.divider()
    section_header(
        "Crime Data Analysis",
        "Distribution of recorded crime incidents across years, categories, time and communities."
    )

    section_header(
        "Crime Trends",
        "Distribution of recorded crime incidents across the available years."
    )

    show_graph("crime_trend_over_years.png",)

    insight_card(
        "-> 2016 Dominates the Dataset",
        "-> 490 out of 498 records belong to 2016. ")

    st.divider()

    left, right = st.columns(2)
    with left:
        section_header("Leading Crime Categories")
        show_graph(
            "top_10_crime_categories.png",
            "Top 10 crime categories from Chicago."
        )

        insight_card(
            "Most Frequent Category",
            "-> THEFT is the leading category with 105 records, "
            "followed by BATTERY with 85 records."
        )

    with right:
        section_header("Community Distribution")
        show_graph(
            "top_10_community_areas.png",
            "Top 10 community areas by recorded crime count."
        )

        insight_card(
            "Highest Community Count",
            "->Austin has 34 records, followed by Near North Side "
            "and Humboldt Park with 20 records each."
        )

    st.divider()

    section_header(
        "Crime Frequency by Month and Day",
        "Distribution of crime records across months and days of the week."
    )

    show_graph("crime_month_day_heatmap.png",)

    insight_card(
        "Highest Recorded Combination",
        "-> Month: May and Day: Wednesday have the highest recorded combination, "
        "-> Combined them 299 records were recorded."
    )

    st.divider()

    section_header(
        "Arrest Analysis",
        "Overall arrest outcomes across the dataset."
    )

    c1, c2 = st.columns(2)
    c1.metric("Total Arrests", "124")
    c2.metric("Overall Arrest Rate", "24.90%")

    st.divider()

    section_header(
        "Statistical Insights & Pattern Detection",
        "Statistical techniques used to examine distributions, outliers and relationships."
    )

    section_header(
        "Crime Distribution by Hour",
        "Examination of crime records across the 24-hour time scale."
    )

    show_graph(
        "crime_distribution_by_hour.png",
        "Source: Statistical Analysis"
    )

    insight_card(
        "->The provided dataset has 498 records, but the 'date' column only contains date values with no specification of hours.",
        "-> Hence all 498 records appear at hour 0."
    )

    st.divider()

    section_header(
        "Community Area Outlier Analysis",
        "Identification of unusual community-level crime counts using the IQR method."
    )

    c1, c2, c3 = st.columns(3)
    c1.metric("Q1", "3")
    c2.metric("Q3", "9")
    c3.metric("IQR", "6")

    insight_card(
        "Identified Outliers",
        "-> IQR = Q3 - Q1"
        "-> Outlier threshold = Q3 + 1.5 × IQR and Q1 - 1.5 × IQR"
        "-> Community areas 25 (Austin), 8 (Near North Side) and 23 (Humboldt Park) were identified as outliers using the 1.5 × IQR rule."
    )

    st.divider()

    section_header(
        "Correlation Between Crime-Related Features",
        "Correlation analysis of selected numerical features."
    )

    show_graph(
        "crime_correlation.png",
        "Source: Statistical Analysis"
    )

    insight_card(
        "Strongest Observed Relationship",
        "-> No strong correlations were observed among the numerical features in the dataset."
        "-> Community code and district code have a correlation coefficient of approximately -0.47. Since these are identifiers, this relationship should not be interpreted as a meaningful causal relationship."
    )

    st.divider()

    section_header(
        "SQL Reporting & Database Integration",
        "Reporting and visualization using SQL summary tables and database views."
    )

    section_header(
        "Yearly Crime Summary",
        "Year-wise crime counts obtained through SQL reporting."
    )

    show_graph("sql_yearly_crimes.png")

    insight_card(
        "Yearly Crime Report",
        "-> The SQL yearly summary reports 490 records in 2016, compared with very small counts in the preceding years."
    )

    st.divider()

    section_header(
        "Crime Category Summary",
        "Crime category counts obtained through SQL reporting."
    )

    show_graph("sql_top_crime_categories.png")

    insight_card(
        "Category Report",
        "-> THEFT is the leading category with 105 records, followed by BATTERY with 85 records."
    )

    st.divider()

    section_header(
        "Yearly Arrest Rate",
        "Comparison of arrest percentages across the available years."
    )

    show_graph("sql_yearly_arrest_rate.png")

    insight_card(
        "Year-wise Arrest Findings",
        "The reported rates are 100% for 2012, 100% for 2013, 0% for 2014, 50% for 2015 and 24.29% for 2016. Earlier years contain very few records, so these percentages should be interpreted cautiously."
    )
