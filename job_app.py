import streamlit as st
import pandas as pd 
import numpy as np
import plotly.express as px
import seaborn as sns
import matplotlib.pyplot as plt
st.set_page_config(page_title="💼 JOB MARKET & SKILLS DASHBOARD", layout="wide")
@st.cache_data
def load_data():
    return pd.read_csv("combined.csv")
combined = load_data()
st.sidebar.image("job_market_photo.png",width=160)
st.sidebar.title("JOB MARKET & SKILLS DASHBOARD")
st.sidebar.divider()
page=st.sidebar.radio("Navigation",["Home","Job Overview","Company Analysis","Location Analysis","Skills Analysis","Time Analysis"])
st.sidebar.divider()
st.sidebar.subheader("Filters")
country=st.sidebar.selectbox("Select Country",["All"]+sorted(combined["search_country"].dropna().unique()))
city=st.sidebar.selectbox("Select City",["All"]+sorted(combined["search_city"].dropna().unique()))
job_type=st.sidebar.selectbox("Select Job Type",["All"]+sorted(combined["job_type"].dropna().unique()))
job_level=st.sidebar.selectbox("Select Job Level",["All"]+sorted(combined["job_level"].dropna().unique()))
filtered=combined.copy()
if country != "All":
    filtered = filtered[filtered["search_country"] == country]
if city != "All":
    filtered = filtered[filtered["search_city"] == city]
if job_type != "All":
    filtered = filtered[filtered["job_type"] == job_type]
if job_level != "All":
    filtered = filtered[filtered["job_level"] == job_level]
st.sidebar.divider()
st.header("💼 JOB MARKET & SKILLS ANALYSIS")
st.info("Explore Job Market Trends and Skills Demand.")
st.divider()
if page == "Home":
    c1, c2, c3, c4 = st.columns(4)
    with c1:
        with st.container(border=True):
            st.metric("Total Jobs",len(filtered))
    with c2:
        with st.container(border=True):
            st.metric("Total Companies",filtered["company"].nunique())
    with c3:
        with st.container(border=True):
            st.metric("Job Locations",filtered["job_location"].nunique())
    with c4:
        with st.container(border=True):
            st.metric("Job Skills",filtered["job_skills"].nunique())
    st.divider()
    st.subheader("Dataset Preview")
    st.dataframe(filtered)
    st.divider()
    st.subheader("About Project")
    st.write("""
    - This project is based on job market and skills collected from Kaggle.
    - This project analyzes job market data to understand job opportunities, companies, locations and demanded skills.
    - Different graphs are used to present the data in a clear and easy-to-understand format.
    - The dashboard helps users quickly explore the dataset and understand important patterns.
    """)
    st.divider()
    st.subheader("Project Objectives")
    st.write("""
    - Analyze job types and job levels.
    - Identify top hiring companies.
    - Explore job locations and countries.
    - Find demanded job skills.
    - Analyze job processing trends.
    """)
    st.divider()
    st.subheader("Technologies Used")
    st.write("- Python")
    st.write("- Pandas")
    st.write("- NumPy")
    st.write("- Plotly")
    st.write("- Seaborn")
    st.write("- Matplotlib")
    st.write("- Streamlit")
    st.divider()
    st.subheader("Project Workflow")
    steps = [("1. Data Collection","Collected job market & skills dataset."),("2. Data Loading","Loaded and combined data using Pandas."),("3. Data Cleaning","Checked missing values and duplicate records."),("4. Data Processing","Prepared and organized data for analysis."),("5. Exploratory Data Analysis","Explored companies, jobs, loactions and skills."),("6. Data Visualization","Created 10 interactive graphs using Plotly."),("7. Dashboard Development","Built an interactive dashboard using Streamlit."),("8. Insights and Conclusion","Identified important job market trends.")]
    for title, description in steps:
        with st.expander(title):
            st.write(description)
    st.divider()
