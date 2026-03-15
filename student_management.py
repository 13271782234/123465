import os
import json

STUDENTS_FILE = "scores.txt"
SUBJECTS = ["数学", "英语", "物理"]
students = {}


def load_data():
    if os.path.exists(STUDENTS_FILE):
        try:
            with open(STUDENTS_FILE, "r", encoding="utf-8") as f:
                content = f.read().strip()
                if content:
                    global students
                    students = json.loads(content)
                    print(f"已加载 {len(students)} 条学生记录")
        except Exception as e:
            print(f"加载数据失败: {e}")


def save_data():
    try:
        with open(STUDENTS_FILE, "w", encoding="utf-8") as f:
            json.dump(students, f, ensure_ascii=False, indent=2)
        print("数据已保存")
    except Exception as e:
        print(f"保存数据失败: {e}")


def get_valid_score(subject):
    while True:
        try:
            score = float(input(f"请输入{subject}成绩: "))
            if 0 <= score <= 100:
                return score
            else:
                print("成绩必须在0-100之间，请重新输入")
        except ValueError:
            print("请输入有效的数字成绩")


def calculate_average(scores):
    return sum(scores.values()) / len(scores)


def add_student():
    student_id = input("请输入学号: ").strip()
    if not student_id:
        print("学号不能为空")
        return
    if student_id in students:
        print("该学号已存在")
        return
    
    name = input("请输入姓名: ").strip()
    if not name:
        print("姓名不能为空")
        return
    
    scores = {}
    for subject in SUBJECTS:
        scores[subject] = get_valid_score(subject)
    
    students[student_id] = {
        "姓名": name,
        "成绩": scores,
        "平均分": calculate_average(scores)
    }
    print("添加成功")
    save_data()


def query_student():
    print("1. 按学号查询")
    print("2. 显示所有学生")
    choice = input("请选择: ")
    
    if choice == "1":
        student_id = input("请输入学号: ").strip()
        if student_id in students:
            display_student(student_id, students[student_id])
        else:
            print("未找到该学生")
    elif choice == "2":
        if not students:
            print("没有学生记录")
        else:
            for sid, info in students.items():
                display_student(sid, info)
    else:
        print("无效选择")


def display_student(sid, info):
    print(f"\n学号: {sid}")
    print(f"姓名: {info['姓名']}")
    for subject, score in info["成绩"].items():
        print(f"{subject}: {score}")
    print(f"平均分: {info['平均分']:.2f}")


def modify_student():
    student_id = input("请输入要修改的学号: ").strip()
    if student_id not in students:
        print("未找到该学生")
        return
    
    print("1. 修改姓名")
    print("2. 修改成绩")
    choice = input("请选择: ")
    
    if choice == "1":
        new_name = input("请输入新姓名: ").strip()
        if new_name:
            students[student_id]["姓名"] = new_name
            print("姓名修改成功")
            save_data()
        else:
            print("姓名不能为空")
    elif choice == "2":
        for subject in SUBJECTS:
            change = input(f"是否修改{subject}成绩? (y/n): ").lower()
            if change == "y":
                students[student_id]["成绩"][subject] = get_valid_score(subject)
        students[student_id]["平均分"] = calculate_average(students[student_id]["成绩"])
        print("成绩修改成功")
        save_data()
    else:
        print("无效选择")


def delete_student():
    student_id = input("请输入要删除的学号: ").strip()
    if student_id in students:
        del students[student_id]
        print("删除成功")
        save_data()
    else:
        print("未找到该学生")


def statistics():
    if not students:
        print("没有学生记录")
        return
    
    all_scores = {subject: [] for subject in SUBJECTS}
    all_averages = []
    
    for info in students.values():
        all_averages.append(info["平均分"])
        for subject, score in info["成绩"].items():
            all_scores[subject].append(score)
    
    print("\n===== 统计信息 =====")
    for subject in SUBJECTS:
        scores = all_scores[subject]
        print(f"\n{subject}:")
        print(f"  最高分: {max(scores)}")
        print(f"  最低分: {min(scores)}")
        print(f"  平均分: {sum(scores)/len(scores):.2f}")
    
    print(f"\n整体平均分: {sum(all_averages)/len(all_averages):.2f}")
    print(f"最高平均分: {max(all_averages):.2f}")
    print(f"最低平均分: {min(all_averages):.2f}")


def sort_students():
    if not students:
        print("没有学生记录")
        return
    
    print("1. 按平均分排序")
    for i, subject in enumerate(SUBJECTS, 2):
        print(f"{i}. 按{subject}排序")
    
    choice = input("请选择: ")
    reverse = input("是否降序? (y/n): ").lower() == "y"
    
    sorted_list = []
    if choice == "1":
        sorted_list = sorted(students.items(), key=lambda x: x[1]["平均分"], reverse=reverse)
    elif choice in ["2", "3", "4"]:
        subject_idx = int(choice) - 2
        if subject_idx < len(SUBJECTS):
            subject = SUBJECTS[subject_idx]
            sorted_list = sorted(students.items(), key=lambda x: x[1]["成绩"][subject], reverse=reverse)
    else:
        print("无效选择")
        return
    
    print("\n排序结果:")
    for sid, info in sorted_list:
        display_student(sid, info)


def main_menu():
    load_data()
    
    while True:
        print("\n" + "="*30)
        print("    学生成绩管理系统")
        print("="*30)
        print("1. 添加学生成绩")
        print("2. 查询学生成绩")
        print("3. 修改学生成绩")
        print("4. 删除学生成绩")
        print("5. 统计分析")
        print("6. 成绩排序")
        print("0. 退出系统")
        print("="*30)
        
        choice = input("请选择操作: ").strip()
        
        if choice == "1":
            add_student()
        elif choice == "2":
            query_student()
        elif choice == "3":
            modify_student()
        elif choice == "4":
            delete_student()
        elif choice == "5":
            statistics()
        elif choice == "6":
            sort_students()
        elif choice == "0":
            save_data()
            print("感谢使用，再见!")
            break
        else:
            print("无效选择，请重新输入")


if __name__ == "__main__":
    main_menu()
