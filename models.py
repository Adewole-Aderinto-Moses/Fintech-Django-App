from django.db import models
from django.contrib.auth.models import AbstractUser
from django.db import models
from datetime import datetime
from django.contrib.auth.models import User
from .utils import*

# Create your models here.
class Accounts(AbstractUser):
    user_status = models.CharField(max_length=100,default=None, null=True)
    
    def __str__(self):
        return self.username+" "+self.first_name+" "+self.last_name+" "+self.password

#Customer details table
class CustomersDetail(models.Model):
    customer_id = models.CharField(max_length=100,default=None, null=True)
    referral_id = models.CharField(max_length=100,default=None, null=True)
    wallet_phrase = models.CharField(max_length=100,default=None, null=True)
    wallet_pin = models.CharField(max_length=100,default=None, null=True)
    fn = models.CharField(max_length=100,default=None, null=True)
    ln = models.CharField(max_length=100,default=None, null=True)
    mdn = models.CharField(max_length=100,default=None, null=True)
    phone = models.IntegerField(default=None, null=True)
    state_of_residence = models.CharField(max_length=100,default=None, null=True)
    user_status = models.CharField(max_length=100,default=None, null=True)
    chosen_plan = models.CharField(max_length=100,default=None, null=True)
    daily_amount = models.IntegerField(default=None, null=True)
    email = models.CharField(max_length=100,default=None, null=True)
#Customer details table
class AdminStaff(models.Model):
    customer_id = models.CharField(max_length=100,default=None, null=True)
    referral_id = models.CharField(max_length=100,default=None, null=True)
    wallet_phrase = models.CharField(max_length=100,default=None, null=True)
    wallet_pin = models.CharField(max_length=100,default=None, null=True)
    fn = models.CharField(max_length=100,default=None, null=True)
    ln = models.CharField(max_length=100,default=None, null=True)
    mdn = models.CharField(max_length=100,default=None, null=True)
    phone= models.IntegerField(default=None, null=True)
    state_of_residence = models.CharField(max_length=100,default=None, null=True)
    user_status = models.CharField(max_length=100,default=None, null=True)
    
    def __str__(self):
        return self.customer_id+" "+self.fn+" "+self.mdn+" "+self.ln+" "+self.referral_id+" "+self.wallet_phrase+" "+self.phone+" "+self.user_satus


class RefferralBonus(models.Model):
    customer_id = models.CharField(max_length=100,default=None, null=True)
    referral_bonus = models.IntegerField(default=None, null=True)
    day = models.CharField(max_length=100,default=None, null=True)
    month = models.CharField(max_length=100,default=None, null=True)
    year = models.CharField(max_length=100,default=None, null=True)
       
    def __str__(self):
        return self.customer_id+" "+str(self.referral_bonus)+self.day+" "+self.month+" "+self.year

class Referral(models.Model):
    customer_id = models.CharField(max_length=100,default=None, null=True)
    referral_id = models.CharField(max_length=100,default=None, null=True)
    chosen_plan = models.CharField(max_length=100,default=None, null=True)
    daily_amount = models.IntegerField(default=None, null=True)
    day = models.CharField(max_length=100,default=None, null=True)
    month = models.CharField(max_length=100,default=None, null=True)
    year = models.CharField(max_length=100,default=None, null=True)
    
    def __str__(self):
        return  self.customer_id+" "+self.referral_id+" "+ self.chosen_plan+" "+str(self.daily_amount)+self.day+" "+self.month+" "+self.year

class RefferralBonusMonitor(models.Model):
    referral_id = models.CharField(max_length=100,default=None, null=True)
    plan = models.CharField(max_length=100,default=None, null=True)
    daily_amount = models.CharField(max_length=100,default=None, null=True)
    deducted_referral_bonus = models.IntegerField(default=None, null=True)
    number_of_days = models.IntegerField(default=None, null=True)
    
    month = models.CharField(max_length=100,default=None, null=True)
    year = models.CharField(max_length=100,default=None, null=True)

