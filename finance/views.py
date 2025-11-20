from django.shortcuts import render, redirect
from datetime import datetime
from django.http import HttpResponse

import pytz
total_time_package = datetime.now(pytz.timezone("Africa/Lagos"))
from .models import *
from django.contrib import messages
from django.contrib.auth.hashers import make_password
from dateutil.parser import parse

from django.shortcuts import render
from django.utils import timezone
from datetime import timedelta

from .models import Income, Category, Budget 


from .models import Expense
from django.contrib.auth.models import User, auth
from .models import *
# from .forms import Expenseform

from django.db.models import Sum
from django.contrib.auth.decorators import login_required
from django.db.models import Sum
from decimal import Decimal


# Create your views here.
def homepage(request):
    return render(request, 'home.html')

def aboutpage(request):
    return render(request, 'about.html')

def contactpage(request):
    return render(request, 'contact.html')

 

def sign_uppage(request):
    if request.method == "POST":
        #Get all data & submit to database
        name = request.POST.get('name')
        get_email = request.POST.get('email')
        phone = request.POST.get('phone')
        dob = request.POST.get('dob')
        ph = request.POST.get('ph')
        gender = request.POST.get('gender')
        location = request.POST.get('location')
        get_username = request.POST.get('username')
        get_password = request.POST.get('password')

        # check for existing user name and email
        if User.objects.filter(username=get_username).exists() or User.objects.filter(email=get_email).exists():
            messages.info(request, "Email or Username already exists in our records!")
            return redirect('/sign_up')
        else:
            # Free to submit to database
            # 1. Lets submit to auth_user which is the default django table for sign up
            # password  is_superuser  username  first_name    email 

            auth_user_submit = User.objects.create_user(password=get_password, is_superuser=0, username=get_username, first_name=name, email=get_email)
            auth_user_submit.save()

            # 2. Lets submit to sign up which is the table we created and houses all other sign up info
            # name	email	phone	dob	ph	gender	Location	username	is_superuser
            if "fileToUpload" in request.FILES:
                get_passport = request.FILES['fileToUpload']
            else:
                get_passport = "abc.jpg"

            signup_submit = Signup.objects.create(name=name, email=get_email, phone=phone, dob=dob, ph=ph, gender=gender, location=location, username=get_username, is_superuser = 0, passport=get_passport, user=auth_user_submit)
            signup_submit.save()

            messages.info(request, f"{name}, you have been  registered as an admin.")
            return redirect('/login')
        
    else:
             return render(request, 'sign_up.html')


def admin_signuppage(request):
    if request.method == "POST":
        #Get all data & submit to database
        name = request.POST.get('name')
        get_email = request.POST.get('email')
        gender = request.POST.get('gender')
        location = request.POST.get('location')
        get_username = request.POST.get('username')
        get_password = request.POST.get('password')

        # check for existing user name and email
        if User.objects.filter(username=get_username).exists() or User.objects.filter(email=get_email).exists():
            messages.info(request, "Email or Username already exists in our records!")
            return redirect('/sign_up')
        else:
            # Free to submit to database
            # 1. Lets submit to auth_user which is the default django table for sign up
            # password  is_superuser  username  first_name    email 

            auth_user_submit = User.objects.create_user(password=get_password, is_superuser=1, username=get_username, first_name=name, email=get_email)
            auth_user_submit.save()

            # 2. Lets submit to sign up which is the table we created and houses all other sign up info
            # name	email	phone	dob	ph	gender	Location	username	is_superuser
            if "fileToUpload" in request.FILES:
                get_passport = request.FILES['fileToUpload']
            else:
                get_passport = "abc.jpg"

            signup_submit = Signup.objects.create(name=name, email=get_email, gender=gender, location=location, username=get_username, is_superuser = 1, passport=get_passport, user=auth_user_submit)
            signup_submit.save()

            messages.info(request, f"{name}, you have been  registered as an admin.")
            return redirect('/login')
        
    else:
       return render(request, 'admin_signup.html')
    
def admin_dashboardpage(request):
    return render(request, 'admin_dashboard.html')
    
