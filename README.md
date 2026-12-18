# Contrast-Enhanced Mammography for Improved Breast Lesion Detection

Evaluating the effect of CLAHE contrast enhancement on CNN-based classification of mammography images, with a desktop tool for choosing CLAHE parameters.

## 🩺 Overview

Mammography images often have low local contrast, which can make lesions harder to distinguish. This project simulates contrast enhancement with **CLAHE (Contrast Limited Adaptive Histogram Equalization)** and measures its effect on a binary CNN classifier. The same CNN architecture is trained on the original images and on the CLAHE-enhanced images, and the accuracy and loss of the two runs are compared. A PyQt5 desktop application lets a user try different CLAHE settings on an image and compare the result with plain histogram equalization.

## Key Features

- CLAHE preprocessing of image folders with adjustable clip limit and tile grid size (OpenCV).
- A four-block convolutional neural network (PyTorch) for binary classification, trained with class weighting to handle the imbalanced classes.
- Side-by-side comparison of training, validation and test performance with and without CLAHE.
- Desktop application to load an image, apply CLAHE or standard histogram equalization, preview the result next to the original, and save it.

## Tech Stack

- Python, Jupyter notebooks
- OpenCV (CLAHE and histogram equalization)
- PyTorch / torchvision (CNN training and evaluation)
- pandas, NumPy, scikit-learn, matplotlib, seaborn, Pillow
- PyQt5 (desktop application)

## 📁 Repository Structure

| Path | Description |
|------|-------------|
| `AI_notebook.ipynb` | Data exploration, CNN definition, training and evaluation, and the result comparison plots |
| `Contrast_Applying.ipynb` | Applies CLAHE to every image in a folder and writes the enhanced copies to a new folder |
| `Desktop_Application_for_selecting_best_parameters.py` | PyQt5 GUI for applying CLAHE / histogram equalization with adjustable parameters |
| `Media/` | Accuracy and loss comparison charts used in this README |
| `requirements.txt` | Python dependencies |

## Installation

```bash
git clone https://github.com/Ziyad-HF/MammoCLAHE.git
cd MammoCLAHE
pip install -r requirements.txt
```

## Usage

### Desktop application

```bash
python Desktop_Application_for_selecting_best_parameters.py
```

Use **Load Image** to open a PNG, JPG, BMP or TIF image, adjust the **Clip Limit** (0.1 to 4.0) and **Grid Size** (2 to 32) sliders, then click **Apply CLAHE** (or **Apply HE** for plain histogram equalization). **Save Processed** writes the result to disk.

### Notebooks

```bash
jupyter notebook
```

1. `Contrast_Applying.ipynb`: calls `process_images(input_folder, output_folder, clip_limit, grid_size)` on `train_data` and `test_data`, producing `train_data_enhanced` and `test_data_enhanced`. The function defaults are `clip_limit=4.0` and `grid_size=4`; the notebook runs use `clip_limit=3.0` and `grid_size=8`.
2. `AI_notebook.ipynb`: reads `raw_data/train_df.csv` and `raw_data/test_df.csv` (columns `filename`, `label`, `path`), resizes images to 299 x 299, splits the training CSV 80/20 into training and validation sets, and trains the CNN for 10 epochs (Adam, learning rate 0.0001, batch size 32). To train on enhanced images, point `DATA_DIR` and the CSV paths at the enhanced data.

## Data

The images come from public Kaggle datasets:

- [DDSM Mammography Dataset](https://www.kaggle.com/datasets/sdalab1402/ddsm-mammography-data)
- [CBIS-DDSM Dataset](https://www.kaggle.com/datasets/awsaf49/cbis-ddsm-breast-cancer-image-dataset)

The data is not included in this repository. The notebooks expect it under `raw_data/`, `train_data/` and `test_data/` (these folders are git-ignored). The training CSV in the notebook output contains 55,885 images: 48,596 with label 0 and 7,289 with label 1. The test set contains 15,364 images.

## 📊 Results

Parameters reported for the best CLAHE configuration: `clipLimit = 4`, `gridSize = (4, 4)`.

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

CLAHE improved model performance and generalization on these splits by enhancing features in the mammography scans.

## 📚 References

- [Contrast Enhancement Algorithms – OpenGenus](https://iq.opengenus.org/contrast-enhancement-algorithms/)
- [DDSM Dataset – Kaggle](https://www.kaggle.com/datasets/sdalab1402/ddsm-mammography-data)
- [CBIS-DDSM – Kaggle](https://www.kaggle.com/datasets/awsaf49/cbis-ddsm-breast-cancer-image-dataset)

## 👨‍⚕️ Team / Credits

- Ahmed Kamal
- Amgad Atef
- Ziyad Hossam
- Mohamed Sayed
- Mohamed Samy

The repository was uploaded by Ziyad ElFayoumy (GitHub: Ziyad-HF).

## License

No license file is included in this repository.

## Contact

Ziyad ElFayoumy: [LinkedIn](https://www.linkedin.com/in/ziyad-el-fayoumy)
