#Rawdata excelsheet creation from rawdata.txt file
import pandas as pd
from pathlib import Path

BASE = Path(r"C:\Users\ARCHISMAN\Desktop\PROJECT\smartphone+based+recognition+of+human+activities+and+postural+transitions")
RAW = BASE / "RawData"
OUT = BASE / "RawData Excel"
OUT.mkdir(exist_ok=True)


def read(path, cols):
    return pd.read_csv(path, sep=r"\s+", header=None, names=cols)


def auto_fill(data, segments):
    col = data.columns.get_loc("label")
    for s in segments.itertuples():
        data.iloc[s.start - 1:s.end, col] = s.label
    return data


labels = read(RAW / "labels.txt", ["exp", "user", "label", "start", "end"])

for (exp, user), segments in labels.groupby(["exp", "user"]):
    tag = f"exp{exp:02d}_user{user:02d}"
    acc = read(RAW / f"acc_{tag}.txt", ["Accx", "Accy", "Accz"])
    gyro = read(RAW / f"gyro_{tag}.txt", ["Gyrox", "Gyroy", "Gyroz"])
    assert len(acc) == len(gyro), f"row counts differ in {tag}"

    data = pd.concat([acc, gyro], axis=1)
    data["label"] = 0
    data = auto_fill(data, segments)

    name = f"raw_data_exp_{exp:02d}_user_{user:02d}.xlsx"
    data.to_excel(OUT / name, index=False)
    print("saved", name, len(data))