# views.py
def user_dashboardpage(request):
    sum_payments = Expense.objects.all().aggregate(total_sum=Sum('amount'))
    total_payments = sum_payments['total_sum']

    sum_income = Income.objects.all().aggregate(total_sum=Sum('amount'))
    total_income = sum_income['total_sum']

    sum_outcome = outcome.objects.all().aggregate(total_sum=Sum('amount'))
    total_outcome = sum_outcome['total_sum']

    # Fetch top five recent expenses 
    recent_expenses = Expense.objects.all().order_by('-date')[:5]


    return render(request, 'user_dashboard.html', {'total_payments': total_payments, 'total_income': total_income, 'recent_expenses': recent_expenses}) 





def loginpage(request):
    if request.method == 'POST':
        get_username = request.POST.get("username")
        get_password = request.POST.get("password")
        user = auth.authenticate(username= get_username, password=get_password)
        
        if user is None:
            messages.info(request, "login failed, Please Retry or Click forgot password")
            return redirect('/login')
        else:
            auth.login(request, user)
            get_username = request.user
            get_superuser = get_username.is_superuser
            get_signup_row = Signup.objects.get(username = get_username)
            get_status = get_signup_row.status

        if get_status=="block":
            messages.info(request, "Your account has been locked.....please")
            return render('/login.html')
        else:
            if get_superuser == 1:
                return redirect('/admin_dashboard')
            else:
                return redirect("/user_dashboard")
    else:
        return render(request, 'login.html')

 

@login_required
def add_expensepage(request):
    if request.method == 'POST':
        title = request.POST.get('title')
        amount = request.POST.get('amount')
        category = request.POST.get('category')
        date = request.POST.get('date')
        note = request.POST.get('description')

        user_identity = request.user  # the user_identity here is representing the username
        userinfo_row = Signup.objects.get(username=user_identity)
        user_id = userinfo_row.user_id

        # Validate amount
        if not amount:
            messages.error(request, 'Please enter an expense amount.')
            return render(request, 'add_expense.html')

        if not category:
            messages.error(request, 'Please select a category.')
            return render(request, 'add_expense.html')

        # ✅ Convert amount to Decimal safely
        try:
            amount = Decimal(amount)
        except Exception:
            messages.error(request, 'Invalid amount entered.')
            return render(request, 'add_expense.html')

        # ✅ Check if a budget exists for this category
        budget_qs = Budget.objects.filter(category=category, user_id=user_id)
        if not budget_qs.exists():
            messages.error(request, f"No budget set for category '{category}'. Please create a budget first.")
            return render(request, 'add_expense.html')

        # ✅ Get totals (always Decimal)
        total_budget = budget_qs.aggregate(totalb=Sum('amount'))['totalb'] or Decimal('0')
        total_expenses = Expense.objects.filter(category=category, user_id=user_id).aggregate(total=Sum('amount'))['total'] or Decimal('0')
        new_total = total_expenses + amount

        # ✅ Check budget limit
        if new_total > total_budget:
            messages.error(request, f"Adding this expense exceeds your budget for '{category}'.")
            return render(request, 'add_expense.html')

        # ✅ Save expense
        expense = Expense.objects.create(
            title=title,
            amount=amount,
            category=category,
            date=date,
            description=note,
            user_id=user_id
        )
        expense.save()

        messages.success(request, "Expense added successfully!")
        return redirect('/user_dashboard')

    else:
        expense = Expense.objects.all()  # Fetch all expenses
        categories = Category.objects.all()  # Fetch all categories
        return render(request, 'add_expense.html', {
            'expenses': expense, 'categories': categories
        })


def logoutpage(request):
    auth.logout(request)
    messages.info(request, "You have been logged out successfully.")
    return redirect('/login')



def expense_categoriespage(request):
    if request.method == 'POST':
        category_name = request.POST.get('category_name')
        if category_name:
            Category.objects.create(name=category_name)
            messages.success(request, f"Category '{category_name}' created successfully.")
        else:
            messages.error(request, "Please enter a valid category name.")

    categories = Category.objects.all()
    expenses = Expense.objects.all()  # Fetch all expenses

    return render(request, 'expense_categories.html', {
        'categories': categories,
        'expenses': expenses,  # Pass expenses to template
    })




