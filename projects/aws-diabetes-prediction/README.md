# AWS Diabetes Prediction

An educational end-to-end machine learning workflow for TripleTen Sprint 13. It uses Amazon S3 for storage, an Amazon EC2 instance for training, an IAM instance role for authorized S3 access, and Python with scikit-learn for classification.

## Workflow

```text
Course CSV -> Amazon S3 -> EC2 / Python -> Random Forest -> model.pkl -> Amazon S3
```

The course dataset contains 768 records with eight health measurements and a binary `Outcome` target. The script performs an 80/20 train/test split (random_state=42), fits a RandomForestClassifier with 100 trees and maximum depth 10, prints evaluation metrics and feature importances, and writes `models/diabetes_model.pkl`.

## Observed lab results

The following values were observed on the original EC2 run with 154 test records.

| Class | Precision | Recall | F1 | Support |
|---|---:|---:|---:|---:|
| 0 (no diabetes) | 0.81 | 0.79 | 0.80 | 99 |
| 1 (diabetes) | 0.64 | 0.67 | 0.65 | 55 |

**Test accuracy: 74.68% (115/154).**

| Feature | Importance |
|---|---:|
| Glucose | 0.270195 |
| BMI | 0.170263 |
| Age | 0.143464 |
| DiabetesPedigreeFunction | 0.114588 |
| BloodPressure | 0.084033 |
| Insulin | 0.079117 |
| Pregnancies | 0.072479 |
| SkinThickness | 0.065862 |

The trained model was successfully uploaded to S3 in the temporary lab. The lab subsequently expired; the final Codio auto-grader pass was not confirmed. The results above describe the observed training run, not a production deployment or a current cloud resource.

## Reproduce locally

Use Python 3.9 or a compatible environment. From this folder:

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
mkdir -p datasets
# Place an authorized copy of the course diabetes.csv at datasets/diabetes.csv.
python train.py
```

On Windows PowerShell, activate with `.\.venv\Scripts\Activate.ps1` and create the dataset folder with `New-Item -ItemType Directory -Force datasets`.

The dataset is not redistributed here; obtain an authorized copy through your course or an appropriate public source. The CSV must include the eight predictor columns and an `Outcome` column. The generated model is intentionally excluded from version control.

## Cloud reproduction

In an authorized AWS training environment, create a private S3 bucket and an EC2 instance with a narrowly scoped IAM role that permits reading the dataset object and writing the model artifact. On EC2, download the dataset into `datasets/`, run the local steps above, and upload the resulting artifact using the AWS CLI:

```bash
aws s3 cp s3://YOUR-LAB-BUCKET/datasets/diabetes.csv datasets/diabetes.csv
python train.py
aws s3 cp models/diabetes_model.pkl s3://YOUR-LAB-BUCKET/models/diabetes_model.pkl
```

Do not commit credentials, private dataset copies, or cloud account identifiers. Avoid loading pickle files from untrusted sources.

## Limitations and next steps

One split is not sufficient to establish model generalization. Future work includes cross-validation, data-quality checks, class-specific error analysis, hyperparameter tuning, and comparisons against baseline models. Feature importance is not a causal explanation. This coursework model is not validated for clinical use. AI-assisted development was used.
