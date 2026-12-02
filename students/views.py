from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render

from .forms import StudentForm, TeacherForm
from .models import Student, Teacher


@login_required
def home(request):
    return redirect("student_list")


@login_required
def about(request):
    return redirect("student_list")


def _list(request, model, kind):
    records = model.objects.all()
    query = request.GET.get("q", "").strip()
    selected_course = request.GET.get("course", "").strip() if kind == "student" else ""
    selected_year_level = request.GET.get("year_level", "").strip() if kind == "student" else ""
    selected_subject = request.GET.get("subject", "").strip() if kind == "teacher" else ""
    if query:
        searchable = Q(first_name__icontains=query) | Q(middle_name__icontains=query) | Q(last_name__icontains=query) | Q(email__icontains=query) | Q(record_code__icontains=query)
        searchable |= Q(course__icontains=query) if kind == "student" else Q(subject__icontains=query)
        records = records.filter(searchable)
    if kind == "student":
        if selected_course:
            records = records.filter(course=selected_course)
        if selected_year_level.isdigit():
            records = records.filter(year_level=int(selected_year_level))
        courses = Student.objects.order_by("course").values_list("course", flat=True).distinct()
        year_levels = Student.YEAR_LEVEL_CHOICES
    else:
        courses = ()
        year_levels = ()
        if selected_subject:
            records = records.filter(subject=selected_subject)
        subjects = Teacher.objects.order_by("subject").values_list("subject", flat=True).distinct()
    page = Paginator(records, 10).get_page(request.GET.get("page"))
    return render(request, "students/record_list.html", {
        "page_obj": page, "records": page.object_list, "query": query,
        "courses": courses, "course_filter": selected_course,
        "year_levels": year_levels, "year_level_filter": selected_year_level,
        "subjects": subjects if kind == "teacher" else (), "subject_filter": selected_subject, "kind": kind,
        "student_count": Student.objects.count(), "teacher_count": Teacher.objects.count(),
        "course_count": Student.objects.values("course").distinct().count(),
    })


@login_required
def student_list(request):
    return _list(request, Student, "student")


@login_required
def teacher_list(request):
    return _list(request, Teacher, "teacher")


def _detail(request, model, kind, record_id):
    record = get_object_or_404(model, pk=record_id)
    return render(request, "students/record_detail.html", {
        "record": record, "kind": kind,
        "student_count": Student.objects.count(), "teacher_count": Teacher.objects.count(),
        "course_count": Student.objects.values("course").distinct().count(),
    })


@login_required
def student_detail(request, record_id):
    return _detail(request, Student, "student", record_id)


@login_required
def teacher_detail(request, record_id):
    return _detail(request, Teacher, "teacher", record_id)


def _form_view(request, model, form_class, kind, action, record_id=None):
    record = get_object_or_404(model, pk=record_id) if record_id is not None else None
    form = form_class(request.POST or None, instance=record)
    if request.method == "POST" and form.is_valid():
        saved = form.save()
        verb = {"create": "added", "update": "updated"}[action]
        messages.success(request, f"{saved.name} was {verb} successfully.")
        return redirect(f"{kind}_list")
    title = f"{'Add' if action == 'create' else 'Edit'} {kind}"
    return render(request, "students/record_form.html", {
        "form": form, "record": record, "kind": kind, "title": title,
        "button_label": f"{'Add' if action == 'create' else 'Save changes'} {kind}",
        "student_count": Student.objects.count(), "teacher_count": Teacher.objects.count(),
        "course_count": Student.objects.values("course").distinct().count(),
        "courses": Student.objects.order_by("course").values_list("course", flat=True).distinct(),
        "subjects": Teacher.objects.order_by("subject").values_list("subject", flat=True).distinct(),
    })


@login_required
def student_create(request):
    return _form_view(request, Student, StudentForm, "student", "create")


@login_required
def student_update(request, record_id):
    return _form_view(request, Student, StudentForm, "student", "update", record_id)


@login_required
def teacher_create(request):
    return _form_view(request, Teacher, TeacherForm, "teacher", "create")


@login_required
def teacher_update(request, record_id):
    return _form_view(request, Teacher, TeacherForm, "teacher", "update", record_id)


def _delete(request, model, kind, record_id):
    record = get_object_or_404(model, pk=record_id)
    if request.method == "POST":
        name = record.name
        record.delete()
        messages.success(request, f"{name} was deleted.")
        return redirect(f"{kind}_list")
    return render(request, "students/record_confirm_delete.html", {"record": record, "kind": kind})


@login_required
def student_delete(request, record_id):
    return _delete(request, Student, "student", record_id)


@login_required
def teacher_delete(request, record_id):
    return _delete(request, Teacher, "teacher", record_id)
