import os 
import django 
 
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'library_project.settings') 
django.setup() 
 
from library.models import Book, Author, Publisher, Genre 
 
print(\"🌱 Seeding database with sample data...\") 
