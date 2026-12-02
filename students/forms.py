from django import forms

from .models import Student, Teacher


class PersonForm(forms.ModelForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["first_name"].required = True
        self.fields["last_name"].required = True

    class Meta:
        fields = ["first_name", "middle_name", "last_name", "email", "address"]
        widgets = {
            "first_name": forms.TextInput(attrs={"autocomplete": "given-name", "minlength": 2}),
            "middle_name": forms.TextInput(attrs={"autocomplete": "additional-name"}),
            "last_name": forms.TextInput(attrs={"autocomplete": "family-name", "minlength": 3}),
            "email": forms.EmailInput(attrs={"autocomplete": "email"}),
            "address": forms.TextInput(attrs={"autocomplete": "street-address"}),
        }


class StudentForm(PersonForm):
    course = forms.CharField(
        required=True,
        label="Course",
        widget=forms.TextInput(attrs={
            "list": "course-options",
            "autocomplete": "off",
            "placeholder": "Select or type a course",
        }),
    )
    year_level = forms.CharField(
        label="Year level",
        required=True,
        widget=forms.TextInput(attrs={
            "list": "year-level-options",
            "autocomplete": "off",
            "placeholder": "Select or type year level",
        }),
    )

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        if self.instance and self.instance.pk and self.instance.year_level:
            self.initial["year_level"] = self.instance.get_year_level_display()

    def clean_year_level(self):
        value = self.cleaned_data["year_level"].strip()
        choices = {str(label).casefold(): int(year) for year, label in Student.YEAR_LEVEL_CHOICES}
        choices.update({str(year): int(year) for year, _label in Student.YEAR_LEVEL_CHOICES})
        try:
            return choices[value.casefold()]
        except KeyError as exc:
            raise forms.ValidationError("Enter or select a valid year level (1st to 4th Year).") from exc

    class Meta(PersonForm.Meta):
        model = Student
        fields = PersonForm.Meta.fields + ["age", "course", "year_level"]


class TeacherForm(PersonForm):
    subject = forms.CharField(
        required=True,
        label="Subject",
        widget=forms.TextInput(attrs={
            "list": "subject-options",
            "autocomplete": "off",
            "placeholder": "Select or type a subject",
        }),
    )

    class Meta(PersonForm.Meta):
        model = Teacher
        fields = PersonForm.Meta.fields + ["age", "subject"]
