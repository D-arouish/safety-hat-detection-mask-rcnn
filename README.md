# Safety Hat Detection with Mask R-CNN

Instance-segmentation project that detects safety helmets in workplace images using Mask R-CNN. The repository includes the annotated dataset, training code, evaluation notebooks, metrics, and example predictions.

## Demo

| Prediction examples | Training evidence |
| --- | --- |
| ![Prediction example 1](docs/images/1.png) | ![Training and validation loss](docs/images/graphs/training_and_validation_loss.png) |
| ![Prediction example 2](docs/images/2.png) | ![Confusion matrix](docs/images/graphs/confusion_matrix.png) |

More examples are available in [`docs/images`](docs/images), and the complete evaluation workflow is in [`test_model_FV.ipynb`](samples/hats/test_model_FV.ipynb).

## Highlights

- Pixel-level safety-hat segmentation with bounding boxes and confidence scores
- Custom Mask R-CNN configuration for one foreground class
- VGG Image Annotator (VIA) polygon annotations
- 150 training images and 30 validation images
- Training and validation logs, confusion matrix, and loss curves
- Reproducible inference notebook and test images

## Results

The recorded 20-epoch training run produced:

| Metric | Value |
| --- | ---: |
| Final training loss | 0.2068 |
| Final validation loss | 0.1734 |
| Safety-hat true positives | 30 |
| Safety-hat false positives | 2 |
| Safety-hat false negatives | 0 |

These values come from the included experiment artifacts. The test notebook reports an average precision of `1.0` on its small demonstration set; this should not be interpreted as performance on a large independent benchmark.

## Project structure

```text
.
├── docs/images/                 # README figures and prediction examples
├── mrcnn/                       # Mask R-CNN implementation
├── samples/hats/
│   ├── datasets/                # Train/validation images and VIA annotations
│   ├── test_images/             # Images used for inference
│   ├── hats.py                  # Training and inference entry point
│   ├── hats.ipynb               # Experiment notebook
│   └── test_model_FV.ipynb      # Evaluation and visual results
├── requirements.txt
└── setup.py
```

## Installation

The project uses the legacy TensorFlow 1.x / Keras 2.x Mask R-CNN stack. For the most reproducible setup, use **Python 3.7** in an isolated environment.

```bash
git clone https://github.com/D-arouish/safety-hat-detection-mask-rcnn.git
cd safety-hat-detection-mask-rcnn

python3.7 -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
python -m pip install --upgrade "pip<24" setuptools wheel
pip install -r requirements.txt
pip install -e .
```

GPU execution requires a CUDA/cuDNN combination compatible with TensorFlow 1.15. The default requirements install the CPU package to keep the environment portable.

## Training

The dataset folders must contain VIA JSON annotations alongside the images.

```bash
python samples/hats/hats.py train \
  --dataset=samples/hats/datasets \
  --weights=coco \
  --logs=logs
```

If you already have trained weights, replace `coco` with the path to the `.h5` file. Generated weights and logs are ignored by Git.

## Inference and evaluation

Start Jupyter and open the evaluation notebook:

```bash
jupyter notebook samples/hats/test_model_FV.ipynb
```

The notebook loads test images, runs detection, draws masks and bounding boxes, and calculates the experiment metrics. The training history is preserved in [`training.txt`](samples/hats/training.txt) and [`logs.txt`](samples/hats/logs.txt).

## Model configuration

| Parameter | Value |
| --- | --- |
| Classes | Background + Safety Hat |
| Images per GPU | 1 |
| Steps per epoch | 100 |
| Learning rate | 0.001 |
| Training confidence threshold | 0.9 |
| Inference confidence threshold | 0.7 |
| Epochs | 20 |

## Limitations and future work

- The dataset is small and should be expanded with more environments, lighting conditions, and helmet types.
- Results should be validated on a separate, larger test set.
- The legacy TensorFlow/Keras stack should eventually be migrated to a maintained framework.
- Data augmentation, learning-rate scheduling, and early stopping could improve robustness.

## License

This project is distributed under the license included in [`LICENSE`](LICENSE). The Mask R-CNN implementation is based on the Matterport project.
