
# BGAI Image Super-Resolution

## Project Title
Broadcast-Gated Attention with Identity Adaptive Integration for Efficient Image Super-Resolution

## Project Description
This project reproduces and evaluates the BGAI framework for 4x single-image super-resolution.

The objective is to reconstruct high-resolution images from low-resolution inputs while preserving image details, edges, and textures.

## Main Components
- Broadcast-Gated Multi-Head Self-Attention (BGMSA)
- Identity Attention Adaptive Integration (IAAI)
- Inception Separate Orthogonal Convolution (ISOConv)
- Efficient Convolutional Feed-Forward Network (EConvFFN)

## Implementation
The experiments were conducted using Google Colab and GPU acceleration.

Training and testing configurations are maintained separately in the `configs` folder.

Project-specific scripts are maintained in the `scripts` folder.

The BGAI model architecture and BasicSR framework are external dependencies. They are not claimed as independently implemented source code in this project.

## Dataset
- Training dataset: DIV2K
- Testing dataset: Set5
- Super-resolution scale: 4x


## Project Structure

```text
BGAI-Image-Super-Resolution/
├── README.md
├── BGAI_Set5_comparison.png
├── configs/
│   └── train_BGAI_x4_100epochs.yml
└── scripts/
    ├── train.py
    ├── test.py
    └── visualize.py
```

## Training

Run in Google Colab after mounting Google Drive:

```python
%cd /content/gdrive/MyDrive/BGAI/BGAI

!python /content/gdrive/MyDrive/BGAI_Project_Source_Code/scripts/train.py
```

## Testing

```python
!python /content/gdrive/MyDrive/BGAI_Project_Source_Code/scripts/test.py
```

The testing configuration uses the available pretrained BGAI ×4 checkpoint.

## Visualization

```python
!python /content/gdrive/MyDrive/BGAI_Project_Source_Code/scripts/visualize.py \
  --lr "/content/gdrive/MyDrive/BGAI/BGAI/datasets/Set5/X4" \
  --sr "/content/gdrive/MyDrive/BGAI/BGAI/results/BGAI_Set5_Recovered/visualization/Set5" \
  --hr "/content/gdrive/MyDrive/BGAI/BGAI/datasets/Set5/HR_mod4" \
  --output "/content/gdrive/MyDrive/BGAI_Project_Source_Code/BGAI_Set5_comparison.png"
```

## Dependencies

- Python
- PyTorch
- BasicSR
- OpenCV
- NumPy
- Matplotlib

The BGAI architecture and BasicSR training framework are external dependencies.
