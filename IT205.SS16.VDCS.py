      
"""
PHÂN TÍCH VÀ THIẾT KẾ GIẢI PHÁP

- validate_gender(gender_input)
  Input: str
  Output: bool
  Kiểm tra giới tính Nam/Nu hợp lệ.

- find_patient_index(patient_list, patient_id)
  Input: list, str
  Output: int
  Trả về vị trí bệnh nhân, không tìm thấy trả về -1.

- display_patients(patient_list)
  Hiển thị danh sách bệnh nhân.

- add_patient(patient_list)
  Thêm bệnh nhân mới.

- update_diagnosis(patient_list)
  Cập nhật chẩn đoán bệnh.

- search_by_disease(patient_list)
  Tìm kiếm bệnh nhân theo tên bệnh.

String được chuẩn hóa bằng strip(), upper(), title(),
capitalize(), lower().

List dùng để lưu danh sách bệnh nhân.
Khi truyền patient_list vào hàm, Python truyền tham chiếu
đối tượng nên thay đổi trong hàm sẽ tác động trực tiếp
đến dữ liệu gốc.
"""

patients = [
    ["BN001", "Nguyen Van A", "Nam", "Viem Phoi"],
    ["BN002", "Tran Thi B", "Nu", "Sot Xuat Huyet"]
]


def validate_gender(gender_input):
    """
    Kiểm tra giới tính hợp lệ.
    """
    gender = gender_input.strip().lower()
    return gender in ["nam", "nu"]


def find_patient_index(patient_list, patient_id):
    """
    Tìm vị trí bệnh nhân theo mã.
    """
    patient_id = patient_id.strip().upper()

    for index, patient in enumerate(patient_list):
        if patient[0] == patient_id:
            return index

    return -1


def display_patients(patient_list):
    """
    Hiển thị danh sách bệnh nhân.
    """
    if len(patient_list) == 0:
        print("Hiện không có bệnh nhân nào đang điều trị.")
        return

    print("----- DANH SÁCH BỆNH NHÂN ĐANG ĐIỀU TRỊ -----")

    for index, patient in enumerate(patient_list, start=1):
        print(
            f"{index}. Mã: {patient[0]} | "
            f"Tên: {patient[1]} | "
            f"Giới tính: {patient[2]} | "
            f"Bệnh: {patient[3]}"
        )


def add_patient(patient_list):
    print("----- TIẾP NHẬN BỆNH NHÂN MỚI -----")

    patient_id = input("Nhập mã bệnh nhân: ").strip().upper()

    if len(patient_id) == 0:
        print("Mã bệnh nhân không được để trống!")
        return

    if find_patient_index(patient_list, patient_id) != -1:
        print("Mã bệnh nhân đã tồn tại trong hệ thống, vui lòng kiểm tra lại!")
        return

    patient_name = input("Nhập tên bệnh nhân: ").strip().title()

    if len(patient_name) == 0:
        print("Tên bệnh nhân không được để trống!")
        return

    while True:
        gender_input = input("Nhập giới tính Nam/Nu: ")

        if validate_gender(gender_input):
            gender = gender_input.strip().capitalize()
            break

        print("Giới tính không hợp lệ, vui lòng nhập lại!")

    diagnosis = input("Nhập chẩn đoán bệnh: ").strip().capitalize()

    new_patient = [
        patient_id,
        patient_name,
        gender,
        diagnosis
    ]

    patient_list.append(new_patient)

    print("Tiếp nhận bệnh nhân thành công!")


def update_diagnosis(patient_list):
    print("----- CẬP NHẬT CHẨN ĐOÁN BỆNH -----")

    patient_id = input(
        "Nhập mã bệnh nhân cần cập nhật: "
    ).strip().upper()

    if len(patient_id) == 0:
        print("Mã bệnh nhân không được để trống!")
        return

    patient_index = find_patient_index(
        patient_list,
        patient_id
    )

    if patient_index == -1:
        print(f"Không tìm thấy hồ sơ mang mã {patient_id}!")
        return

    print(
        f"Tìm thấy bệnh nhân: "
        f"{patient_list[patient_index][1]}"
    )

    print(
        f"Chẩn đoán hiện tại: "
        f"{patient_list[patient_index][3]}"
    )

    new_diagnosis = input(
        "Nhập chẩn đoán mới: "
    ).strip().capitalize()

    if len(new_diagnosis) == 0:
        print("Chẩn đoán bệnh không được để trống!")
        return

    patient_list[patient_index][3] = new_diagnosis

    print("Cập nhật chẩn đoán bệnh thành công!")


def search_by_disease(patient_list):
    print("----- TÌM KIẾM BỆNH NHÂN THEO TÊN BỆNH -----")

    keyword = input(
        "Nhập từ khóa tên bệnh: "
    ).strip()

    if len(keyword) == 0:
        print("Từ khóa tìm kiếm không được để trống!")
        return

    count = 0

    print("Kết quả tìm kiếm:")

    for patient in patient_list:
        if keyword.lower() in patient[3].lower():
            count += 1

            print(
                f"{count}. Mã: {patient[0]} | "
                f"Tên: {patient[1]} | "
                f"Giới tính: {patient[2]} | "
                f"Bệnh: {patient[3]}"
            )

    if count == 0:
        print("Không tìm thấy bệnh nhân nào phù hợp.")

    print(
        f"\nCó tổng cộng {count} bệnh nhân "
        f"mắc bệnh liên quan đến '{keyword}'."
    )


while True:
    print("\n===== HỆ THỐNG QUẢN LÝ BỆNH NHÂN RIKKEI =====")
    print("1. Hiển thị danh sách bệnh nhân")
    print("2. Tiếp nhận bệnh nhân mới")
    print("3. Cập nhật chẩn đoán bệnh theo mã BN")
    print("4. Tìm kiếm và thống kê theo tên bệnh")
    print("5. Thoát chương trình")
    print("===========================================")

    choice = input("Nhập lựa chọn của bạn: ").strip()

    match choice:
        case "1":
            display_patients(patients)

        case "2":
            add_patient(patients)

        case "3":
            update_diagnosis(patients)

        case "4":
            search_by_disease(patients)

        case "5":
            print("Đã thoát chương trình.")
            break

        case _:
            print(
                "Lựa chọn không hợp lệ, "
                "vui lòng nhập từ 1 đến 5!"
            )

    