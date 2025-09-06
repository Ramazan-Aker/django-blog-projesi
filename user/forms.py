from django import forms
class loginForm(forms.Form):
     username = forms.CharField(max_length=150,label="Kullanıcı Adı", required=True)
     password= forms.CharField(max_length=50,label="Şifre",widget=forms.PasswordInput, required=True)
     def clean(self):
          cleaned_data = super().clean()
          username = cleaned_data.get("username")
          password = cleaned_data.get("password")
          values={
               "username":username,
               "password":password
          }
          return values
class registerForm(forms.Form):
     username = forms.CharField(max_length=150,label="Kullanıcı Adı", required=True)
     email = forms.EmailField(max_length=50,label="E-Posta Adresi",required=True)
     password= forms.CharField(max_length=50,label="Şifre",widget=forms.PasswordInput, required=True)
     confirm_password= forms.CharField(max_length=50,label="Şifre Tekrar",widget=forms.PasswordInput, required=True)
     def clean(self):
          cleaned_data = super().clean()
          email = cleaned_data.get("email")
          username = cleaned_data.get("username")
          password = cleaned_data.get("password")
          confirm_password = cleaned_data.get("confirm_password")

          if password != confirm_password:
               raise forms.ValidationError(
                    "Şifre ve Şifre Tekrar alanları eşleşmiyor."
               )
          values={
               "username":username,
               "password":password,
               "email":email
          }
          return values
        

     

