# src/model.py
import torch
import torch.nn as nn
import torch.optim as optim
import json

class IntentModel(nn.Module):
    def __init__(self, vocab_size, embed_dim=128, hidden_dim=256, num_classes=10):
        super(IntentModel, self).__init__()
        self.embedding = nn.Embedding(vocab_size, embed_dim)
        self.fc1 = nn.Linear(embed_dim, hidden_dim)
        self.relu = nn.ReLU()
        self.fc2 = nn.Linear(hidden_dim, hidden_dim)
        self.fc3 = nn.Linear(hidden_dim, num_classes)

    def forward(self, x):
        x = self.embedding(x)   # [batch, seq_len, embed_dim]
        x = x.mean(dim=1)       # simple average pooling
        x = self.relu(self.fc1(x))
        x = self.relu(self.fc2(x))
        return self.fc3(x)

def count_parameters(model):
    return sum(p.numel() for p in model.parameters() if p.requires_grad)

