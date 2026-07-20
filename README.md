# 🤖 AI Website Chatbot

## 📌 Project Overview

The **AI Website Chatbot** is a serverless chatbot developed as part of the **CodeAlpha Cloud Computing Internship – Task 4**. The chatbot provides instant responses to user queries using predefined question-answer pairs stored in Amazon DynamoDB.

The frontend is built using **HTML, CSS, and JavaScript**, while the backend uses **AWS Lambda** integrated with **Amazon API Gateway**. The application is hosted on **Amazon S3** and accelerated using **Amazon CloudFront**.

---

## 🎯 Objectives

- Design an AI-powered chatbot using a retrieval-based model.
- Provide instant responses to website users.
- Store chatbot responses in Amazon DynamoDB.
- Integrate the chatbot with a website.
- Deploy the application using AWS Cloud services.
- Optimize the chatbot for fast and reliable responses.

---

# 🏗️ System Architecture

```
                User
                  │
                  ▼
     Website (HTML, CSS, JavaScript)
                  │
                  ▼
          Amazon API Gateway
                  │
                  ▼
           AWS Lambda (Python)
                  │
                  ▼
         Amazon DynamoDB
                  │
                  ▼
        Chatbot Response
```

---

# ☁️ AWS Services Used

| AWS Service | Purpose |
|-------------|---------|
| AWS Lambda | Executes chatbot backend logic |
| Amazon API Gateway | Provides REST API endpoint |
| Amazon DynamoDB | Stores chatbot questions and answers |
| Amazon S3 | Hosts the static website |
| Amazon CloudFront | Delivers content with low latency |
| AWS IAM | Manages access permissions |
| Amazon CloudWatch | Logs and monitors Lambda execution |

---

# 💻 Technologies Used

- HTML5
- CSS3
- JavaScript
- Python
- AWS Lambda
- Amazon API Gateway
- Amazon DynamoDB
- Amazon S3
- Amazon CloudFront
- Git
- GitHub

---

# 📂 Project Structure

```
AI-Website-Chatbot/
│
├── frontend/
│   ├── index.html
│   ├── style.css
│   └── script.js
│
├── lambda/
│   └── lambda_function.py
│
├── Screenshots/
│   ├── 01-homepage.png
│   ├── 02-chatbot-response.png
│   ├── 03-dynamodb-table.png
│   ├── 04-lambda-function.png
│   ├── 05-api-gateway.png
│   ├── 06-s3-bucket.png
│   ├── 07-s3-static-hosting.png
│   ├── 08-cloudfront.png
│   ├── 09-postman-api-test.png
│   ├── 10-iam-role.png
│   ├── 11-architecture-diagram.png
│   └── 12-github-repository.png
│
└── README.md
```

---

# 🚀 Features

- AI-powered chatbot
- Retrieval-based response model
- Instant response to user queries
- REST API integration
- Serverless backend architecture
- Static website hosting
- Scalable and secure deployment
- Easy to customize

---

# ⚙️ How It Works

1. User opens the chatbot website.
2. User enters a message.
3. JavaScript sends the request to Amazon API Gateway.
4. API Gateway invokes the AWS Lambda function.
5. Lambda searches the user's question in Amazon DynamoDB.
6. DynamoDB returns the matching response.
7. Lambda sends the response back through API Gateway.
8. The chatbot displays the answer on the website.

---

# 📸 Project Screenshots

## Homepage

<img src="Screenshots/01-homepage.png" width="800">

---

## Chatbot Response

<img src="Screenshots/02-chatbot-response.png" width="800">

---

## Amazon DynamoDB

<img src="Screenshots/03-dynamodb-table.png" width="800">

---

## AWS Lambda

<img src="Screenshots/04-lambda-function.png" width="800">

---

## Amazon API Gateway

<img src="Screenshots/05-api-gateway.png" width="800">

---

## Amazon S3

<img src="Screenshots/06-s3-bucket.png" width="800">

---

## Static Website Hosting

<img src="Screenshots/07-s3-static-hosting.png" width="800">

---

## Amazon CloudFront

<img src="Screenshots/08-cloudfront.png" width="800">

---

## Postman API Testing

<img src="Screenshots/09-postman-api-test.png" width="800">

---

## IAM Role

<img src="Screenshots/10-iam-role.png" width="800">

---

## Architecture Diagram

<img src="Screenshots/11-architecture-diagram.png" width="800">

---

## GitHub Repository

<img src="Screenshots/12-github-repository.png" width="800">

---

# ▶️ Installation

### Clone the Repository

```bash
git clone https://github.com/ruchi1792/CodeAlpha_AI-Website-Chatbot.git
```

### Open the Project

```bash
cd AI-Website-Chatbot
```

### Run the Website

Open `frontend/index.html` using **VS Code Live Server** or deploy the frontend to **Amazon S3 Static Website Hosting**.

---

# 📚 Learning Outcomes

This project helped me gain practical experience in:

- Serverless Application Development
- AWS Lambda Functions
- Amazon API Gateway
- Amazon DynamoDB
- Amazon S3 Static Website Hosting
- Amazon CloudFront
- REST API Development
- Frontend and Backend Integration
- Git & GitHub

---

# 🔮 Future Enhancements

- Integrate Generative AI (Amazon Bedrock/OpenAI)
- Voice-enabled chatbot
- Multi-language support
- User authentication
- Chat history storage
- AI-based recommendations

---

# 👩‍💻 Author

**Ruchita Deshmukh**

**CodeAlpha Cloud Computing Internship**

GitHub: https://github.com/ruchi1792

LinkedIn: *(Add your LinkedIn profile URL here)*

---

# 📄 License

This project was developed for educational purposes as part of the **CodeAlpha Cloud Computing Internship**.