if page == "Job Overview":
    st.title("Job Overview")
    col1, col2 = st.columns(2)
    with col1:
        with st.container(border=True):
            fig=px.pie(combined,names="job_type",title="Job Type Distribution",hole=0.4)
            fig.update_layout(title_x=0.5,template="plotly_white",width=700,height=500,legend_title="Job Types")
            st.plotly_chart(fig,use_container_width=True)
            st.subheader("Graph Explanation")
            with st.expander("What does this graph represent?"):
                st.write("""
                - This graph represent the distribution of different job types in the dataset.
                - It shows how many jobs belong to each job type in percentage form.
                """)
            with st.expander("Which columns and functions are used?"):
                st.write("""
                - **COLUMN:** job_type
                - **LIBRARY:** Plotly Express
                - **FUNCTION:** px.pie(), update_layout(), plotly_chart()
                - **PARAMETERS:** names, hole, title, title_x, template, width, height, legend_title
                """)
            with st.expander("How is this graph created?"):
                st.write("""
                - First select the **job_type** column from dataset.
                - Then, we used the **px.pie()** function to create a donut chart.
                - The **hole=0.4** parameter creates a hole in the center of the pie chart.
                - Finally, we used **update_layout()** function to customized its layout.
                """)
            with st.expander("What are key insights of this graph?"):
                st.write("""
                - Shows the percentage of each job type.
                - Helps identify the most common job types.
                - Makes it easy to compare different job categories.
                """)
            with st.expander("What is the conclusion?"):
                st.write("This graph helps us understand the distribution of different job types in the job market.")
    with col2:
        with st.container(border=True):
            data=combined["last_status"].fillna("Unknown").value_counts().reset_index()
            data.columns=["Job Status","Count"]
            fig=px.pie(data,names="Job Status",values="Count",title="Job Status Percentage",hole=0.4)
            fig.update_traces(textinfo="label+percent")
            fig.update_layout(title_x=0.5,template="plotly_white",width=700,height=500)
            st.plotly_chart(fig,use_container_width=True)
            st.subheader("Graph Explanation")
            with st.expander("What does this graph represent?"):
                st.write("""
                - This graph represent the distribution of different job statuses in the dataset. 
                - Each section represents the percentage one job status. 
                - It shows the cotribution of each status to total records.
                """)
            with st.expander("Which columns and functions are used?"):
                st.write("""
                - **COLUMN:** last_status
                - **LIBRARY:** Plotly Express
                - **FUNCTION:** fillna(), value_counts(), reset_index(), px.pie(), update_traces(), update_layout(), plotly_chart()
                - **PARAMETERS:** names, values, hole, textinfo, title, title_x, template, width, height
                """)
            with st.expander("How is this graph created?"):
                st.write("""
                - We replaced missing status values with "Unknown".
                - We counted each status using **value_counts()**.
                - We created a donut chart using **px.pie()**.
                """)
            with st.expander("What are key insights of this graph?"):
                st.write("""
                - Identifies the most common job status.
                - Compares the percentage of different statuses.
                - Shows the overall status distribution. 
                """)
            with st.expander("What is the conclusion?"):
                st.write("This graph helps us understand the status distribution of job records.")
    st.divider()
