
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
BGAI_Project_Source_Code/
│
├── configs/
│
├── scripts/
│   └── visualize.py
│
├── BGAI_Set5_comparison.png
└── README.md
