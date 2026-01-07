import csv
import os

def generate_csv(user_id, nama, data):
    filename = f"hutang_{nama}_{user_id}.csv"
    with open(filename, mode='w', newline='') as file:
        writer = csv.writer(file)
        writer.writerow(['Nama', 'Jumlah/Mutasi'])
        for row in data:
            writer.writerow(row)
    return filename