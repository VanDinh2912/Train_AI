import torch
import torch.nn as nn
import torchvision.models as models
from torchvision.models import ResNet18_Weights


def get_resnet18(num_classes=5, pretrained=True):
    """Tải ResNet18, thay classifier cuối"""
    if pretrained:
        weights = ResNet18_Weights.IMAGENET1K_V1
    else:
        weights = None
    model = models.resnet18(weights=weights)
    model.fc = nn.Linear(model.fc.in_features, num_classes)
    return model
