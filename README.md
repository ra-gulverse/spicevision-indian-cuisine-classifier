# 🍛 RasoiAI — Indian Cuisine Classifier

> A full-stack deep learning web app that classifies **80 Indian cuisines** from meal photos using a custom CNN model.

![RasoiAI Banner](https://img.shields.io/badge/Deep%20Learning-CNN-F4A024?style=for-the-badge&logo=tensorflow&logoColor=white)
![React](https://img.shields.io/badge/React-18-61DAFB?style=for-the-badge&logo=react&logoColor=black)
![Django](https://img.shields.io/badge/Django-4.2-092E20?style=for-the-badge&logo=django&logoColor=white)
![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white)
![TensorFlow](https://img.shields.io/badge/TensorFlow-2.x-FF6F00?style=for-the-badge&logo=tensorflow&logoColor=white)

---

## ✨ Features

- 📸 **Drag & Drop Image Upload** — Upload any meal photo directly
- 🧠 **CNN Inference** — TensorFlow model classifies across 80 Indian cuisines
- 📊 **Top-5 Predictions** — Ranked results with confidence scores & progress bars
- 🎨 **Modern Dark UI** — Editorial Indian-aesthetic design with saffron/chili palette
- ⚡ **Demo Mode** — Works without the model file for UI exploration
- 🔌 **REST API** — Django REST Framework backend with `/classify/`, `/health/`, `/categories/` endpoints

---

## 🏗 Project Structure

```
indian-food-classifier/
├── frontend/                    # React + Vite frontend
│   ├── src/
│   │   ├── App.jsx              # Main component — upload, classify, results
│   │   ├── App.css              # Full styling — dark theme, animations
│   │   └── main.jsx             # React entry point
│   ├── index.html
│   ├── vite.config.js           # Dev proxy → Django :8000
│   └── package.json
│
└── backend/                     # Django REST API
    ├── indian_food_api/
    │   ├── settings.py          # Django config, CORS, model path
    │   ├── urls.py              # Root URL routing
    │   └── wsgi.py
    ├── classifier/
    │   ├── views.py             # ClassifyView, HealthCheckView, CategoriesView
    │   └── urls.py              # /api/classify/, /api/health/, /api/categories/
    ├── models/                  # 👈 Place your .h5 model here
    │   └── indian_food_classifier.h5
    ├── manage.py
    └── requirements.txt
```

---

## 🧠 Model Architecture

Custom CNN trained with TensorFlow/Keras on the Indian Food Images dataset:

```
Input (128×128×3)
    ↓
Conv2D(32, 3×3, ReLU) → MaxPool(2×2)
    ↓
Conv2D(64, 3×3, ReLU) → MaxPool(2×2)
    ↓
Conv2D(128, 3×3, ReLU) → MaxPool(2×2)
    ↓
Flatten
    ↓
Dense(128, ReLU) + Dropout(0.5)
    ↓
Dense(80, Softmax) → 80 Class Predictions
```

| Parameter     | Value              |
|---------------|--------------------|
| Input Size    | 128 × 128 × 3      |
| Optimizer     | Adam               |
| Loss          | Categorical CE     |
| Epochs        | 20                 |
| Batch Size    | 32                 |
| Output        | 80 classes         |

---

## 🚀 Getting Started

### Prerequisites

- Python 3.10+
- Node.js 18+
- npm or yarn

---

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/indian-food-classifier.git
cd indian-food-classifier
```

---

### 2. Backend Setup (Django)

```bash
cd backend

# Create a virtual environment
python -m venv venv
source venv/bin/activate        # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Create models directory and place your trained model
mkdir -p models
cp /path/to/indian_food_classifier.h5 models/

# Start the Django server
python manage.py runserver 8000
```

> **Note:** If you don't have the `.h5` model file yet, the frontend runs in **Demo Mode** and simulates predictions so you can still explore the full UI.

The API will be available at:
- `http://localhost:8000/api/classify/` — POST image for classification
- `http://localhost:8000/api/health/` — GET server + model status
- `http://localhost:8000/api/categories/` — GET all 80 cuisine names

---

### 3. Frontend Setup (React + Vite)

```bash
cd frontend

# Install dependencies
npm install

# Start the development server
npm run dev
```

Open [http://localhost:3000](http://localhost:3000) in your browser.

---

### 4. Full Stack (Both Together)

Run both servers in separate terminal windows:

**Terminal 1 — Backend:**
```bash
cd backend && source venv/bin/activate && python manage.py runserver 8000
```

**Terminal 2 — Frontend:**
```bash
cd frontend && npm run dev
```

---

## 🔌 API Reference

### `POST /api/classify/`

Classify an uploaded food image.

**Request:** `multipart/form-data`
| Field   | Type | Description              |
|---------|------|--------------------------|
| `image` | File | JPG, PNG, or WEBP image  |

**Response:**
```json
{
  "prediction": {
    "class_name": "biryani",
    "confidence": 94.37
  },
  "top_predictions": [
    { "class_name": "biryani",        "confidence": 94.37 },
    { "class_name": "dal_makhani",    "confidence": 3.12  },
    { "class_name": "butter_chicken", "confidence": 1.45  },
    { "class_name": "chana_masala",   "confidence": 0.72  },
    { "class_name": "palak_paneer",   "confidence": 0.34  }
  ],
  "model_info": {
    "architecture": "CNN (3 Conv Blocks + Dense)",
    "num_classes": 80,
    "input_size": 128
  }
}
```

### `GET /api/health/`

Check server and model status.

```json
{
  "status": "ok",
  "model_loaded": true,
  "model_file_exists": true,
  "categories_count": 80,
  "image_size": 128
}
```

### `GET /api/categories/`

List all 80 supported cuisine classes.

```json
{
  "count": 80,
  "categories": [
    { "id": 0, "name": "adhirasam", "display": "Adhirasam" },
    ...
  ]
}
```

---

## 🍽 Supported Cuisines (80 Classes)

| # | Cuisine | # | Cuisine | # | Cuisine |
|---|---------|---|---------|---|---------|
| 1 | Adhirasam | 29 | Dharwad Pedha | 57 | Modak |
| 2 | Aloo Gobi | 30 | Doodhpak | 58 | Mysore Pak |
| 3 | Aloo Matar | 31 | Double Ka Meetha | 59 | Naan |
| 4 | Aloo Methi | 32 | Dum Aloo | 60 | Navrattan Korma |
| 5 | Aloo Shimla Mirch | 33 | Gajar Ka Halwa | 61 | Palak Paneer |
| 6 | Aloo Tikki | 34 | Gavvalu | 62 | Paneer Butter Masala |
| 7 | Anarsa | 35 | Ghevar | 63 | Phirni |
| 8 | Ariselu | 36 | Gulab Jamun | 64 | Pithe |
| 9 | Bandar Laddu | 37 | Imarti | 65 | Poha |
| 10 | Basundi | 38 | Jalebi | 66 | Poornalu |
| 11 | Bhatura | 39 | Kachori | 67 | Pootharekulu |
| 12 | Bhindi Masala | 40 | Kadai Paneer | 68 | Qubani Ka Meetha |
| 13 | Biryani | 41 | Kadhi Pakoda | 69 | Rabri |
| 14 | Boondi | 42 | Kajjikaya | 70 | Ras Malai |
| 15 | Butter Chicken | 43 | Kakinada Khaja | 71 | Rasgulla |
| 16 | Chak Hao Kheer | 44 | Kalakand | 72 | Sandesh |
| 17 | Cham Cham | 45 | Karela Bharta | 73 | Shankarpali |
| 18 | Chana Masala | 46 | Kofta | 74 | Sheer Korma |
| 19 | Chapati | 47 | Kuzhi Paniyaram | 75 | Sheera |
| 20 | Chhena Kheeri | 48 | Lassi | 76 | Shrikhand |
| 21 | Chicken Razala | 49 | Ledikeni | 77 | Sohan Halwa |
| 22 | Chicken Tikka | 50 | Litti Chokha | 78 | Sohan Papdi |
| 23 | Chicken Tikka Masala | 51 | Lyangcha | 79 | Sutar Feni |
| 24 | Chikki | 52 | Maach Jhol | 80 | Unni Appam |
| 25 | Daal Baati Churma | 53 | Makki Di Roti Sarson Da Saag | | |
| 26 | Daal Puri | 54 | Malapua | | |
| 27 | Dal Makhani | 55 | Misi Roti | | |
| 28 | Dal Tadka | 56 | Misti Doi | | |

---

## 🧰 Tech Stack

| Layer       | Technology                        |
|-------------|-----------------------------------|
| Frontend    | React 18, Vite, CSS3 Animations   |
| Backend     | Django 4.2, Django REST Framework |
| ML Model    | TensorFlow 2.x, Keras             |
| Image Proc  | Pillow, NumPy, OpenCV             |
| Fonts       | Playfair Display, DM Sans         |
| Deployment  | Gunicorn + Nginx (production)     |

---

## 🌐 Deployment (Optional)

### Frontend — Vercel / Netlify

```bash
cd frontend
npm run build          # Creates dist/ folder
# Push to GitHub → connect to Vercel → auto-deploy
```

### Backend — Railway / Render / Heroku

```bash
# Procfile (already compatible)
web: gunicorn indian_food_api.wsgi:application --bind 0.0.0.0:$PORT
```

Update `ALLOWED_HOSTS` and `CORS_ALLOWED_ORIGINS` in `settings.py` with your production URLs.

---

## 👨‍💻 Author

Built with ❤️ as a Computer Vision portfolio project.

**Skills demonstrated:**
- Deep Learning & CNN Architecture
- Transfer learning & image preprocessing
- REST API design with Django
- Modern React with hooks & state management
- Full-stack integration
- Linux deployment workflows

---

## 📄 License

MIT License — feel free to use, fork, and build upon this project.
