# File Size Comparison: CSV, JSON and Parquet

| File format | File size |
|---|---:|
| CSV | 1,729 KB |
| JSON | 4,756 KB |
| Parquet | 795 KB |

## Why are the file sizes different?
Parquet has the smallest file size because it uses a columnar storage approach along with encoding and compression techniques. For example, our dataset contains only three cities across 100,000 records. Instead of storing repeated values inefficiently, Parquet can encode them in a more storage-efficient way. It also stores data in binary format.
CSV is larger than Parquet but smaller than JSON. It stores data as plain text in a row-oriented structure, with column names generally stored once in the header.
JSON has the largest file size because it repeatedly stores column names in every record. This adds extra data, especially when the dataset contains many records.

## Preferred format for analytical workloads
I would prefer Parquet for analytical workloads because it requires less storage and supports efficient column-based reading. This is especially useful when working with large datasets and querying only a few required columns.