if page == "Company Analysis":
    st.title("Company Analysis")
    col1, col2 = st.columns(2)
    with col1:
        with st.container(border=True):
            top_companies=combined["company"].value_counts().head(10)
            fig=px.bar(x=top_companies.index,y=top_companies.values,title="Top 10 Companies")
            fig.update_layout(title_x=0.5,height=500,width=1000,template="plotly_white",xaxis_title="Companies",yaxis_title="Number of companies",legend_title="Top Comapies")
            st.plotly_chart(fig,use_container_width=True)
            st.subheader("Graph Explanation")
            with st.expander("What does this graph represent?"):
                st.write("""
                - It represents the top 10 companies with highest number of job records.
                - It compares the number of records for different companies.
                - It highlights companies with more job postings in the dataset.
                """)
            with st.expander("Which columns and functions are used?"):
                st.write("""
                - **COLUMN:** company
                - **LIBRARY:** Plotly Express
                - **FUNCTION:** value_counts(), head(), px.pie(), update_layout(), plotly_chart()
                - **PARAMETERS:** x, y, title, title_x, height, width, template, xaxis_title, yaxis_title, legend_title
                """)
            with st.expander("How is this graph created?"):
                st.write("""
                - We selected the company column from the dataset.
                - We counted company records and selected the top 10.
                - We used **px.bar()** to create a bar chart.
                """)
            with st.expander("What are key insights of this graph?"):
                st.write("""
                - Identifies the top 10 companies.
                - Compares company-wise job records.
                - Highlights companies with more job postings.
                """)
            with st.expander("What is the conclusion?"):
                st.write("This graph helps identify compaies with the highest number of job records.")
    with col2:
        with st.container(border=True):
            top_companies=combined["company"].value_counts().head(10).index
            company_data=combined[combined["company"].isin(top_companies)]
            fig=px.histogram(company_data,x="first_seen",color="company",marginal="box",text_auto="true",nbins=30,title="First Company Seen")
            fig.update_layout(title_x=0.5,template="plotly_white",height=500,width=1000,xaxis_title="First Seen",yaxis_title="Number of Companies",legend_title="Top 10 Companies")
            st.plotly_chart(fig,use_container_width=True)
            st.subheader("Graph Explanation")
            with st.expander("What does this graph represent?"):
                st.write("""
                - It represents the distribution of job records according to their first-seen dates.
                - Different colours represent different companies.
                - It shows when company job records were first observed.
                """)
            with st.expander("Which columns and functions are used?"):
                st.write("""
                - **COLUMN:** first_seen, company
                - **LIBRARY:** Plotly Express
                - **FUNCTION:** px.histogram(), update_layout(), plotly_chart()
                - **PARAMETERS:** x, color, marginal, text_auto, title, title_x, nbins, height, width, xaxis_title, yaxis_title, legend_title
                """)
            with st.expander("How is this graph created?"):
                st.write("""
                - We selected the **first_seen** column for the X-axis.
                - We used the **company** column to assign different colours.
                - We created a histogram with a **marginal** box plot.
                """)
            with st.expander("What are key insights of this graph?"):
                st.write("""
                - Shows when job records were first observed.
                - Compares records belonging to different companies.
                - Identifies periods with more first-seen records.
                """)
            with st.expander("What is the conclusion?"):
                st.write("This graph helps analyze the first-seen dates of job records across companies.")
    st.divider()
