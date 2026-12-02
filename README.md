# Personalized Tracking System

A full-stack web application designed to help users manage and track their essential information efficiently. The application integrates a React frontend with a FastAPI backend and PostgreSQL database to provide seamless data management and retrieval.

## 🚀 Tech Stack

**Frontend**
- React.js
- JavaScript
- CSS

**Backend**
- Python
- FastAPI
- Uvicorn

**Database**
- PostgreSQL

## ✨ Features

- **Add Records:** Create and store new tracking records in the database.
- **View Records:** Retrieve and display stored information in a structured table.
- **Update Records:** Modify existing records whenever necessary.
- **Delete Records:** Remove unwanted records from the database.
- **Refresh Data:** Fetch the latest records and refresh the displayed information.
- **Database Integration:** PostgreSQL integration for persistent data storage.
- **Primary Key Identification:** Each record is associated with a unique primary key for efficient identification and management.
- **Dynamic Data Display:** Displays record names alongside their corresponding primary keys in a structured table.

## 🏗️ Project Architecture

The application follows a client-server architecture:

1. **React Frontend:** Provides the user interface for adding, viewing, updating, and deleting records.
2. **FastAPI Backend:** Handles API requests and processes CRUD operations.
3. **PostgreSQL Database:** Stores and manages application data with unique primary key identification.
4. **Uvicorn:** Runs the FastAPI application as an ASGI server.

## 📂 Project Structure

```text
Personalized-Tracking-System/
│
├── frontend/
│   ├── public/
│   ├── src/
│   ├── package.json
│   └── ...
│
├── main.py
├── database.py
├── database_models.py
├── models.py
├── requirements.txt
└── .gitignore
```

## ⚙️ Installation & Setup

### 1. Clone the Repository

```bash
git clone https://github.com/PraveenKumar090506/Pravz-Trac.git
cd Pravz-Trac
```

### 2. Backend Setup

Create and activate a virtual environment:

```bash
python -m venv env
```

For Windows PowerShell:

```powershell
env\Scripts\Activate.ps1
```

Install the required dependencies:

```bash
pip install -r requirements.txt
```

### 3. Database Configuration

- Install and configure PostgreSQL.
- Create a database for the application.
- Configure the database connection credentials in your environment variables or database configuration file.

### 4. Run the Backend

```bash
uvicorn main:app --reload
```

The FastAPI server will be available at:

`http://127.0.0.1:8000`

Access the interactive API documentation:

`http://127.0.0.1:8000/docs`

### 5. Run the Frontend

Open another terminal:

```bash
cd frontend
npm install
npm start
```

If your project uses Vite, use:

```bash
npm run dev
```

## 🔄 CRUD Operations

| Operation | Description |
|---|---|
| Create | Add new tracking records |
| Read | Retrieve records from PostgreSQL |
| Update | Modify existing records |
| Delete | Remove records |
| Refresh | Fetch the latest database records |

## 🎯 Learning Outcomes

- Developed a full-stack application using React and FastAPI.
- Implemented CRUD functionality through backend API endpoints.
- Integrated PostgreSQL for persistent data management.
- Connected frontend components with backend API services.
- Worked with relational database concepts, including primary keys.
- Gained practical experience in REST API development and client-server communication.

## 👨‍💻 Author

Developed as a personal full-stack development project to gain practical experience in frontend development, backend engineering, API integration, and database management.
