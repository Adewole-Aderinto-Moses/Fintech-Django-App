from django.contrib import admin

from .models import *

# Register your models here.

#All Accounts Admin
@admin.register(Accounts)
class AccountAdmin(admin.ModelAdmin):
    list_display = ('username','first_name', 'last_name', 'password','email','user_status')
#Customers Details Admin

@admin.register(CustomersDetail)
class CustomersDetailAdmin(admin.ModelAdmin):
    list_display = ('wallet_phrase','wallet_pin','customer_id',
                    'referral_id', 'fn', 'mdn', 'ln', 'phone',
                    'state_of_residence', 'user_status','chosen_plan', 'daily_amount','email')
    
@admin.register(AdminStaff)
class AcademicSessionAdmin(admin.ModelAdmin):
    list_display = ('wallet_phrase','wallet_pin','customer_id',
                    'referral_id', 'fn', 'mdn', 'ln', 'phone',
                    'state_of_residence', 'user_status')

@admin.register(DailyLogTransaction)
class DailyLogTransactionAdmin(admin.ModelAdmin):
    list_display = ('customer_id','amount_deposited','plan','daily_amount','day',
                    'month', 'year','admin_confirm_1', 'admin_confirm_2',"transaction_status")

@admin.register(TransactionsAlert)
class TransactionsAlertAdmin(admin.ModelAdmin):
    list_display = ('admin_depositor_id','amount_deposited','day',
                    'month', 'year','admin_confirm_1')

@admin.register(CustomerPiggy)
class CustomerPiggyAdmin(admin.ModelAdmin):
    list_display = ('customer_id','chosen_plan','daily_amount','amount_deposited','charges_fee','amount_available_for_withdrawal','amount_withdrawn','referral_bonus',
                    'day','month', 'year')


@admin.register(Referral)
class ReferralAdmin(admin.ModelAdmin):
    list_display = ('customer_id','referral_id','chosen_plan', 'daily_amount',
                    'month', 'year')


@admin.register(RefferralBonusMonitor)
class RefferralBonusMonitorAdmin(admin.ModelAdmin):
    list_display = ('referral_id','plan', 'daily_amount','number_of_days','deducted_referral_bonus',
                    'month', 'year')

@admin.register(MonthlyEcardMonitor)
class MonthlyEcardMonitorAdmin(admin.ModelAdmin):
    list_display = ('customer_id','plan', 'daily_amount','amount_deposited','number_of_days',
                    'month', 'year')
    
@admin.register(AdminAdustableSetting)
class AdminAdustableSettingAdmin(admin.ModelAdmin):
    list_display = ('day_of_withdrawal', 'maximum_day_of_daily_payment')

@admin.register(DailyTransaction)
class DailyTransactionAdmin(admin.ModelAdmin):
    list_display = ('admin_depositor_id','amount_deposited','day',
                    'month', 'year','admin_confirm_1', 'admin_confirm_2')

@admin.register(CashoutRequest)
class CashoutRequestAdmin(admin.ModelAdmin):
    list_display = ('withdrawer_id','customer_id','bank_account_number','bank_name','amount_requested','day',
                    'month', 'year','admin_confirm_1','transaction_status')

@admin.register(Cashout)
class CashoutAdmin(admin.ModelAdmin):
    list_display = ('withdrawer_id','customer_id','amount_requested','day',
                    'month', 'year','admin_confirm_1')

@admin.register(Message)
class MessageAdmin(admin.ModelAdmin):
    list_display = ('message_header', 'message_body')

@admin.register(CustomerComplaint)
class CustomerComplaintAdmin(admin.ModelAdmin):
    list_display = ('customer_id', 'complaint_body', 'complaint_body', 'date')

@admin.register(CustomerComplaintResponse)
class CustomerComplaintResponseAdmin(admin.ModelAdmin):
    list_display = ('customer_id', 'reply_body', 'reply_body', 'date')

@admin.register(BronzePlan)
class BronzePlanAdmin(admin.ModelAdmin):
    list_display = ('daily_amounts', 'referral_bonus', 'monthly_deduction')

@admin.register(GoldPlan)
class GoldPlanAdmin(admin.ModelAdmin):
    list_display = ('daily_amounts', 'referral_bonus', 'monthly_deduction')

@admin.register(PlatinumPlan)
class PlatinumPlanAdmin(admin.ModelAdmin):
    list_display = ('daily_amounts', 'referral_bonus', 'monthly_deduction')

@admin.register(WithdrawalAlertMessage)
class WithdrawalAlertMessageAdmin(admin.ModelAdmin):
    list_display = ('withdrawal_id', 'customer_id', 'withdrawal_header', 'withdrawal_body', 'date')