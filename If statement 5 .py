def add(x, y):
    """ฟังก์ชันสำหรับบวก"""
    return x + y

def subtract(x, y):
    """ฟังก์ชันสำหรับลบ"""
    return x - y

def multiply(x, y):
    """ฟังก์ชันสำหรับคูณ"""
    return x * y

def divide(x, y):
    """ฟังก์ชันสำหรับหาร"""
    if y == 0:
        return "ไม่สามารถหารด้วยศูนย์ได้ (Error: Division by Zero)"
    return x / y

def calculator():
    """ฟังก์ชันหลักของเครื่องคิดเลข"""
    print("----- เครื่องคิดเลขอย่างง่าย -----")
    print("1. บวก (+)")
    print("2. ลบ (-)")
    print("3. คูณ (*)")
    print("4. หาร (/)")
    print("---------------------------------")

    while True:
        # รับการเลือกจากผู้ใช้
        choice = input("เลือกการดำเนินการ (1/2/3/4) หรือ 'q' เพื่อออก: ")

        if choice == 'q':
            print("ออกจากโปรแกรมเครื่องคิดเลข ขอบคุณที่ใช้บริการ! 👋")
            break

        if choice in ('1', '2', '3', '4'):
            try:
                # รับตัวเลขจากผู้ใช้
                num1 = float(input("ป้อนตัวเลขแรก: "))
                num2 = float(input("ป้อนตัวเลขที่สอง: "))
            except ValueError:
                print("อินพุตไม่ถูกต้อง กรุณาป้อนตัวเลขเท่านั้น ❌")
                continue

            if choice == '1':
                print(f"{num1} + {num2} = {add(num1, num2)}")

            elif choice == '2':
                print(f"{num1} - {num2} = {subtract(num1, num2)}")

            elif choice == '3':
                print(f"{num1} * {num2} = {multiply(num1, num2)}")

            elif choice == '4':
                result = divide(num1, num2)
                print(f"{num1} / {num2} = {result}")

        else:
            print("ตัวเลือกไม่ถูกต้อง กรุณาเลือก 1, 2, 3, 4 หรือ 'q' เท่านั้น 🧐")

# เริ่มต้นการทำงานของโปรแกรม
if __name__ == "__main__":
    calculator()ๅ