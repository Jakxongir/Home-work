import json

# 1. O'zgaruvchini JSON ko'rinishida saqlash va konsolga chiqarish
data = {"Model": "Malibu", "Rang": "Qora", "Yil": 2020, "Narh": 40000}
data_json = json.dumps(data, indent=4, ensure_ascii=False)
print(data_json)

# 2. JSON matnni o'qib, ism va familiyani konsolga chiqarish
talaba_json = """{"ism":"Hasan","familiya":"Husanov","tyil":2000}"""
talaba = json.loads(talaba_json)
print(f"{talaba['ism']} {talaba['familiya']}")

# 3. Ikkala o'zgaruvchini alohida JSON fayllarga saqlash
with open("data.json", "w", encoding="utf-8") as f1:
    json.dump(data, f1, indent=4, ensure_ascii=False)

with open("talaba.json", "w", encoding="utf-8") as f2:
    json.dump(talaba, f2, indent=4, ensure_ascii=False)
