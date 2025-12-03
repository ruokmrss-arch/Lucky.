students = ["baby","maxkee","lucky","mina","taem"]
print("ລາຍຊື່ນັກສືກສາ")
print("ເລີ່ມການກວດສອບລາຍຊື່")
for std in students:
    if std =="baby":
      continue
    if std == "samchai":
      print(f">>ພົບເປົ້າໜາຍເເລ້ວ ຢູດການເຮັດວຽກ (Break): {std}")
      break
    print("ຊື່: " + std)


print("\n--- ການສະເເດງຊື່ລະບຸ Index (ຮູບເເບບ 1) ---")
print(students[0])
print(students[2])