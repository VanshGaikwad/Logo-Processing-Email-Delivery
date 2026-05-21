# AI Logo Processing System

A Flask-based backend application that processes uploaded logos/images using Computer Vision techniques and automatically emails the generated outputs.

---

# Features

- Upload PNG/JPG/JPEG images
- Generate:
  - Grayscale Output
  - Border / Edge Detection
  - Silhouette Output
- Automatic email delivery with attachments
- Multiple email support
- File size validation (5MB max)
- Clean Flask backend architecture
- OpenCV-based image processing

---

# Tech Stack

## Backend
- Python
- Flask

## Computer Vision
- OpenCV
- NumPy

## Email Automation
- Yagmail (SMTP)

## Frontend
- HTML
- CSS

---

# Project Structure

```bash
logo-processing-assignment/
│
├── app.py
├── processor.py
├── mailer.py
├── config.py
├── requirements.txt
├── README.md
├── .env
├── .gitignore
│
├── uploads/
├── outputs/
│
├── templates/
│   ├── index.html
│   └── result.html
│
└── static/
```


# System Architecture

![LOGO-PROCESSING System Architecture](System-Architecture/image.png)

---
# Setup Instructions

## 1. Clone Repository

```bash
git clone <your-github-repo-url>
```

Go inside project:

```bash
cd logo-processing-assignment
```

---

# 2. Create Virtual Environment

## Windows

```bash
python -m venv venv
```

Activate:

```bash
venv\Scripts\activate
```

---

## Mac/Linux

```bash
python3 -m venv venv
```

Activate:

```bash
source venv/bin/activate
```

---

# 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

# 4. Configure Environment Variables

Create a `.env` file in root directory.

Example:

```env
SENDER_EMAIL=yourgmail@gmail.com
SENDER_PASSWORD=yourgmailapppassword
RECIPIENT_EMAIL=defaultrecipient@gmail.com
```

---

# Gmail App Password Setup

This project uses Gmail SMTP authentication.

## Steps

1. Enable 2-Step Verification on your Google account

2. Open:

https://myaccount.google.com/apppasswords

3. Generate App Password

4. Use generated password inside `.env`

Example:

```env
SENDER_PASSWORD=abcdefghijklmnop
```

Do NOT use your normal Gmail password.

---

# 5. Run Application

```bash
python app.py
```

Server will start at:

```bash
http://127.0.0.1:5000
```

---

# Usage

1. Open browser
2. Upload logo/image
3. Enter recipient email(s)
4. Click:
   `Process Image`

System will:
- Generate grayscale output
- Generate border detection output
- Generate silhouette output
- Automatically send outputs via email

---

# Supported Formats

- PNG
- JPG
- JPEG

---

# File Size Limit

Maximum upload size:

```bash
5 MB
```

---

# API Endpoint

## POST `/process`

Processes uploaded image and sends outputs through email.

---

# Outputs Generated

## 1. Grayscale

Converts original image to grayscale.

---

## 2. Border Detection

Uses OpenCV edge detection to generate image outlines.

---

## 3. Silhouette

Generates filled silhouette shape using:
- thresholding
- contour detection

---

# Error Handling

The application handles:

- Unsupported file types
- Missing uploads
- Empty filenames
- File size limit exceeded
- Processing failures
- Email delivery failures

---

# Dependencies

Main libraries used:

- Flask
- OpenCV
- NumPy
- python-dotenv
- yagmail

---

# Install Requirements Manually

```bash
pip install flask
pip install opencv-python
pip install numpy
pip install python-dotenv
pip install yagmail
```

---

# Security Notes

- Sensitive credentials stored using environment variables
- `.env` excluded using `.gitignore`
- Gmail App Password used instead of real password

---

# Future Improvements

- Drag & Drop Upload
- Async Processing
- Docker Deployment
- Cloud Storage
- User Authentication
- Download ZIP Feature

---

# Author

Vansh Gaikwad

---

# Demo Flow

```text
Upload Image
      ↓
Image Processing
      ↓
Generate Outputs
      ↓
Automatic Email Delivery
      ↓
Preview Results
```

---

# License

This project is developed for internship assessment purposes.