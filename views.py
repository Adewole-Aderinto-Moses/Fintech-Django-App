from django.shortcuts import render, HttpResponse, HttpResponseRedirect, redirect
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.shortcuts import render, redirect
from .models import*
from datetime import datetime
from django.contrib.auth.hashers import make_password
import random
from .utils import*
import requests
import json

day = datetime.now().day
month = datetime.now().month
year = datetime.now().year

# Create your views here.
year = datetime.now().year

def index(request):
    return render(request, 'htmlfiles/index.html', {
        'year':year,
    })
   
def customer_signup(request):
    if request.method == "POST":
        #calling necessary data from thee database
        all_accounts = Accounts()
        all_customers = CustomersDetail()
        all_customer = CustomersDetail.objects.values()
        all_username = Accounts.objects.values()
        
        #collecting all necessary data from the form submitted
        all_accounts.first_name = request.POST.get("fname")
        all_accounts.last_name = request.POST.get("lname")
        all_accounts.middle_name = request.POST.get("mdname")
        all_accounts.user_status = "Customer"
        
        #cutomers table in database
        all_customers.fn = request.POST.get("fname")
        all_customers.ln = request.POST.get("lname")
        all_customers.mdn = request.POST.get("mdname")
        all_customers.state_of_residence = request.POST.get("state-of-residence")
        all_customers.user_status = "Customer"
        
        #special collections
        get_customer_chosen_plan = request.POST.get('get-plan')
        get_customer_daily_amount = int(request.POST.get('daily-amount'))
        get_referral_id = request.POST.get('referral-id')
        get_wallet_phrase = request.POST.get("wallet-phrase")
        get_password1 = request.POST.get("wallet-pin")
        get_password2 = request.POST.get("wallet-pin2")
        get_email = request.POST.get("the-email")
        get_phone = request.POST.get("phone")
        
        
        #Validating wallet phrase
        if Accounts.objects.filter(username=get_wallet_phrase).values():
            return render(request, 'htmlfiles/signup.html', {
                'year':year,
                "error_message":"Wallet_phrase Error: Wallet Phrase already exist !!!"
            })
        else:
            #Storing Wallet Phrase after Validation
            all_accounts.username = get_wallet_phrase
            all_customers.wallet_phrase = get_wallet_phrase
            
            #Validate password
            if get_password1 == get_password2:
                #storing validated customer password
                all_accounts.password = make_password(get_password1)
                all_customers.wallet_pin = make_password(get_password1)
                
                # Validating email
                if Accounts.objects.filter(email=get_email).values():
                    return render(request, 'htmlfiles/signup.html', {
                            'year':year,
                            "error_message":"Email Error: Email already used by another customer !!!"
                        })
                else:
                    #Storing validated customer provided email address
                    all_accounts.email = get_email
                    #validating phone number
                    if  get_phone[0] == "0":
                        if len(get_phone) == 11:
                            if CustomersDetail.objects.filter(phone=int(get_phone[1:])).values():
                                return render(request, 'htmlfiles/signup.html', {
                                'year':year,
                                "error_message":"Phone Error: Phone number already exist !!!"
                            })
                            else:
                                #Storing Customer valid phone number to Database
                                all_customers.phone = int(get_phone)
                                #Generating Customer ID which is also the customer referral code
                                generate_customer_id = customer_id()
                                if CustomersDetail.objects.filter(customer_id=generate_customer_id):
                                    pass
                                else:
                                    #Generate another non-existed customer id and store in Database for the new customer.
                                    generate_customer_id = customer_id()
                                    all_customers.customer_id = generate_customer_id
                                    
                                    #confirming new customer provided referral id
                                    if CustomersDetail.objects.filter(customer_id=get_referral_id) and get_referral_id != "":
                                        #storing Referral ID for this new customer
                                         all_customers.referral_id = get_referral_id
                                         # Storing the New customer to the Monthly Referral 
                                         all_referrals = Referral()
                                         all_referrals.referral_id = get_referral_id
                                         all_referrals.customer_id = generate_customer_id
                                         
                                         #Checking and Validating New Customer's Chosen Plan and Daily amount
                                         if get_customer_chosen_plan == "Bronze" and (int(get_customer_daily_amount) % 500 == 0) and int(get_customer_daily_amount) <= 1500 and int(get_customer_daily_amount) >= 500:
                                            #After validation let do the needful
                                            all_customers.chosen_plan = get_customer_chosen_plan
                                            all_customers.daily_amount = int(get_customer_daily_amount)
                                            all_referrals.chosen_plan = get_customer_chosen_plan
                                            all_referrals.daily_amount = int(get_customer_daily_amount)
                                            all_referrals.day = day
                                            all_referrals.month = month
                                            all_referrals.year = year
                                            all_accounts.save()
                                            all_customers.save()
                                            all_referrals.save()
                                            return render(request, 'htmlfiles/signup.html', {
                                                'year':year,
                                                "success_message":"Acount Created Successfully. We welcome you on board !!!",
                                                })
                                         elif get_customer_chosen_plan == "Platinum" and (int(get_customer_daily_amount) % 500 == 0) and int(get_customer_daily_amount) <=9500 and int(get_customer_daily_amount) >= 2000:
                                            #After validation let do the needful
                                            all_customers.chosen_plan = get_customer_chosen_plan
                                            all_customers.daily_amount = int(get_customer_daily_amount)
                                            all_referrals.chosen_plan = get_customer_chosen_plan
                                            all_referrals.daily_amount = int(get_customer_daily_amount)
                                            all_referrals.day = day
                                            all_referrals.month = month
                                            all_referrals.year = year
                                            all_accounts.save()
                                            all_customers.save()
                                            all_referrals.save()
                                            return render(request, 'htmlfiles/signup.html', {
                                                'year':year,
                                                "success_message":"Acount Created Successfully. We welcome you on board !!!",
                                                })
                                         elif get_customer_chosen_plan == "Gold" and (int(get_customer_daily_amount) % 10000 == 0) and int(get_customer_daily_amount) == 10000:
                                            #After validation let do the needful
                                            all_customers.chosen_plan = get_customer_chosen_plan
                                            all_customers.daily_amount = int(get_customer_daily_amount)
                                            all_referrals.chosen_plan = get_customer_chosen_plan
                                            all_referrals.daily_amount = int(get_customer_daily_amount)
                                            all_referrals.day = day
                                            all_referrals.month = month
                                            all_referrals.year = year
                                            all_accounts.save()
                                            all_customers.save()
                                            all_referrals.save()
                                            return render(request, 'htmlfiles/signup.html', {
                                                'year':year,
                                                "success_message":"Acount Created Successfully. We welcome you on board !!!",
                                                })
                                        
                                         else:
                                             return render(request, 'htmlfiles/signup.html', {
                                            'year':year,
                                            "error_message":"Plan and Daily Amount Error: Plan and Daily amount doesn't comply with our terms and conditions !!!",
                                            })
                                    
                                    #saving new customer without provided referral id
                                    elif get_referral_id == "":
                                         #Checking and Validating New Customer's Chosen Plan and Daily amount
                                         if get_customer_chosen_plan == "Bronze" and (int(get_customer_daily_amount) % 500 == 0) and int(get_customer_daily_amount) <= 1500 and int(get_customer_daily_amount) >= 500:
                                            #After validation let do the needful
                                            all_customers.chosen_plan = get_customer_chosen_plan
                                            all_customers.daily_amount = int(get_customer_daily_amount)
                                            all_accounts.save()
                                            all_customers.save()
                                            return render(request, 'htmlfiles/signup.html', {
                                                'year':year,
                                                "success_message":"Acount Created Successfully. We welcome you on board !!!",
                                                })
                                            
                                         elif get_customer_chosen_plan == "Platinum" and (int(get_customer_daily_amount) % 500 == 0) and int(get_customer_daily_amount) <=9500 and int(get_customer_daily_amount) >= 2000:
                                            #After validation let do the needful
                                            all_customers.chosen_plan = get_customer_chosen_plan
                                            all_customers.daily_amount = int(get_customer_daily_amount)
                                            all_accounts.save()
                                            all_customers.save()                                            
                                            return render(request, 'htmlfiles/signup.html', {
                                                'year':year,
                                                "success_message":"Acount Created Successfully. We welcome you on board !!!",
                                                })
                                            
                                         elif get_customer_chosen_plan == "Gold" and (int(get_customer_daily_amount) % 10000 == 0) and int(get_customer_daily_amount) == 10000:
                                            #After validation let do the needful
                                            all_customers.chosen_plan = get_customer_chosen_plan
                                            all_customers.daily_amount = int(get_customer_daily_amount)
                                            all_accounts.save()
                                            all_customers.save()
                                            return render(request, 'htmlfiles/signup.html', {
                                                'year':year,
                                                "success_message":"Acount Created Successfully. We welcome you on board !!!",
                                                })
                                        
                                         else:
                                             return render(request, 'htmlfiles/signup.html', {
                                            'year':year,
                                            "error_message":"Plan and Daily Amount Error: Plan and Daily amount doesn't comply with our terms and conditions !!!",
                                            })
                                             
                                    else:
                                         return render(request, 'htmlfiles/signup.html', {
                                        'year':year,
                                        "error_message":"Referral ID Error: The Referral ID provided is not one of our valid customers.Please, leave it blank if you weren't referred. Thank you !!!",
                                        })
                        else:
                            return render(request, 'htmlfiles/signup.html', {
                            'year':year,
                            "error_message":"Phone Number Error: The Phone number lenght must be 11 digits."
                    })
                    else:
                        return render(request, 'htmlfiles/signup.html', {
                        'year':year,
                        "error_message":"Phone Number Error: The Phone number provided should start from '0'."
                    })
            else:
                return render(request, 'htmlfiles/signup.html', {
                        'year':year,
                        "error_message":"Password Error: Password doesn't match !!!"
                    })
                                        
    return render(request, 'htmlfiles/signup.html', {
                'year':year,
            })
        
