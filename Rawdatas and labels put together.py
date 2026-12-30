import pandas as pd
from pathlib import Path
RAW=Path(r"C:/Users/ARCHISMAN/Desktop/PROJECT/smartphone+based+recognition+of+human+activities+and+postural+transitions/RawData")
RAW_Excel=Path(r"C:\Users\ARCHISMAN\Desktop\PROJECT\smartphone+based+recognition+of+human+activities+and+postural+transitions\RawData Excel")
labels = pd.read_csv(RAW/"labels.txt", sep=r"\s+", header=None,
                     names=["exp", "user", "label", "start", "end"])
print(labels.head())

acc11 = pd.read_csv(RAW/"acc_exp03_user02.txt", sep=r"\s+",
                  header=None, names=["Accx", "Accy", "Accz"])
gyro11 = pd.read_csv(RAW / "gyro_exp03_user02.txt", sep=r"\s+",
                     header=None, names=["Gyroxy", "Gyroyz", "Gyrozx"])

assert len(acc11) == len(gyro11), "row counts differ"

data11 = pd.concat([acc11, gyro11], axis=1)

data11["label"] = 0

print(data11.head())

#function to fill out the labels data
def auto_fill(data11,labels):
    i=45
    while labels["user"][i]==1 and labels["exp"][i]==2:
        data11.iloc[labels["start"][i]-1:labels["end"][i], data11.columns.get_loc("label")]=labels["label"][i]
        i+=1
    return data11
data11=auto_fill(data11,labels)
data11.to_excel(RAW_Excel/"raw_data_exp_03_user_02.xlsx", index=False)
print(data11)