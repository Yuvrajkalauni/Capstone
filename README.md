# Study Planner — CS50 Final Project

## Project Overview

Study Planner is a web-based application built using Django and JavaScript, designed to help students track their study activities, manage subjects, and analyze their study habits over time. The project allows users to register and log in securely, add subjects they are studying, log study sessions specifying the subject, duration, and date, and visualize their cumulative study time using dynamic charts. The system is fully mobile-responsive and provides an intuitive interface for both desktop and mobile users.

This application was built with both backend and frontend engineering principles in mind. On the backend, Django handles authentication, relational database management, and aggregation of study session data. On the frontend, JavaScript and Chart.js render interactive bar charts that allow users to quickly understand their study distribution among different subjects. The combination of secure authentication, relational modeling, dynamic frontend charts, and responsive design makes this application both practical and complex, demonstrating the application of full-stack development concepts.


## Distinctiveness and Complexity

This project is distinctly different from prior CS50 projects such as social networks or e-commerce applications. Unlike those, Study Planner is a **personal productivity and analytics tool**, focusing on data aggregation and visualization for individual users’ study habits. It is not simply a CRUD application: it involves relational modeling between users, subjects, and study sessions; data aggregation to calculate total study time per subject; and dynamic frontend visualizations with Chart.js.

The complexity arises from several factors:

1. **Authentication and Authorization:** Only registered users can log in, view their dashboard, add subjects, or log study sessions. Django's built-in authentication system was customized to provide a signup page, login, and secure logout that redirects users to the login page.
   
2. **Data Modeling:** The application uses one-to-many relationships: a user can have multiple subjects, and each subject can have multiple study sessions. This relational structure ensures data integrity and personalized experiences for each user.

3. **Analytics and Visualization:** Study session data is aggregated on the server side and passed to the frontend using JSON. Chart.js is used to render responsive bar charts showing total minutes studied per subject. This demonstrates integration of backend data processing with interactive frontend components.

4. **Responsive Design:** All pages, including dashboards, forms, and analytics charts, adapt to mobile and desktop devices, ensuring usability across platforms.

5. **User Experience:** Seamless transitions between login, signup, dashboard, adding subjects, adding sessions, and analytics pages enhance user engagement. Security considerations are maintained by protecting views with `@login_required` decorators.

Overall, this project reflects **full-stack engineering skills**, including secure user authentication, database modeling, server-side processing, frontend JavaScript integration, and responsive UI design.

---

## File Structure and Content

- `studyplanner/` — Django project folder containing settings, URLs, and WSGI configuration.
  - `settings.py` — project configuration, including installed apps, templates, and database settings.
  - `urls.py` — route configuration for admin, planner app, and authentication endpoints.
- `planner/` — Django app managing subjects, study sessions, and analytics.
  - `models.py` — defines `Subject` and `StudySession` models with relational fields.
  - `views.py` — contains views for dashboard, adding subjects, adding sessions, analytics, signup, and authentication handling.
  - `urls.py` — routes within the planner app for dashboard, analytics, add session, add subject, and signup.
  - `templates/` — HTML templates for all pages, including `base.html`, `dashboard.html`, `add_subject.html`, `add_session.html`, `analytics.html`, and `signup.html`.
- `db.sqlite3` — SQLite database storing users, subjects, and sessions.
- `manage.py` — Django command-line utility.
- `requirements.txt` — Python dependencies (Django, etc.)
- `README.md` — project documentation.

---

## How to Run the Application

1. Clone the repository.
2. Navigate to the project folder.
3. Create and activate a virtual environment:
   ```bash
   python -m venv venv
   venv\Scripts\activate  # Windows
   source venv/bin/activate  # Mac/Linux
4. Install dependencies: pip install -r requirements.txt
5. Run datebase migrations:python manage.py makemigrations
                           python manage.py migrate
6. Create a superuser: python manage.py createsuperuser
7. Run the server: python manage.py runserver
8. Open browser at http://127.0.0.1:8000/

---

## Additional Notes

JavaScript is used only for frontend analytics charts (Chart.js).

Security is handled with Django’s authentication system and @login_required decorators to protect user-specific data.

Mobile responsiveness ensures usability across devices.
