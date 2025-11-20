"""
URL configuration for expensetracker project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/4.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.urls import path
from finance import views

from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('', views.homepage, name='homepage'),
    path('sign_up', views.sign_uppage, name='sign_up'),
    path('login', views.loginpage, name='login'),
    path('logout/', views.logoutpage, name='logout'),
    path('about', views.aboutpage, name='about'),
    path('contact', views.contactpage, name='contact'),
    path('admin_signup', views.admin_signuppage, name='admin_signup'),
    path('user_dashboard/', views.user_dashboardpage, name='user_dashboard'),
    path('admin_dashboard/', views.admin_dashboardpage, name='admin_dashboard'),
    path('add_expense/', views.add_expensepage, name='add_expense'),
    path('summary_expense', views.summary_expensepage, name='summary_expense'),
    path('expense_categories/', views.expense_categoriespage, name='expense_categories'),
    # View Category 
    path('category/<name>', views.categorypage, name='category'), 
    path('edit_expense/<int:expense_id>/', views.edit_expensepage, name='edit_expense'),
    path('delete_expense/<int:expense_id>/', views.delete_expensepage, name='delete_expense'),
    path('edit_budget/<int:budget_id>/', views.edit_budgetpage, name='edit_budget'),
    path('delete_budget/<int:budget_id>/', views.delete_budgetpage, name='delete_budget'),
    path('view_expenses/', views.view_expensespage, name='view_expenses'),
    path('add_budget/', views.add_budgetpage, name='add_budget'),
    path('excel/', views.excelpage, name='excel'),
    path('reset_password', views.reset_password, name='reset_password'),
    path('new_password/<int:id>', views.new_password),
    path('income/', views.incomepage, name='income'),
    path('outcome/', views.outcomepage, name='outcome'),
    path('view_budget/', views.view_budgetpage, name='view_budget'),
    path('edit_income/<int:income_id>/', views.edit_incomepage, name='edit_income'),
    path('delete_income/<int:income_id>/', views.delete_incomepage, name='delete_income'),
    path('chart-data/', views.chart_data, name='chart_data'),

    


    # path('input_budget/', views.input_budgetpage, name='input_budget'),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
