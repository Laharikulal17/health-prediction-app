Health Prediction Application
Overview
The Health Prediction Application is a full-stack web application developed to manage patient health records and predict potential health risks based on blood test parameters.
The application enables healthcare personnel to maintain patient information, perform health risk assessments using a machine learning model, and generate health-related remarks automatically based on prediction results.
The project was developed as part of an AI/ML evaluation task and demonstrates skills in frontend development, backend development, database management, machine learning integration, data validation, and application design.

Problem Statement
Healthcare professionals often need to analyze multiple blood test parameters to identify potential health risks. Manual assessment can be time-consuming and prone to inconsistencies.
This application provides a centralized system for storing patient records and generating health risk predictions based on blood test values, thereby assisting in preliminary health screening.

Technologies Used
Frontend
* Vue.js 3
* Bootstrap 5
* Axios

Backend
* Python
* Flask
* Flask-SQLAlchemy

Database
* SQLite

Machine Learning
* Scikit-Learn
* Pickle Model Serialization

Data Visualization
* Chart.js

Version Control
* Git
* GitHub

System Features
Patient Management
* Create patient records
* View patient records
* Update patient information
* Delete patient records

Health Prediction
* Predict health risk based on:

  * Glucose
  * Haemoglobin
  * Cholesterol
* Categorize patients into:

  * High Risk
  * Moderate Risk
  * Low Risk

Automated Remarks Generation
* Generate health-related remarks automatically based on prediction results.

Dashboard Analytics
* Total Patients
* High Risk Patients
* Moderate Risk Patients
* Low Risk Patients
* Average Glucose Level
* Average Cholesterol Level
* Average Haemoglobin Level

Search and Filtering
* Search patients by name
* Filter patients by risk category

 Data Export
* Export patient records to CSV format

 User Experience Enhancements
* Risk visualization using progress indicators
* Interactive dashboard charts
* Activity tracking
* Dark mode support
* Responsive user interface

 Data Validation
The application implements validation rules to ensure data quality:
* Full Name is mandatory
* Name cannot contain numeric values
* Valid email format is required
* Date of Birth cannot be a future date
* Blood test values must be numeric
* Mandatory field validation before submission

Machine Learning Integration
A custom machine learning model was developed using Scikit-Learn.

Input Features
* Glucose
* Haemoglobin
* Cholesterol

Prediction Output
* High Risk
* Moderate Risk
* Low Risk

The prediction result is automatically stored and displayed within the application together with generated remarks.

Database Design
Patient information is stored in a SQLite database using SQLAlchemy ORM.

Patient Attributes
* Full Name
* Date of Birth
* Email Address
* Glucose
* Haemoglobin
* Cholesterol
* Prediction Result
* Remarks

The database provides persistent storage and supports all CRUD operations.

Requirement Mapping

| Requirement        | Implementation                         |
| ------------------ | -------------------------------------- |
| CRUD Operations    | Implemented using Flask API and Vue.js |
| User Interface     | Responsive Vue.js and Bootstrap UI     |
| Data Validation    | Client-side and server-side validation |
| Persistent Storage | SQLite Database                        |
| AI/ML Integration  | Custom Scikit-Learn Prediction Model   |
| Remarks Generation | Automated based on prediction output   |

## Challenges Faced
* Designing an effective risk prediction workflow.
* Integrating machine learning predictions with CRUD operations.
* Maintaining synchronization between frontend and backend.
* Implementing real-time dashboard analytics.
* Ensuring proper validation and error handling.

Conclusion
The Health Prediction Application successfully fulfills all task requirements by combining patient record management, machine learning-based health risk prediction, automated remarks generation, persistent data storage, and interactive dashboard analytics within a single web-based solution.
