with open("shop_logs.txt", "r") as file:
    lines = file.readlines()

unique_users = set()
total_purchases = 0
total_sum = 0
user_spending = {}

for line in lines:
    parts = line.strip().split(";")

    date = parts[0]
    user_id = parts[1]
    action = parts[2]


    unique_users.add(user_id)

    if action == "BUY":
        amount = int(parts[3])

        total_purchases += 1
        total_sum += amount


        if user_id in user_spending:
            user_spending[user_id] += amount
        else:
            user_spending[user_id] = amount


top_user = max(user_spending, key=user_spending.get)


average_check = total_sum / total_purchases if total_purchases > 0 else 0


with open("report.txt", "w") as report:
    report.write(f"Уникальных пользователей: {len(unique_users)}\n")
    report.write(f"Всего покупок: {total_purchases}\n")
    report.write(f"Общая сумма: {total_sum}\n")
    report.write(f"Самый активный покупатель: {top_user}\n")
    report.write(f"Средний чек: {average_check:.2f}\n")

print("Отчет создан: report.txt")
import csv

employees = []
departments = {}

total_salary = 0
count = 0


with open("employees.csv", "r", newline="") as file:
    reader = csv.DictReader(file)

    for row in reader:
        name = row["name"]
        department = row["department"]
        salary = int(row["salary"])


        employees.append({
            "name": name,
            "department": department,
            "salary": salary
        })

        total_salary += salary
        count += 1


        if department not in departments:
            departments[department] = []
        departments[department].append(salary)


average_salary = total_salary / count


department_avg = {}
for dept, salaries in departments.items():
    department_avg[dept] = sum(salaries) / len(salaries)


top_department = max(department_avg, key=department_avg.get)


top_employee = max(employees, key=lambda x: x["salary"])


high_salary_employees = []
for emp in employees:
    if emp["salary"] > average_salary:
        high_salary_employees.append(emp)


with open("high_salary.csv", "w", newline="") as file:
    fieldnames = ["name", "department", "salary"]
    writer = csv.DictWriter(file, fieldnames=fieldnames)

    writer.writeheader()
    for emp in high_salary_employees:
        writer.writerow(emp)


print(f"Средняя зарплата: {average_salary:.2f}")
print("Средняя зарплата по отделам:")
for dept, avg in department_avg.items():
    print(f"{dept}: {avg:.2f}")

print(f"Отдел с самой высокой средней зарплатой: {top_department}")
print(f"Самый высокооплачиваемый сотрудник: {top_employee['name']} ({top_employee['salary']})")
print("Сотрудники с зарплатой выше средней:")
for emp in high_salary_employees:
    print(emp["name"])
import json


with open("orders.json", "r") as file:
    orders = json.load(file)

total_revenue = 0
user_orders = {}
total_items = 0
item_count = {}

max_order_value = 0
top_user = ""

for order in orders:
    user = order["user"]
    total = order["total"]
    items = order["items"]


    total_revenue += total


    if user not in user_orders:
        user_orders[user] = 0
    user_orders[user] += 1


    total_items += len(items)


    for item in items:
        if item not in item_count:
            item_count[item] = 0
        item_count[item] += 1


    if total > max_order_value:
        max_order_value = total
        top_user = user


most_popular_item = max(item_count, key=item_count.get)


summary = {
    "total_revenue": total_revenue,
    "top_user": top_user,
    "most_popular_item": most_popular_item,
    "total_orders": len(orders)
}

with open("summary.json", "w") as file:
    json.dump(summary, file, indent=4)

# Вывод
print("Общая сумма заказов:", total_revenue)
print("Количество заказов по пользователям:", user_orders)
print("Всего продано товаров:", total_items)
print("Пользователь с самым дорогим заказом:", top_user)
print("Самый популярный товар:", most_popular_item)
import csv
import json

suspicious_transactions = []
suspicious_users = set()
user_operations = {}
total_suspicious_amount = 0


with open("transactions.csv", "r", newline="") as file:
    reader = csv.DictReader(file)

    for row in reader:
        user = row["user_id"]
        amount = int(row["amount"])


        if user not in user_operations:
            user_operations[user] = 0
        user_operations[user] += 1


        if amount > 500000:
            suspicious_transactions.append((user, amount))
            suspicious_users.add(user)
            total_suspicious_amount += amount

for user, count in user_operations.items():
    if count > 3:
        suspicious_users.add(user)
with open("fraud_report.txt", "w") as file:
    file.write(f"Подозрительных транзакций: {len(suspicious_transactions)}\n")
    file.write(f"Подозрительных пользователей: {len(suspicious_users)}\n")
    file.write(f"Список пользователей: {', '.join(suspicious_users)}\n")
    file.write(f"Общая сумма подозрительных операций: {total_suspicious_amount}\n")
with open("fraud_users.json", "w") as file:
    json.dump(list(suspicious_users), file, indent=4)

print("Отчет fraud_report.txt и fraud_users.json созданы.")