if page == "Location Analysis":
    st.title("Location Analysis")
    col1, col2 = st.columns(2)
    with col1:
        with st.container(border=True):
            fig=px.bar(combined["search_city"].value_counts().head(10).reset_index(name="Search Count"),x="Search Count",y="search_city",orientation="h",title="Top 10 Search Cities")
            fig.update_layout(title_x=0.5,height=500,width=1000,template="plotly_white",yaxis_title="Search City")
            st.plotly_chart(fig,use_container_width=True)
            st.subheader("Graph Explanation")
            with st.expander("What does this graph represent?"):
                st.write("""
                - It represents the top 10 cities with the highest number of search records.
                - It compares search counts across different cities.
                - It shows which cities appear most frequently in the dataset.
                """)
            with st.expander("Which columns and functions are used?"):
                st.write("""
                - **COLUMN:** search_city
                - **LIBRARY:** Plotly Express
                - **FUNCTION:** value_counts(), head(), reset_index(), px.bar(), update_layout(), plotly_chart() 
                - **PARAMETERS:** x, y, orientation, name, title, title_x, height, width, template, xaxis_title, yaxis_title
                """)
            with st.expander("How is this graph created?"):
                st.write("""
                - We counted the occurrences of each city.
                - We selected the top 10 cities and converted the result into a DataFrame.
                - We created a horizontal bar chart using Plotly Express.
                """)
            with st.expander("What are key insights of this graph?"):
                st.write("""
                - Identifies the top 10 search cities.
                - Compares city-wise search counts.
                - Highlights cities with more search records.
                """)
            with st.expander("What is the conclusion?"):
                st.write("This graph helps identify the most frequently appearing cities in job search records.")
    with col2:
        with st.container(border=True):
            fig=px.treemap(combined,path=["search_country","search_city","search_position"],title="Job Market Treemap")
            fig.update_layout(title_x=0.5,height=900,width=1000,template="plotly_white")
            st.plotly_chart(fig,use_container_width=True)
            st.subheader("Graph Explanation")
            with st.expander("What does this graph represent?"):
                st.write("""
                - It represents the hierarchical structure of countries, cities and search positions.
                - It displays categories using rectangular sections.
                - It provides an overview of different job market segments.
                """)
            with st.expander("Which columns and functions are used?"):
                st.write("""
                - **COLUMNS:** search_country, search_city, search_position
                - **LIBRARY:** Plotly Express
                - **FUNCTION:** px.treemap(),update_layout(), plotly_chart()
                - **PARAMETERS:** path, title, height, width, template
                """)
            with st.expander("How is this graph created?"):
                st.write("""
                - We selected four columns from the dataset.
                - We arranged them in a hierarchical order using the path parameter.
                - We created a treemap using Plotly Express.
                """)
            with st.expander("What are key insights of this graph?"):
                st.write("""
                - Shows company-wise job market distribution.
                - Displays country and city relationships.
                - Helps explore different search positions.
                """)
            with st.expander("What is the conclusion?"):
                st.write("This graph helps visualize job market information through a hierarchical structure.")
    with st.container(border=True):
        top_locations=combined["job_location"].value_counts().head(10).index
        sunburst_data=combined[combined["job_location"].isin(top_locations)]
        fig=px.sunburst(sunburst_data,path=["job_location","job_level","job_type"],title="Job Location, Level and Type")
        fig.update_traces(textinfo="label+percent entry")
        fig.update_layout(title_x=0.5, template="plotly_white", width=700, height=500,margin=dict(t=50,l=20,r=20,b=20))
        st.plotly_chart(fig,use_container_width=True)
        st.subheader("Graph Explanation")
        with st.expander("What does this graph represent?"):
            st.write("""
            - It represents the relationship between job locations, job levels and job types.
            - It displays information in different hierarchical rings.
            - It shows how job records are distributed across these categories.
            """)
        with st.expander("Which columns and functions are used?"):
            st.write("""
            - **COLUMN:** job_location, job_level, job_type
            - **LIBRARY:** Plotly Express
            - **FUNCTION:** value_counts(), head(), isin(), px.sunburst(), update_layout(), plotly_chart()
            - **PARAMETERS:** path, textinfo, title, width, height, margin, template, title_x
            """)
        with st.expander("How is this graph created?"):
            st.write("""
            - We selected the top 10 job locations using **value_counts()** and **head(10)**.
            - We filtered the dataset using **isin()**.
            - We created a sunburst chart using location, level and type columns.
            """)
        with st.expander("What are key insights of this graph?"):
            st.write("""
            - Identifies the distribution of job locations.
            - Compares different job levels within locations.
            - Shows job type distribution within each level.
            """)
        with st.expander("What is the conclusion?"):
            st.write("This graph helps explore the hierarchical distribution of jobs by location, level and type.")
    st.divider()
if page == "Skills Analysis":
    st.title("Skills Analysis")
    with st.container(border=True):
        top_skills=combined["job_skills"].value_counts().head(10)
        fig = px.bar(x=top_skills.index,y=top_skills.values,title="Top 10 Job Skills")
        fig.update_layout(title_x=0.5,height=500,width=1000,template="plotly_white",xaxis_title="Job Skills",yaxis_title="Number of Jobs",legend_title="Top Skills")
        st.plotly_chart(fig,use_container_width=True)
        st.subheader("Graph Explanation")
        with st.expander("What does this graph represent?"):
            st.write("""
            - It represents the 10 most frequently appearing entries in the job skills column.
            - It compares the frequency of different skill entries.
            - It provides an overview of commonly mentioned skills in the dataset.
            """)
        with st.expander("Which columns and functions are used?"):
            st.write("""
            - **COLUMN:** job_skills
            - **LIBRARY:** Plotly Express
            - **FUNCTION:** value_counts(), head(), px.bar(), update_layout(), plotly_chart()
            - **PARAMETERS:** x, y, title, height, width, template, xaxis_title, yaxis_title, legend_title
            """)
        with st.expander("How is this graph created?"):
            st.write("""
            - We selected the **job_skills** column.
            - We counted skill entries and selected the top 10.
            - We created a bar chart using **px.bar()**.
            """)
        with st.expander("What are key insights of this graph?"):
            st.write("""
            - Identifies frequently appearing skill entries.
            - Compares the frequency of different skills or skill combinations.
            - Helps understand common skill requirements in job records.
            """)
        with st.expander("What is the conclusion?"):
            st.write("This graph helps identify the most frequently mentioned skill entries in the dataset.")
    st.divider()