def login_user(request):
    all_account = Accounts.objects.values()
    if request.method == "POST":
        username = request.POST['wallet_phrase']
        password = request.POST['wallet_pin']
        user = authenticate(request, username=username, password=password)
        if user is not None:
            for get_user in all_account:
                if username == get_user['username'] and 'Admin' == get_user['user_status']:
                    login(request, user)
                    return redirect('main-admin-dashboard')
                
                elif username == get_user['username'] and 'Staff' == get_user['user_status']:
                    login(request, user)
                    return redirect('admin-staff')
                
                elif username == get_user['username'] and 'Customer' == get_user['user_status']:
                    login(request, user)
                    return redirect('customer-dashboard')
        else:
            message = "Username or Password incorrect !!!"
            return render(request, "htmlfiles/login.html",{
            'year':year,
            'message':message
    })
    else:
        return render(request, "htmlfiles/login.html",{
        'year':year,
    })
        
    return render(request, "htmlfiles/login.html",{
        'year':year,
    })
    
@login_required(login_url="/login_user")
def main_admin_dashboard(request):
    all_customers = CustomersDetail.objects.values()
    piggy_bank = CustomerPiggy.objects.values()
    total_monthly_earning = 0
    total_monthly_charges = 0
    for each_total_customer_earning in piggy_bank:
        if month == int(each_total_customer_earning['month']):
            chosen_plan = each_total_customer_earning['chosen_plan']
            daily_amount = each_total_customer_earning['daily_amount']
            deposited_amount = each_total_customer_earning['amount_deposited']
            total_monthly_charges = total_monthly_charges + the_charges(deposited_amount, daily_amount, chosen_plan)
    total_customers = len(all_customers)
    for each_cutomer_earnings in piggy_bank:
        total_monthly_earning = total_monthly_earning + each_cutomer_earnings['amount_deposited']
    return render(request, 'dashboard/main-admin-dashboard.html', {
        'year':year,
        'total_customers':total_customers,
        'total_monthly_charges':total_monthly_charges,
        'total_monthly_earning':total_monthly_earning,
        'month':month,
        'day':day,
        'year':year,
    })
    
@login_required(login_url="/login_user")
def admin_cashout_requests(request):
    return render(request, 'dashboard/admin-cashout-requests.html', {
        
    })

@login_required(login_url="/login_user")
def admin_cashout_paid(request):
    return render(request, 'dashboard/admin-cashout-paid.html', {
        
    })

@login_required(login_url="/login_user")
def customer_referrals(request):
    return render(request, 'dashboard/admin-customer-referrals.html', {
        
    })

@login_required(login_url="/login_user")
def admin_daily_transactions(request):
    return render(request, 'dashboard/admin-daily-transactions.html', {
        
    })
    
    
@login_required(login_url="/login_user")
def admin_customer_logs(request):
    all_daily_logs = DailyLogTransaction.objects.values()
    return render(request, 'dashboard/admin-customers-logs.html', {
        'daily_log_transactions':all_daily_logs,
    })


@login_required(login_url="/login_user")
def admin_all_customers(request):
    all_customers = CustomersDetail.objects.values()
    return render(request, 'dashboard/all-customers.html', {
        'all_customers':all_customers,
    })

