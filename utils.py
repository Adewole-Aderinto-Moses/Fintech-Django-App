import random 
from .models import*

#Generating Customer ID
def customer_id():
    id = random.randint(11111,99999)
    return id


#Deducing the month of the year

def get_month(month):
    months = ['', 'January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November','December']
    return months[int(month)]

#Calculating monthly charges
def the_charges(deposited,daily_amount,plan):
    if plan == 'Bronze' and daily_amount == 500:
        total_charges = deposited*2/100
        return total_charges
    
    if plan == 'Bronze' and daily_amount == 1000:
        total_charges = deposited*1.8/100
        return total_charges
    
    if plan == 'Bronze' and daily_amount == 1500:
        total_charges = deposited*1.6/100
        return total_charges
    
    if plan == 'Gold' and daily_amount == 2000:
        total_charges = deposited*0.3/100
        return total_charges
    
    if plan == 'Gold' and daily_amount == 2500:
        total_charges = deposited*0.29/100
        return total_charges
    
    if plan == 'Gold' and daily_amount == 3000:
        total_charges = deposited*0.28/100
        return total_charges
    
    if plan == 'Gold' and daily_amount == 3500:
        total_charges = deposited*0.27/100
        return total_charges
    
    if plan == 'Gold' and daily_amount == 4000:
        total_charges = deposited*0.26/100
        return total_charges
    
    if plan == 'Gold' and daily_amount == 4500:
        total_charges = deposited*0.25/100
        return total_charges
    
    if plan == 'Gold' and daily_amount == 5000:
        total_charges = deposited*0.24/100
        return total_charges
    
    if plan == 'Gold' and daily_amount == 5500:
        total_charges = deposited*0.23/100
        return total_charges
    
    if plan == 'Gold' and daily_amount == 6000:
        total_charges = deposited*0.22/100
        return total_charges
    
    if plan == 'Gold' and daily_amount == 6500:
        total_charges = deposited*0.21/100
        return total_charges
    
    if plan == 'Gold' and daily_amount == 7000:
        total_charges = deposited*0.2/100
        return total_charges
    
    if plan == 'Gold' and daily_amount == 7500:
        total_charges = deposited*0.19/100
        return total_charges
    
    if plan == 'Gold' and daily_amount == 8000:
        total_charges = deposited*0.18/100
        return total_charges
    
    if plan == 'Gold' and daily_amount == 8500:
        total_charges = deposited*0.17/100
        return total_charges
    
    if plan == 'Gold' and daily_amount == 9000:
        total_charges = deposited*0.16/100
        return total_charges
    
    if plan == 'Gold' and daily_amount == 9500:
        total_charges = deposited*0.15/100
        return total_charges
    
    if plan == 'Platinum' and daily_amount >= 10000:
        total_charges = deposited*0.12/100
        return total_charges
    else:
        return 0

def withdrawable_amount(deposited, daily_amount, plan):
    return deposited - the_charges(deposited, daily_amount, plan)

#Calculating referral monthly referral bonuses for each customer
def the_monthly_referral_bonus(daily_amount,plan):
    if plan == 'Bronze' and daily_amount == 500:
        monthly_referral_bonus = 50
        return monthly_referral_bonus
    
    if plan == 'Bronze' and daily_amount == 1000:
        monthly_referral_bonus = 60
        return monthly_referral_bonus
    
    if plan == 'Bronze' and daily_amount == 1500:
        monthly_referral_bonus = 70
        return monthly_referral_bonus
    
    if plan == 'Gold' and daily_amount == 2000:
        monthly_referral_bonus = 80
        return monthly_referral_bonus
    
    if plan == 'Gold' and daily_amount == 2500:
        monthly_referral_bonus = 90
        return monthly_referral_bonus
    
    if plan == 'Gold' and daily_amount == 3000:
        monthly_referral_bonus = 100
        return monthly_referral_bonus
    
    if plan == 'Gold' and daily_amount == 3500:
        monthly_referral_bonus = 110
        return monthly_referral_bonus
    
    if plan == 'Gold' and daily_amount == 4000:
        monthly_referral_bonus = 120
        return monthly_referral_bonus
    
    if plan == 'Gold' and daily_amount == 4500:
        monthly_referral_bonus = 130
        return monthly_referral_bonus
    
    if plan == 'Gold' and daily_amount == 5000:
        monthly_referral_bonus = 140
        return monthly_referral_bonus
    
    if plan == 'Gold' and daily_amount == 5500:
        monthly_referral_bonus = 150
        return monthly_referral_bonus
    
    if plan == 'Gold' and daily_amount == 6000:
        monthly_referral_bonus = 160
        return monthly_referral_bonus
    
    if plan == 'Gold' and daily_amount == 6500:
        monthly_referral_bonus = 170
        return monthly_referral_bonus
    
    if plan == 'Gold' and daily_amount == 7000:
        monthly_referral_bonus = 180
        return monthly_referral_bonus
    
    if plan == 'Gold' and daily_amount == 7500:
        monthly_referral_bonus = 190
        return monthly_referral_bonus
    
    if plan == 'Gold' and daily_amount == 8000:
        monthly_referral_bonus = 200
        return monthly_referral_bonus
    
    if plan == 'Gold' and daily_amount == 8500:
        monthly_referral_bonus = 210
        return monthly_referral_bonus
    
    if plan == 'Gold' and daily_amount == 9000:
        monthly_referral_bonus = 220
        return monthly_referral_bonus
    
    if plan == 'Gold' and daily_amount == 9500:
        monthly_referral_bonus = 230
        return monthly_referral_bonus
    
    if plan == 'Platinum' and daily_amount >= 10000:
        monthly_referral_bonus = 240
        return monthly_referral_bonus

#Checking customer valid amount for deposit
def check_deposit_amount(deposit_amount, plan, daily_amount):
    if plan == "Bronze":
        if deposit_amount % daily_amount == 0:
            return deposit_amount
        else:
            return "Depositing amount: "+str(deposit_amount)+" does'nt conform with the "+plan+" policies."
    elif plan == "Gold":
        if deposit_amount % daily_amount == 0:
            return deposit_amount
        else:
            return "Depositing amount: "+str(deposit_amount)+" does'nt conform with the "+plan+" policies."
    elif plan == "Platinum":
        if deposit_amount % daily_amount == 0:
            return deposit_amount
        else:
            return "Depositing amount: "+str(deposit_amount)+" does'nt conform with the "+plan+" policies."
        

#Calculating month of the year
def get_month(day):
    months = ['','January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December']
    return months[day]