#Monthly Ecard
class MonthlyEcardMonitor(models.Model):
    customer_id = models.CharField(max_length=100,default=None, null=True)
    plan = models.CharField(max_length=100,default=None, null=True)
    daily_amount = models.CharField(max_length=100,default=None, null=True)
    amount_deposited = models.IntegerField(default=None, null=True)
    number_of_days = models.IntegerField(default=None, null=True)
    month = models.CharField(max_length=100,default=None, null=True)
    year = models.CharField(max_length=100,default=None, null=True)


class AdminAdustableSetting(models.Model):
    day_of_withdrawal = models.CharField(max_length=100,default=None, null=True)
    maximum_day_of_daily_payment = models.CharField(max_length=100,default=None, null=True)
     

#Transaction Tables
class CustomerPiggy(models.Model):
    customer_id = models.CharField(max_length=100,default=None, null=True)
    chosen_plan = models.CharField(max_length=100,default=None, null=True)
    daily_amount = models.IntegerField(default=0, null=True)
    amount_deposited = models.IntegerField(default=0, null=True)
    amount_withdrawn = models.IntegerField(default=0, null=True)
    referral_bonus = models.IntegerField(default=0, null=True)
    charges_fee = models.IntegerField(default=0, null=True)
    day = models.CharField(max_length=100,default=0, null=True)
    month = models.CharField(max_length=100,default=0, null=True)
    year = models.CharField(max_length=100,default=0, null=True)
       
    def __str__(self):
        return self.customer_id+" "+str(self.amount_deposited)+" "+str(self.amount_withdrawn)+" "+self.day+" "+self.month+" "+self.year

    def amount_available_for_withdrawal(self):
        return withdrawable_amount(self.amount_deposited, self.daily_amount, self.chosen_plan) + self.referral_bonus
        
    
    def charges_fee(self):
       return the_charges(self.amount_deposited, self.daily_amount, self.chosen_plan)
        
    
    
class DailyTransaction(models.Model):
    admin_depositor_id = models.CharField(max_length=100,default=None, null=True)
    customer_id = models.CharField(max_length=100,default=None, null=True)
    amount_deposited = models.IntegerField(default=None, null=True)
    day = models.CharField(max_length=100,default=None, null=True)
    month = models.CharField(max_length=100,default=None, null=True)
    year = models.CharField(max_length=100,default=None, null=True)
    admin_confirm_1 = models.CharField(max_length=100,default=None, null=True)
    admin_confirm_2= models.CharField(max_length=100,default=None, null=True)
    
    
    def __str__(self):
        return self.customer_id+" "+str(self.amount_deposited)+" "+self.day+" "+self.month+" "+self.year+" "+self.admin_confirm_1+" "+self.admin_confirm_2

class TransactionsAlert(models.Model):
    admin_depositor_id = models.CharField(max_length=100,default=None, null=True)
    customer_id = models.CharField(max_length=100,default=None, null=True)
    amount_deposited = models.IntegerField(default=None, null=True)
    day = models.CharField(max_length=100,default=None, null=True)
    month = models.CharField(max_length=100,default=None, null=True)
    year = models.CharField(max_length=100,default=None, null=True)
    admin_confirm_1 = models.CharField(max_length=100,default=None, null=True)
    
    def __str__(self):
        return self.customer_id+" "+str(self.amount_deposited)+" "+self.day+" "+self.month+" "+self.year+" "+self.admin_confirm_1

class DailyLogTransaction(models.Model):
    admin_depositor_id = models.CharField(max_length=100,default=None, null=True)
    customer_id = models.CharField(max_length=100,default=None, null=True)
    daily_amount = models.IntegerField(default=None, null=True)
    plan = models.CharField(max_length=100,default=None, null=True)
    amount_deposited = models.IntegerField(default=None, null=True)
    day = models.CharField(max_length=100,default=None, null=True)
    month = models.CharField(max_length=100,default=None, null=True)
    year = models.CharField(max_length=100,default=None, null=True)
    admin_confirm_1 = models.CharField(max_length=100,default=None, null=True)
    admin_confirm_2 = models.CharField(max_length=100,default=None, null=True)
    transaction_status = models.CharField(max_length=100,default='Pending', null=True)
    

