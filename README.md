# Waste Image Classification

A small image-classification project for the LCE3_IoT3 AI and Machine Learning course (2026–2027). The project explores whether image features can distinguish **plastic, paper, and glass**. It is a coursework experiment, not a deployed waste-sorting system.

## Project files

| File | Description |
| --- | --- |
| AKREMI_JBENIANI_ABDEDDAIEM_TLICH_V2_Notebook.ipynb | Executed notebook with data exploration, feature extraction, model comparison, evaluation, and discussion. |
| donnees.py | Reproduces the image selection and downloads or reads the required images. |
| .gitignore | Excludes local caches, archives, environments, and data files from Git. |

## Dataset and access

The source is [Garbage Classification v2 by sumn2u on Kaggle](https://www.kaggle.com/datasets/sumn2u/garbage-classification-v2), **version 12**. The project uses only the original/ images in the plastic, paper, and glass categories. No dataset images or archive are stored in this repository.

The loader selects 200 images used for the earlier experiment and 90 additional images for a separate check. It verifies the selected paths and image hashes. On first run, donnees.py downloads the selected images and keeps them in the local images_cache/ folder. If automatic access fails, download version 12 from [Kaggle](https://www.kaggle.com/api/v1/datasets/download/sumn2u/garbage-classification-v2?datasetVersionNumber=12), place the archive beside the notebook and name it garbage-v12.zip.

Access to Kaggle and the dataset is subject to Kaggle's terms and the dataset owner's conditions. Check the dataset page before reusing or redistributing its images.

## Method

The notebook first compares a k-nearest-neighbors classifier (k-NN) with a random-forest classifier using five basic color, contrast, and edge measurements. It then adds color histograms and measurements from image regions, producing a 61-feature representation, and compares random forests with five and 61 features.

The selected model is the random forest using 61 features. The notebook reports:

| Evaluation | Result |
| --- | ---: |
| Mean macro F1 across four grouped folds | 0.521 |
| Separate 90-image check | 56/90 correct (62.2%) |
| k-NN on the same 90 images | 38/90 correct (42.2%) |
| Random forest with five features on the same 90 images | 39/90 correct (43.3%) |

These results come from a small sample from one dataset. The classes can be confused by similar colors, backgrounds, and reflections; glass and plastic are frequent sources of error. The model always returns one of the three classes, even for an image outside those categories. It should not be used to control a real bin.

## Run the notebook

Use Python 3.12 and place the notebook and donnees.py in the same directory. The notebook records the versions used for the reported run: NumPy 2.5.5, pandas 3.0.1, SciPy 1.18.1, scikit-learn 1.9.1, Pillow 13.0.0, and Matplotlib 3.11.2.

Create an environment:

    python -m venv .venv

On Windows, activate it with:

    .venv\Scripts\Activate.ps1

Install the packages and launch JupyterLab:

    python -m pip install jupyterlab numpy==2.5.5 pandas==3.0.1 scipy==1.18.1 scikit-learn==1.9.1 Pillow==13.0.0 matplotlib==3.11.2
    jupyter lab

Open the notebook from the project directory. The first data download requires an internet connection; see **Dataset and access** for the local-archive option. The images_cache/ folder and garbage-v12.zip are local files and are excluded from this repository.

## Project team

- Mohamed Naceur Akremi
- Youssef Jbeniani
- Adem Abdeddaiem
- Ihsen Tlich

The notebook describes the AI assistance used during preparation of the code, figures, and written explanations.
