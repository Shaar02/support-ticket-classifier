
# Support Ticket Classifier

## Project Overview

Support Ticket Classifier is a simple web application that classifies customer support queries into three categories:

- Bug
- Billing
- Feature Request

The application uses a Next.js frontend and a FastAPI backend.

## Technologies Used

- Python
- FastAPI
- Pydantic
- Next.js
- React
- TypeScript
- SQLite

## Features

1. Customer support query input form.
2. REST API endpoint using FastAPI.
3. Input validation using Pydantic.
4. API key authentication check.
5. Automatic ticket classification.
6. Confidence score and classification rationale.
7. SQLite database for storing ticket results.
8. Frontend loading and error states.

## Project Structure

support-ticket-classifier/
|
|-- main.py
|-- requirements.txt
|-- README.md
|
|-- frontend/
    |-- app/
        |-- page.tsx

## API Endpoint

POST /classify

### Sample Request

{
  "query": "I was charged twice for my subscription."
}

### Required Header

X-API-Key: demo123

### Sample Response

{
  "category": "Billing",
  "confidence": 0.95,
  "rationale": "The query relates to payment or billing."
}

## How to Run the Backend

Install dependencies:

pip install -r requirements.txt

Start FastAPI:

uvicorn main:app --reload

Open API documentation:

http://127.0.0.1:8000/docs

## How to Run the Frontend

Create a Next.js application in the frontend folder and add the provided page.tsx file.

Install dependencies:

npm install

Start the frontend:

npm run dev

Open:

http://localhost:3000

## Classification Logic

The current demonstration uses a rule-based classifier to identify keywords related to bugs, billing, and feature requests.

A real LLM integration can replace this classifier to provide more advanced classification and reasoning using structured prompts.

## Future Improvements

- Integrate a real LLM API.
- Implement JWT authentication.
- Add rate limiting.
- Improve classification accuracy.
- Add a dashboard to view stored tickets.

## Author

Developed as a practical assignment demonstrating full-stack development, REST APIs, validation, and prompt engineering.
