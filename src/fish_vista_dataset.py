import torch
from torch import nn
from torch.utils.data import Dataset, DataLoader
import os
from PIL import Image
from pathlib import Path

traits = ["adipose_fin", "pelvic_fin", "barbel", "multiple_dorsal_fin"]

class FishVistaDataset(Dataset):
    def __init__(self, rows, root, transform):
        self.image_paths = [Path(root) / name for name in rows["file_name"]]
        self.targets = torch.tensor(
            rows[traits].to_numpy(dtype="float32")
        )
        self.transform = transform

    def __len__(self):
        return len(self.image_paths)

    def __getitem__(self, index):
        with Image.open(self.image_paths[index]) as photo:
            image = self.transform(photo.convert("RGB"))
        return image, self.targets[index]
