# AWS S3 & Databricks Assignment

This project demonstrates how to integrate **AWS S3** with **Databricks** using **Python**, **Boto3**, and **Apache Spark**.

---

## 📌 Project Overview

The objective of this assignment is to perform basic AWS S3 operations and process data using Databricks.

The dataset used in this project is:

**On_Time_Reporting_Carrier_On_Time_Performance_(1987_present)_2008_11.csv**

---

## 🛠 Technologies Used

- Python
- AWS S3
- Boto3
- Databricks
- Apache Spark
- Pandas

---

## 📂 Project Files

| File | Description |
|------|-------------|
| `bucket_operations.py` | Python script for AWS S3 bucket operations |
| `S3_Assignment.py` | Databricks notebook exported as Python |
| `.gitignore` | Git ignore configuration |

---

## ✅ Tasks Performed

### 1. Check if an S3 Bucket Exists
- Connected to AWS S3 using Boto3.
- Verified whether the specified bucket exists.

### 2. Create an S3 Bucket
- Created a new bucket if it did not already exist.

### 3. Upload CSV File to S3
- Uploaded the airline performance dataset to the S3 bucket.

### 4. Read CSV from S3 in Databricks
- Downloaded the CSV from S3.
- Loaded it into a Spark DataFrame.
- Displayed sample records.
- Counted total rows and columns.

### 5. Save DataFrame Back to S3
- Converted the Spark DataFrame to a Pandas DataFrame.
- Saved it as a CSV file.
- Uploaded the generated CSV back to the S3 bucket.

### 6. Store Data in S3 Using Partitions
- Partitioned the dataset based on the **Month** column.
- Uploaded partitioned CSV files to S3.

---

## 📊 Dataset Information

- **Rows:** 523,272
- **Columns:** 110

---

## 📁 S3 Folder Structure

```
S3 Bucket
│
├── On_Time_Reporting_Carrier_On_Time_Performance_(1987_present)_2008_11.csv
├── output.csv
└── partition/
    └── month=11/
        └── data.csv
```

---

## ▶️ How to Run

1. Configure your AWS credentials.
2. Create or use an existing S3 bucket.
3. Upload the dataset.
4. Run `bucket_operations.py`.
5. Import and execute `S3_Assignment.py` in Databricks.

---

## 👨‍💻 Author

**Ujjawal Kumar**

GitHub: https://github.com/UJJAWALSINGHRAJ

---

## ⭐ Project Status

✅ Assignment Completed Successfully