if page == "Time Analysis":
    st.title("Time Analysis")
    col1, col2 = st.columns(2)
    with col1:
        with st.container(border=True):
            fig = px.histogram(combined,x="last_processed_time",color="job_type",marginal="box",text_auto="true",nbins=30,title="Job Processing Time Distribution")
            fig.update_layout(title_x=0.5,template="plotly_white",xaxis_title="Last Processed Time",yaxis_title="Number of Jobs",legend_title="Job Type")
            st.plotly_chart(fig,use_container_width=True)
            st.subheader("Graph Explanation")
            with st.expander("What does this graph represent?"):
                st.write("""
                - It represents the distribution of job records according to their last processed dates.
                - Different colours represent different job types.
                - It shows how job records are distributed over processing time.
                """)
            with st.expander("Which columns and functions are used?"):
                st.write("""
                - **COLUMN:** last_processed_time, job_type 
                - **LIBRARY:** Plotly Express
                - **FUNCTION:** px.histogram(), update_layout(), plotly_chart()
                - **PARAMETERS:** x, color, marginal, text_auto, nbins, title,  template, title_x, xaxis_title, yaxis_title, legend_title
                """)
            with st.expander("How is this graph created?"):
                st.write("""
                - We selected the **last_processed_time** column for the X-axis.
                - We used **job_type** to differentiate job records with colours.
                - We created a histogram with a **marginal** box plot using Plotly Express.
                """)
            with st.expander("What are key insights of this graph?"):
                st.write("""
                - Shows the frequency of records across last-processed date intervals.
                - Compares different job types.
                - Displays the spread of dates through a box plot.
                """)
            with st.expander("What is the conclusion?"):
                st.write("It provides an overview of job record processing dates.")
    with col2:
        with st.container(border=True):
            fig=px.scatter(combined,x="first_seen",y="last_processed_time",color="job_type",opacity=0.6,title="First Seen vs Last Processed Time")
            fig.update_layout(title_x=0.5,height=500,width=1000,template="plotly_white",xaxis_title="First Seen",yaxis_title="Last Processed Time",legend_title="Job Type")
            st.plotly_chart(fig,use_container_width=True)
            st.subheader("Graph Explanation")
            with st.expander("What does this graph represent?"):
                st.write("""
                - It represents the relationship between first-seen and last-processed dates.
                - Each dot represents a job record.
                - Different colours represent different job types.
                """)
            with st.expander("Which columns and functions are used?"):
                st.write("""
                - **COLUMNS:** first_seen, last_processed_time, job_type
                - **LIBRARY:** Plotly Express
                - **FUNCTION:** px.scatter(), update_layout(), plotly_chart()
                - **PARAMETERS:** x, y, color, opacity, title, title_x, height, width, template, xaxis_title, yaxis_title, legend_title
                """)
            with st.expander("How is this graph created?"):
                st.write("""
                - We selected the first-seen and last-processed columns.
                - We placed them on the X-axis and Y-axis respectively.
                - We used different colours for job types and created a scatter plot.
                """)
            with st.expander("What are key insights of this graph?"):
                st.write("""
                - Compares first-seen and last-processed dates.
                - Shows the distribution of job records.
                - Helps identify unusual date patterns.
                """)
            with st.expander("What is the conclusion?"):
                st.write("This graph helps compare the first-seen and last-processed dates of different job records.")
    st.divider()