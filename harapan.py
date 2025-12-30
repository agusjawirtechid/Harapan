import requests

databse = "https://grouo-592e9-default-rtdb.asia-southeast1.firebasedatabase.app"



print(""" __________________
|     harapan      |
|__________________|""")
print("Menu:")
print("1. Tambahkan harapan ")
print("2. Lihat harapan")
try:
  pilih = int(input("masukan 1/2: "))
except:
  print("harus angka")

def data_tambah():
  nama = input('masukan namamu: ').strip()
  harapan = input('harapan di tahun 2026 gimana? : ')

  data = {
    "nama": nama,
    "harapan": harapan
  }
  req = requests.put(f'{databse}/harapan/{nama}.json', json=data)
  if req.status_code == 200:
    print('berhasil')
  else:
    print("gagal")
  
def data_liat():
  data = requests.get(f"{databse}/harapan.json").json()
  print("list harapan:")
  for user in data:
    info = data[user]
    print(f"Nama: {info['nama']} \nharapan: {info['harapan']} \n")
    
if pilih == 1:
  data_tambah()
elif pilih == 2:
  data_liat()
else:
  print("pilihan gk ada")
