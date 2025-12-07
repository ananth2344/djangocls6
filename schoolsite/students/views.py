from django.shortcuts import render

# Sample student data
students_data = {
    "Arun": "Arun scored 85% in final exams.",
    "Meera": "Meera scored 92% in final exams.",
    "Vishnu": "Vishnu scored 78% in final exams.",
    "Lakshmi": "Lakshmi scored 88% in final exams.",
}

def home(request):
    # send list of student names
    return render(request, "home.html", {"students": students_data.keys()})


def view_result(request, student_name):
    # get student's result
    result = students_data.get(student_name, "No result found.")
    return render(request, "result.html", {
        "name": student_name,
        "result": result
    })
