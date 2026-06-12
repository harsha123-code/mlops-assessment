import pandas as pd
import yaml
import time
import json
import logging


pd.set_option("display.max_columns", None)

start_time = time.time()

logging.basicConfig(
    filename="run.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


with open("config.yaml", "r") as f:
    config = yaml.safe_load(f)

print("Config Loaded:")
print(config)

logging.info("Job Started")
logging.info(f"Config Loaded: {config}")

df = pd.read_csv("data.csv")

df = df.iloc[:, 0].str.split(",", expand=True)

df.columns = [
    "timestamp",
    "open",
    "high",
    "low",
    "close",
    "volume_btc",
    "volume_usd"
]

print("\nColumns:")
print(df.columns.tolist())

print("\nRows:")
print(len(df))

df["close"] = pd.to_numeric(df["close"],errors="coerce")
print(df["close"].dtype)

logging.info(f"Rows Loaded: {len(df)}")

window = config["window"]

df["rolling_mean"] = (
    df["close"]
    .rolling(window=window)
    .mean()
)

print(
    df[
        ["close","rolling_mean"]
    ].head(10)
)

logging.info("Rolling Mean Computed")

df["signal"] = (
    df["close"] >
    df["rolling_mean"]
).astype(int)

logging.info("Signal Generated")

print("\n")

print(
    df[
        ["close","rolling_mean","signal"]
    ].head(10)
)

rows_processed = len(df)

signal_rate = df["signal"].mean()

print("\nRows Processed:")
print(rows_processed)

print("\nSignal Rate:")
print(signal_rate)



end_time = time.time()

latency_ms = int(
    (end_time - start_time) * 1000
)

print("\nLatency:")
print(latency_ms)

metrics = {
    "version": config["version"],
    "rows_processed": rows_processed,
    "metric": "signal_rate",
    "value": float(round(signal_rate, 4)),
    "latency_ms": latency_ms,
    "seed": config["seed"],
    "status": "success"
}

logging.info(f"Signal Rate: {signal_rate}")
logging.info(f"Rows Processed: {rows_processed}")

print(metrics)



with open("metrics.json", "w") as f:
    json.dump(
        metrics,
        f,
        indent=4
    )
    
logging.info("metrics.json created")
logging.info("Job Completed Successfully")



print("\nmetrics.json created successfully")