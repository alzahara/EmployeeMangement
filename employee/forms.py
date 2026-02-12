# from django import forms
# class EmployeeForm(forms.Form):
#     emp_id=forms.IntegerField()
#     emp_name=forms.CharField()
#     email=forms.CharField()
#     phone_number=forms.IntegerField()
#     designation=forms.CharField()
#     salary=forms.IntegerField()
#     image=forms.ImageField()

from django import forms
from employee.models import Employee


class EmployeeForm(forms.ModelForm):
    class Meta:
        model = Employee
        fields = "__all__"

