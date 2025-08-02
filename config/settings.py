# -- DATABASE SETTINGS --
DB_HOST = "localhost"
DB_USER = "root"
DB_PASSWORD = "password"
DB_NAME = "customer_support_db"

# -- MODEL & TOKENIZER --
BASE_MODEL_NAME = "distilbert-base-uncased"
FINE_TUNED_MODEL_PATH = "models/fine-tuned-intent-classifier/"

# -- DATASET --
DATA_FILE_PATH = "data/intent_dataset.csv"

# -- TRAINING ARGUMENTS --
TRAINING_OUTPUT_DIR = "training/trainer_output"
NUM_TRAIN_EPOCHS = 20
LEARNING_RATE = 2e-5
PER_DEVICE_TRAIN_BATCH_SIZE = 16
PER_DEVICE_EVAL_BATCH_SIZE = 16
WEIGHT_DECAY = 0.01
EVALUATION_STRATEGY = "epoch" 
LOGGING_STRATEGY = "epoch"
SAVE_STRATEGY = "epoch"
LOAD_BEST_MODEL_AT_END = True
METRIC_FOR_BEST_MODEL = "f1"