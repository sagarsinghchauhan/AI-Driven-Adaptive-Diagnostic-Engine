import asyncio
from app.db import db

questions = [
    {
        "topic": "Introduction",
        "text": "What is Machine Learning?",
        "options": [
            "A programming language for data analysis",
            "A subset of AI that enables systems to learn from data without being explicitly programmed",
            "A database management system",
            "A type of computer hardware"
        ],
        "correct_answer": "A subset of AI that enables systems to learn from data without being explicitly programmed",
        "difficulty": 0.1,
        "tags": ["basics", "definition", "supervised", "unsupervised"]
    },
    {
        "topic": "Core Concepts",
        "text": "What is the difference between supervised and unsupervised learning?",
        "options": [
            "Supervised uses more data than unsupervised",
            "Supervised learning uses labeled data while unsupervised learning finds patterns in unlabeled data",
            "Supervised is faster than unsupervised",
            "There is no difference, they are the same"
        ],
        "correct_answer": "Supervised learning uses labeled data while unsupervised learning finds patterns in unlabeled data",
        "difficulty": 0.15,
        "tags": ["supervised", "unsupervised", "basics", "classification"]
    },
    {
        "topic": "Data Splitting",
        "text": "What is a training dataset and a test dataset?",
        "options": [
            "Training data is for validation, test data is for training",
            "They are the same dataset used at different times",
            "Training data trains the model, test data evaluates its performance on unseen data",
            "Test data is always larger than training data"
        ],
        "correct_answer": "Training data trains the model, test data evaluates its performance on unseen data",
        "difficulty": 0.15,
        "tags": ["basics", "training", "testing", "evaluation"]
    },
    {
        "topic": "Model Evaluation",
        "text": "What is overfitting in machine learning?",
        "options": [
            "When a model performs equally well on training and test data",
            "When a model is too simple to capture patterns",
            "When a model learns training data too well including noise and performs poorly on new data",
            "When the dataset is too large for the model"
        ],
        "correct_answer": "When a model learns training data too well including noise and performs poorly on new data",
        "difficulty": 0.2,
        "tags": ["overfitting", "bias-variance", "regularization", "basics"]
    },
    {
        "topic": "Feature Engineering",
        "text": "What is a feature in machine learning?",
        "options": [
            "The output prediction of a model",
            "An individual measurable property or input variable used by the model",
            "The algorithm used to train the model",
            "The error metric of the model"
        ],
        "correct_answer": "An individual measurable property or input variable used by the model",
        "difficulty": 0.1,
        "tags": ["features", "basics", "input", "preprocessing"]
    },
    {
        "topic": "Neural Networks",
        "text": "What is the purpose of the activation function in a neural network?",
        "options": [
            "To normalize the input data before training",
            "To introduce non-linearity so the network can learn complex patterns",
            "To calculate the loss between predictions and true values",
            "To reduce the number of parameters in the model"
        ],
        "correct_answer": "To introduce non-linearity so the network can learn complex patterns",
        "difficulty": 0.35,
        "tags": ["neural networks", "activation function", "ReLU", "sigmoid", "intermediate"]
    },
    {
        "topic": "Optimization",
        "text": "Explain the concept of gradient descent and how it works.",
        "options": [
            "An algorithm that increases the loss function to find the maximum",
            "A method to split data into training and test sets",
            "An iterative optimization algorithm that minimizes loss by updating parameters in the direction of steepest descent",
            "A technique to normalize input features"
        ],
        "correct_answer": "An iterative optimization algorithm that minimizes loss by updating parameters in the direction of steepest descent",
        "difficulty": 0.4,
        "tags": ["gradient descent", "optimization", "learning rate", "intermediate"]
    },
    {
        "topic": "Regularization",
        "text": "What is the difference between L1 and L2 regularization?",
        "options": [
            "L1 uses squared weights, L2 uses absolute weights",
            "L1 adds absolute weight penalties and produces sparse models, L2 adds squared weight penalties and shrinks all weights",
            "L1 is for classification, L2 is for regression",
            "They are identical in effect but differ in computational cost"
        ],
        "correct_answer": "L1 adds absolute weight penalties and produces sparse models, L2 adds squared weight penalties and shrinks all weights",
        "difficulty": 0.45,
        "tags": ["regularization", "L1", "L2", "lasso", "ridge", "intermediate"]
    },
    {
        "topic": "Model Evaluation",
        "text": "What is cross-validation and why is it used?",
        "options": [
            "A method to cross-check data entries for errors",
            "Splitting data only once into train and test sets",
            "A technique that evaluates model performance by training and testing on multiple different splits of the data",
            "A way to merge multiple datasets together"
        ],
        "correct_answer": "A technique that evaluates model performance by training and testing on multiple different splits of the data",
        "difficulty": 0.35,
        "tags": ["cross-validation", "k-fold", "evaluation", "intermediate"]
    },
    {
        "topic": "Ensemble Methods",
        "text": "How does a Random Forest algorithm work?",
        "options": [
            "A single large decision tree with many branches",
            "An ensemble of decision trees trained on random data subsets with random feature selection, combined by voting or averaging",
            "A neural network with random weight initialization",
            "A clustering algorithm that randomly assigns data to groups"
        ],
        "correct_answer": "An ensemble of decision trees trained on random data subsets with random feature selection, combined by voting or averaging",
        "difficulty": 0.45,
        "tags": ["random forest", "ensemble", "decision tree", "bagging", "intermediate"]
    },
    {
        "topic": "Deep Learning",
        "text": "What is the vanishing gradient problem in deep neural networks?",
        "options": [
            "When the neural network's loss function reaches zero too quickly",
            "When gradients become extremely small during backpropagation causing early layers to train very slowly",
            "When the model uses too much GPU memory",
            "When the validation accuracy is higher than training accuracy"
        ],
        "correct_answer": "When gradients become extremely small during backpropagation causing early layers to train very slowly",
        "difficulty": 0.65,
        "tags": ["vanishing gradient", "deep learning", "backpropagation", "advanced"]
    },
    {
        "topic": "Transformers",
        "text": "Explain the attention mechanism and its role in Transformers.",
        "options": [
            "A mechanism that reduces model size by removing unnecessary neurons",
            "A mechanism allowing the model to dynamically focus on relevant parts of input using Query Key Value computations",
            "A technique for data augmentation in NLP tasks",
            "A method to speed up matrix multiplication in neural networks"
        ],
        "correct_answer": "A mechanism allowing the model to dynamically focus on relevant parts of input using Query Key Value computations",
        "difficulty": 0.75,
        "tags": ["attention", "transformer", "NLP", "self-attention", "advanced"]
    },
    {
        "topic": "Model Theory",
        "text": "What is the bias-variance tradeoff?",
        "options": [
            "The tradeoff between training speed and model accuracy",
            "The balance between model complexity and generalization — simple models have high bias, complex models have high variance",
            "The difference between training loss and test loss",
            "The tradeoff between the number of features and number of training samples"
        ],
        "correct_answer": "The balance between model complexity and generalization — simple models have high bias, complex models have high variance",
        "difficulty": 0.5,
        "tags": ["bias", "variance", "tradeoff", "generalization", "intermediate"]
    },
    {
        "topic": "Transfer Learning",
        "text": "What is transfer learning and when should you use it?",
        "options": [
            "Training a model from scratch on a completely new dataset",
            "Moving model weights from one computer to another",
            "Using a model pretrained on one task as the starting point for a related task",
            "A technique to transfer data between different database formats"
        ],
        "correct_answer": "Using a model pretrained on one task as the starting point for a related task",
        "difficulty": 0.6,
        "tags": ["transfer learning", "pretrained", "fine-tuning", "deep learning", "advanced"]
    },
    {
        "topic": "Generative Models",
        "text": "What are GANs (Generative Adversarial Networks) and how do they work?",
        "options": [
            "A single neural network that generates and analyzes data simultaneously",
            "Two competing networks where a generator creates fake data and a discriminator tries to detect it",
            "A type of recurrent neural network for sequence generation",
            "An algorithm that generates random training data for data augmentation"
        ],
        "correct_answer": "Two competing networks where a generator creates fake data and a discriminator tries to detect it",
        "difficulty": 0.7,
        "tags": ["GAN", "generative", "discriminator", "generator", "advanced"]
    },
    {
        "topic": "Dimensionality",
        "text": "What is the curse of dimensionality?",
        "options": [
            "The difficulty of coding in multiple programming languages simultaneously",
            "The exponential increase in data sparsity and computational complexity as the number of features grows",
            "The problem of having too many output classes in classification",
            "The challenge of training models with too many layers"
        ],
        "correct_answer": "The exponential increase in data sparsity and computational complexity as the number of features grows",
        "difficulty": 0.6,
        "tags": ["dimensionality", "high-dimensional", "curse", "advanced", "theory"]
    },
    {
        "topic": "NLP",
        "text": "Explain how BERT works and what makes it different from previous NLP models.",
        "options": [
            "BERT is a recurrent neural network that processes text left to right",
            "BERT is a bidirectional Transformer encoder pretrained on masked language modeling and next sentence prediction",
            "BERT is a generative model that produces text like GPT",
            "BERT uses convolutional layers to extract features from text sequences"
        ],
        "correct_answer": "BERT is a bidirectional Transformer encoder pretrained on masked language modeling and next sentence prediction",
        "difficulty": 0.8,
        "tags": ["BERT", "NLP", "transformer", "pretraining", "advanced"]
    },
    {
        "topic": "Reinforcement Learning",
        "text": "What is reinforcement learning and what are its key components?",
        "options": [
            "A method where an agent learns from labeled training examples provided by a teacher",
            "An unsupervised clustering technique for grouping similar data",
            "A learning paradigm where an agent learns to maximize cumulative reward through trial and error interactions with an environment",
            "A technique for reducing the dimensionality of input data"
        ],
        "correct_answer": "A learning paradigm where an agent learns to maximize cumulative reward through trial and error interactions with an environment",
        "difficulty": 0.65,
        "tags": ["reinforcement learning", "reward", "agent", "policy", "advanced"]
    },
    {
        "topic": "Deep Learning",
        "text": "What is batch normalization and why is it effective?",
        "options": [
            "A technique to increase the batch size during training for faster convergence",
            "Normalizing layer inputs to have zero mean and unit variance per batch to stabilize and accelerate training",
            "A method to normalize the final output predictions to sum to one",
            "Splitting training data into batches of equal size"
        ],
        "correct_answer": "Normalizing layer inputs to have zero mean and unit variance per batch to stabilize and accelerate training",
        "difficulty": 0.55,
        "tags": ["batch normalization", "deep learning", "training", "intermediate"]
    },
    {
        "topic": "Model Theory",
        "text": "What is the difference between parametric and non-parametric models in machine learning?",
        "options": [
            "Parametric models have no parameters, non-parametric models have parameters",
            "Parametric models have a fixed number of parameters regardless of data size, non-parametric models grow in complexity with data",
            "Parametric models are always more accurate than non-parametric models",
            "Parametric models require more training data than non-parametric models"
        ],
        "correct_answer": "Parametric models have a fixed number of parameters regardless of data size, non-parametric models grow in complexity with data",
        "difficulty": 0.7,
        "tags": ["parametric", "non-parametric", "model theory", "advanced"]
    },
    {
        "topic": "Computer Vision",
        "text": "Explain the architecture and working of a Convolutional Neural Network (CNN).",
        "options": [
            "A network that uses only fully connected layers to process images pixel by pixel",
            "A network using learnable filters that slide over inputs to detect spatial patterns, followed by pooling layers for downsampling",
            "A recurrent network that processes image rows sequentially",
            "A network that only works with grayscale images using threshold operations"
        ],
        "correct_answer": "A network using learnable filters that slide over inputs to detect spatial patterns, followed by pooling layers for downsampling",
        "difficulty": 0.5,
        "tags": ["CNN", "convolutional", "image", "pooling", "intermediate"]
    },
    {
        "topic": "Dimensionality Reduction",
        "text": "What is Principal Component Analysis (PCA) and how does it work?",
        "options": [
            "A supervised classification algorithm using principal vectors",
            "A technique that finds orthogonal directions of maximum variance in data to project it into lower dimensions",
            "A clustering algorithm that groups data into principal clusters",
            "A method to increase the number of features by combining existing ones"
        ],
        "correct_answer": "A technique that finds orthogonal directions of maximum variance in data to project it into lower dimensions",
        "difficulty": 0.55,
        "tags": ["PCA", "dimensionality reduction", "eigenvectors", "intermediate"]
    },
    {
        "topic": "ML System Design",
        "text": "What are the SOLID principles, and how do they apply to ML systems?",
        "options": [
            "SOLID principles only apply to software engineering and have no relevance to ML",
            "SOLID principles guide ML system design through separation of concerns, extensible interfaces, and dependency abstractions",
            "SOLID stands for Scalable Optimized Learning In Deep networks",
            "SOLID principles require ML models to always use object-oriented programming"
        ],
        "correct_answer": "SOLID principles guide ML system design through separation of concerns, extensible interfaces, and dependency abstractions",
        "difficulty": 0.85,
        "tags": ["system design", "architecture", "advanced", "MLOps"]
    },
    {
        "topic": "Advanced Evaluation",
        "text": "What is model calibration and why does it matter?",
        "options": [
            "Adjusting model hyperparameters to improve training speed",
            "Ensuring predicted probabilities accurately reflect true outcome frequencies in the real world",
            "Calibrating GPU memory usage during model training",
            "Normalizing model outputs to ensure they sum to one"
        ],
        "correct_answer": "Ensuring predicted probabilities accurately reflect true outcome frequencies in the real world",
        "difficulty": 0.8,
        "tags": ["calibration", "probability", "evaluation", "advanced"]
    },
    {
        "topic": "Federated Learning",
        "text": "What are the key challenges and approaches in federated learning?",
        "options": [
            "A technique to speed up centralized model training by distributing computation",
            "A distributed learning approach where models are trained locally on private data and only model updates are shared with a central server",
            "A method to federate or merge multiple separately trained models by averaging their outputs",
            "A cloud-based training approach that uses federated cloud servers"
        ],
        "correct_answer": "A distributed learning approach where models are trained locally on private data and only model updates are shared with a central server",
        "difficulty": 0.9,
        "tags": ["federated learning", "privacy", "distributed", "advanced"]
    }
]

async def seed():
    # Clear existing questions
    # await db["questions"].delete_many({})

    
    # Insert all questions
    result = await db["questions"].insert_many(questions)
    print(f"Inserted {len(result.inserted_ids)} questions into database!")

if __name__ == "__main__":
    asyncio.run(seed())
