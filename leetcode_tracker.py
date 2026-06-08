import csv 
from pathlib import Path
number=input("問題番号:")
problem=input("問題名: ")
difficulty=input("難易度: ")
reproduced=input("白紙再現できた?(yes/no): ")
csv_path=Path(__file__).with_name("progress.csv")
with open (csv_path, "a",newline="",encoding="utf-8") as file:
	writer=csv.writer(file)
	writer.writerow([number,problem,difficulty,reproduced])
print("保存しました")
print("---これまでの記録---")
with open (csv_path,"r",encoding="utf-8")as file:
	reader=csv.reader(file)
	for row in reader:
		print(f"問題番号:{row[0]},問題名:{row[1]},難易度:{row[2]},白紙再現:{row[3]}")