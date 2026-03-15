"""
classifier/views.py
CNN Inference API — Indian Food Cuisine Classifier
"""

import io
import numpy as np
from PIL import Image

from django.conf import settings
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.parsers import MultiPartParser, FormParser
from rest_framework import status


# ─── Food Categories (must match training order) ───────────────────────────
CATEGORIES = [
    "adhirasam", "aloo_gobi", "aloo_matar", "aloo_methi", "aloo_shimla_mirch",
    "aloo_tikki", "anarsa", "ariselu", "bandar_laddu", "basundi", "bhatura",
    "bhindi_masala", "biryani", "boondi", "butter_chicken", "chak_hao_kheer",
    "cham_cham", "chana_masala", "chapati", "chhena_kheeri", "chicken_razala",
    "chicken_tikka", "chicken_tikka_masala", "chikki", "daal_baati_churma",
    "daal_puri", "dal_makhani", "dal_tadka", "dharwad_pedha", "doodhpak",
    "double_ka_meetha", "dum_aloo", "gajar_ka_halwa", "gavvalu", "ghevar",
    "gulab_jamun", "imarti", "jalebi", "kachori", "kadai_paneer", "kadhi_pakoda",
    "kajjikaya", "kakinada_khaja", "kalakand", "karela_bharta", "kofta",
    "kuzhi_paniyaram", "lassi", "ledikeni", "litti_chokha", "lyangcha",
    "maach_jhol", "makki_di_roti_sarson_da_saag", "malapua", "misi_roti",
    "misti_doi", "modak", "mysore_pak", "naan", "navrattan_korma", "palak_paneer",
    "paneer_butter_masala", "phirni", "pithe", "poha", "poornalu", "pootharekulu",
    "qubani_ka_meetha", "rabri", "ras_malai", "rasgulla", "sandesh", "shankarpali",
    "sheer_korma", "sheera", "shrikhand", "sohan_halwa", "sohan_papdi",
    "sutar_feni", "unni_appam",
]

# ─── Lazy model loader ─────────────────────────────────────────────────────
_model = None

def get_model():
    """Load the Keras model once, reuse on subsequent requests."""
    global _model
    if _model is None:
        import os
        import tensorflow as tf
        model_path = settings.MODEL_PATH
        if not os.path.exists(model_path):
            raise FileNotFoundError(
                f"Model file not found at: {model_path}\n"
                "Place 'indian_food_classifier.h5' in the backend/models/ directory."
            )
        _model = tf.keras.models.load_model(model_path)
    return _model


def preprocess_image(image_file):
    """
    Load an uploaded image file, resize to model input, and normalize.
    Returns numpy array of shape (1, IMG_SIZE, IMG_SIZE, 3).
    """
    img_size = settings.IMAGE_SIZE
    img = Image.open(image_file).convert("RGB")
    img = img.resize((img_size, img_size), Image.LANCZOS)
    img_array = np.array(img, dtype=np.float32) / 255.0
    return np.expand_dims(img_array, axis=0)  # (1, H, W, 3)


# ─── API Views ──────────────────────────────────────────────────────────────

class ClassifyView(APIView):
    """
    POST /api/classify/
    Body: multipart/form-data with field 'image'
    Returns: { prediction: { class_name, confidence }, top_predictions: [...] }
    """
    parser_classes = [MultiPartParser, FormParser]

    def post(self, request):
        # ── Validate input ──────────────────────────────────────────────────
        if "image" not in request.FILES:
            return Response(
                {"error": "No image file provided. Use the 'image' field."},
                status=status.HTTP_400_BAD_REQUEST,
            )

        uploaded = request.FILES["image"]

        # Validate file type
        if not uploaded.content_type.startswith("image/"):
            return Response(
                {"error": f"Invalid file type: {uploaded.content_type}. Please upload an image."},
                status=status.HTTP_400_BAD_REQUEST,
            )

        try:
            # ── Preprocess ──────────────────────────────────────────────────
            img_array = preprocess_image(uploaded)

            # ── Inference ───────────────────────────────────────────────────
            model = get_model()
            predictions = model.predict(img_array, verbose=0)  # shape: (1, 80)
            probs = predictions[0]  # (80,)

            # ── Format results ──────────────────────────────────────────────
            top_n = 5
            top_indices = np.argsort(probs)[::-1][:top_n]

            top_predictions = [
                {
                    "class_name": CATEGORIES[int(i)],
                    "confidence": round(float(probs[i]) * 100, 2),
                }
                for i in top_indices
            ]

            best = top_predictions[0]

            return Response(
                {
                    "prediction": {
                        "class_name": best["class_name"],
                        "confidence": best["confidence"],
                    },
                    "top_predictions": top_predictions,
                    "model_info": {
                        "architecture": "CNN (3 Conv Blocks + Dense)",
                        "num_classes": len(CATEGORIES),
                        "input_size": settings.IMAGE_SIZE,
                    },
                },
                status=status.HTTP_200_OK,
            )

        except FileNotFoundError as e:
            return Response(
                {"error": str(e)},
                status=status.HTTP_503_SERVICE_UNAVAILABLE,
            )
        except Exception as e:
            return Response(
                {"error": f"Classification failed: {str(e)}"},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )


class HealthCheckView(APIView):
    """
    GET /api/health/
    Returns server + model status.
    """
    def get(self, request):
        import os
        model_exists = os.path.exists(settings.MODEL_PATH)
        return Response({
            "status": "ok",
            "model_loaded": _model is not None,
            "model_file_exists": model_exists,
            "categories_count": len(CATEGORIES),
            "image_size": settings.IMAGE_SIZE,
        })


class CategoriesView(APIView):
    """
    GET /api/categories/
    Returns all 80 supported food categories.
    """
    def get(self, request):
        return Response({
            "count": len(CATEGORIES),
            "categories": [
                {"id": i, "name": cat, "display": cat.replace("_", " ").title()}
                for i, cat in enumerate(CATEGORIES)
            ],
        })
