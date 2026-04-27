PawCare – Smart Pet Healthcare System

PawCare is a full-stack pet healthcare platform designed to help pet owners and veterinarians manage pet health efficiently.
It provides AI-powered disease prediction, diet guidance, appointment management, and medical tracking all in one place.

FEATURES:
(A)Pet Owner
Register & Login (JWT Authentication)
Add & manage pets
Book appointments with vets
View vaccination schedules
Track medical records
Get diet recommendations 
AI chatbot
View billing & invoices

(B)Veterinarian
Role-based login
View all patients
Manage appointments
Add medical records
Add vaccinations
Generate invoices

AI & ML FEATURES:
Disease prediction using symptoms
Frequency matching + ML models (CatBoost / sklearn)
Diet recommendation engine
Emergency detection alerts
Food safety checker

TECH STACK:
(A)Frontend:
HTML
CSS
JavaScript

(B)Backend:
Flask
Flask-JWT-Extended (Authentication)
Flask-CORS

(c)Database:
MongoDB

(D)Machine Learning:
Scikit-learn
CatBoost
Pandas
NumPy

PROJECT STRUCTURE:
PawCare/
│
├── backend/
│   ├── app.py
│   ├── extensions.py
│   ├── mongo_config.py
│   ├── routes/
│   ├── services/
│   ├── ml/
│   │   ├── predictor.py
│   │   ├── animal_models.pkl
│   │   └── mlb.pkl
│   ├── diet/
│
├── frontend/
│   ├── html files
│   ├── css/
│   ├── js/
│   ├── images/
│
├── dataset/
├── requirements.txt
└── README.md


AUTHENTICATION:
JWT-based authentication
Role-based access:
Pet Owner
Veterinarian

SCREENSHOTS:
![add_pet](screenshots/add_pet.jpeg)
![billing](screenshots/billing.jpeg)
![chatbot](screenshots/chatbot.png)
![chatbot2](screenshots/chatbot2.png)
![diet](screenshots/diet.jpeg)
![home](screenshots/home.jpg)
![patients](screenshots/load_patients.jpg)
![loading](screenshots/loading.jpeg)
![login](screenshots/login.jpeg)
![medical](screenshots/medical.jpeg)
![notifications](screenshots/notifications.jpg)
![vet_vaccine](screenshots/vaccination_vet.jpg)
![vet_app](screenshots/vet_appointments.jpg)
![vet_dashboard](screenshots/vet_dashboard.jpg)


Future Improvements
Mobile app (Android APK) 
Real-time chat with vet 
Payment gateway integration 
Cloud deployment 

AUTHOR
Pragnya V

CONCLUSION
PawCare is a complete AI-powered pet healthcare system combining machine learning with full-stack development to improve pet care and veterinary management.