@login_required(login_url="/login_user")
def admin_deposit_page(request):
    if request.method == "POST":
        daily_log_transaction = DailyLogTransaction()
        get_customer_id = request.POST.get('customer-id')
        get_confirm_customer_id = request.POST.get('confirm-customer-id')
        get_amount_deposited = int(request.POST.get('amount-deposited'))
        if get_customer_id == get_confirm_customer_id:
            #Since Customer ID matched. Checking if he/she exist or not as valid customer
            try:
                get_depositor_id = CustomersDetail.objects.filter(customer_id=get_customer_id).values()
            except:
                return render(request, 'dashboard/admin-deposit-page.html', {
                        'error_customer_id':"Customer Error Invalid customer ID !!!"
                        })
            #Checking if depositor exist
            if get_depositor_id:
                #If depositor exist, checking if referred or is the referral
                if Referral.objects.filter(customer_id=get_depositor_id[0]['customer_id']).values():
                    get_depositor_as_referral = Referral.objects.filter(customer_id=get_depositor_id[0]['customer_id']).values()
                    referral_as_id = get_depositor_as_referral[0]['customer_id']
                    get_referral_details = CustomersDetail.objects.filter(customer_id=referral_as_id).values()
                    #checking amount depositing for referred if meet Referrer's chosen plan and daily amount
                    plan = get_referral_details[0]['chosen_plan']
                    daily_amount = get_referral_details[0]['daily_amount']
                    checking_amount = check_deposit_amount(get_amount_deposited,plan, daily_amount)
                    if checking_amount == get_amount_deposited:
                        #since this customer is referred, checking if a referral bonus monitor as being created
                        if MonthlyEcardMonitor(customer_id=referral_as_id,
                            plan=plan, daily_amount=daily_amount, month=month, 
                            year=year) and CustomerPiggy.objects.filter(customer_id=referral_as_id, daily_amount=daily_amount,
                            month=month, year=year, chosen_plan=plan) and RefferralBonusMonitor(referral_id=referral_as_id,
                            plan=plan, daily_amount=daily_amount,month=month, year=year):
                            
                            #Checking for enabled stated days for this month daily contribution
                            check_stated_days_for_daily_contribution = AdminAdustableSetting.objects.values()
                            stated_days_for_daily_contribution = check_stated_days_for_daily_contribution[0]['maximum_day_of_daily_payment']
                            
                            #updating Referral Bonus Monitor and calculating the number of days
                            get_num_day = RefferralBonusMonitor.objects.filter(referral_id=referral_as_id, daily_amount=daily_amount,
                            month=month, year=year, plan=plan).values()
                            existed_num_days =get_num_day[0]['number_of_days']
                            new_num_days = (get_amount_deposited/daily_amount) + int(existed_num_days)
                            if new_num_days <= int(stated_days_for_daily_contribution):
                                #Now updating Referral Bonus Monitor
                                RefferralBonusMonitor.objects.filter(referral_id=referral_as_id,
                                plan=plan, daily_amount=daily_amount,month=month, year=year).update(number_of_days=new_num_days)
                                
                                #Updating Mothly Ecard for referred customer
                                #Get existing amount deposited
                                get_amount_existing_in_ecard = MonthlyEcardMonitor.objects.filter(customer_id=referral_as_id,
                                plan=plan, daily_amount=daily_amount,month=month, year=year).values()
                                new_amount_for_ecard = get_amount_existing_in_ecard[0]['amount_deposited'] + get_amount_deposited
                                
                                #Now updating Mothly Ecard for referred customer
                                MonthlyEcardMonitor.objects.filter(customer_id=referral_as_id,
                                plan=plan, daily_amount=daily_amount,month=month, 
                                year=year).update(amount_deposited=new_amount_for_ecard, number_of_days=new_num_days)
                                
                                #Now updating refferred customer epiggy
                                #checking existing amount
                                get_existing_amount = CustomerPiggy.objects.filter(customer_id=referral_as_id, daily_amount=daily_amount,
                                month=month, year=year, chosen_plan=plan).values()
                                existing_amount = get_existing_amount[0]['amount_deposited']
                                new_amount = existing_amount + get_amount_deposited
                                CustomerPiggy.objects.filter(customer_id=referral_as_id, daily_amount=daily_amount,
                                month=month, year=year, chosen_plan=plan).update(amount_deposited=new_amount,
                                                                                day=new_num_days)
                                
                                #Creating a new transaction history for referred customer
                                transaction_history = DailyLogTransaction()
                                transaction_history.plan= plan
                                transaction_history.month = month
                                transaction_history.day = day
                                transaction_history.year = year
                                transaction_history.customer_id = referral_as_id
                                transaction_history.daily_amount = get_existing_amount[0]['daily_amount']
                                transaction_history.amount_deposited = int(get_amount_deposited)
                                #special data for transaction history
                                transaction_history.admin_depositor_id = 'Admin'
                                transaction_history.admin_confirm_1 = "Admin"
                                transaction_history.admin_confirm_2 = "Admin"
                                transaction_history.save()
                                
                                #Checking for due referral bonus
                                if new_num_days == int(stated_days_for_daily_contribution):
                                    bonus_for_referral = the_monthly_referral_bonus(int(daily_amount),plan)
                                    #Checking if customer was as a Referral
                                    #Getting referral identity as well
                                    if get_referral_details[0]['referral_id'] and CustomerPiggy.objects.filter(customer_id=get_referral_details[0]['referral_id']):
                                        #Get deducted referral bonus from the referred customer
                                        get_referral_bonus_for_this_month = RefferralBonusMonitor.objects.filter(referral_id=referral_as_id,
                                        plan=get_referral_details[0]['chosen_plan'], daily_amount=get_referral_details[0]['daily_amount'], month=month,
                                        year=year).values()
                                        
                                        #Get Referral details from customer details
                                        the_referral_details = CustomersDetail.objects.filter(customer_id=get_referral_details[0]['referral_id']).values()
                                        
                                        #obtaining the customer created Epiggy for referral bonus update
                                        CustomerPiggy.objects.filter(customer_id=the_referral_details[0]['customer_id'], chosen_plan=the_referral_details[0]['chosen_plan'],
                                        daily_amount=the_referral_details[0]['daily_amount'], month=month, year=year).update(referral_bonus=get_referral_bonus_for_this_month[0]['deducted_referral_bonus'])
                                        return render(request, "dashboard/admin-deposit-page.html",{                         
                                                'details1':"Transaction Successful and Monthly Bonus Deposited for the referral. Referral ID: "+get_referral_details[0]['referral_id'],
                                            })
                                                                                    
                            else:
                                return render(request, "dashboard/admin-deposit-page.html", {
                                    'error_customer_id':'Error: Amount as exceeded the total number of days for this month in respect to you plan and daily amount.',
                                    'details1':'Please, check Ecard Monitor and transaction history for more details. Thanks.'
                                })
                        
                            return render(request, 'dashboard/admin-deposit-page.html', {
                                'message_success':"Transaction Successful."
                                })
                        else:
                            #Since Referred Customer doesn't have any trasaction detail. Let's create one for the customer
                            #Creating Referral Bonus Monitor
                            #Checking necessary data
                            create_num_days_for_first_deposit = (get_amount_deposited/daily_amount)
                            get_customer_plan = CustomersDetail.objects.filter(customer_id=get_customer_id).values()
                            customer_plan = get_customer_plan[0]['chosen_plan']
                            daily_amount = get_customer_plan[0]['daily_amount']
                            
                            #checking necesssary monthly stipulated days for contribution.
                            check_stated_days_for_daily_contribution = AdminAdustableSetting.objects.values()
                            stated_days_for_daily_contribution = check_stated_days_for_daily_contribution[0]['maximum_day_of_daily_payment']
                            if create_num_days_for_first_deposit <= int(stated_days_for_daily_contribution):
                                if get_customer_plan[0]['referral_id']:
                                    referred_customer_referral = get_customer_plan[0]['referral_id']
                                else:
                                    referred_customer_referral = ''
                                #Calling Referral Bonus Monitor
                                bonus_monitor = RefferralBonusMonitor()
                                #Uploading data to Ferral Bonus Monitor
                                bonus_monitor.deducted_referral_bonus = the_monthly_referral_bonus(daily_amount,customer_plan)
                                bonus_monitor.number_of_days = int(create_num_days_for_first_deposit)
                                bonus_monitor.daily_amount = int(daily_amount)
                                bonus_monitor.month = month
                                bonus_monitor.year = year
                                bonus_monitor.plan = customer_plan
                                if referred_customer_referral != '':
                                    bonus_monitor.referral_id = get_customer_id
                                bonus_monitor.save()
                                
                                #Creating a new transaction history for referred customer
                                transaction_history = DailyLogTransaction()
                                transaction_history.plan = customer_plan
                                transaction_history.month = month
                                transaction_history.day = day
                                transaction_history.year = year
                                transaction_history.daily_amount = daily_amount
                                transaction_history.customer_id = get_customer_id
                                transaction_history.amount_deposited = int(get_amount_deposited)
                                #special data for transaction history
                                transaction_history.admin_depositor_id = 'Admin'
                                transaction_history.admin_confirm_1 = "Admin"
                                transaction_history.admin_confirm_2 = "Admin"
                                transaction_history.save()
                                
                                #Creating New Monthly Ecard Monitor
                                ecard_monitor = MonthlyEcardMonitor()
                                ecard_monitor.customer_id = get_customer_id
                                ecard_monitor.daily_amount = int(daily_amount)
                                ecard_monitor.amount_deposited = int(get_amount_deposited)
                                ecard_monitor.plan = customer_plan
                                ecard_monitor.number_of_days = create_num_days_for_first_deposit
                                ecard_monitor.month = month
                                ecard_monitor.year = year
                                ecard_monitor.save()
                                
                                #Creating Epiggy for the new month
                                epiggy = CustomerPiggy()
                                epiggy.month = month
                                epiggy.year = year
                                epiggy.amount_deposited = get_amount_deposited
                                epiggy.chosen_plan = customer_plan
                                epiggy.customer_id = get_customer_id
                                epiggy.day = create_num_days_for_first_deposit
                                epiggy.daily_amount = int(daily_amount)
                                epiggy.save()
                                
                                #Checking stipulated number of days for the month to set referral bonus
                                if int(create_num_days_for_first_deposit) == int(stated_days_for_daily_contribution):
                                    if get_customer_plan[0]['referral_id'] and CustomerPiggy.objects.filter(customer_id=get_customer_plan[0]['referral_id'], month=month, year=year):                                                        
                                        #checking if maximum days has been recorded to avoid doublr duplicate of bonus
                                        get_num_days_recorded = RefferralBonusMonitor.objects.filter(referral_id=get_customer_id, 
                                        plan=customer_plan, month=month, year=year).values()
                                        if get_num_days_recorded[0]['number_of_days'] == int(stated_days_for_daily_contribution):
                                            bonus_for_referral = the_monthly_referral_bonus(int(daily_amount), customer_plan)
                                            CustomerPiggy.objects.filter(customer_id=get_customer_plan[0]['referral_id'], month=month, year=year).update(referral_bonus=bonus_for_referral)               
                                            return render(request, 'dashboard/admin-deposit-page.html', {
                                            'details1':'bonus deposited', 
                                            })
                                return render(request, 'dashboard/admin-deposit-page.html', {
                                    'details1':"First Deposit Successful.",
                                    'details2':"Created: New Month Ecard Daily Monitor and Epiggy.Please check your transaction details. Thanks"                                  
                                     })
                            else:
                                return render(request, "dashboard/admin-deposit-page.html", {
                                    'error_customer_id':'Error: Amount as exceeded the total number of days for this month in respect to you plan and daily amount.',                                   
                                    'details1':'Please, check the amount you depositing relating to plan and daily amount. Thanks.'
                                })
                        
                    else:
                        return render(request, 'dashboard/admin-deposit-page.html', {
                            'error_customer_id':"Error: Depositing amount insufficient or does not conform with your plan and daily amount.",
                            'details1':"Please contact of representatives or check details on our website.",
                            }) 
                else:
                    #Working on non-referred customers which already have existed ecard and epiggy in database
                    get_customer_details = CustomersDetail.objects.filter(customer_id=get_customer_id).values()
                    #since this customer is notreferred, checking if an ecard has being created
                    if MonthlyEcardMonitor(customer_id=get_customer_details[0]['customer_id'],
                        plan=get_customer_details[0]['chosen_plan'], daily_amount=get_customer_details[0]['daily_amount'], month=month, 
                        year=year) and CustomerPiggy.objects.filter(customer_id=get_customer_details[0]['customer_id'], 
                        daily_amount=get_customer_details[0]['daily_amount'],month=month, year=year, chosen_plan=get_customer_details[0]['chosen_plan']):
                            
                        #Checking for enabled stated days for this month daily contribution
                        check_stated_days_for_daily_contribution = AdminAdustableSetting.objects.values()
                        stated_days_for_daily_contribution = check_stated_days_for_daily_contribution[0]['maximum_day_of_daily_payment']
                            
                        #updating Referral Bonus Monitor and calculating the number of days
                        get_num_day = MonthlyEcardMonitor.objects.filter(customer_id=get_customer_details[0]['customer_id'],
                        daily_amount=get_customer_details[0]['daily_amount'],month=month, year=year, plan=get_customer_details[0]['chosen_plan']).values()
                        existed_num_days =get_num_day[0]['number_of_days']
                        daily_amount = int(get_customer_details[0]['daily_amount'])
                        new_num_days = (get_amount_deposited/daily_amount) + int(existed_num_days)
                        if new_num_days <= int(stated_days_for_daily_contribution):
                            
                            #Updating Mothly Ecard for non referred customer
                            #Get existing amount deposited
                            get_amount_existing_in_ecard = MonthlyEcardMonitor.objects.filter(customer_id=get_customer_details[0]['customer_id'],
                            plan=get_customer_details[0]['chosen_plan'], daily_amount=get_customer_details[0]['daily_amount'],month=month, year=year).values()
                            
                            #Calculating new amount to be deposited into the non-referred customer ecard
                            new_amount_for_ecard = get_amount_existing_in_ecard[0]['amount_deposited'] + get_amount_deposited
                                
                            #Now updating Mothly Ecard for referred customer
                            MonthlyEcardMonitor.objects.filter(customer_id=get_customer_details[0]['customer_id'],
                            plan=get_customer_details[0]['chosen_plan'], daily_amount=get_customer_details[0]['daily_amount'],month=month, 
                            year=year).update(amount_deposited=new_amount_for_ecard, number_of_days=new_num_days)
                                
                            #Now updating non-refferred customer epiggy
                            #checking existing amount
                            get_existing_amount = CustomerPiggy.objects.filter(customer_id=get_customer_details[0]['customer_id'], 
                            daily_amount=get_customer_details[0]['daily_amount'],month=month, year=year, 
                            chosen_plan=get_customer_details[0]['chosen_plan']).values()
                            
                            existing_amount = get_existing_amount[0]['amount_deposited']
                            
                            #Calculating new amount to be deposited back to the non-refreerd customer Piggy
                            new_amount = existing_amount + get_amount_deposited
                            
                            #Storing the new amount back to the customer piggy
                            CustomerPiggy.objects.filter(customer_id=get_customer_details[0]['customer_id'], daily_amount=get_customer_details[0]['daily_amount'],
                            month=month, year=year, chosen_plan=get_customer_details[0]['chosen_plan']).update(amount_deposited=new_amount,
                            day=new_num_days)
                                
                            #Creating a new transaction history for referred customer
                            transaction_history = DailyLogTransaction()
                            transaction_history.plan= get_customer_details[0]['chosen_plan']
                            transaction_history.month = month
                            transaction_history.day = day
                            transaction_history.year = year
                            transaction_history.customer_id = get_customer_details[0]['customer_id']
                            transaction_history.daily_amount = get_customer_details[0]['daily_amount']
                            transaction_history.amount_deposited = int(get_amount_deposited)
                            #special data for transaction history
                            transaction_history.admin_depositor_id = 'Admin'
                            transaction_history.admin_confirm_1 = "Admin"
                            transaction_history.admin_confirm_2 = "Admin"
                            transaction_history.save()
                                                                                    
                        else:
                            return render(request, "dashboard/admin-deposit-page.html", {
                                'error_customer_id':'Error: Amount as exceeded the total number of days for this month in respect to you plan and daily amount.',
                                'details1':'Please, check Ecard Monitor and transaction history for more details. Thanks.'
                                })
                        
                        return render(request, 'dashboard/admin-deposit-page.html', {
                            'message_success':"Transaction Successful."
                             })
                    else:
                        #Working on non-referred customers who doesn't have existing ecard and epiggy in database
                        get_customer_details = CustomersDetail.objects.filter(customer_id=get_customer_id).values()
                        #Checking if total amount deposited runs through the month
                        get_max_days_for_new_month = AdminAdustableSetting.objects.values()
                        max_days_for_new_month = get_max_days_for_new_month[0]['maximum_day_of_daily_payment']
                        get_num_of_days_from_deposited_amount = get_amount_deposited/int(get_customer_details[0]['daily_amount'])
                        if get_num_of_days_from_deposited_amount <= int(max_days_for_new_month):
                            #Validating amount deposited
                            if int(get_amount_deposited) % int(get_customer_details[0]['daily_amount']) == 0:
                                #Let's start creating necessary tables for our non referral customers
                                #Creating new Ecard Monitor for our non referral customers
                                #Checking stipulated number of days for daily contribution this month
                                get_stipulated_days = AdminAdustableSetting.objects.values()
                                stipulated_days_for_this_month = int(get_stipulated_days[0]['maximum_day_of_daily_payment'])
                                
                                #Calculating number of days for the customer based on the amount deposited
                                new_num_days = int(get_amount_deposited)/int(get_customer_details[0]['daily_amount'])
                                
                                if new_num_days <= stipulated_days_for_this_month:
                                    ecard = MonthlyEcardMonitor()
                                    ecard.customer_id = get_customer_details[0]['customer_id']
                                    ecard.month = month
                                    ecard.year = year
                                    ecard.daily_amount = int(get_customer_details[0]['daily_amount'])
                                    ecard.number_of_days = new_num_days
                                    ecard.amount_deposited = int(get_amount_deposited)
                                    ecard.plan = get_customer_details[0]['chosen_plan']
                                    ecard.save()
                                    
                                    #Creating new Eiggy for our non referral customer
                                    epiggy = CustomerPiggy()
                                    epiggy.amount_deposited = int(get_amount_deposited)
                                    epiggy.day = new_num_days
                                    epiggy.month = month
                                    epiggy.year = year
                                    epiggy.customer_id = get_customer_details[0]['customer_id']
                                    epiggy.chosen_plan = get_customer_details[0]['chosen_plan']
                                    epiggy.daily_amount = get_customer_details[0]['daily_amount']
                                    epiggy.save()
                                    
                                    #updating daily transactions for our non referred customer
                                    transactions_history = DailyLogTransaction()
                                    transactions_history.customer_id = get_customer_details[0]['customer_id']
                                    transactions_history.admin_confirm_1 = "Admin"
                                    transactions_history.admin_confirm_2 = "Admin"
                                    transactions_history.admin_depositor_id = "Admin"
                                    transactions_history.amount_deposited = int(get_amount_deposited)
                                    transactions_history.plan = get_customer_details[0]['chosen_plan']
                                    transactions_history.daily_amount = get_customer_details[0]['daily_amount']
                                    transactions_history.day = day
                                    transactions_history.month = month
                                    transactions_history.year =year
                                    transactions_history.save()
                                    return render(request, 'dashboard/admin-deposit-page.html', {
                                        'details1':"First Deposit Successful.",
                                        'details2':"Created: New Month Ecard Daily Monitor and Epiggy.Please check your transaction details. Thanks"                                  
                                        
                                        })
                                else:
                                    return render(request, "dashboard/admin-deposit-page.html", {
                                            'error_customer_id':'Error: Amount as exceeded the total number of days for this month in respect to you plan and daily amount.',                                   
                                            'details1':'Please, check the amount you depositing relating to plan and daily amount. Thanks.'
                                        }) 
                            else:
                                return render(request, 'dashboard/admin-deposit-page.html', {
                                    'error_customer_id':"Error: Depositing amount insufficient or does not conform with your plan and daily amount.",
                                    'details1':"Please contact of representatives or check details on our website."
                                    })
                        else:
                            return render(request, "dashboard/admin-deposit-page.html", {
                                    'error_customer_id':'Error: Amount as exceeded the total number of days for this month in respect to you plan and daily amount.',                                   
                                    'details1':'Please, check the amount you depositing relating to plan and daily amount. Thanks.'
                                })                       
            else:
                return render(request, 'dashboard/admin-deposit-page.html', {
                        'error_customer_id':"Error: Invalid Customer Id : "+get_customer_id
                        })
            
        else:
            return render(request, 'dashboard/admin-deposit-page.html', {
                'error_customer_id':"Error: Customer ID doesn't match !!!"
            })
        

    return render(request, 'dashboard/admin-deposit-page.html', {
        
    })

