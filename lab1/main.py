import pyarrow.csv as pv
import pyarrow.parquet as pq
import pyarrow.dataset as ds
import pyarrow.compute as pc
import pyarrow as pa
import time
import os

CSV_FILE = "products-1000000.csv"
COMPRESSIONS = [None, "snappy", "gzip", "brotli", "zstd", "lz4"]

convert_options = pv.ConvertOptions(
    column_types={
        "Index": pa.int64(),
        "Name": pa.string(),
        "Description": pa.string(),
        "Brand": pa.string(),
        "Category": pa.string(),
        "Price": pa.int64(),
        "Currency": pa.string(),
        "Stock": pa.int64(),
        "EAN": pa.string(),
        "Color": pa.string(),
        "Size": pa.string(),
        "Availability": pa.string(),
        "Internal ID": pa.int64(),
    }
)

csv_schema = pa.schema(
    [
        ("Index", pa.int64()),
        ("Name", pa.string()),
        ("Description", pa.string()),
        ("Brand", pa.string()),
        ("Category", pa.string()),
        ("Price", pa.int64()),
        ("Currency", pa.string()),
        ("Stock", pa.int64()),
        ("EAN", pa.string()),
        ("Color", pa.string()),
        ("Size", pa.string()),
        ("Availability", pa.string()),
        ("Internal ID", pa.int64()),
    ]
)


def benchmark_read_csv(filepath, convert_options=None):
    start = time.time()
    table = pv.read_csv(filepath, convert_options=convert_options)
    return table, time.time() - start


def benchmark_read_parquet(filepath):
    start = time.time()
    table = pq.read_table(filepath)
    return table, time.time() - start


def benchmark_lookup_dataset(dataset):
    start = time.time()
    table = dataset.to_table(columns=["Price", "Brand"])
    filter_value = pc.approximate_median(table["Price"])
    _ = table.filter(pc.field("Price") > filter_value)
    return time.time() - start


def benchmark_aggregation_dataset(dataset):
    start = time.time()
    table = dataset.to_table(columns=["Price", "Brand"])
    _ = table.group_by("Brand").aggregate([("Price", "mean")])
    return time.time() - start


def benchmark_lookup_table(table):
    start = time.time()
    filter_value = pc.approximate_median(table["Price"])
    _ = table.filter(pc.field("Price") > filter_value)
    return time.time() - start


def benchmark_aggregation_table(table):
    start = time.time()
    _ = table.group_by("Brand").aggregate([("Price", "mean")])
    return time.time() - start


def print_results(results):
    headers = [
        "Format",
        "Compression",
        "File Size (MB)",
        "Read Time (s)",
        "Lookup Time Disk (s)",
        "Aggregation Time Disk (s)",
        "Lookup Time Memory (s)",
        "Aggregation Time Memory (s)",
    ]

    col_widths = {}
    for h in headers:
        max_len = len(h)
        for r in results:
            max_len = max(max_len, len(str(r[h])))
        col_widths[h] = max_len

    header_row = " | ".join(f"{h:<{col_widths[h]}}" for h in headers)
    print(header_row)
    print("-" * len(header_row))

    for r in results:
        row = " | ".join(f"{str(r[h]):<{col_widths[h]}}" for h in headers)
        print(row)


def main():
    results = []

    table_csv_infer, read_time_csv_infer = benchmark_read_csv(CSV_FILE)
    csv_size = os.path.getsize(CSV_FILE) / (1024 * 1024)
    results.append(
        {
            "Format": "CSV",
            "Compression": "uncompressed",
            "File Size (MB)": round(csv_size, 2),
            "Read Time (s)": round(read_time_csv_infer, 4),
            "Lookup Time Disk (s)": round(
                benchmark_lookup_dataset(ds.dataset(CSV_FILE, format="csv")), 4
            ),
            "Aggregation Time Disk (s)": round(
                benchmark_aggregation_dataset(ds.dataset(CSV_FILE, format="csv")), 4
            ),
            "Lookup Time Memory (s)": round(benchmark_lookup_table(table_csv_infer), 4),
            "Aggregation Time Memory (s)": round(
                benchmark_aggregation_table(table_csv_infer), 4
            ),
        }
    )

    table_csv_typed, read_time_csv_typed = benchmark_read_csv(
        CSV_FILE, convert_options=convert_options
    )
    results.append(
        {
            "Format": "CSV (typed)",
            "Compression": "uncompressed",
            "File Size (MB)": round(csv_size, 2),
            "Read Time (s)": round(read_time_csv_typed, 4),
            "Lookup Time Disk (s)": round(
                benchmark_lookup_dataset(
                    ds.dataset(CSV_FILE, format="csv", schema=csv_schema)
                ),
                4,
            ),
            "Aggregation Time Disk (s)": round(
                benchmark_aggregation_dataset(
                    ds.dataset(CSV_FILE, format="csv", schema=csv_schema)
                ),
                4,
            ),
            "Lookup Time Memory (s)": round(benchmark_lookup_table(table_csv_typed), 4),
            "Aggregation Time Memory (s)": round(
                benchmark_aggregation_table(table_csv_typed), 4
            ),
        }
    )

    for comp in COMPRESSIONS:
        parquet_file = f"output_{comp or 'uncompressed'}.parquet"
        pq.write_table(table_csv_typed, parquet_file, compression=comp)

        size_mb = os.path.getsize(parquet_file) / (1024 * 1024)
        table_parquet, read_time_parquet = benchmark_read_parquet(parquet_file)
        dataset = ds.dataset(parquet_file, format="parquet")

        results.append(
            {
                "Format": "Parquet",
                "Compression": comp or "uncompressed",
                "File Size (MB)": round(size_mb, 2),
                "Read Time (s)": round(read_time_parquet, 4),
                "Lookup Time Disk (s)": round(benchmark_lookup_dataset(dataset), 4),
                "Aggregation Time Disk (s)": round(
                    benchmark_aggregation_dataset(dataset), 4
                ),
                "Lookup Time Memory (s)": round(
                    benchmark_lookup_table(table_parquet), 4
                ),
                "Aggregation Time Memory (s)": round(
                    benchmark_aggregation_table(table_parquet), 4
                ),
            }
        )

    print_results(results)


if __name__ == "__main__":
    main()
