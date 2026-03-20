import pandas as pd
from django.core.management.base import BaseCommand
from student.models import Student
import os
from django.conf import settings


class Command(BaseCommand):
    help = 'Import student from csv file'
    def handle(self, *args, **kwargs):
        #Path to the 'data' folder
        data_dir = os.path.join(settings.BASE_DIR, 'data')

        #Create the full path to the csv file   
        csv_file_path = os.path.join(data_dir, 'sample.csv')
        try:
            #Load csv file to DataFrame
            df = pd.read_csv(csv_file_path)

            #Fill missing values
            df['name'] = df['name'].fillna(value='Unknown')
            df['age'] = df['age'].ffill()
            df['city'] = df['city'].fillna(value='Unknown')
            df['fees'] = 5000

            # SAVE FEES BACK TO CSV 
            df.to_csv(csv_file_path, index=False)
        except FileNotFoundError:
            print('CSV file not found')
        
        #Iterating in that pandas df and storing in django db
        for _,row in df.iterrows():
            Student.objects.update_or_create(
                name = row['name'],
                age = row['age'],
                city = row['city'],
                defaults={'fees': row['fees']}
            )
        self.stdout.write(self.style.SUCCESS(
            'Successfully imported students.' ))
        