@login_required(login_url="/login_user")
def admin_withdrawal_page(request):
    if request.method == "POST":
        get_customer_id = request.POST.get('customer_id')
        get_verify_customer_id = request.POST.get('verify_customer_id')
        get_account_number = request.POST.get('account_number')
        get_withdrawal_amount = request.POST.get('withdrawal_amount')
        get_bank_name = request.POST.get('bank_name')
        
        #Validating customer id and verify customer id
        if get_customer_id == get_verify_customer_id:
            #Checking if customer exist with us
            if CustomersDetail.objects.filter(customer_id=get_customer_id):
                get_customer_details = CustomersDetail.objects.filter(customer_id=get_customer_id).values()
                
                #checking if amount to withdraw exist in customer piggy
                get_customer_piggy = CustomerPiggy.objects.get(customer_id=get_customer_id,
                chosen_plan=get_customer_details[0]['chosen_plan'],daily_amount=get_customer_details[0]['daily_amount'],
                month=month, year=year)
                
                #Validating amount avaailable for withdrawal
                if float(get_withdrawal_amount) == get_customer_piggy.amount_available_for_withdrawal():
                    
                    #Checking specified withdrawal date by the admininstration
                    checking_withdrawal_date = AdminAdustableSetting.objects.values()
                    specify_withdrawal_date = checking_withdrawal_date[0]['day_of_withdrawal']
                    if day == int(specify_withdrawal_date):
                        
                        #Working on deducting the withdrwala money from the Ecard Monitor
                        #Get amount deposited on customer's epiggy
                        get_customer_deposited_amount_in_ecard = MonthlyEcardMonitor.objects.filter(customer_id=get_customer_id,
                plan=get_customer_details[0]['chosen_plan'],daily_amount=get_customer_details[0]['daily_amount'],
                month=month, year=year).values()
                        
                        #Checking if Customer has made a withdrawal
                        if get_customer_deposited_amount_in_ecard[0]['amount_deposited'] == 0:
                            return render(request, 'dashboard/admin-withdrawal-page.html', {
                                    'error_message':"Cashout Request Error: This Customer has made a withdrawal for this month.",
                                })
                        else:
                            #Make first withdrawal
                            get_customer_deposited_amount_in_ecard = MonthlyEcardMonitor.objects.filter(customer_id=get_customer_id,
                    plan=get_customer_details[0]['chosen_plan'],daily_amount=get_customer_details[0]['daily_amount'],
                    month=month, year=year).update(amount_deposited=0)
                            
                            #creating Cashout request table for this withdrawal
                            cashout_request_history = CashoutRequest()
                            cashout_request_history.day = day
                            cashout_request_history.month = month
                            cashout_request_history.year = year
                            cashout_request_history.customer_id = get_customer_id
                            cashout_request_history.admin_confirm_2 = "Admin"
                            cashout_request_history.admin_confirm_1 = "Admin"
                            cashout_request_history.transaction_status = "Pending"
                            cashout_request_history.bank_name= get_bank_name.title()
                            cashout_request_history.bank_account_number = get_account_number
                            cashout_request_history.amount_requested = get_withdrawal_amount
                            cashout_request_history.withdrawer_id = "Admin"
                            #cashout_request_history.save()
                            
                            return render(request, 'dashboard/admin-withdrawal-page.html', {
                                'success_message1':"Cashout Request Submitted!!!",
                                'success_message2':"This usually takes 10-25mins.",
                                })
                    else:
                        return render(request, 'dashboard/admin-withdrawal-page.html', {
                            'success_message1':"Alert: Not a withdrawal day.",  
                            'success_message2':"Withdrawal Date: "+str(specify_withdrawal_date)+"/"+str(month)+"/"+str(year),       
                            })
                    
                    return render(request, 'dashboard/admin-withdrawal-page.html', {
                    'success_message1':str(type(get_customer_piggy.amount_available_for_withdrawal())),  
                    'success_message2':str(type(float(get_withdrawal_amount))),               
                    })
                else:
                    return render(request, 'dashboard/admin-withdrawal-page.html', {
                    'error_message':"Withdrawal Amount Error.",
                    "success_message1":"Available Withdrawal Amount forThis Customer:",
                    "success_message2": "NGN "+str(get_customer_piggy.amount_available_for_withdrawal()),
                    })
            else:
                return render(request, 'dashboard/admin-withdrawal-page.html', {
                'error_message':"Error: Customer ID doesn't exist. Please recheck ID."
                })
        else:
            return render(request, 'dashboard/admin-withdrawal-page.html', {
                'error_message':"Error: Customer ID doesn't match."
    })
    return render(request, 'dashboard/admin-withdrawal-page.html', {
        
    })

