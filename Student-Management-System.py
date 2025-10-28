import mysql.connector

# ---------- Database Connection ----------
def connect_db():
    return mysql.connector.connect(
        host="localhost",
        user="root",       # 🔹 replace with your MySQL username
        password="priyanka@2205" \
        "",   # 🔹 replace with your MySQL password
        database="student_db"
    )

# ---------- Add Student ----------
def add_student():
    name = input("Enter student name: ").strip()
    age = input("Enter student age: ").strip()
    course = input("Enter course name: ").strip()

    if not (name and age.isdigit() and course):
        print("❌ Invalid input! Try again.\n")
        return

    db = connect_db()
    cur = db.cursor()
    cur.execute("INSERT INTO students (name, age, course) VALUES (%s, %s, %s)", (name, int(age), course))
    db.commit()
    db.close()
    print("✅ Student added successfully!\n")

# ---------- View All Students ----------
def view_students():
    db = connect_db()
    cur = db.cursor()
    cur.execute("SELECT * FROM students")
    rows = cur.fetchall()

    if not rows:
        print("⚠️ No student records found.\n")
    else:
        print("\n--- Student Records ---")
        for r in rows:
            print(f"ID: {r[0]} | Name: {r[1]} | Age: {r[2]} | Course: {r[3]}")
        print()

    db.close()

# ---------- Update Student ----------
def update_student():
    view_students()
    student_id = input("Enter Student ID to update: ").strip()
    if not student_id.isdigit():
        print("❌ Invalid ID!\n")
        return

    name = input("Enter new name: ").strip()
    age = input("Enter new age: ").strip()
    course = input("Enter new course: ").strip()

    if not (name and age.isdigit() and course):
        print("❌ Invalid input!\n")
        return

    db = connect_db()
    cur = db.cursor()
    cur.execute(
        "UPDATE students SET name=%s, age=%s, course=%s WHERE id=%s",
        (name, int(age), course, int(student_id))
    )
    db.commit()
    db.close()
    print("✅ Student updated successfully!\n")

# ---------- Delete Student ----------
def delete_student():
    view_students()
    student_id = input("Enter Student ID to delete: ").strip()

    if not student_id.isdigit():
        print("❌ Invalid ID!\n")
        return

    db = connect_db()
    cur = db.cursor()
    cur.execute("DELETE FROM students WHERE id=%s", (int(student_id),))
    db.commit()
    db.close()
    print("🗑️ Student deleted successfully!\n")

# ---------- Main Menu ----------
def main():
    while True:
        print("===== Student Management System =====")
        print("1. Add Student")
        print("2. View Students")
        print("3. Update Student")
        print("4. Delete Student")
        print("5. Exit")

        choice = input("Enter your choice (1-5): ").strip()

        if choice == '1':
            add_student()
        elif choice == '2':
            view_students()
        elif choice == '3':
            update_student()
        elif choice == '4':
            delete_student()
        elif choice == '5':
            print("👋 Exiting the system. Goodbye!")
            break
        else:
            print("❌ Invalid choice! Please try again.\n")

# ---------- Run Program ----------
if __name__ == "__main__":
    main()