def categorypage(request, name):
    # get the category from the URL parameter
    if not name:
        return render(request, 'category.html', {'error': 'No category specified.'})
    try:
        category = Category.objects.get(name=name)
        expenses = Expense.objects.filter(category=category)
        total_amount = expenses.aggregate(Sum('amount'))['amount__sum'] or 0
    except Category.DoesNotExist:
        return render(request, 'category.html', {'error': 'Category not found.'})
    
    return render(request, 'category.html', {
        'categories': category,
        'expenses': expenses,
        'total_amount': total_amount,
    })


def summary_expensepage(request):
    
    # Get current time and calculate 30 days ago
    current_time = timezone.now()
    thirty_days_ago = current_time - timedelta(days=30)

    # Get recent expenses and calculate total in one query
    total_amount = Expense.objects.all().aggregate(tot_sum = Sum('amount'))
    total_amount = total_amount['tot_sum']

    return render(request, 'summary_expense.html', {
        'expenses': total_amount,
        'total_amount': float(total_amount),
        'current_time': current_time,
    })

@login_required 
def edit_expensepage(request, expense_id):
    try:
        expense = Expense.objects.get(id=expense_id)
    except Expense.DoesNotExist:
        messages.error(request, "Expense not found.")
        return redirect('view_expenses')    
    
    if request.method == 'POST':
        get_id = expense_id
        expense = Expense.objects.get(id=get_id)
        # expense.title = request.POST.get('title')
        expense.amount = request.POST.get('amount')
        expense.category = request.POST.get('category')
        # expense.date = request.POST.get('date')
        expense.description = request.POST.get('description')  

        expense.save()
        messages.success(request, "Expense updated successfully.")
        return redirect('view_expenses') 
    else:
        return render(request, 'edit_expense.html', {'expense': expense})       

@login_required         
def delete_expensepage(request, expense_id):
    try:
        expense = Expense.objects.get(id=expense_id)
        expense.delete()
        messages.success(request, "Expense deleted successfully.")              
    except Expense.DoesNotExist:
        messages.error(request, "Expense not found.")
    return redirect('view_expenses')
          


@login_required
def edit_budgetpage(request, budget_id):
    
    try:
        budget = Budget.objects.get(id=budget_id)
    except Budget.DoesNotExist:
        messages.error(request, "Budget not found.")
        return redirect('view_budgets')    
    
    if request.method == 'POST':
        get_id = budget_id
        budget = Budget.objects.get(id=get_id)
        # expense.title = request.POST.get('title')
        budget.amount = request.POST.get('amount')
        budget.title = request.POST.get('title')
        budget.category = request.POST.get('category')
       # budget.date = request.POST.get('date')
        budget.description = request.POST.get('description')  

        budget.save()
        messages.success(request, "Budget updated successfully.")
        return redirect('view_budget') 
    else:
        return render(request, 'edit_budget.html', {'budget': budget})
    

@login_required         
def delete_budgetpage(request, budget_id):
    try:
        budget = Budget.objects.get(id=budget_id)
        budget.delete()
        messages.success(request, "BUdget deleted successfully.")              
    except Budget.DoesNotExist:
        messages.error(request, "Budget not found.")
    return redirect('view_budget')



@login_required
def edit_incomepage(request, income_id):
    try:
        income = Income.objects.get(id=income_id)
    except Income.DoesNotExist:
        messages.error(request, "Income not found.")
        return redirect('view_incomes')    
    
    if request.method == 'POST':
        get_id = income_id
        income = Income.objects.get(id=get_id)
        income.title = request.POST.get('title')
        income.amount = request.POST.get('amount')
        income.source = request.POST.get('source')
        # income.date = request.POST.get('date')
        income.description = request.POST.get('description')  

        income.save()
        messages.success(request, "Income updated successfully.")
        return redirect('income') 
    else:
        return render(request, 'edit_income.html', {'income': income})
    
