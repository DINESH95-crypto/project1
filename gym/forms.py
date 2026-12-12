from django import forms
from .models import Enquiry

class EnquiryForm(forms.ModelForm):
    class Meta:
        model = Enquiry
        fields = ["name", "phone", "plan"]
from django.contrib.auth.forms import UserCreationForm
from .models import Enquiry, Member

class SignupForm(UserCreationForm):
    plan = forms.ChoiceField(choices=Enquiry.PLANS)

    def save(self):
        user = super().save()
        Member.objects.create(user=user, plan=self.cleaned_data["plan"])
        return user