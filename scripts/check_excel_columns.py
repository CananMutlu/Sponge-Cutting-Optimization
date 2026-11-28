"""
Excel dosyasındaki sütun adlarını kontrol et
"""
import pandas as pd

import os
excel_file = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data", "test_siparis_dokumu.xlsx")

print(f"Excel dosyası okunuyor: {excel_file}")
df = pd.read_excel(excel_file, nrows=5)  # İlk 5 satırı oku

print("\n" + "="*60)
print("SÜTUN ADLARI:")
print("="*60)
for i, col in enumerate(df.columns, 1):
    print(f"{i:2}. '{col}'")

print("\n" + "="*60)
print("İLK SATIR ÖRNEĞİ:")
print("="*60)
print(df.head(1).to_string())

print("\n" + "="*60)
print("SÜTUN SAYISI:", len(df.columns))
print("="*60)

