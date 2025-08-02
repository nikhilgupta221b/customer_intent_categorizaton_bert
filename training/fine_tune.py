import torch
import numpy as np
from transformers import AutoModelForSequenceClassification, Trainer, TrainingArguments, AutoTokenizer
from sklearn.metrics import accuracy_score, f1_score
from config import settings
from transformers import IntervalStrategy

def compute_metrics(eval_pred):
    """ Computes accuracy and F1-score for evaluation[cite: 53]. """
    logits, labels = eval_pred
    predictions = np.argmax(logits, axis=-1)
    acc = accuracy_score(labels, predictions)
    f1 = f1_score(labels, predictions, average='weighted')
    return {"accuracy": acc, "f1": f1}

def fine_tune_model(dataset_dict, id2label, label2id):
    """
    Script to run the model fine-tuning process.
    """
    # Check for MPS (Apple Silicon GPU) availability
    device = "mps" if torch.backends.mps.is_available() else "cpu"
    print(f"Using device: {device}")
    
    tokenizer = AutoTokenizer.from_pretrained(settings.BASE_MODEL_NAME)

    # Load the base distilbert-base-uncased model
    model = AutoModelForSequenceClassification.from_pretrained(
        settings.BASE_MODEL_NAME,
        num_labels=len(label2id),
        id2label=id2label,
        label2id=label2id
    ).to(device)

    # Define TrainingArguments
    training_args = TrainingArguments(
        output_dir=settings.TRAINING_OUTPUT_DIR,
        num_train_epochs=settings.NUM_TRAIN_EPOCHS,
        learning_rate=settings.LEARNING_RATE,
        per_device_train_batch_size=settings.PER_DEVICE_TRAIN_BATCH_SIZE,
        per_device_eval_batch_size=settings.PER_DEVICE_EVAL_BATCH_SIZE,
        weight_decay=settings.WEIGHT_DECAY,
        eval_strategy=IntervalStrategy.EPOCH,
        logging_strategy=IntervalStrategy.EPOCH,
        save_strategy=IntervalStrategy.EPOCH,
        load_best_model_at_end=settings.LOAD_BEST_MODEL_AT_END,
        metric_for_best_model=settings.METRIC_FOR_BEST_MODEL,
        push_to_hub=False,
        report_to="none"
    )

    # Initialize the Hugging Face Trainer
    trainer = Trainer(
        model=model,
        args=training_args,
        train_dataset=dataset_dict["train"],
        eval_dataset=dataset_dict["validation"],
        compute_metrics=compute_metrics,
        tokenizer=tokenizer
    )

    # Start the training process
    print("Starting model fine-tuning...")
    trainer.train()
    print("Fine-tuning complete.")

    # Save the fine-tuned model and its tokenizer
    trainer.save_model(settings.FINE_TUNED_MODEL_PATH)
    tokenizer.save_pretrained(settings.FINE_TUNED_MODEL_PATH)
    print(f"Model saved to {settings.FINE_TUNED_MODEL_PATH}")