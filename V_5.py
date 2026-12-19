import json
import os

STATUS_RU = {"Scheduled": "Запланирован", "Completed": "Завершён", "Canceled": "Отменён"}
DEPARTMENT_RU = {"Neurology": "Неврология", "Surgery": "Хирургия", "Therapy": "Терапия",
                 "Cardiology": "Кардиология", "Pediatrics": "Педиатрия"}


SAMPLE_DATA = [
    {"appointment_id": "APP-1000", "patient_name": "Shelby", "doctor_name": "Dr. Brown", "department": "Neurology", "status": "Scheduled", "appointment_date": "17.12.2026", "start_time": "16:00", "end_time": "17:00", "cost": 176},
    {"appointment_id": "APP-1001", "patient_name": "Marty", "doctor_name": "Dr. Miller", "department": "Neurology", "status": "Scheduled", "appointment_date": "11.12.2026", "start_time": "11:30", "end_time": "13:00", "cost": 119},
    {"appointment_id": "APP-1002", "patient_name": "Donn", "doctor_name": "Dr. Miller", "department": "Surgery", "status": "Completed", "appointment_date": "25.10.2026", "start_time": "09:30", "end_time": "10:30", "cost": 50},
    {"appointment_id": "APP-1003", "patient_name": "Marty", "doctor_name": "Dr. Garcia", "department": "Therapy", "status": "Canceled", "appointment_date": "03.11.2026", "start_time": "14:00", "end_time": "15:30", "cost": 245},
    {"appointment_id": "APP-1004", "patient_name": "Yanira", "doctor_name": "Dr. Johnson", "department": "Cardiology", "status": "Canceled", "appointment_date": "20.12.2026", "start_time": "12:30", "end_time": "13:00", "cost": 142},
    {"appointment_id": "APP-1005", "patient_name": "Shannon", "doctor_name": "Dr. Jones", "department": "Therapy", "status": "Canceled", "appointment_date": "19.10.2026", "start_time": "15:30", "end_time": "16:00", "cost": 228},
    {"appointment_id": "APP-1006", "patient_name": "Fidel", "doctor_name": "Dr. Smith", "department": "Therapy", "status": "Scheduled", "appointment_date": "05.11.2026", "start_time": "15:30", "end_time": "17:00", "cost": 183},
    {"appointment_id": "APP-1007", "patient_name": "Fidel", "doctor_name": "Dr. Davis", "department": "Pediatrics", "status": "Scheduled", "appointment_date": "22.10.2026", "start_time": "11:00", "end_time": "12:00", "cost": 158},
    {"appointment_id": "APP-1008", "patient_name": "Antony", "doctor_name": "Dr. Johnson", "department": "Neurology", "status": "Completed", "appointment_date": "29.10.2026", "start_time": "16:00", "end_time": "17:00", "cost": 101},
    {"appointment_id": "APP-1009", "patient_name": "Shannon", "doctor_name": "Dr. Davis", "department": "Surgery", "status": "Completed", "appointment_date": "04.10.2026", "start_time": "12:00", "end_time": "12:30", "cost": 79},
    {"appointment_id": "APP-1010", "patient_name": "Shannon", "doctor_name": "Dr. Brown", "department": "Surgery", "status": "Canceled", "appointment_date": "29.10.2026", "start_time": "17:00", "end_time": "18:00", "cost": 79},
    {"appointment_id": "APP-1011", "patient_name": "Jere", "doctor_name": "Dr. Johnson", "department": "Surgery", "status": "Completed", "appointment_date": "10.12.2026", "start_time": "12:00", "end_time": "12:30", "cost": 255},
    {"appointment_id": "APP-1012", "patient_name": "Fidel", "doctor_name": "Dr. Williams", "department": "Therapy", "status": "Scheduled", "appointment_date": "26.10.2026", "start_time": "14:00", "end_time": "15:30", "cost": 124},
    {"appointment_id": "APP-1013", "patient_name": "Yanira", "doctor_name": "Dr. Johnson", "department": "Neurology", "status": "Completed", "appointment_date": "23.10.2026", "start_time": "09:30", "end_time": "10:30", "cost": 191},
    {"appointment_id": "APP-1014", "patient_name": "Agustin", "doctor_name": "Dr. Johnson", "department": "Surgery", "status": "Canceled", "appointment_date": "22.10.2026", "start_time": "13:00", "end_time": "14:30", "cost": 297},
    {"appointment_id": "APP-1015", "patient_name": "Dollie", "doctor_name": "Dr. Jones", "department": "Pediatrics", "status": "Canceled", "appointment_date": "14.11.2026", "start_time": "13:30", "end_time": "14:00", "cost": 122},
    {"appointment_id": "APP-1016", "patient_name": "Ronnie", "doctor_name": "Dr. Davis", "department": "Cardiology", "status": "Completed", "appointment_date": "03.12.2026", "start_time": "11:00", "end_time": "12:30", "cost": 119},
    {"appointment_id": "APP-1017", "patient_name": "Sherise", "doctor_name": "Dr. Garcia", "department": "Cardiology", "status": "Scheduled", "appointment_date": "14.10.2026", "start_time": "09:00", "end_time": "10:00", "cost": 174},
    {"appointment_id": "APP-1018", "patient_name": "Reuben", "doctor_name": "Dr. Davis", "department": "Neurology", "status": "Scheduled", "appointment_date": "23.10.2026", "start_time": "12:30", "end_time": "13:30", "cost": 76},
    {"appointment_id": "APP-1019", "patient_name": "Shannon", "doctor_name": "Dr. Brown", "department": "Pediatrics", "status": "Canceled", "appointment_date": "18.11.2026", "start_time": "12:30", "end_time": "13:00", "cost": 262},
    {"appointment_id": "APP-1020", "patient_name": "Ronnie", "doctor_name": "Dr. Johnson", "department": "Therapy", "status": "Canceled", "appointment_date": "21.10.2026", "start_time": "14:30", "end_time": "15:30", "cost": 238},
    {"appointment_id": "APP-1021", "patient_name": "Keneth", "doctor_name": "Dr. Smith", "department": "Pediatrics", "status": "Completed", "appointment_date": "22.10.2026", "start_time": "09:30", "end_time": "11:00", "cost": 197},
    {"appointment_id": "APP-1022", "patient_name": "Mauricio", "doctor_name": "Dr. Johnson", "department": "Pediatrics", "status": "Scheduled", "appointment_date": "23.11.2026", "start_time": "15:30", "end_time": "16:30", "cost": 249},
    {"appointment_id": "APP-1023", "patient_name": "Yanira", "doctor_name": "Dr. Johnson", "department": "Pediatrics", "status": "Canceled", "appointment_date": "26.11.2026", "start_time": "11:00", "end_time": "12:30", "cost": 288},
    {"appointment_id": "APP-1024", "patient_name": "Fidel", "doctor_name": "Dr. Davis", "department": "Pediatrics", "status": "Canceled", "appointment_date": "22.11.2026", "start_time": "15:00", "end_time": "15:30", "cost": 95},
    {"appointment_id": "APP-1025", "patient_name": "Kay", "doctor_name": "Dr. Garcia", "department": "Neurology", "status": "Canceled", "appointment_date": "05.11.2026", "start_time": "11:00", "end_time": "12:30", "cost": 107},
    {"appointment_id": "APP-1026", "patient_name": "Eura", "doctor_name": "Dr. Jones", "department": "Therapy", "status": "Canceled", "appointment_date": "17.12.2026", "start_time": "09:30", "end_time": "11:00", "cost": 177},
    {"appointment_id": "APP-1027", "patient_name": "Marty", "doctor_name": "Dr. Davis", "department": "Neurology", "status": "Canceled", "appointment_date": "25.11.2026", "start_time": "13:30", "end_time": "15:00", "cost": 159},
    {"appointment_id": "APP-1028", "patient_name": "Burt", "doctor_name": "Dr. Miller", "department": "Surgery", "status": "Completed", "appointment_date": "07.11.2026", "start_time": "14:00", "end_time": "15:30", "cost": 196},
    {"appointment_id": "APP-1029", "patient_name": "Kay", "doctor_name": "Dr. Smith", "department": "Pediatrics", "status": "Canceled", "appointment_date": "10.10.2026", "start_time": "09:30", "end_time": "10:00", "cost": 185},
]


