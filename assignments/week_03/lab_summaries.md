# Week 3 – Lab Summaries

## Lab 1: Generating Raw and Messy Data

In this lab, I learnt how to generate CSV files containing sample data. I generated two CSV files for use in the upcoming labs.

One of the key learnings for me was generating messy data intentionally.

Previously, I thought I would need to find or download synthetic datasets to practise data engineering concepts. During Week 2, I learnt how to generate sample datasets using NumPy and Pandas. This week, we went a step further.

I learnt how to introduce common data quality problems, such as missing values, incorrect data types, inconsistent text values and duplicate records.

This gave me confidence that I can generate my own messy datasets and use them to practise different data engineering concepts without depending entirely on external datasets.

## Lab 2: Extracting Data from a REST API

Working with APIs was not entirely new to me because of my backend development background. However, this lab introduced me to a new application of API integration in data engineering.

I learnt how to retrieve information from a public REST API and save the received data into a JSON file for further processing.

I particularly liked Pandas' `itertuples()` method. It allows us to iterate over a DataFrame one row at a time and access individual column values. I found this useful when making API requests using the latitude and longitude values of different cities.

This lab helped me understand how data can be extracted from external APIs and stored for further processing in a data pipeline.

## Lab 3: Data Profiling

This was a very interesting lab because I understood the importance of data profiling.

Before performing transformations or other operations on received data, we should first understand the data and identify potential problems.

In this lab, I analysed the raw sales dataset using Pandas methods and properties such as `shape`, `dtypes`, `duplicated()`, `isna()` and `value_counts()`.

I learnt how to identify the number of rows and columns, understand data types, detect missing values, identify duplicate records and examine the distribution of values in a column.

This stage helped me understand why we should not immediately start cleaning or transforming data without first examining its quality and structure.

## Lab 4: Data Cleaning and Joining

I consider this one of the most important labs in Week 3.

Here, I learnt how to clean raw data by removing duplicate records, handling missing values, standardising text values and converting data types.

One important understanding I gained is that there is no universal approach to data cleaning. For example, duplicate records can be handled in different ways depending on the business requirements. The appropriate approach depends on the meaning of the data and the requirements of the application.

I also learnt how to convert values from one data type to another using methods such as `pd.to_numeric()` and `astype()`. I understood how missing values are represented using `NaN` and how invalid values can be converted into missing values during numeric conversion.

Finally, I learnt how to join multiple DataFrames using Pandas' `merge()` method. Since I was already familiar with SQL joins, understanding Pandas merges was relatively easy.

This lab helped me understand how raw data can be cleaned and enriched by combining information from different sources.

## Lab 5: Data Quality Checks and Aggregation

In this lab, I learnt how to validate data quality after completing the cleaning and joining operations.

We implemented three quality checks to verify that order IDs were unique, order amounts were within an acceptable range, and region information was not missing.

Initially, I was confused about Python's `assert` statement because I had previously encountered it mainly while learning pytest. I understood that `assert` is actually a built-in Python statement that checks whether a condition is true or false. Pytest also uses this statement as part of its testing framework.

Another important learning was that Pandas methods can perform the actual data checks, while Python's `assert` statement can enforce the expected conditions.

Finally, I learnt how to group sales records by region and calculate the order count and total amount using `groupby()` and `agg()`.

After completing the checks and aggregation, I saved the cleaned dataset as `sales_clean.csv`. This file will be used in the upcoming work involving Amazon S3.

## Overall Learning

Week 3 helped me understand a basic data engineering workflow using Python, Pandas and REST APIs.

I worked through generating raw data, extracting information from an external API, profiling the data, cleaning it, joining information from different sources, checking data quality and saving the final dataset.

One of my biggest takeaways is that data engineering is not simply about moving data from one place to another. We must understand the data, identify quality problems, apply appropriate transformations and validate the results before making the data available for further use.