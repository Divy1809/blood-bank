# Blood Bank Management System (MySQL + Flask)

## Prerequisites
- Python 3.8+
- MySQL Server

## MySQL Setup
1. Log in to your MySQL terminal.
2. Create the database:
   ```sql
   CREATE DATABASE bloodbank_db;
   USE bloodbank_db;
   ```
3. Create the `donors` table:
   ```sql
   CREATE TABLE donors (
       id INT AUTO_INCREMENT PRIMARY KEY,
       name VARCHAR(255) NOT NULL,
       age INT NOT NULL,
       gender VARCHAR(50) NOT NULL,
       blood_group VARCHAR(10) NOT NULL,
       city VARCHAR(255) NOT NULL,
       phone VARCHAR(20) NOT NULL,
       last_donation_date DATE NOT NULL
   );
   ```

## Local Setup
1. Clone/Download the `bloodbank_mysql` folder.
2. Create a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Update `.env` with your MySQL credentials.
5. Run the application:
   ```bash
   python app.py
   ```
6. Open `http://127.0.0.1:5000` in your browser.
