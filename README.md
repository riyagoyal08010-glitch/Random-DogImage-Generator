
# 🐶 Random Dog Image Generator (Python)

![Badge](https://img.shields.io/badge/Language-Python-blue)
![Badge](https://img.shields.io/badge/API-Dog%20CEO%20API-green)
![Badge](https://img.shields.io/badge/Category-CLI%20Fun%20App-orange)
![Badge](https://img.shields.io/badge/Status-Active-brightgreen)

A fun and simple **Random Dog Image Generator** built using Python.  
The script fetches a random dog image from the **Dog CEO API** and automatically opens it in your default web browser.  
Perfect for beginners exploring APIs and web requests!

---

## 🚀 Features

- 🐾 Fetches **random dog images**  
- 🌐 Opens the image directly in your browser  
- 🔧 Uses Dog CEO Free API  
- 🧠 Beginner-friendly and only requires two Python modules  
- ✔ Great for practicing API requests  

---

## 📂 Project Structure

```
Random_DogImage_Generator/
│
├── RandomDogImageGenerator.py       # Main script
└── README.md                        # Documentation
└── LICENSE         
```

---

## ▶️ How to Run

### 1️⃣ Install required package:
```bash
pip install requests
```

### 2️⃣ Run the script:
```bash
python RandomDogImageGenerator.py
```

Your browser will automatically open a cute dog image!

---

## 🧠 How It Works

1. Sends a GET request to the **Dog CEO API**
2. Extracts the image URL from the JSON response  
3. Uses `webbrowser.open()` to open the image  
4. Displays an error message if API request fails  

---

## 📝 Sample Output

```
Fetching a random dog image...
Opening in your browser...
```

Browser opens → 🐶 *a random adorable dog image appears!*

---

## 💡 Concepts Used

- `requests` module for API calls  
- JSON handling  
- `webbrowser.open()` for opening URLs  
- HTTP status code checks  
- Simple CLI output  

---

## 🌟 Future Enhancements

- Allow choosing specific breeds  
- Download the image locally  
- Show multiple random dog images  
- Build a GUI version with Tkinter  
- Add error retry mechanism  

---

## 🛡 License  
MIT License  

---

## 👤 Author  
**riyagoyal08010-glitch**


