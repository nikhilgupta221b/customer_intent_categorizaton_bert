import pandas as pd
from datasets import Dataset, DatasetDict
from transformers import AutoTokenizer
from config import settings
import re

def load_and_preprocess_data():
    """
    Script to load, clean, and split the data.
    """
    # Load the dataset from the CSV file
    df = pd.read_csv(settings.DATA_FILE_PATH)

    # Select only the 'utterance' and 'intent' columns
    df = df[['utterance', 'intent']]

    # Rename columns to the generic 'text' and 'label' that the pipeline expects.
    # 'utterance' becomes 'text' and 'intent' becomes 'label'.
    df = df.rename(columns={'utterance': 'text', 'intent': 'label'})

    # Perform necessary text cleaning
    def clean_text(text):
        text = text.lower() # Lowercasing
        text = re.sub(r'[^\w\s]', '', text) # Remove special characters
        return text
    
    df['text'] = df['text'].apply(clean_text)

    # Encoding Categorical Labels
    unique_labels = df['label'].unique()
    label2id = {label: i for i, label in enumerate(unique_labels)}
    id2label = {i: label for label, i in label2id.items()}
    df['label'] = df['label'].map(label2id)

    # Convert pandas DataFrame to Hugging Face Dataset
    dataset = Dataset.from_pandas(df)

    # Tokenize the entire dataset
    tokenizer = AutoTokenizer.from_pretrained(settings.BASE_MODEL_NAME)

    def tokenize_function(examples):
        return tokenizer(examples["text"], padding="max_length", truncation=True)

    tokenized_dataset = dataset.map(tokenize_function, batched=True)

    # Split the dataset into training and validation sets
    train_test_split = tokenized_dataset.train_test_split(test_size=0.2, seed=42)
    dataset_dict = DatasetDict({
        'train': train_test_split['train'],
        'validation': train_test_split['test']
    })
    
    return dataset_dict, id2label, label2id