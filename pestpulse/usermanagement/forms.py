# accounts/forms.py
from django import forms
from .models import Register, FarmerProfile, ExpertProfile, ShopkeeperProfile

# ----------------- Farmer Registration -----------------
class FarmerRegistrationForm(forms.ModelForm):
    farm_name = forms.CharField(label="Farm Name")
    farm_location = forms.CharField(label="Farm Location")
    crop_type = forms.CharField(label="Crop Type")

    class Meta:
        model = Register
        fields = ['username', 'email', 'password', 'phone']

    def save(self, commit=True):
        user = super().save(commit=False)
        user.user_type = 'farmer'
        user.set_password(self.cleaned_data['password'])
        if commit:
            user.save()
            FarmerProfile.objects.create(
                user=user,
                farm_name=self.cleaned_data['farm_name'],
                farm_location=self.cleaned_data['farm_location'],
                crop_type=self.cleaned_data['crop_type']
            )
        return user

# ----------------- Expert Registration -----------------
class ExpertRegistrationForm(forms.ModelForm):

    expertise_area = forms.CharField(label="Expertise Area")
    years_of_experience = forms.IntegerField(label="Years of Experience")
    qualification = forms.CharField(label="Qualification")
    current_job = forms.CharField(label="Current Job")


    class Meta:
        model = Register
        fields = ['username', 'email', 'password', 'phone']

    def save(self, commit=True):
        user = super().save(commit=False)
        user.user_type = 'expert'
        user.set_password(self.cleaned_data['password'])
        if commit:
            user.save()
            ExpertProfile.objects.create(
                user=user,
                expertise_area=self.cleaned_data['expertise_area'],
                years_of_experience=self.cleaned_data['years_of_experience']
            )
        return user

# ----------------- Shopkeeper Registration -----------------
class ShopkeeperRegistrationForm(forms.ModelForm):
    shop_name = forms.CharField(label="Shop Name")
    shop_location = forms.CharField(label="Shop Location")

    class Meta:
        model = Register
        fields = ['username', 'email', 'password', 'phone']

    def save(self, commit=True):
        user = super().save(commit=False)
        user.user_type = 'shopkeeper'
        user.set_password(self.cleaned_data['password'])
        if commit:
            user.save()
            ShopkeeperProfile.objects.create(
                user=user,
                shop_name=self.cleaned_data['shop_name'],
                shop_location=self.cleaned_data['shop_location']
            )
        return user



from django import forms
from .models import Pest

class PestForm(forms.ModelForm):
    class Meta:
        model = Pest
        fields = ['name', 'description', 'pest_type', 'symptoms', 'affected_crops', 'mode_of_attack']
        widgets = {
            'description': forms.Textarea(attrs={'rows':3}),
            'symptoms': forms.Textarea(attrs={'rows':2}),
            'affected_crops': forms.Textarea(attrs={'rows':2}),
            'mode_of_attack': forms.Textarea(attrs={'rows':2}),
        }
from django import forms
from .models import Weed

class WeedForm(forms.ModelForm):
    class Meta:
        model = Weed
        fields = ['name', 'description', 'pest_type', 'symptoms', 'affected_crops', 'growth_period', 'control_method']
        widgets = {
            'description': forms.Textarea(attrs={'rows':3}),
            'symptoms': forms.Textarea(attrs={'rows':2}),
            'affected_crops': forms.Textarea(attrs={'rows':2}),
            'control_method': forms.Textarea(attrs={'rows':2}),
        }

from django import forms
from .models import  ExpertProfile, FarmerProfile, ShopkeeperProfile



class ExpertProfileForm(forms.ModelForm):
    class Meta:
        model = ExpertProfile
        fields = ['expertise_area', 'qualification', 'years_of_experience', 'contact', 'bio', 'profile_picture']

class FarmerProfileForm(forms.ModelForm):
    class Meta:
        model = FarmerProfile
        fields = ['farm_name', 'farm_location', 'crop_type', 'experience', 'contact', 'bio', 'profile_picture' ]

class ShopkeeperProfileForm(forms.ModelForm):
    class Meta:
        model = ShopkeeperProfile
        fields = ['shop_name', 'shop_location', 'contact', 'bio', 'profile_picture']

from django import forms
from .models import Product

class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = ['name', 'description', 'price', 'available', 'quantity', 'quantity_type', 'image']
        widgets = {
            'description': forms.Textarea(attrs={'rows': 3}),
        }

from django import forms
from .models import Enquiry

class EnquiryForm(forms.ModelForm):
    class Meta:
        model = Enquiry
        fields = ['message']

class EnquiryReplyForm(forms.ModelForm):
    class Meta:
        model = Enquiry
        fields = ['message']

