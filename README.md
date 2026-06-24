# Prodigy_CS_T1
CaesarCipherProject(T1)

# Caesar Cipher Web Application

A simple and interactive Caesar Cipher encryption/decryption web application built using **Python Flask**. This project allows users to encrypt and decrypt messages using a customizable shift value through a modern web interface.

## Features

* Encrypt plaintext using the Caesar Cipher algorithm
* Decrypt encrypted messages automatically
* User-friendly and responsive web interface
* Supports uppercase and lowercase letters
* Preserves numbers, spaces, and special characters
* Built with Flask and Jinja2 templates

## Technologies Used

* Python 3
* Flask
* HTML5
* CSS3
* Jinja2 Template Engine

## Project Structure

```text
caesar-cipher-flask/
│
├── app.py
├── templates/
│   └── index.html
├── static/
│   └── style.css
├── requirements.txt
└── README.md
```

> Note: If `index.html` is not found, the application automatically renders an embedded HTML template using `render_template_string()`.

## Installation

### 1. Clone the Repository

```bash
git clone https://github.com/shivamshuklabtech/Prodigy_CS_T1.git
cd caesar-cipher-flask
```

### 2. Create a Virtual Environment (Optional)

```bash
python -m venv venv
```

Activate the environment:

**Windows**

```bash
venv\Scripts\activate
```

**Linux/macOS**

```bash
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install flask
```

or

```bash
pip install -r requirements.txt
```

## Running the Application

Start the Flask development server:

```bash
python app.py
```

Open your browser and visit:

```text
http://127.0.0.1:5000
```

## How Caesar Cipher Works

The Caesar Cipher is a substitution cipher where each letter in the message is shifted by a fixed number of positions in the alphabet.

### Example

**Input**

```text
Message: HELLO
Shift: 3
```

**Encrypted Output**

```text
KHOOR
```

**Decrypted Output**

```text
HELLO
```
## Future Improvements

* Separate Encrypt and Decrypt buttons
* File encryption support
* Dark/Light theme switcher
* Copy-to-clipboard functionality
* User authentication and history tracking
* Support for additional cryptographic algorithms

## Learning Objectives

This project demonstrates:

* Flask web application development
* HTTP GET and POST request handling
* Form processing in Flask
* Jinja2 template rendering
* Basic cryptography concepts
* Frontend styling with CSS

## License

This project is licensed under the MIT License.

## Author

**Bhoopendra Singh Thakur**

GitHub: https://github.com/your-username

---

⭐ If you found this project useful, consider giving it a star on GitHub.