@login_required         
def delete_incomepage(request, income_id):
    try:
        income = Income.objects.get(id=income_id)
        income.delete()
        messages.success(request, "Income deleted successfully.")              
    except Income.DoesNotExist:
        messages.error(request, "Income not found.")
    return redirect('income')


@login_required
def view_expensespage(request):
    
    # Get the current user's info
    user_identity = request.user
    username = str(user_identity)
    userinfo_row = Signup.objects.get(username=username)
    user_id = userinfo_row.user_id

        # Fetch all expenses for this user
       # expenses = Expense.objects.filter(user_id=user_id).order_by('-date')
    total_amount = Expense.objects.all().aggregate(tot_sum = Sum('amount'))
    total_amount = total_amount['tot_sum']
    expenses = Expense.objects.all()  # Fetch all expenses

    return render(request, 'view_expenses.html', {
        'expenses': expenses,
        'total_amount': total_amount,
    })
    
    #return render(request, 'view_expenses.html', {'error': str(e)})

@login_required
def view_budgetpage(request):
    # Get the current user's info
    user_identity = request.user
    username = str(user_identity)
    userinfo_row = Signup.objects.get(username=username)
    user_id = userinfo_row.user_id

    # Fetch all expenses for this user 
    total_amount = Budget.objects.all().aggregate(tot_sum = Sum('amount'))
    total_amount = total_amount['tot_sum']
    budgets = Budget.objects.all()  # Fetch all expenses

    return render(request, 'view_budget.html', {
        'budgets': budgets,
        'total_amount': total_amount,
    })  

@login_required 
def add_budgetpage(request):

   if request.method == 'POST':
       # form = Expenseform(request.POST):
        # Check if the form is valid
        amount = request.POST.get('amount')
        title = request.POST.get('title')
        category = request.POST.get('category')
        date = request.POST.get('date')
        end_date = request.POST.get('end_date')
        note = request.POST.get('description')

        user_identity = request.user # the user_identity here is representing the username
        userinfo_row = Signup.objects.get(username=user_identity)
        user_id = userinfo_row.user_id


        if not amount:
            messages.error(request, 'Please enter an expense amount.')
            return render(request, 'add_budget.html')
        
        budget = Budget.objects.create(
            amount = amount,
            title = title,
            category = category,
            date=date,
            end_date=end_date,
            description=note,
            user_id = user_id
        )
        budget.save()

        return redirect('/user_dashboard')
        
   else:
        budget = Budget.objects.all()  # Fetch all expenses
        categories = Category.objects.all()  # Fetch all categories
        return render(request, 'add_budget.html', {
             'budgets': budget, 'categories': categories
              })
   

   
@login_required
def edit_add_budgetpage(request, budget_id):
    try:
        budget = Budget.objects.get(id=budget_id)
    except Budget.DoesNotExist:
        messages.error(request, "Budget not found.")
        return redirect('view_Budgets')    
    
    if request.method == 'POST':
        get_id = budget_id
        budget = Budget.objects.get(id=get_id)
        budget.title = request.POST.get('title')
        budget.amount = request.POST.get('amount')
        budget.category = request.POST.get('category')
        # income.date = request.POST.get('date')
        budget.description = request.POST.get('description')  

        budget.save()
        messages.success(request, "Budget updated successfully.")
        return redirect('budget') 
    else:
        return render(request, 'add_budget.html', {'budget': budget})
    
@login_required         
def delete_add_budgetpage(request, budget_id):
    try:
        budget = Budget.objects.get(id=budget_id)
        budget.delete()
        messages.success(request, "Budget deleted successfully.")              
    except Budget.DoesNotExist:
        messages.error(request, "Budget not found.")
    return redirect('edit_budget')


  

@login_required
def excelpage(request):
    # Get the current user's info
    user_identity = request.user
    username = str(user_identity)
    userinfo_row = Signup.objects.get(username=username)
    user_id = userinfo_row.user_id

    # Fetch all expenses for this user 
    total_amount = Expense.objects.all().aggregate(tot_sum = Sum('amount'))
    total_amount = total_amount['tot_sum']
    expenses = Expense.objects.all()  # Fetch all expenses

    return render(request, 'excel.html', {
        'expenses': expenses,
        'total_amount': total_amount,
    })