class Appointment:
    """Приём у врача. appointment_id - приватный атрибут."""

    def __init__(self, appointment_id, patient_name, doctor_name, department,
                 status, appointment_date, start_time, end_time, cost):
        self.__appointment_id = appointment_id   # приватный атрибут
        self.patient_name = patient_name
        self.doctor_name = doctor_name
        self.department = department
        self.status = status
        self.appointment_date = appointment_date
        self.start_time = start_time
        self.end_time = end_time
        self.cost = cost

    @property
    def appointment_id(self):
        return self.__appointment_id


def ensure_data_file(filename):
    """Если файла с данными рядом нет, создаёт его из SAMPLE_DATA (чтобы программа запускалась сразу)."""
    if not os.path.exists(filename):
        with open(filename, "w", encoding="utf-8") as file:
            json.dump(SAMPLE_DATA, file, ensure_ascii=False, indent=4)
        print(f"Файл '{filename}' не найден, создан из встроенных данных")


def load_appointments(filename):
    """Читает JSON и возвращает список объектов Appointment."""
    try:
        with open(filename, "r", encoding="utf-8") as file:
            data = json.load(file)
    except FileNotFoundError:
        print(f"Ошибка: файл '{filename}' не найден")
        return None
    except json.JSONDecodeError:
        print("Ошибка: файл повреждён или не является корректным JSON")
        return None

    appointments = []
    for item in data:
        try:
            appointments.append(Appointment(
                item["appointment_id"], item["patient_name"], item["doctor_name"],
                item["department"], item["status"], item["appointment_date"],
                item["start_time"], item["end_time"], item["cost"]))
        except KeyError as e:
            print(f"Запись пропущена: нет ключа {e}")
    return appointments