@login_required(login_url="/login_user")
def plan_chosen(request):
    return render(request, 'htmlfiles/plan-chososen-details.html', {
        'year':year,
    })

@login_required(login_url="/login_user")
def bronze_plan(request):
    return render(request, 'htmlfiles/bronze-plans.html', {
        'year':year,
    })

@login_required(login_url="/login_user")
def gold_plan(request):
    return render(request, 'htmlfiles/gold-plans.html', {
        'year':year,
    })


@login_required(login_url="/login_user")
def platinum_plan(request):
    return render(request, 'htmlfiles/platinum-plans.html', {
        'year':year,
    })

@login_required(login_url="/login_user")
def charts(request):
    return render(request, 'htmlfiles/charts.html', {
        'year':year,
    })

@login_required(login_url="/login_user")
def messages(request):
    return render(request, 'dashboard/messages.html', {
        'year':year,
    })

@login_required(login_url="/login_user")
def reply_messages(request):
    return render(request, 'dashboard/reply-messages.html', {
        'year':year,
    })

@login_required(login_url="/login_user")
def complaints(request):
    return render(request, 'dashboard/complaints.html', {
        'year':year,
    })

@login_required(login_url="/login_user")
def reply_complaints(request):
    return render(request, 'dashboard/reply-complaints.html', {
        'year':year,
    })

@login_required(login_url="/login_user")
def admin_add_new_staff(request):
    return render(request, 'admin-add-new-staff.html', {
        'year':year,
    })

@login_required(login_url="/login_user")
def admin_confirm_transaction(request, id):
    get_deposit_details = DailyLogTransaction.objects.filter(id=id).values()
    
    #Get the deposit amount
    deposit_amount = get_deposit_details[0]['amount_deposited']
    
    #Get date of transaction
    date = get_deposit_details[0]['day']+"/"+get_deposit_details[0]['month']+"/"+get_deposit_details[0]['year']
    
    #Get customer plan and daily amount
    daily_amount = get_deposit_details[0]['daily_amount']
    chosen_plan = get_deposit_details[0]['plan']
    
    #Get Customer ID
    customer_id = get_deposit_details[0]['customer_id']
    
    #Get Customer full name
    all_customers = CustomersDetail.objects.filter(customer_id=customer_id).values()
    customer_fullname = all_customers[0]['fn'].title()+" "+all_customers[0]['mdn'].title()+" "+all_customers[0]['fn'].title()
    
    #Confirming Transactions
    if request.method == "POST":
        #Get all necceary details
        deposit_amount = request.POST.get('deposit_amount')
        customer_id = request.POST.get('customer_id')
        #Validating real trasaction logged
        if DailyLogTransaction.objects.filter(id=id,customer_id=customer_id,amount_deposited=deposit_amount, day=get_deposit_details[0]['day'],
                        month=get_deposit_details[0]['month'], year=get_deposit_details[0]['year']):
            DailyLogTransaction.objects.filter(id=id, plan=get_deposit_details[0]['plan'],
            daily_amount=get_deposit_details[0]['daily_amount'], amount_deposited=get_deposit_details[0]['amount_deposited']).update(transaction_status="Successful")
        return render(request, 'dashboard/admin-confirm-transaction.html', {
        'year':year,
        'success_message':"Transaction confirmation successful. Thanks."+customer_id
        })
    else:
        return render(request, 'dashboard/admin-confirm-transaction.html', {
        'year':year,
        'error_message':"Deposit Error: Please, do not edit any data on this page just press the confirm button. Thanks.",
        'year':year,
        'deposit_amount':deposit_amount,
        'date':date,
        'daily_amount':daily_amount,
        'chosen_plan':chosen_plan,
        "fullname":customer_fullname,
        "customer_id":customer_id,
        })
    return render(request, 'dashboard/admin-confirm-transaction.html', {
        'year':year,
        'deposit_amount':deposit_amount,
        'date':date,
        'daily_amount':daily_amount,
        'chosen_plan':chosen_plan,
        "fullname":customer_fullname,
        "customer_id":customer_id
    })
    
@login_required(login_url="/login_user")
def admin_add_new_customer(request):
    return render(request, 'admin-add-new-customer.html', {
        'year':year,
    })

@login_required(login_url="/login_user")
def staff(request):
    return render(request, 'admin-add-new-customer.html', {
        'year':year,
    })
    
@login_required(login_url="/login_user")
def admin_staff(request):
    return render(request, 'dashboard/admin-staff.html', {
        'year':year,
    })

@login_required(login_url="/login_user")
def admin_staff_withdrawal_request(request):
    return render(request, 'dashboard/staff-withdrawal-requests-page.html', {
        'year':year,
    })

@login_required(login_url="/login_user")
def admin_staff_deposit(request):
    return render(request, 'dashboard/staff-deposit-page.html', {
        'year':year,
    })

@login_required(login_url="/login_user")
def admin_staff_customer_logs(request):
    all_daily_logs = DailyLogTransaction.objects.values()
    return render(request, 'dashboard/staff-customers-logs.html', {
        'year':year,
        'daily_log_transactions':all_daily_logs,
    })

@login_required(login_url="/login_user")
def admin_staff_customer_details(request):
    all_customers = CustomersDetail.objects.values()
    return render(request, 'dashboard/staff-customers-details-page.html', {
        'year':year,
        'all_customers':all_customers,
    })

@login_required(login_url="/login_user")
def admin_staff_withdrawal_page(request):
    
    return render(request, 'dashboard/staff-customer-withdrawal-page.html', {
        'year':year,
    })

@login_required(login_url="/login_user")
def admin_staff_cashout_page(request):
    return render(request, 'dashboard/staff-cashout-page.html', {
        'year':year,
    })