@login_required
def incomepage(request):
    if request.method == 'POST':
        # form = Expenseform(request.POST):
        # Check if the form is valid
        title = request.POST.get('title')
        amount = request.POST.get('amount')
        category = request.POST.get('Category')
        date = request.POST.get('date')
        note = request.POST.get('description')

        user_identity = request.user # the user_identity here is representing the username
        userinfo_row = Signup.objects.get(username=user_identity)
        user_id = userinfo_row.user_id


        if not amount:
            messages.error(request, 'Please enter an income amount.')
            return render(request, 'income.html')
        
        income_obj = Income.objects.create(
            title=title,
            amount=amount,
            source=category,
            date=date,
            description=note,
            user_id=user_id
        )
        income_obj.save()

        return redirect('/user_dashboard') 
    
   
    else:
        incomes = Income.objects.all()  # Fetch all expenses
        categories = Category.objects.all()  # Fetch all categories
        return render(request, 'income.html', {
            'incomes': incomes, 'categories': categories
        })
    
    
     
    
@login_required
def outcomepage(request):

 if request.method == 'POST':
    title = request.POST.get('title')
    amount = request.POST.get('amount')
    source = request.POST.get('source')
    date = request.POST.get('date')
    description = request.POST.get('description')

    user_identity = request.user # the user_identity here is representing the username
    userinfo_row = Signup.objects.get(username=user_identity)
    user_id = userinfo_row.user_id

    if not amount:
        messages.error(request, 'please enter an outcome amount.')
        return render(request,'outcome.html')

    outcome = outcome.objects.create(title=title, amount=amount, source=source, date=date, description=description, user_id=user_id )
    outcome.save()
    return redirect('/user_dashboard')

 return render(request, 'outcome.html')



    
    


    
import random
# Email modules
from django.conf import settings
from django.core.mail import send_mail
from django.core.mail import EmailMessage
def reset_password(request):
    if request.method == 'POST':
        email = request.POST.get('get_email')
        if Signup.objects.filter(email=email).exists():
            reset_token = random.randint(1000000000000000, 999999999999999)
            user_identity = Signup.objects.get(email=email)
            user_name = user_identity.username
            user_identity.reset = reset_token
            user_identity.save()
            subject = 'Paswword Reset'
            mssg = (
                f"Click the link below to change your password \n\n"
                f"https://januarycoders2035.com.ng/new_password/{reset_token} \n\n"
                f"Your username is {user_name}"
            )
           # to = email 
            send = send_mail(subject, mssg, settings.Email_HOST_USER, [email])
            if send == 1:
                messages.info(request, "A reset link has been sent to your email address")
                return redirect('/login')
            else:
                messages.info(request, "Email not sent, please contact your server administrator")
        else:
         messages.info(request, f"{email} does not exist on our server")
    else:
        return render(request, 'reset_password.html')
    
def new_password(request, id):
        if Signup.objects.filter(reset=id).exists():
            user_identity = Signup.objects.get(reset=id)
            get_email = user_identity.email
            if request.metthod == 'POST':
                get_email = request.POST.get('get_email')
                get_password = request.POST.get('get_password')
                user_identity_authuser = User.objects.get(email=get_email)
                user_identity_authuser.password = make_password(get_password)
                user_identity_authuser.save()
                user_identity.reset = ""
                user_identity.reset = ""
                user_identity.save()
                messages.info(request, "Your password has been successfully changed")
                return redirect('/login')
            
            return render(request, 'new_password', {'get_email': get_email})
        else:
            return redirect('/login')
        
from django.http import JsonResponse
from django.db.models import Sum
from .models import Expense
from django.contrib.auth.decorators import login_required

@login_required
def chart_data(request):
    # Group by category name (since it's a CharField)
    expenses = (
        Expense.objects.filter(user=request.user)
        .values("category")
        .annotate(total=Sum("amount"))
        .order_by("category")
    )

    labels = [item["category"] for item in expenses]
    data = [float(item["total"]) for item in expenses]

    return JsonResponse({
        "labels": labels,
        "data": data,
    })