def count_by_status(appointments):
    """1. Количество приёмов по каждому статусу."""
    counts = {}
    for a in appointments:
        counts[a.status] = counts.get(a.status, 0) + 1
    return counts


def completed_sum_by(appointments, attribute):
    """Сумма стоимости завершённых приёмов, сгруппированная по атрибуту."""
    sums = {}
    for a in appointments:
        if a.status == "Completed":
            key = getattr(a, attribute)
            sums[key] = sums.get(key, 0) + a.cost
    return sums


def top_by_completed_sum(appointments, attribute):
    """Ключ с наибольшей суммой завершённых приёмов и сама сумма."""
    sums = completed_sum_by(appointments, attribute)
    if not sums:
        return None
    name = max(sums, key=sums.get)
    return name, sums[name]


def cheapest_department(appointments):
    """4. Отделение с наименьшей средней стоимостью завершённого приёма."""
    totals = {}
    counts = {}
    for a in appointments:
        if a.status == "Completed":
            totals[a.department] = totals.get(a.department, 0) + a.cost
            counts[a.department] = counts.get(a.department, 0) + 1
    if not totals:
        return None
    averages = {dep: totals[dep] / counts[dep] for dep in totals}
    dep = min(averages, key=averages.get)
    return dep, round(averages[dep], 2)


def save_result(result, filename):
    with open(filename, "w", encoding="utf-8") as file:
        json.dump(result, file, ensure_ascii=False, indent=4)


def main():
    ensure_data_file("V_5_data.json")
    appointments = load_appointments("V_5_data.json")
    if appointments is None:
        return

    counts = count_by_status(appointments)
    doctor = top_by_completed_sum(appointments, "doctor_name")
    patient = top_by_completed_sum(appointments, "patient_name")
    department = cheapest_department(appointments)

    result = {
        "Количество приёмов по статусам": {STATUS_RU.get(s, s): n for s, n in counts.items()},
        "Врач с наибольшей суммой завершённых приёмов": {
            "Имя врача": doctor[0], "Сумма завершённых приёмов": doctor[1]} if doctor else None,
        "Пациент с наибольшей суммой на завершённые приёмы": {
            "Имя пациента": patient[0], "Общая сумма": patient[1]} if patient else None,
        "Отделение с наименьшей средней стоимостью завершённого приёма": {
            "Отделение": DEPARTMENT_RU.get(department[0], department[0]),
            "Средняя стоимость": department[1]} if department else None,
    }

    save_result(result, "result.json")
    print("Результат записан в result.json")
    print(json.dumps(result, ensure_ascii=False, indent=4))


if __name__ == "__main__":
    main()