@login_required(login_url="/login_user")
def customers_request_transactions(request):
    all_cashouts = CashoutRequest.objects.values()
    all_customers = CustomersDetail.objects.values()
    return render(request, 'dashboard/customer-cashouts-transaction.html', {
        'year':year,
        'cashouts':all_cashouts,
        'customers':all_customers,
    })

@login_required(login_url="/login_user")
def customers_transactions(request):
    get_all_transactions = DailyLogTransaction.objects.values()
    all_customers = CustomersDetail.objects.values()
    return render(request, 'dashboard/customer-transactons.html', {
        'year':year,
        'transactions':get_all_transactions,
        'customers':all_customers,
    })
    

@login_required(login_url="/login_user")
def customer_dashboard(request):
    #Fetching Customers' Monthly Ecard
    get_customer_piggy_details = CustomerPiggy.objects.values()
    
    #Fetching Customers' details
    get_customer_details = CustomersDetail.objects.values()
    
    #Fetching Admin specified day for this month daily payment
    get_admin_specified_day_for_this_month = AdminAdustableSetting.objects.values()
    total_num_days_for_this_month_contribution = get_admin_specified_day_for_this_month[0]['maximum_day_of_daily_payment']
    return render(request, 'dashboard/customer-dashboard.html', {
        'year':year,
        'ecard':get_customer_piggy_details,
        'customer_details':get_customer_details,
        'total_num_days':total_num_days_for_this_month_contribution,
    })

@login_required(login_url="/login_user")
def customer_deposit(request, username):
    #Getting the customer_details
    customer_details = CustomersDetail.objects.filter(wallet_phrase=username).values()
    
    customer_id = customer_details[0]['customer_id']
    plan = customer_details[0]['chosen_plan']
    daily_amount = customer_details[0]['daily_amount']
    if request.method == "POST":
        depositing_amount = int(request.POST.get('amount'))
        #Validating if amount corresponds with our daily amount plan protocol
        checking_amount = check_deposit_amount(depositing_amount, plan, daily_amount)
        if checking_amount == depositing_amount:
            
        #checking user deposited amount
            new_num_days = depositing_amount/int(daily_amount)
            
            #Validating customer_ecard
            if MonthlyEcardMonitor.objects.filter(customer_id=customer_details[0]['customer_id']).values():
                
                #Geting exiting ecard for customer
                ecard = MonthlyEcardMonitor.objects.filter(customer_id=customer_details[0]['customer_id']).values()
                
                #Calculating ecard number and new number of days
                total_num_of_days = new_num_days + ecard[0]['number_of_days']
                
                #Get this mont number of days
                get_this_month_num_days = AdminAdustableSetting.objects.values()
                this_month_num_days = get_this_month_num_days[0]['maximum_day_of_daily_payment']
                if total_num_of_days <= int(this_month_num_days):
                    
                    customers = CustomersDetail.objects.values()
                    return redirect(f'paystack-payment-page/{username}/{depositing_amount}')
                else:
                    return render(request, 'dashboard/customers-deposit-page.html', {
                    'year':year,
                    'error_message':"Ecard Monitor Error: It looks like your ecard is filled up for this month. Please check again",
                })
            else:
                pass
        else:
            return render(request, 'dashboard/customers-deposit-page.html', {
                'year':year,
                'error_message':checking_amount+" "+plan+str(daily_amount)+customer_id,
            })
    return render(request, 'dashboard/customers-deposit-page.html', {
                'year':year,
            })
@login_required(login_url="/login_user")
def paystack_payment_page(request,username,amount):
    customers = CustomersDetail.objects.filter(wallet_phrase=username).values()
    #Checking all details]
    if request.method == "POST":
        amount = int(request.POST.get("amount"))
        email = request.POST.get('email-address')
        auth_headers ={
        "Authorization": "Bearer sk_test_c0be6f6d968043519839cfdffe4303de697f7a1e",
        "Content-Type": "application/json"
        }
        auth_data = {"email": "customer@email.com", "amount": amount*100,'currency':"NGN","Reference":1111111}
        auth_data = json.dumps(auth_data)
        req = requests.post('https://api.paystack.co/transaction/initialize', headers=auth_headers, data=auth_data)
        response_data = json.loads(req.text)
        paystack_url = response_data['data']['authorization_url']
        
        return redirect(paystack_url)
    
    return render(request, 'dashboard/paystack-payment-page.html', {
        'year':year,
        'customers':customers,
        'amount':amount,
    })

@login_required(login_url="/login_user")
def paystack_payment_callback(request):
    ref = request.args['trxref']
    auth_headers ={
            "Authorization": "Bearer sk_test_7e747d8832ca52dad6639c6f2b7042e10c5fb6eb",
            "Content-Type": "application/json"
        }
    req = requests.get('https://api.paystack.co/transaction/verify/{}'.format(ref), headers=auth_headers)
    tr_data = json.loads(req.text)
    message = tr_data['data']['status']
    amount = tr_data['data']['amount']
    amount = (amount/100)
    amount = "{:.2f}".format(amount)
    tr_id = tr_data['data']['id']

    return render(request, "dashboard/paystack-payment-callback.html",{
        
    })
    
@login_required(login_url="/login_user")
def customer_withdrawal(request):
    if request.method == "POST":
        get_customer_id = request.POST.get('customer_id')
        get_verify_customer_id = request.POST.get('verify_customer_id')
        get_account_number = request.POST.get('account_number')
        get_withdrawal_amount = request.POST.get('withdrawal_amount')
        get_bank_name = request.POST.get('bank_name')
        
        #Validating customer id and verify customer id
        if get_customer_id == get_verify_customer_id:
            #Checking if customer exist with us
            if CustomersDetail.objects.filter(customer_id=get_customer_id):
                get_customer_details = CustomersDetail.objects.filter(customer_id=get_customer_id).values()
                
                #checking if amount to withdraw exist in customer piggy
                get_customer_piggy = CustomerPiggy.objects.get(customer_id=get_customer_id,
                chosen_plan=get_customer_details[0]['chosen_plan'],daily_amount=get_customer_details[0]['daily_amount'],
                month=month, year=year)
                
                #Validating amount avaailable for withdrawal
                if float(get_withdrawal_amount) == get_customer_piggy.amount_available_for_withdrawal():
                    
                    #Checking specified withdrawal date by the admininstration
                    checking_withdrawal_date = AdminAdustableSetting.objects.values()
                    specify_withdrawal_date = checking_withdrawal_date[0]['day_of_withdrawal']
                    if day == int(specify_withdrawal_date):
                        
                        #Working on deducting the withdrwala money from the Ecard Monitor
                        #Get amount deposited on customer's epiggy
                        get_customer_deposited_amount_in_ecard = MonthlyEcardMonitor.objects.filter(customer_id=get_customer_id,
                plan=get_customer_details[0]['chosen_plan'],daily_amount=get_customer_details[0]['daily_amount'],
                month=month, year=year).values()
                        
                        #Checking if Customer has made a withdrawal
                        if get_customer_deposited_amount_in_ecard[0]['amount_deposited'] == 0:
                            return render(request, 'dashboard/customer-withdrawal-page.html', {
                                    'error_message':"Cashout Request Error: This Customer has made a withdrawal for this month.",
                                    "ok":""
                                })
                        else:
                            #Make first withdrawal
                            get_customer_deposited_amount_in_ecard = MonthlyEcardMonitor.objects.filter(customer_id=get_customer_id,
                    plan=get_customer_details[0]['chosen_plan'],daily_amount=get_customer_details[0]['daily_amount'],
                    month=month, year=year).update(amount_deposited=0)
                            
                            #creating Cashout request table for this withdrawal
                            cashout_request_history = CashoutRequest()
                            cashout_request_history.day = day
                            cashout_request_history.month = month
                            cashout_request_history.year = year
                            cashout_request_history.customer_id = get_customer_id
                            cashout_request_history.admin_confirm_2 = "Admin"
                            cashout_request_history.admin_confirm_1 = "Admin"
                            cashout_request_history.transaction_status = "Pending"
                            cashout_request_history.bank_name= get_bank_name.title()
                            cashout_request_history.bank_account_number = get_account_number
                            cashout_request_history.amount_requested = get_withdrawal_amount
                            cashout_request_history.withdrawer_id = "Admin"
                            #cashout_request_history.save()
                            
                            return render(request, 'dashboard/customer-withdrawal-page.html', {
                                'success_message1':"Cashout Request Submitted!!!",
                                'success_message2':"This usually takes 10-25mins.",
                                'error_message':"Withdrawal Amount Error.",
                                "ok":""
                                })
                    else:
                        return render(request, 'dashboard/customer-withdrawal-page.html', {
                            'success_message1':"Alert: Not a withdrawal day.", 
                            'error_message':"", 
                            'success_message2':"Withdrawal Date: "+str(specify_withdrawal_date)+"/"+str(month)+"/"+str(year),       
                            })
                else:
                    return render(request, 'dashboard/customer-withdrawal-page.html', {
                    'error_message':"Withdrawal Amount Error.",
                    "success_message1":"Available Withdrawal Amount forThis Customer:",
                    "success_message2": "NGN "+str(get_customer_piggy.amount_available_for_withdrawal()),
                    "ok":""
                    })
            else:
                return render(request, 'dashboard/customer-withdrawal-page.html', {
                'error_message':"Error: Customer ID doesn't exist. Please recheck ID."
                })
        else:
            return render(request, 'dashboard/customer-withdrawal-page.html', {
                'error_message':"Error: Customer ID doesn't match.",
                "ok":""
    })
    return render(request, 'dashboard/customer-withdrawal-page.html', {
        'error_message':"",
        "success_message1":"",
        "success_message2":"",
        "ok":""
    })
    



