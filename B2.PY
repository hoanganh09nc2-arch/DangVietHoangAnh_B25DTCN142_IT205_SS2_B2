print("--- BLOOD DONOR SCREENING SYSTEM ---")
donor_age = int(input("Enter donor's age: "))
donor_weight = float(input("Enter donor's weight (kg): "))

# Hệ thống kiểm tra điều kiện hiến máu
if donor_age >= 18 and donor_weight >= 50:
    print("Result: ELIGIBLE. Please proceed to the blood donation room.")
else:
    print("Result: NOT ELIGIBLE. Thank you for your interest.")


#Khi sử dụng or thì chỉ cần đúng 1 trong 2 điều kiện thì sẽ trả về true và thực thi lệnh trong if còn and thì phải đáp ứng đúng tất cả điều kiện thì mới trả về true
