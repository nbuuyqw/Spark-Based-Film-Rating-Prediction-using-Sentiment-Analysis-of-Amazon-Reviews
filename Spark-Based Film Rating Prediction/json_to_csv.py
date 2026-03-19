import json
import csv

json_file = 'Movies_and_TV.json'
csv_file = 'Movies_and_TV.csv'

with open(json_file, 'r', encoding='utf-8') as file:
    lines = file.readlines()


with open(csv_file, mode='w', newline='', encoding='utf-8') as csvfile:
    writer = None
    all_fieldnames = set()  #存储所有字段名,因为不是每一行都有所有字段
    for line in lines:
        json_data = json.loads(line)
        all_fieldnames.update(json_data.keys())

    with open(csv_file, mode='w', newline='', encoding='utf-8') as csvfile:
        writer = csv.DictWriter(csvfile, fieldnames=all_fieldnames)
        writer.writeheader()  # 写入所有表头

        # 再次遍历每一行，将数据写入 CSV
        for line in lines:
            json_data = json.loads(line)
            if isinstance(json_data, dict):
                writer.writerow(json_data)


print(f"CSV 文件 '{csv_file}' 已成功创建。")