@login_required(login_url="/login_user")
def customer_referrals_activities(request):
    customers = CustomersDetail.objects.values()
    referrals = RefferralBonusMonitor.objects.values()
    get_total_days = AdminAdustableSetting.objects.values()
    
    return render(request, 'dashboard/customer-referral-activities.html', {
        'year':year,
        'month':get_month(month),
        'customers':customers,
        'referrals':get_total_days,
        'total_days':get_total_days[0]['maximum_day_of_daily_payment']
    })

@login_required(login_url="/login_user")
def customer_make_complaints(request):
    return render(request, 'dashboard/customer-complaints.html', {
        'year':year,
    })

@login_required(login_url="/login_user")
def customer_Ecard_monitor(request, username):
    #Getting customer details
    customer_detail = CustomersDetail.objects.filter(wallet_phrase=username).values()
    #Double checking if this customer has made any deposit for this month, that's checking for customer's Ecard monitor
    if MonthlyEcardMonitor.objects.filter(customer_id=customer_detail[0]['customer_id']):
        get_customer_monthly_ecard = MonthlyEcardMonitor.objects.filter(customer_id=customer_detail[0]['customer_id']).values()
        get_customer_monthly_ecard[0]['number_of_days']
        num_of_days_completed_by_customer_for_the_month = int(get_customer_monthly_ecard[0]['number_of_days'])
        daily_amount = get_customer_monthly_ecard[0]['daily_amount']
            
        week1 = []
        week2 = []
        week3 = []
        week4 = []
        week5 = []
            
        if num_of_days_completed_by_customer_for_the_month == 1:
            for x in range(0,1):
                if x < 8 and x > 0:
                    week1.append("NGN "+daily_amount)
                if x > 8 and x < 16:
                    week2.append("NGN "+daily_amount)
                if x > 14 and x < 22:
                    week3.append("NGN "+daily_amount)
                if x > 20 and x < 28:
                    week4.append("NGN "+daily_amount)
                if x == 28:
                    week5.append("NGN "+daily_amount)
                    
        elif num_of_days_completed_by_customer_for_the_month == 2:
            for x in range(0,2):
                if x < 8 and x > 0:
                    week1.append("NGN "+daily_amount)
                if x > 8 and x < 16:
                    week2.append("NGN "+daily_amount)
                if x > 14 and x < 22:
                    week3.append("NGN "+daily_amount)
                if x > 20 and x < 28:
                    week4.append("NGN "+daily_amount)
                if x == 28:
                    week5.append("NGN "+daily_amount)
                    
        elif num_of_days_completed_by_customer_for_the_month == 3:
            for x in range(0,3):
                if x < 8 and x > 0:
                    week1.append("NGN "+daily_amount)
                if x > 8 and x < 16:
                    week2.append("NGN "+daily_amount)
                if x > 14 and x < 22:
                    week3.append("NGN "+daily_amount)
                if x > 20 and x < 28:
                    week4.append("NGN "+daily_amount)
                if x == 28:
                    week5.append("NGN "+daily_amount)
                    
        elif num_of_days_completed_by_customer_for_the_month == 4:
            for x in range(0,4):
                if x < 8 and x > 0:
                    week1.append("NGN "+daily_amount)
                if x > 8 and x < 16:
                    week2.append("NGN "+daily_amount)
                if x > 14 and x < 22:
                    week3.append("NGN "+daily_amount)
                if x > 20 and x < 28:
                    week4.append("NGN "+daily_amount)
                if x == 28:
                    week5.append("NGN "+daily_amount)
                    
        elif num_of_days_completed_by_customer_for_the_month == 5:
            for x in range(0,5):
                if x < 8 and x > 0:
                    week1.append("NGN "+daily_amount)
                if x > 8 and x < 16:
                        week2.append("NGN "+daily_amount)
                if x > 14 and x < 22:
                    week3.append("NGN "+daily_amount)
                if x > 20 and x < 28:
                    week4.append("NGN "+daily_amount)
                if x == 28:
                    week5.append("NGN "+daily_amount)
                    
        elif num_of_days_completed_by_customer_for_the_month == 6:
            for x in range(0,6):
                if x < 8 and x > 0:
                    week1.append("NGN "+daily_amount)
                if x > 8 and x < 16:
                    week2.append("NGN "+daily_amount)
                if x > 14 and x < 22:
                    week3.append("NGN "+daily_amount)
                if x > 20 and x < 28:
                    week4.append("NGN "+daily_amount)
                if x == 28:
                    week5.append("NGN "+daily_amount)
                    
        elif num_of_days_completed_by_customer_for_the_month == 7:
            for x in range(0,7):
                if x < 8 and x > 0:
                    week1.append("NGN "+daily_amount)
                if x > 8 and x < 16:
                    week2.append("NGN "+daily_amount)
                if x > 14 and x < 22:
                    week3.append("NGN "+daily_amount)
                if x > 20 and x < 28:
                    week4.append("NGN "+daily_amount)
                if x == 28:
                    week5.append("NGN "+daily_amount)
                    
        elif num_of_days_completed_by_customer_for_the_month == 8:
            for x in range(0,8):
                if x < 8 and x > 0:
                    week1.append("NGN "+daily_amount)
                if x > 8 and x < 16:
                    week2.append("NGN "+daily_amount)
                if x > 14 and x < 22:
                    week3.append("NGN "+daily_amount)
                if x > 20 and x < 28:
                    week4.append("NGN "+daily_amount)
                if x == 28:
                    week5.append("NGN "+daily_amount)
                        
        elif num_of_days_completed_by_customer_for_the_month == 9:
            for x in range(0,9):
                if x < 8 and x > 0:
                    week1.append("NGN "+daily_amount)
                if x > 8 and x < 16:
                    week2.append("NGN "+daily_amount)
                if x > 14 and x < 22:
                    week3.append("NGN "+daily_amount)
                if x > 20 and x < 28:
                    week4.append("NGN "+daily_amount)
                if x == 28:
                    week5.append("NGN "+daily_amount)
                        
        elif num_of_days_completed_by_customer_for_the_month == 10:
            for x in range(0,10):
                if x < 8 and x > 0:
                    week1.append("NGN "+daily_amount)
                if x > 8 and x < 16:
                    week2.append("NGN "+daily_amount)
                if x > 14 and x < 22:
                    week3.append("NGN "+daily_amount)
                if x > 20 and x < 28:
                    week4.append("NGN "+daily_amount)
                if x == 28:
                    week5.append("NGN "+daily_amount)
                        
        elif num_of_days_completed_by_customer_for_the_month == 11:
            for x in range(0,11):
                if x < 8 and x > 0:
                    week1.append("NGN "+daily_amount)
                if x > 8 and x < 16:
                    week2.append("NGN "+daily_amount)
                if x > 14 and x < 22:
                    week3.append("NGN "+daily_amount)
                if x > 20 and x < 28:
                    week4.append("NGN "+daily_amount)
                if x == 28:
                    week5.append("NGN "+daily_amount)
                        
        elif num_of_days_completed_by_customer_for_the_month == 12:
            for x in range(0,12):
                if x < 8 and x > 0:
                    week1.append("NGN "+daily_amount)
                if x > 8 and x < 16:
                    week2.append("NGN "+daily_amount)
                if x > 14 and x < 22:
                    week3.append("NGN "+daily_amount)
                if x > 20 and x < 28:
                    week4.append("NGN "+daily_amount)
                if x == 28:
                    week5.append("NGN "+daily_amount)
                        
        elif num_of_days_completed_by_customer_for_the_month == 13:
            for x in range(0,13):
                if x < 8 and x > 0:
                    week1.append("NGN "+daily_amount)
                if x > 8 and x < 16:
                    week2.append("NGN "+daily_amount)
                if x > 14 and x < 22:
                    week3.append("NGN "+daily_amount)
                if x > 20 and x < 28:
                    week4.append("NGN "+daily_amount)
                if x == 28:
                    week5.append("NGN "+daily_amount)
                        
        elif num_of_days_completed_by_customer_for_the_month == 14:
            for x in range(0,14):
                if x < 8 and x > 0:
                    week1.append("NGN "+daily_amount)
                if x > 8 and x < 16:
                    week2.append("NGN "+daily_amount)
                if x > 14 and x < 22:
                    week3.append("NGN "+daily_amount)
                if x > 20 and x < 28:
                    week4.append("NGN "+daily_amount)
                if x == 28:
                    week5.append("NGN "+daily_amount)
                        
        elif num_of_days_completed_by_customer_for_the_month == 15:
            for x in range(0,15):
                if x < 8 and x > 0:
                    week1.append("NGN "+daily_amount)
                if x > 8 and x < 16:
                    week2.append("NGN "+daily_amount)
                if x > 14 and x < 22:
                    week3.append("NGN "+daily_amount)
                if x > 20 and x < 28:
                    week4.append("NGN "+daily_amount)
                if x == 28:
                    week5.append("NGN "+daily_amount)
                    
        elif num_of_days_completed_by_customer_for_the_month == 16:
            for x in range(0,16):
                if x < 8 and x > 0:
                    week1.append("NGN "+daily_amount)
                if x > 8 and x < 16:
                    week2.append("NGN "+daily_amount)
                if x > 14 and x < 22:
                    week3.append("NGN "+daily_amount)
                if x > 20 and x < 28:
                    week4.append("NGN "+daily_amount)
                if x == 28:
                    week5.append("NGN "+daily_amount)
                        
        elif num_of_days_completed_by_customer_for_the_month == 17:
            for x in range(0,17):
                if x < 8 and x > 0:
                    week1.append("NGN "+daily_amount)
                if x > 8 and x < 16:
                    week2.append("NGN "+daily_amount)
                if x > 14 and x < 22:
                    week3.append("NGN "+daily_amount)
                if x > 20 and x < 28:
                    week4.append("NGN "+daily_amount)
                if x == 28:
                    week5.append("NGN "+daily_amount)
                        
        elif num_of_days_completed_by_customer_for_the_month == 18:
            for x in range(0,18):
                if x < 8 and x > 0:
                    week1.append("NGN "+daily_amount)
                if x > 8 and x < 16:
                    week2.append("NGN "+daily_amount)
                if x > 14 and x < 22:
                    week3.append("NGN "+daily_amount)
                if x > 20 and x < 28:
                    week4.append("NGN "+daily_amount)
                if x == 28:
                    week5.append("NGN "+daily_amount)
                        
        elif num_of_days_completed_by_customer_for_the_month == 19:
            for x in range(0,19):
                if x < 8 and x > 0:
                    week1.append("NGN "+daily_amount)
                if x > 8 and x < 16:
                    week2.append("NGN "+daily_amount)
                if x > 14 and x < 22:
                    week3.append("NGN "+daily_amount)
                if x > 20 and x < 28:
                    week4.append("NGN "+daily_amount)
                if x == 28:
                    week5.append("NGN "+daily_amount)
                        
        elif num_of_days_completed_by_customer_for_the_month == 20:
            for x in range(0,20):
                if x < 8 and x > 0:
                    week1.append("NGN "+daily_amount)
                if x > 8 and x < 16:
                    week2.append("NGN "+daily_amount)
                if x > 14 and x < 22:
                    week3.append("NGN "+daily_amount)
                if x > 20 and x < 28:
                    week4.append("NGN "+daily_amount)
                if x == 28:
                    week5.append("NGN "+daily_amount)
                        
        elif num_of_days_completed_by_customer_for_the_month == 21:
            for x in range(0,21):
                if x < 8 and x > 0:
                    week1.append("NGN "+daily_amount)
                if x > 8 and x < 16:
                    week2.append("NGN "+daily_amount)
                if x > 14 and x < 22:
                    week3.append("NGN "+daily_amount)
                if x > 20 and x < 28:
                    week4.append("NGN "+daily_amount)
                if x == 28:
                    week5.append("NGN "+daily_amount)
                        
        elif num_of_days_completed_by_customer_for_the_month == 22:
            for x in range(0,22):
                if x < 8 and x > 0:
                    week1.append("NGN "+daily_amount)
                if x > 8 and x < 16:
                    week2.append("NGN "+daily_amount)
                if x > 14 and x < 22:
                    week3.append("NGN "+daily_amount)
                if x > 20 and x < 28:
                    week4.append("NGN "+daily_amount)
                if x == 28:
                    week5.append("NGN "+daily_amount)
            
        elif num_of_days_completed_by_customer_for_the_month == 23:
            for x in range(0,23):
                if x < 8 and x > 0:
                    week1.append("NGN "+daily_amount)
                if x > 8 and x < 16:
                    week2.append("NGN "+daily_amount)
                if x > 14 and x < 22:
                    week3.append("NGN "+daily_amount)
                if x > 20 and x < 28:
                    week4.append("NGN "+daily_amount)
                if x == 28:
                    week5.append("NGN "+daily_amount)
            
        elif num_of_days_completed_by_customer_for_the_month == 24:
            for x in range(0,124):
                if x < 8 and x > 0:
                    week1.append("NGN "+daily_amount)
                if x > 8 and x < 16:
                    week2.append("NGN "+daily_amount)
                if x > 14 and x < 22:
                    week3.append("NGN "+daily_amount)
                if x > 20 and x < 28:
                    week4.append("NGN "+daily_amount)
                if x == 28:
                    week5.append("NGN "+daily_amount)
                        
        elif num_of_days_completed_by_customer_for_the_month == 25:
            for x in range(0,25):
                if x < 8 and x > 0:
                    week1.append("NGN "+daily_amount)
                if x > 8 and x < 16:
                    week2.append("NGN "+daily_amount)
                if x > 14 and x < 22:
                    week3.append("NGN "+daily_amount)
                if x > 20 and x < 28:
                    week4.append("NGN "+daily_amount)
                if x == 28:
                    week5.append("NGN "+daily_amount)
            
        elif num_of_days_completed_by_customer_for_the_month == 26:
            for x in range(0,26):
                if x < 8 and x > 0:
                    week1.append("NGN "+daily_amount)
                if x > 8 and x < 16:
                    week2.append("NGN "+daily_amount)
                if x > 14 and x < 22:
                    week3.append("NGN "+daily_amount)
                if x > 20 and x < 28:
                    week4.append("NGN "+daily_amount)
                if x == 28:
                    week5.append("NGN "+daily_amount)
            
        elif num_of_days_completed_by_customer_for_the_month == 27:
            for x in range(0,27):
                if x < 8 and x > 0:
                    week1.append("NGN "+daily_amount)
                if x > 8 and x < 16:
                    week2.append("NGN "+daily_amount)
                if x > 14 and x < 22:
                    week3.append("NGN "+daily_amount)
                if x > 20 and x < 28:
                    week4.append("NGN "+daily_amount)
                if x == 28:
                    week5.append("NGN "+daily_amount)
            
        elif num_of_days_completed_by_customer_for_the_month == 28:
            for x in range(0,28):
                if x < 8 and x > 0:
                    week1.append("NGN "+daily_amount)
                if x > 8 and x < 16:
                    week2.append("NGN "+daily_amount)
                if x > 14 and x < 22:
                    week3.append("NGN "+daily_amount)
                if x > 20 and x < 28:
                    week4.append("NGN "+daily_amount)
                if x == 28:
                    week5.append("NGN "+daily_amount)
            
        elif num_of_days_completed_by_customer_for_the_month == 29:
            for x in range(0,29):
                if x < 8 and x > 0:
                    week1.append("NGN "+daily_amount)
                if x > 8 and x < 16:
                    week2.append("NGN "+daily_amount)
                if x > 14 and x < 22:
                    week3.append("NGN "+daily_amount)
                if x > 20 and x < 28:
                    week4.append("NGN "+daily_amount)
                if x == 28:
                    week5.append("NGN "+daily_amount)
                    
        elif num_of_days_completed_by_customer_for_the_month == 30:
            for x in range(0,30):
                if x < 8 and x > 0:
                    week1.append("NGN "+daily_amount)
                if x > 8 and x < 16:
                    week2.append("NGN "+daily_amount)
                if x > 14 and x < 22:
                    week3.append("NGN "+daily_amount)
                if x > 20 and x < 28:
                    week4.append("NGN "+daily_amount)
                if x == 28:
                    week5.append("NGN "+daily_amount)

        elif num_of_days_completed_by_customer_for_the_month == 31:
            for x in range(0,31):
                if x < 8 and x > 0:
                    week1.append("NGN "+daily_amount)
                if x > 8 and x < 16:
                    week2.append("NGN "+daily_amount)
                if x > 14 and x < 22:
                    week3.append("NGN "+daily_amount)
                if x > 20 and x < 28:
                    week4.append("NGN "+daily_amount)
                if x == 28:
                    week5.append("NGN "+daily_amount)
        return render(request, 'dashboard/e-cards.html', {
            'year':year,
            'week1':week1,
            'week2':week2,
            'week3':week3,
            'week4':week4,
            'week5':week5,
            'success':"Your Ecard for the month of "+get_month(month)+", "+str(year),
        })
    else:
        return render(request, 'dashboard/e-cards.html', {
            'year':year,
            'error':"Oops!!! You haven't made any deposit for the month of "+get_month(month)+", "+str(year),
        })
    
    
def logout_user(request):
    logout(request)
    return redirect('login')