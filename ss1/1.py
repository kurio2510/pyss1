# CODE Cũ
print(' --- HỆ THỐNG TIẾP NHẬN BỆNH NHÂN --- ');
name_patient = input ('Nhập tên bệnh nhân: ');
age = int(input('Mời bạn nhập tuổi: '));
symptom = input ('Mời bạn nhập triệu chứng bênh: ');

print(' -- PHIẾU KHÁM BỆNH --- ');
print ('Tên bệnh nhân:', symptom);
print('Tuổi:', name_patient);
print ('Triệu chứng:', age);

# (1) Phân tích lỗi
# Code không sai nhưng đang để tên mảng sai vị trí khi 
# print ra nên code vẫn chạy và in ra được nhưng kết quả không như mong muốn

# (2) Sửa lỗi
# CODE mới
print(' --- HỆ THỐNG TIẾP NHẬN BỆNH NHÂN --- ');
name_patient = input ('Nhập tên bệnh nhân: ');
age = int(input('Mời bạn nhập tuổi: '));
symptom = input ('Mời bạn nhập triệu chứng bênh: ');

print(' -- PHIẾU KHÁM BỆNH --- ');
print ('Tên bệnh nhân:', name_patient);
print('Tuổi:', age);
print ('Triệu chứng:', symptom);