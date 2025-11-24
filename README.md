# 📚 Django Bibliotheksmanagementsystem 
 
//img.shields.io/badge/Django-5.2-green) 
//img.shields.io/badge/Django0REST0Framework-3.15-blue) 
//img.shields.io/badge/Python-3.8B-yellow) 
//img.shields.io/badge/PostgreSQL-Ready-blue) 
 
## 🏗️ Projektübersicht 
Ein vollständiges und professionelles Bibliotheksmanagementsystem entwickelt mit **Django** und **Django REST Framework**. 
 
## ✨ Hauptfeatures 
 
### 👥 Benutzerverwaltung 
- ✅ **Custom User Model** mit Email als Benutzername 
- ✅ **JWT Authentifizierung** mit Djoser 
- ✅ **Sichere Passwort-Hashing** 
- ✅ **Benutzerrollen und Berechtigungen** 
 
### 📚 Buchmanagement 
- ✅ **Vollständige CRUD-Operationen** für Bücher 
- ✅ **Autoren- und Verlagverwaltung** 
- ✅ **Genre-Kategorisierung** 
- ✅ **Erweiterte Suche und Filterung** 
- ✅ **Bild-Upload für Buchcover** 
 
### 🔄 Ausleihsystem 
- ✅ **Ausleihhistorie verfolgen** 
- ✅ **Automatische Rückgabefristen** 
- ✅ **Verlängerungsfunktion** 
- ✅ **Überfällige Ausleihen verwalten** 
 
### 📅 Reservierungssystem 
- ✅ **Online-Buchreservierung** 
- ✅ **Wartelisten-Management** 
- ✅ **Automatische Benachrichtigungen** 
 
### 🌐 RESTful APIs 
- ✅ **Vollständige API-Endpoints** 
- ✅ **Django REST Framework** 
- ✅ **API-Dokumentation** 
- ✅ **Filterung und Paginierung** 
 
## 📁 Projektstruktur 
 
``` 
django-library-management/ 
├── 📁 src/                           # Django Quellcode 
│   ├── 📁 core/                      # Benutzerverwaltung 
│   ├── 📁 library/                   # Haupt-Bibliotheks-App 
│   ├── 📁 library_project/           # Projekteinstellungen 
│   ├── 📄 manage.py                  # Django Management 
│   └── 📄 requirements.txt           # Python Abhängigkeiten 
├── 📁 documentation/                 # Projektdokumentation 
│   ├── 📄 api-endpoints.md           # API Dokumentation 
│   ├── 📄 installation-guide.md      # Installationsanleitung 
│   └── 📄 models-diagram.md          # Datenbankmodell 
├── 📁 scripts/                       # Hilfsskripte 
│   ├── 📄 seed_database.py           # Testdaten generieren 
│   └── 📄 setup_environment.sh       # Environment Setup 
├── 📁 tests/                         # Unit Tests 
├── 📁 .github/                       # GitHub Configurations 
├── 📄 .gitignore                     # Git Ignore Rules 
├── 📄 README.md                      # Diese Datei 
├── 📄 LICENSE                        # MIT Lizenz 
└── 📄 setup.cfg                      # Projektkonfiguration 
``` 
 
## 🚀 Schnellstart 
 
### Voraussetzungen 
- Python 3.8 oder höher 
- pip (Python Package Manager) 
- Git 
 
### Installation 
 
```bash 
# 1. Repository klonen 
git clone https://github.com/username/django-library-management.git 
cd django-library-management 
 
# 2. Virtual Environment erstellen 
python -m venv venv 
source venv/bin/activate  # Linux/Mac 
# oder 
venv\Scripts\activate     # Windows 
 
# 3. Abhängigkeiten installieren 
cd src 
pip install -r requirements.txt 
 
# 4. Datenbank einrichten 
python manage.py migrate 
 
# 5. Superuser erstellen (optional) 
python manage.py createsuperuser 
 
# 6. Entwicklungsserver starten 
python manage.py runserver 
``` 
 
## 🌐 API Endpoints 
 
### Authentifizierung 
- `POST /auth/users/` - Benutzer registrieren 
- `POST /auth/jwt/create/` - JWT Token erhalten 
- `POST /auth/jwt/refresh/` - Token aktualisieren 
 
### Bücherverwaltung 
- `GET /api/books/` - Bücherliste abrufen 
- `POST /api/books/` - Neues Buch erstellen 
- `GET /api/books/{id}/` - Buchdetails abrufen 
- `PUT /api/books/{id}/` - Buch aktualisieren 
- `DELETE /api/books/{id}/` - Buch löschen 
 
### Ausleihverwaltung 
- `GET /api/loans/` - Ausleihhistorie 
- `POST /api/loans/` - Neue Ausleihe erstellen 
- `PATCH /api/loans/{id}/` - Ausleihe aktualisieren 
 
## 🗃️ Datenbankmodell 
 
### Hauptmodelle 
- **Book** - Bücher mit allen Metadaten 
- **Author** - Autoreninformationen 
- **Publisher** - Verlagdetails 
- **Genre** - Buchkategorien 
- **Member** - Bibliotheksmitglieder 
- **Loan** - Ausleihhistorie 
- **Reservation** - Buchreservierungen 
 
## 🛠️ Technologien 
 
### Backend 
- **Django 5.2** - Web Framework 
- **Django REST Framework** - API Entwicklung 
- **Django Filter** - Erweiterte Filterung 
- **Djoser** - Authentifizierung 
- **Simple JWT** - JWT Tokens 
 
### Datenbank 
- **SQLite** - Entwicklung (Standard) 
- **PostgreSQL** - Produktion (Empfohlen) 
 
### Entwicklung 
- **Django Debug Toolbar** - Debugging 
- **pytest** - Testing 
 
## 📊 Features im Detail 
 
### 🔍 Erweiterte Suche 
- Volltextsuche in Buchtiteln und Beschreibungen 
- Filterung nach Autor, Verlag, Genre 
- Veröffentlichungsdatum Range 
- Verfügbarkeitsstatus 
 
- Ausleihstatistiken 
- Beliebte Bücher 
- Mitgliederaktivität 
- Überfällige Ausleihen 
 
### 🔐 Sicherheit 
- JWT-basierte Authentifizierung 
- Rolle-basierte Berechtigungen 
- CSRF Protection 
- SQL Injection Prevention 
 
## 👨‍💻 Entwickler 
 
**Alireza Gholamipour** 
- Spezialisiert auf Backend-Development und APIs 
- Portfolio: alireza-cv.xyz 
- Bewerbung für Ausbildung als Anwendungsentwickler in Deutschland 
 
## 📄 Lizenz 
MIT License - Siehe [LICENSE](LICENSE) Datei für Details. 
 
--- 
 
*Dieses Projekt demonstriert umfassende Django-Kenntnisse und ist ideal für Bewerbungen in der IT-Branche.* 
