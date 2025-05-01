# Contrast-Enhanced Mammography for Improved Breast Lesion Detection

This project simulates and evaluates the effect of **Contrast-Enhanced Mammography (CEM)** on the classification of breast lesions. We implemented **CLAHE (Contrast Limited Adaptive Histogram Equalization)** to enhance image visibility, and assessed its impact on a CNN classification model's performance.

## 🩺 Objective

- Apply CLAHE for contrast enhancement of mammography images
- Train a CNN model to classify breast lesions before and after enhancement
- Build a desktop app to explore and select the best CLAHE parameters

## 📁 Project Files

| File | Description |
|------|-------------|
| `AI_notebook.ipynb` | Trains and evaluates CNN model using original vs. CLAHE-enhanced images |
| `Contrast_Applying.ipynb` | Applies CLAHE with different parameter settings |
| `Desktop_Application_for_selecting_best_parameters.py` | GUI for users to apply and evaluate CLAHE parameters on images |

## 🧪 Methodology

### 1. CLAHE Implementation
- Images converted to grayscale
- CLAHE applied using OpenCV with adjustable:
  - **Clip Limit**: maximum contrast amplification
  - **Grid Size**: tile size for localized enhancement
- Optimal parameters found: `clipLimit = 4`, `gridSize = (4, 4)`

### 2. Datasets
- [DDSM Mammography Dataset](https://www.kaggle.com/datasets/sdalab1402/ddsm-mammography-data)
- [CBIS-DDSM Dataset](https://www.kaggle.com/datasets/awsaf49/cbis-ddsm-breast-cancer-image-dataset)

### 3. CNN Model
- A simple CNN model was used to classify images
- Evaluated using training, validation, and test splits
- Performance compared with and without CLAHE

## 📊 Results

### Accuracy

| Dataset     | Without CLAHE | With CLAHE |
|-------------|----------------|-------------|
| Training    | 92.53%         | 94.74%      |
| Validation  | 92.27%         | 94.83%      |
| Testing     | 93.28%         | 95.12%      |

![Accuracy chart](Media/Accuracy_Comparision.png)

### Loss

| Dataset     | Without CLAHE | With CLAHE |
|-------------|----------------|-------------|
| Training    | 0.0492         | 0.0348      |
| Validation  | 0.1859         | 0.1330      |

![Loss chart](Media/Loss_Comparision.png)

> CLAHE significantly improved model performance and generalization by enhancing critical features in mammography scans.

## 🖥 Desktop App

The GUI application allows users to:
- Apply CLAHE with custom settings
- Visually compare results
- Select the best parameter combination for classification

## ▶️ How to Run

### Clone the repository
```bash
git clone https://github.com/your-username/contrast-enhanced-mammography.git
cd contrast-enhanced-mammography
```

### Install dependencies
```bash
pip install -r requirements.txt
```

### Launch the app
```bash
python Desktop_Application_for_selecting_best_parameters.py
```

Or open the notebooks in Jupyter to run the preprocessing and training steps interactively.

## 📚 References

- [Contrast Enhancement Algorithms – OpenGenus](https://iq.opengenus.org/contrast-enhancement-algorithms/)
- [DDSM Dataset – Kaggle](https://www.kaggle.com/datasets/sdalab1402/ddsm-mammography-data)
- [CBIS-DDSM – Kaggle](https://www.kaggle.com/datasets/awsaf49/cbis-ddsm-breast-cancer-image-dataset)

---

## 👨‍⚕️ Contributors

- Ahmed Kamal
- Amgad Atef
- Ziyad Hossam
- Mohamed Sayed
- Mohamed Samy

