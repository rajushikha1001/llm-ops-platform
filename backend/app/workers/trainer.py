import mlflow
from transformers import Trainer, TrainingArguments

def finetune(model, dataset):
    mlflow.start_run()

    training_args = TrainingArguments(
        output_dir = "./models",
        per_device_train_batch_size =2,
        num_train_ephochs=1,
        logging_steps=10
    )

    trainer = Trainer(
        model=model,
        args=training_args,
        train_dataset=dataset
    )

    trainer.train()
    mlflow.log_metric("loss", trainer.state.log_history[-1]["loss"])
    mlflow.end_run()