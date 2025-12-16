import pandas as pd
import csv
from datetime import datetime
from data_entry import get_amount , get_category , get_date , get_description


class CSV:
     FORMAT = '%d-%m-%Y'
     CSV_FILE = 'finance_data.csv'
     columns = ['date','amount','category','description']

     @classmethod
     def initialize_csv(cls):
          try:
               pd.read_csv(cls.CSV_FILE)
          except FileNotFoundError:
               df = pd.DataFrame(columns = ['date','amount','category','description'])
               df.to_csv(cls.CSV_FILE , index = False)

     @classmethod
     def add_entry(cls,date,amount,category,description):
          new_entry = {
               'date': date,
               'amount':amount,
               'category':category,
               'description':description
          }
          with open(cls.CSV_FILE , 'a' , newline='') as csvfile:
               writer = csv.DictWriter(csvfile , fieldnames = cls.columns)
               writer.writerow(new_entry)
               print('Entry added successfully')

     @classmethod
     def get_transactions(cls , start_date , end_date):
          df = pd.read_csv(cls.CSV_FILE)
          df['date'] = pd.to_datetime(df['date'] , cls.FORMAT)
          start_date = datetime.strptime(start_date , cls.FORMAT)
          end_date = datetime.strptime(end_date , cls.FORMAT)
          mask = df['date']>=start_date & df['date']<=end_date
          filtered_df = df.loc[mask]
          if filtered_df.empty :
               print('No transaction found in given date range')

          else :
               print(
                    f'(transaction from {start_date.strftime(cls.FORMAT)} to {end_date.strftime(cls.FORMAT)})'
               )
               print(
                    filtered_df.to_string(
                         index=False , formatters={'date': lambda x:x.strftime(cls.FORMAT)}
                    )
               )
               total_income = filtered_df[filtered_df['category']=='Income']['amount'].sum()
               total_expense = filtered_df[filtered_df['category']=='expense']['ampunt'].sum()
               print('\nSummary:')
               print(f'Total Income: ${total_income:.2f}') 
               print('f total_expense: ${total_expense:.2f}')
               print(f'Net savings: ${(total_income-total_expense):2f}')

          return filtered_df

          

def add():
     CSV.initialize_csv()
     date = get_date('Enter the date of transaction', allow_default=True)
     amount = get_amount()
     category=get_category()
     description = get_description()
     CSV.add_entry(date , amount , category , description)


CSV.get_transactions('01-01-2023' , '30-07-2024')



