from django import forms
from django.contrib.auth.hashers import make_password
from .models import User, Post

class UserRegistrationForm(forms.ModelForm):
    """
    ModelForm for registering a new custom User.
    Validates field constraints, uniqueness of email/username,
    and password confirmation matching. Hashes the password securely.
    """
    password1 = forms.CharField(
        widget=forms.PasswordInput(attrs={
            'placeholder': 'Min. 8 characters',
            'id': 'id_password',
            'autocomplete': 'new-password',
            'class': 'form-control',
        }),
        min_length=8,
        label='Password',
    )
    password2 = forms.CharField(
        widget=forms.PasswordInput(attrs={
            'placeholder': 'Repeat your password',
            'id': 'id_confirm_password',
            'autocomplete': 'new-password',
            'class': 'form-control',
        }),
        label='Confirm Password',
    )

    ROLE_CHOICES = [
        ('customer', 'CUSTOMER'),
        ('admin', 'ADMIN'),
    ]
    role = forms.ChoiceField(
        choices=ROLE_CHOICES,
        widget=forms.RadioSelect(attrs={
            'class': 'role-radio-input'
        }),
        initial='customer',
        label='I am a',
    )

    class Meta:
        model = User
        fields = ['username', 'first_name', 'last_name', 'email']
        widgets = {
            'username': forms.TextInput(attrs={
                'placeholder': 'Choose a username',
                'autocomplete': 'username',
                'class': 'form-control',
            }),
            'first_name': forms.TextInput(attrs={
                'placeholder': 'First name',
                'autocomplete': 'given-name',
                'class': 'form-control',
            }),
            'last_name': forms.TextInput(attrs={
                'placeholder': 'Last name',
                'autocomplete': 'family-name',
                'class': 'form-control',
            }),
            'email': forms.EmailInput(attrs={
                'placeholder': 'you@example.com',
                'autocomplete': 'email',
                'class': 'form-control',
            }),
        }

    def clean_email(self):
        email = self.cleaned_data.get('email')
        if User.objects.filter(email=email).exists():
            raise forms.ValidationError('An account with this email already exists.')
        return email

    def clean_username(self):
        username = self.cleaned_data.get('username')
        if User.objects.filter(username=username).exists():
            raise forms.ValidationError('This username is already taken.')
        return username

    def clean(self):
        cleaned_data = super().clean()
        password1 = cleaned_data.get('password1')
        password2 = cleaned_data.get('password2')

        if password1 and password2 and password1 != password2:
            self.add_error('password2', 'Passwords do not match.')

        return cleaned_data

    def save(self, commit=True):
        user = super().save(commit=False)
        # Hashing password prior to database persistence
        user.password = make_password(self.cleaned_data['password1'])
        
        role = self.cleaned_data.get('role')
        if role == 'admin':
            user.is_staff = True
            user.is_superuser = True
        else:
            user.is_staff = False
            user.is_superuser = False
            
        if commit:
            user.save()
        return user


class PostForm(forms.ModelForm):
    """
    Form for creating a new post. The 'user' field is excluded from user interaction
    and is handled securely server-side.
    """
    class Meta:
        model = Post
        fields = ['text']
        widgets = {
            'text': forms.Textarea(attrs={
                'placeholder': "What's on your mind?",
                'rows': 4,
                'class': 'tradexa-textarea',
                'maxlength': 500,
            }),
        }
        labels = {
            'text': 'Post Content',
        }

    def clean_text(self):
        text = self.cleaned_data.get('text', '').strip()
        if len(text) < 10:
            raise forms.ValidationError('Post must be at least 10 characters long.')
        if len(text) > 500:
            raise forms.ValidationError('Post cannot exceed 500 characters.')
        return text
