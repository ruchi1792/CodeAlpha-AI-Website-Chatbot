# 🤖 AI Website Chatbot

## 📌 Project Overview

The **AI Website Chatbot** is a serverless chatbot developed as part of the **CodeAlpha Cloud Computing Internship – Task 4**.

The chatbot provides instant responses to user queries using predefined question-answer pairs stored in **Amazon DynamoDB**. The frontend is built using **HTML, CSS, and JavaScript**, while the backend is powered by **AWS Lambda** and **Amazon API Gateway**.

---

# 🎯 Objectives

- Design an AI-powered chatbot using a retrieval-based model.
- Enable instant responses to user queries.
- Store chatbot responses in Amazon DynamoDB.
- Integrate the chatbot with a website.
- Deploy the application using AWS Cloud.
- Optimize chatbot performance and accuracy.

---

# 🏗️ Architecture

```text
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

| Service | Purpose |
|----------|---------|
| AWS Lambda | Executes chatbot backend logic |
| Amazon API Gateway | Creates REST API |
| Amazon DynamoDB | Stores chatbot responses |
| Amazon S3 | Hosts the static website |
| Amazon CloudFront | Improves website performance |
| AWS IAM | Access management |
| Amazon CloudWatch | Monitoring and logging |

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

```text
AI-Website-Chatbot
│
├── frontend
│   ├── index.html
│   ├── script.js
│   └── style.css
│
├── lambda
│   └── lambda_function.py
│
├── Screenshots
│
└── README.md
```

---

# 🚀 Features

- AI-powered chatbot
- Retrieval-based response system
- Instant responses
- REST API integration
- Serverless architecture
- Cloud deployment
- Easy to customize

---

# ⚙️ Project Workflow

1. User opens the chatbot website.
2. User enters a question.
3. JavaScript sends the request to API Gateway.
4. API Gateway invokes AWS Lambda.
5. Lambda searches Amazon DynamoDB.
6. DynamoDB returns the matching response.
7. Lambda sends the response back to the website.
8. The chatbot displays the answer.

---

# 📸 Project Screenshots

## 1. Homepage

![Homepage](Screenshots/1-homepage.PNG)

---

## 2. Chatbot Response

![Chatbot Response](Screenshots/2-chatbot-response.PNG)

---

## 3. Amazon DynamoDB

![DynamoDB](Screenshots/3-dynamodb-table.PNG)

![DynamoDB](Screenshots/4-dynamodb-table.PNG)

---

## 4. AWS Lambda

![Lambda](Screenshots/5-lambda-function.PNG)

![Lambda](Screenshots/6-lambda-function.PNG)

![Lambda](Screenshots/7-lambda-function.PNG)

---

## 5. Amazon API Gateway

![API Gateway](Screenshots/8-api-gateway.PNG)

![API Gateway](Screenshots/9-api-gateway.PNG)

![API Gateway](Screenshots/10-api-gateway.PNG)

---

## 6. Amazon S3 Bucket

![S3 Bucket](Screenshots/11-s3-bucket.PNG)

![S3 Bucket](Screenshots/12-s3-bucket.PNG)

---

## 7. Static Website Hosting

![S3 Hosting](Screenshots/13-s3-hosting.PNG)

![S3 Hosting](Screenshots/14-s3-hosting.PNG)

---

## 8. Amazon CloudFront

![CloudFront](Screenshots/15-cloudfront.PNG)

![CloudFront](Screenshots/16-cloudfront.PNG)

---

## 9. API Testing using Postman

![Postman](Screenshots/17-postman-test.PNG)

![Postman](Screenshots/18-postman-test.PNG)

![Postman](Screenshots/19-postman-test.PNG)

![Postman](Screenshots/20-postman-test.PNG)

---

## 10. IAM Configuration

![IAM](Screenshots/21-IAM.PNG)

![IAM](Screenshots/22-IAM.PNG)

---

# ▶️ Installation

## Clone Repository

```bash
git clone https://github.com/ruchi1792/CodeAlpha_AI-Website-Chatbot.git
```

## Open Project

```bash
cd AI-Website-Chatbot
```

## Run Website

Open:

```
frontend/index.html
```

using **VS Code Live Server** or deploy it using **Amazon S3 Static Website Hosting**.

---

# 📚 Learning Outcomes

This project helped me learn:

- AWS Lambda
- Amazon API Gateway
- Amazon DynamoDB
- Amazon S3
- Amazon CloudFront
- Serverless Architecture
- REST API Development
- Frontend and Backend Integration
- Git & GitHub

---

# 🔮 Future Enhancements

- AI-powered chatbot using Amazon Bedrock/OpenAI
- Voice assistant support
- Multiple language support
- User authentication
- Chat history
- Analytics dashboard

---

# 👩‍💻 Author

**Ruchita Amey Deshmukh**

**CodeAlpha Cloud Computing Internship**

GitHub: https://github.com/ruchi1792

LinkedIn:(https://www.linkedin.com/in/ruchi1792/)

---

# 📄 License

This project is developed for educational purposes as part of the **CodeAlpha Cloud Computing Internship**.
