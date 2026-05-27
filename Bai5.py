# input: ho ten va ma benh nhan va trieu chung se dung kieu du lieu string nhiet do va can nang se dung kieu du lieu float nhip tim se dung kieu du lieu int
# output hien thi thong bao
Patient_name = input("Nhap ho ten benh nhan (VD: Tran Manh Duong) : ")
Patient_code = input("Nhap ma benh nhan (VD: BN123) :")
Body_temperature = float(input("Nhap nhiet do co the (VD: 37.5) :"))
Heart_rate = int(input("Nhap nhip tim (VD: 50) :"))
weight = float(input("Nhap so can nang (VD: 102): "))
print(f"--- PHIEU KHAM BENH ---")
print(f"Ho va ten: {Patient_name}")
print(f"Ma benh nhanh: {Patient_code}")
print(f"Nhiet do co the: {Body_temperature} do C")
print(f"Nhip tim: {Heart_rate} nhip/phut")
print(f"Can nang: {weight}kg")

print(f'Patient_name {type(Patient_name)}')
print(f'Patient_code {type(Patient_code)}')
print(f'Body_temperature {type(Body_temperature)}')
print(f'Heart_rate {type(Heart_rate)}')
print(f'weight {type(weight)}')