class CashoutRequest(models.Model):
    withdrawer_id = models.CharField(max_length=100,default=None, null=True)
    customer_id = models.CharField(max_length=100,default=None, null=True)
    bank_name = models.CharField(max_length=100,default=None, null=True)
    bank_account_number = models.IntegerField(default=None, null=True)
    amount_requested = models.IntegerField(default=None, null=True)
    day = models.CharField(max_length=100,default=None, null=True)
    month = models.CharField(max_length=100,default=None, null=True)
    year = models.CharField(max_length=100,default=None, null=True)
    admin_confirm_1 = models.CharField(max_length=100,default=None, null=True)
    admin_confirm_2 = models.CharField(max_length=100,default=None, null=True)
    transaction_status = models.CharField(max_length=100,default=None, null=True)
    
    def __str__(self):
        return self.customer_id+" "+str(self.amount_requested)+" "+self.day+" "+self.month+" "+self.year+" "+self.admin_confirm_1+" "+self.admin_confirm_1


class Cashout(models.Model):
    withdrawer_id = models.CharField(max_length=100,default=None, null=True)
    customer_id = models.CharField(max_length=100,default=None, null=True)
    amount_requested = models.IntegerField(default=None, null=True)
    day = models.CharField(max_length=100,default=None, null=True)
    month = models.CharField(max_length=100,default=None, null=True)
    year = models.CharField(max_length=100,default=None, null=True)
    admin_confirm_1 = models.CharField(max_length=100,default=None, null=True)
    admin_confirm_2 = models.CharField(max_length=100,default=None, null=True)
    
    def __str__(self):
        return self.customer_id+" "+str(self.amount_requested)+" "+self.day+" "+self.month+" "+self.year+" "+self.admin_confirm_1+" "+self.admin_confirm_1

class Message(models.Model):
    message_header = models.CharField(max_length=100,default=None, null=True)
    message_body = models.CharField(max_length=100,default=None, null=True)

    def __str__(self):
        return self.message_header+" "+self.message_body

class CustomerComplaint(models.Model):
    customer_id = models.CharField(max_length=100,default=None, null=True)
    complaint_header = models.CharField(max_length=100,default=None, null=True)
    complaint_body = models.CharField(max_length=100,default=None, null=True)
    date = models.CharField(max_length=100,default=None, null=True)

    def __str__(self):
        return self.customer_id+" "+self.complaint_header+" "+self.complaint_body+" "+self.date

class CustomerComplaintResponse(models.Model):
    customer_id = models.CharField(max_length=100,default=None, null=True)
    reply_header = models.CharField(max_length=100,default=None, null=True)
    reply_body = models.CharField(max_length=100,default=None, null=True)
    date = models.CharField(max_length=100,default=None, null=True)

    def __str__(self):
        return self.customer_id+" "+self.complaint_header+" "+self.complaint_body+" "+self.date

class BronzePlan(models.Model):
    daily_amounts = models.IntegerField(default=None, null=True)
    referral_bonus = models.IntegerField(default=None, null=True)
    monthly_deduction = models.IntegerField(default=None, null=True)

    def __str__(self):
        return str(self.daily_amounts)+" "+str(self.referral_bonus)+" "+str(self.deduction_amount)

class GoldPlan(models.Model):
    daily_amounts = models.IntegerField(default=None, null=True)
    referral_bonus = models.IntegerField(default=None, null=True)
    monthly_deduction = models.IntegerField(default=None, null=True)

    def __str__(self):
        return str(self.daily_amounts)+" "+str(self.referral_bonus)+" "+str(self.deduction_amount)

class PlatinumPlan(models.Model):
    daily_amounts = models.IntegerField(default=None, null=True)
    referral_bonus = models.IntegerField(default=None, null=True)
    monthly_deduction = models.IntegerField(default=None, null=True)

    def __str__(self):
        return str(self.daily_amounts)+" "+str(self.referral_bonus)+" "+str(self.deduction_amount)

class WithdrawalAlertMessage(models.Model):
    withdrawal_id = models.CharField(max_length=100,default=None, null=True)
    customer_id = models.CharField(max_length=100,default=None, null=True)
    withdrawal_header = models.CharField(max_length=100,default=None, null=True)
    withdrawal_body = models.CharField(max_length=100,default=None, null=True)
    date = models.CharField(max_length=100,default=None, null=True)

    def __str__(self):
        return self.withdrawal_id+" "+self.customer_id+" "+self.withdrawal_header+" "+self.withdrawal_body+" "+self.date
