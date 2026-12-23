# Week 2 – Lab Explanations

## Lab 1: Creating an IAM Group and User
I understood the concept of user groups in AWS. It is similar to the group concept in Linux, which I had already learnt. We create groups to organize users. For example, if we create a group and grant permissions to access particular AWS services, future users who need the same permissions can simply be added to that group instead of assigning permissions to each user manually.
I also understood that IAM groups cannot be added inside other IAM groups.
Next, I understood what an IAM user is and why we should use IAM users for our regular AWS operations instead of using the root user for everything.
As part of this lab, I created a group named `data_engineering_admin` with administrative access and created an IAM user and added it to that group.

## Lab 2: Signing in with IAM User and Enabling MFA
Just like I enabled MFA for my root user, I also enabled MFA for my IAM user. I understood that MFA is very important for account security because it adds another layer of protection during sign-in.

## Lab 3: Creating an AWS Access Key
Since I use a screen reader, the terminal is my best friend. Working with the terminal is much easier for me than navigating through long web pages.
In this lab, I created an access key for my IAM user from the Security Credentials section. I understood that access keys are used for programmatic access to AWS services, such as connecting through the AWS CLI.

## Lab 4: Installing and Configuring AWS CLI
I installed AWS CLI in my WSL Ubuntu environment and configured it using the access key and secret access key of my IAM user.
I also configured the default AWS region and output format. After configuration, I verified that the CLI was working by running an AWS command.

## Lab 5: Running Five AWS CLI Commands
I practised all five commands taught in class and understood what each command does.
Initially, I was confused about the difference between `aws sts get-caller-identity` and `aws iam list-groups-for-user`.
I understood that the first command tells us which AWS identity is currently authenticated. The second command shows which IAM groups a specified user belongs to.
I also learnt how to save the command outputs in a text file for submission.

## Lab 6: Converting CSV Data into JSON and Parquet
I understood the different file formats commonly used in data engineering, such as CSV, JSON and Parquet.
CSV and JSON generally store data in a row-oriented structure, whereas Parquet stores data in a columnar and binary format. Parquet is usually more storage-efficient, especially for analytical workloads.
I also learnt how to create DataFrames using Pandas and export data into different file formats. As part of this lab, I generated sample sales data in CSV format, converted it into JSON and Parquet, and compared the sizes of all three files.